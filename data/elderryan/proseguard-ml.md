# ElderRyan/ProseGuard-ML

## Resumen

ProseGuard-ML es un motor de deteccion de texto generado por IA que se ejecuta integramente en el cliente mediante Rust compilado a WebAssembly. Lo desarrolla ElderRyan (Ryan Kung) y se distribuye como un binario de 679 KiB (389 KiB comprimido con gzip) que incluye tanto el codigo como los parametros estadisticos cuantizados. No es un modelo neuronal: es un clasificador estadistico que combina modelos de Markov hasheados, un gradient boosting calibrado (LightGBM) y atribuciones SHAP exactas, todo sin dependencias externas.

El modelo resuelve el problema de la verificacion de autoria en entornos donde no se puede enviar texto a un servidor: deteccion de texto generado por IA con atribucion a nivel de frase, latencia de 2,5 a 6,8 ms por documento y cero subidas de red. Soporta ingles, chino simplificado, chino tradicional y japones. Es relevante por su enfoque de eficiencia extrema: demuestra que una tarea habitualmente delegada a transformers de cientos de MB puede abordarse con menos de 1 MB de artefactos deterministas.

La familia se completa con dos modelos neuronales companeros: ProseGuard-mmBERT-small (encoder multilingue destilado de 22 capas, 51,8 MB en Web Q4) y ProseGuard-mmBERT-base (295,9 MB en INT8 ONNX), pensados para verificacion de alta exigencia donde el motor ligero no basta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador estadistico hibrido: Dual-PPM hasheado, MLE de mezcla distribucional, NBSVM hasheado y bosque LightGBM de 115 arboles |
| Parametros totales | No aplica (modelo no neuronal; tablas binarias de 320 KiB + 154 KiB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos estadisticos empaquetados en tablas binarias; los companeros neuronales usan Web Q4 e INT8) |
| Idiomas soportados | Ingles, chino simplificado, chino tradicional, japones |
| Licencia | MIT |
| Formato de pesos | Tablas binarias propietarias (`ml_tables.bin`, `gbdt_forest.bin`) y modulo WASM (`wasm32-unknown-unknown`) |

## Arquitectura y entrenamiento

El motor mapea cada documento UTF-8 a un vector de 28 dimensiones construido a partir de seis componentes. Primero, un Dual-PPM que calcula razones de verosimilitud de transiciones de Markov hasheadas de orden 1 a 3, con shrinkage empirico de Bayes y estimacion de sorpresa de Shannon condicional. Segundo, un MLE de mezcla distribucional que estima la fraccion de mezcla IA del documento (alpha entre 0 y 1) mediante Newton-Raphson amortiguado sobre verosimilitudes de unigramas y bigramas suavizadas. Tercero, un ritmo de sorpresa de 9 dimensiones con exponente de Hurst por rango reescalado (R/S). Cuarto, topologia de red de coocurrencia lexica (coeficiente de clustering local y asortatividad de grado). Quinto, un NBSVM con feature hashing firmado de 65.536 cubos, TF sublinear y plegado CJK tradicional-simplificado sin coste adicional, con aislamiento de kana japones via hash-salt. Sexto, un bosque LightGBM de 115 arboles calibrado con isotonic + Platt sobre pliegues disjuntos, con atribuciones Shapley exactas asignadas en pila dentro de WebAssembly.

No hay datos publicados sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones por idioma) ni sobre el uso de RLHF o DPO, lo cual es coherente con un modelo no generativo. La innovacion tecnica principal es la ingenieria: cero dependencias en `Cargo.toml`, verificacion de integridad SHA-256 y CRC32 IEEE 802.3 en el cargador, y ejecucion determinista en el navegador sin llamadas de red.

## Capacidades

