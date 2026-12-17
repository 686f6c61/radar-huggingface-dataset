# ElderRyan/ProseGuard-ML

## Resumen

ProseGuard-ML es un clasificador de texto generado por IA desarrollado por ElderRyan (Ryan Kung) que se distribuye como un modulo WebAssembly de 679 KiB (389 KiB comprimido con gzip) con cero dependencias en tiempo de ejecucion. No es un modelo neuronal: combina caracteristicas estilometricas (PPM con hash, mezcla de distribuciones MLE, ritmo de sorpresa, exponente de Hurst, topologia de co-ocurrencia lexica), un NBSVM con feature hashing de 65.536 cubetas y un bosque LightGBM calibrado de 115 arboles con atribuciones TreeSHAP exactas.

Su relevancia radica en el despliegue: toda la inferencia ocurre en el navegador o en Node.js sin subir el texto a ningun servidor, con una latencia de 2,5 a 6,8 ms por documento. Esta pensado como filtro de primera pasada para deteccion de texto generado por IA en ingles, chino simplificado, chino tradicional y japones, con atribucion a nivel de frase.

El rendimiento es modesto en generadores fronterizos recientes: 0,864 ROC-AUC y 39,3% TPR@1%FPR en el conjunto OOD-2026 Modern. El propio autor recomienda emparejarlo con sus modelos neuronales complementarios (`ProseGuard-mmBERT-small` y `ProseGuard-mmBERT-base`) para verificacion de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble estadistico: Dual-PPM con hash (ordenes 1-3), mezcla MLE de distribuciones, NBSVM con feature hashing (65.536 cubetas), bosque LightGBM de 115 arboles calibrado, TreeSHAP exacto. No es un transformer |
| Parametros totales | No disponible en terminos de parametros neuronales; los pesos son tablas binarias de 474 KiB en total (`ml_tables.bin` 320 KiB + `gbdt_forest.bin` 154 KiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica; los parametros estadisticos se almacenan en tablas binarias empaquetadas de 65.536 cubetas |
| Idiomas soportados | Ingles, chino simplificado, chino tradicional y japones |
| Licencia | MIT |
| Formato de pesos | Tablas binarias propietarias (`weights/ml_tables.bin`, `weights/gbdt_forest.bin`) mas modulo `prose_guard_wasm.wasm` compilado con `wasm32-unknown-unknown` |

## Arquitectura y entrenamiento

ProseGuard-ML proyecta cada documento UTF-8 sobre un vector de 28 caracteristicas respaldado por dos tablas binarias inmutables. El pipeline incluye: Dual-PPM con ordenes 1 a 3 de ratios de verosimilitud de transiciones de Markov con contraccion de Bayes empirica y estimacion de sorpresa de Shannon condicional; una mezcla de distribuciones concavas que estima la fraccion de mezcla IA del documento (alpha en [0,1]) mediante Newton-Raphson amortiguado sobre verosimilitudes de unigramas y bigramas suavizados; derivadas de sorpresa condicional en 9 dimensiones junto con un exponente de Hurst por rango reescalado (R/S); topologia de red de co-ocurrencia de palabras (coeficiente de agrupamiento local y asortatividad de grado sobre grafos lexicos deslizantes); un NBSVM con feature hashing con signo de Rademacher y TF sublineal en 65.536 cubetas, con plegado de CJK tradicional a simplificado de coste cero y aislamiento de kana japones mediante salt de hash (`0x4A41_0000`); y un bosque LightGBM de 115 arboles entrenado con pliegues disjuntos (out-of-fold), calibracion de colas con Isotonic + Platt y atribuciones de Shapley exactas dependientes de la ruta, todo asignado en pila dentro de WebAssembly.

El entrenamiento se realizo sobre pliegues disjuntos para obtener predicciones out-of-fold y evitar sobreajuste en la calibracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de refuerzo como RLHF o DPO, que no aplican a un modelo de arboles y estadisticas. La innovacion tecnica principal es la ausencia total de dependencias en Rust (`[dependencies]` vacio en `Cargo.toml`) y el conjunto completo (modulo + pesos) por debajo de 1 MiB, con verificacion de integridad SHA-256 y CRC32 IEEE 802.3 en el cargador JavaScript.

## Capacidades

- Clasificacion binaria de texto generado por IA frente a texto humano, con porcentaje de probabilidad (`aiPct`), veredicto y fraccion de mezcla estimada (`mleAlphaPct`).
- Atribucion a nivel de frase: devuelve un array `sentences` con la puntuacion de cada frase del documento.
- Deteccion multilingue en ingles, chino simplificado, chino tradicional y japones, con plegado CJK y aislamiento de kana.
- Atribuciones explicables por instancia mediante TreeSHAP exacto (Shapley path-dependent) calculado en WebAssembly.
- Ejecucion 100% local en navegador o Node.js sin subida de red, con latencia de 2,5 a 6,8 ms por documento.
- Parametrizacion por genero (`genreCode`) y sensibilidad (`sensitivityCode`) en la API `analyzeArticle`.
- Sin soporte de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modulo de 679 KiB se integra en el cliente y clasifica articulos enviados por usuarios en menos de 7 ms, sin enviar el texto a servidores externos y sin coste de infraestructura de inferencia.
- Filtro de primera pasada en pipelines de verificacion academica: descarta rapidamente documentos claramente humanos o claramente generados y envia los casos limite (borderline) a `ProseGuard-mmBERT-small` o `ProseGuard-mmBERT-base`, reduciendo el coste de GPU del modelo neuronal.
- Extension de navegador para lectores: analiza en local articulos, publicaciones o correos sospechosos sin salida de datos, lo que encaja con requisitos de privacidad de datos personales.
- Deteccion de mezcla en textos hibridos: la estimacion `mleAlphaPct` y la atribucion por frase permiten localizar que parrafos concretos de un documento han sido generados por IA frente a los escritos por una persona.
- Analisis de corpus multilingue CJK: el plegado de chino tradicional a simplificado y el aislamiento de kana permiten procesar contenido de medios chinos y japoneses con un unico binario, sin tokenizadores externos.
- Auditoria reproducible en CI/CD: el cargador JavaScript verifica SHA-256 y CRC32 del modulo y de las tablas, de modo que un pipeline puede comprobar la integridad de los pesos antes de ejecutar la clasificacion sobre un lote de documentos.
- Investigacion sobre estilometria: las 28 caracteristicas (ratios de Markov, sorpresa, Hurst, topologia lexica) y las atribuciones TreeSHAP exactas permiten inspeccionar que senales impulsan cada veredicto, algo poco frecuente en detectores neuronales.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| OOD-2026 Modern (338 humanos vs 56 IA, generadores de 2026) | ROC-AUC | 0,864 |
| OOD-2026 Modern | TPR@1%FPR | 39,3% (IC 95%: 21-52%) |
| OOD-2026 Modern | TPR@1%FPR frente a `Oxidane/TMR` | 39,3% vs 50,0% |
| OOD-2026 Modern | TPR@1%FPR frente a `e5-small-lora` | 39,3% vs 25,0% |
| OOD-2026 Modern | Deteccion de 12 pasajes de Claude Opus 5 a 1% FPR | 0 de 12 |
| OOD-2026 Modern | Falsos positivos a umbral 0,5 en articulos PubMed de no nativos | 3,8% (7/183) |
| NLPCC-2025 Chinese (N=1.400) | TPR@1%FPR | 58,3% |
| C-ReD (N=1.400) | TPR@1%FPR | 97,1% |
| AnxForever (N=1.400) | TPR@1%FPR | 79,8% |
| RAID+MAGE (N=1.400) | TPR@1%FPR | 44,5% |

No se han publicado resultados de benchmarks de APIs comerciales (GPTZero, Originality.ai, Pangram, ZeroGPT) sobre el conjunto OOD-2026 Modern en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB. El modelo no usa GPU; el binario WebAssembly (679 KiB) y las tablas (474 KiB) se ejecutan en CPU.
- GPU recomendadas: no aplica; funciona en cualquier CPU con soporte WebAssembly, incluidos moviles y navegadores.
- Cabe en cualquier dispositivo consumer: el paquete completo ocupa menos de 1 MiB sin comprimir y 389 KiB con gzip.
- Opciones de despliegue: navegador via `wasm-loader.js` (ES/CommonJS), Node.js, y cualquier runtime WebAssembly (Wasmtime, Wasmer) si se compila el crate Rust. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,5 a 6,8 ms por documento segun el autor; no se reportan cifras de throughput agregado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | TPR@1%FPR en OOD-2026 Modern | Licencia |
|---|---|---|---|---|---|
| ProseGuard-ML | Ensemble estadistico + GBDT en WASM | 679 KiB (389 KiB gzip) | EN, ZH, JA | 39,3% | MIT |
| ProseGuard-mmBERT-small | Encoder neuronal destilado de 22 capas | 51,8 MB (Web Q4) | Multilingue | No disponible | No disponible en la informacion proporcionada |
| ProseGuard-mmBERT-base | Encoder neuronal | 295,9 MB (INT8 ONNX) | Multilingue | No disponible | No disponible en la informacion proporcionada |
| Oxidane/TMR | No disponible | No disponible | No disponible | 50,0% | No disponible |
| e5-small-lora | Modelo de embeddings con LoRA | No disponible | No disponible | 25,0% | No disponible |

Los modelos comparables de la misma categoria (detectores de texto IA ligeros y desplegables en cliente) no estan caracterizados en detalle en la informacion disponible; la comparativa se limita a los datos de TPR@1%FPR reportados por el autor sobre el mismo split.

## Limitaciones y advertencias

- Sin representaciones profundas de transformer, los modelos de n-gramas y ritmo por debajo de 1 MiB fallan frente a generadores fronterizos no vistos que suprimen plantillas de transicion y varian la cadencia de frases; el autor cita explicitamente Claude Opus 5, del que no detecta ninguno de los 12 pasajes a 1% FPR.
- Tasa de falsos positivos del 3,8% (7 de 183) a umbral 0,5 sobre articulos PubMed escritos por no nativos, lo que desaconseja su uso como prueba unica en contextos academicos o de evaluacion de personas.
- El TPR@1%FPR global es del 39,3% en el split moderno, insuficiente para verificacion de alto riesgo por si solo; el autor recomienda emparejarlo con los modelos neuronales complementarios.
- No se han probado las APIs comerciales (GPTZero, Originality.ai, Pangram, ZeroGPT) sobre el mismo split, por lo que no hay comparacion directa con ellas.
- La atribucion por frase y la estimacion de mezcla son heuristicas estadisticas, no una identificacion de autor ni una prueba forense.
- No hay datos publicados sobre sesgos por dominio, genero textual o variante dialectal mas alla de los splits citados.
- La licencia MIT permite uso comercial y modificacion sin restricciones, pero no exime de la responsabilidad sobre los falsos positivos en decisiones que afecten a personas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre mantenimiento o soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/ProseGuard-ML
- Model card principal: https://huggingface.co/ElderRyan/proseguard
- Modelo complementario pequeno: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-small
- Modelo complementario base: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-base
- Demo en vivo: https://aidetect.rist.edu.rs
- Informe tecnico: Ryan Kung, "AIDetect: Sub-Megabyte Client-Side AI Text Detection via Hashed Statistical Models, Calibrated Gradient Boosted Trees, and Exact TreeSHAP in WebAssembly" (RIST-CS-AI-2026-03)