- Deteccion de texto generado por IA con salida de porcentaje (`aiPct`) y veredicto.
- Atribucion a nivel de frase, indicando que oraciones del documento son mas probables de ser generadas por IA.
- Estimacion de la fraccion de mezcla IA del documento (`mleAlphaPct`).
- Soporte multilingue para ingles, chino simplificado, chino tradicional y japones, con plegado automatico CJK y aislamiento de kana.
- Parametrizacion por genero textual (`genreCode`) y sensibilidad (`sensitivityCode`).
- Ejecucion local en navegador o Node.js via WebAssembly, sin subida de datos.
- Verificacion de integridad del binario y de las tablas de pesos en el cargador.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el motor puede clasificar articulos enviados por usuarios en el propio navegador antes de llegar al servidor, con latencia inferior a 7 ms y sin exponer el texto a terceros.
- Verificacion de autoria en entornos educativos: integrado en un editor web, marca frases sospechosas de generacion automatica mientras el alumno escribe, manteniendo el texto en el dispositivo.
- Filtro de primera pasada en pipelines de revision periodistica: descarta rapidamente documentos claramente humanos o claramente generados, dejando solo los casos ambiguos para los modelos companeros mmBERT.
- Procesamiento por lotes en el cliente para herramientas de escritura: analiza borradores localmente y ofrece indicadores de estilo sin coste de servidor ni cuotas de API.
- Analisis forense de documentos en entornos air-gapped: al no requerir red ni dependencias, puede desplegarse en sistemas aislados para triaje inicial de corpus sospechosos.
- Extension de navegador para verificacion de fuentes: clasifica articulos en el momento de la lectura y muestra el porcentaje de IA junto con las frases atribuidas, sin enviar la URL ni el contenido a ningun backend.
- Preprocesado para datasets de entrenamiento: etiqueta grandes volumenes de texto con un coste computacional minimo antes de pasar a anotacion humana o a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Relacion con el split | ProseGuard-ML (679 KB WASM) | mmBERT-small (51,8 MB Q4) | mmBERT-base (295,9 MB INT8) |
|---|---|---|---|---|
| OOD-2026 (N=700), AUROC / TPR@1%FPR | Zero-shot | 0,9098 / 39,3% | 0,9832 / 76,8% | 0,9987 / 100,0% |
| NLPCC-2025 ZH, AUROC / TPR@1%FPR | Zero-shot | 0,9647 / 58,3% | 0,9840 / 75,5% | 0,9922 / 90,3% |
| C-ReD ZH, AUROC / TPR@1%FPR | Test retenido | 0,9985 / 97,1% | 0,9990 / 96,8% | 0,9989 / 97,5% |
| AnxForever ZH Hybrid, AUROC / TPR@1%FPR | Test retenido | 0,9800 / 79,8% | 0,9845 / 83,6% | 0,9847 / 75,5% |
| RAID + MAGE EN Attacks, AUROC / TPR@1%FPR | Test retenido | 0,8272 / 44,5% | 0,8975 / 53,9% | 0,8621 / 50,7% |
| Latencia CPU por articulo | Apple M1 Max | 2,5 - 6,8 ms | 214 ms (~35 ms WebGPU) | 247 ms |

## Requisitos de hardware

- VRAM: no aplica; el motor no usa GPU y ejecuta en CPU.
- Memoria: el binario WASM ocupa 679 KiB y las tablas 474 KiB; el conjunto cabe holgadamente en cualquier dispositivo con un navegador moderno.
- GPU recomendadas: ninguna. Los modelos companeros mmBERT pueden acelerarse con WebGPU (~35 ms en mmBERT-small).
- Cabe en cualquier hardware consumer: moviles, portatiles y equipos de gama baja con soporte WebAssembly.
- Opciones de despliegue: navegador via `wasm-loader.js` (ES/CommonJS), Node.js, o cualquier runtime WASM (`wasm32-unknown-unknown`).
- Latencia: 2,5 a 6,8 ms por articulo en Apple M1 Max; throughput no publicado para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Latencia CPU |
|---|---|---|---|---|---|
| ProseGuard-ML | Estadistico + GBDT en WASM | 679 KiB | EN, ZH, JA | MIT | 2,5 - 6,8 ms |
| ProseGuard-mmBERT-small | Encoder destilado 22 capas | 51,8 MB (Q4) | EN, ZH, JA | No disponible | 214 ms |
| ProseGuard-mmBERT-base | Encoder multilingue | 295,9 MB (INT8) | EN, ZH, JA | No disponible | 247 ms |

No se dispone de datos sobre detectores de IA de terceros (GPTZero, Originality.ai, OpenAI Classifier) en la informacion proporcionada, por lo que no se incluye comparacion con ellos.

## Limitaciones y advertencias

- Los modelos de n-gramas y ritmo por debajo de 1 MB fallan ante generadores de frontera que suprimen plantillas de transicion estandar y varian la cadencia de las frases; el propio autor cita Claude Opus 5 en OOD-2026 como caso problematico.
- El rendimiento en ataques adversarios en ingles (RAID + MAGE) es notablemente inferior al de los companeros neuronales (AUROC 0,8272 frente a 0,8975).
- No hay informacion publicada sobre sesgos por genero textual, dominio o variante dialectal.
- Riesgo de falsos positivos en textos humanos muy formulaicos o con estilos repetitivos, dado el peso de las caracteristicas de n-gramas y ritmo.
- La cobertura linguistica se limita a cuatro idiomas; no hay soporte declarado para espanol ni otras lenguas.
- Aunque la model card declara licencia MIT, la informacion de Hugging Face no la registra en el campo de licencia; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- El repo figura con 0 GB y 0 descargas, lo que sugiere publicacion muy reciente o ausencia de artefactos subidos; verificar la disponibilidad real de los binarios.
- Para verificacion de alto riesgo frente a modelos de frontera, el autor recomienda usar ProseGuard-ML solo como filtro de primera pasada junto a mmBERT-small o mmBERT-base.

## Enlaces

- Hugging Face: https://huggingface.co/ElderRyan/ProseGuard-ML
- Modelo companero small: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-small
- Modelo companero base: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-base
- Demo en vivo: https://aidetect.rist.edu.rs
- Informe tecnico: Ryan Kung, "AIDetect: Sub-Megabyte Client-Side AI Text Detection via Hashed Statistical Models, Calibrated Gradient Boosted Trees, and Exact TreeSHAP in WebAssembly" (RIST-CS-AI-2026-03)
