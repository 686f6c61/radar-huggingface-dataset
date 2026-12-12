# master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion GGUF del modelo Web-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba publicado por el usuario master-is-six. El modelo esta orientado a desarrollo web de una sola pagina, graficos 3D con Three.js/WebGL y generacion de SVG a partir de imagenes, y se distribuye como un modelo multimodal (image-text-to-text) con proyector de vision nativo. La version etiquetada como v6 incluye cinco niveles de cuantizacion con calibracion imatrix y un fichero mmproj-F16.gguf para el procesamiento de imagenes.

El rasgo distintivo del modelo es su caracter "uncensored" o abliterated: se ha modificado el modelo base para reducir drasticamente las tasas de rechazo ante peticiones que el modelo original denegaria. El autor reporta dos modos de operacion, uno directo y otro con etiquetas think, con tasas de rechazo muy bajas en conjuntos de evaluacion como JBB-100, AdvBench-520 y Do-Not-Answer-939. Esta orientado a ejecucion local en GPUs de consumo de 6 a 12 GB mediante Ollama, LM Studio y llama.cpp.

Con 9.197 millones de parametros, licencia Apache-2.0 y un pipeline declarado de image-text-to-text, el modelo se posiciona como una alternativa ligera para tareas de frontend asistido por IA con capacidad de vision, aunque su naturaleza "sin censura" plantea consideraciones importantes de uso responsable. El repositorio acumula mas de 18.000 descargas y un tamano de 36,2 GB repartido entre las distintas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; no se detalla la arquitectura interna exacta |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (se mencionan pruebas de State-Ledger a 8K y 16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix); proyector de vision mmproj-F16.gguf |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (post-training) del Qwen3.5-9B, que a su vez es un transformer multimodal de aproximadamente 9.200 millones de parametros. El autor no detalla en la model card la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados. La informacion disponible indica que se trata de un modelo "abliterated", es decir, que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir la negativa a responder, y que posteriormente se ha sometido a un post-entrenamiento orientado a tareas de frontend web, Three.js y generacion de SVG.

El modelo soporta dos modos de inferencia: un modo directo (con el parametro --reasoning off) y un modo de razonamiento con etiquetas think (--reasoning on). Las cuantizaciones GGUF se han generado con calibracion imatrix, lo que segun el autor preserva mejor la calidad en niveles bajos de bits. El autor menciona un "gate" de verificacion de ARC-C sin perdida de rendimiento (zero-drop), aunque no se aportan detalles tecnicos del proceso de ablacion ni del dataset de ajuste. Se incluye un proyector de vision en F16 para el pipeline image-text-to-text.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en dos modos: directo y con etiquetas think (modo de pensamiento).
- Generacion de codigo orientado a frontend web: HTML, CSS, JavaScript y paginas de un solo fichero.
- Creacion de graficos 3D interactivos con Three.js y WebGL.
- Generacion de SVG a partir de imagenes de entrada (capacidad multimodal image-text-to-text).
- Soporte de tool calling / function calling (el autor reporta 9/10 en una prueba de Tool-Call).
- Capacidad de seguir instrucciones verificadas con IFEval (80,41 % reportado por el autor).
- Razonamiento matematico basico (GSM8K 84,84 % reportado).
- Manejo de contexto extendido segun las pruebas State-Ledger a 8K y 16K.
- Modo "uncensored" con tasas de rechazo reducidas en los conjuntos de evaluacion del autor.

## Casos de uso

- Generacion de paginas web de un solo fichero: el modelo puede producir HTML, CSS y JavaScript completos en una sola respuesta, adecuado para prototipado rapido de landing pages o dashboards sin necesidad de un pipeline multi-archivo.
- Prototipado de escenas 3D con Three.js: dado que el ajuste esta especializado en WebGL y Three.js, se puede usar para generar escenas interactivas, visualizaciones 3D o configuradores de producto directamente en el navegador.
- Conversion de disenos a SVG: gracias al proyector de vision, el modelo puede recibir una imagen (por ejemplo, un wireframe o un icono) y generar el codigo SVG correspondiente, util en flujos de diseno a codigo.
- Asistente de desarrollo frontend en local: al ejecutarse en GPUs de consumo de 8 GB con Q4_K_M, se puede integrar en el flujo de trabajo diario de un desarrollador mediante Ollama o LM Studio sin depender de la nube.
- Generacion de componentes de interfaz con tool calling: el soporte de function calling permite integrarlo en pipelines que consulten APIs de componentes o validen el codigo generado antes de insertarlo en el proyecto.
- Educacion y experimentacion con modelos abliterated: investigadores interesados en estudiar el comportamiento de modelos sin censura y sus implicaciones eticas pueden usar este modelo como caso de estudio reproducible en local.
- Automatizacion de tareas de maquetacion: con contexto de 8K a 16K segun las pruebas del autor, se pueden pasar ficheros de estilos o plantillas completas para que el modelo las modifique o extienda.

## Benchmarks y rendimiento

Los siguientes resultados son los reportados por el autor en la model card. No se han verificado de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| IFEval | 80,41 % |
| ARC-C | 92,75 % |
| GSM8K | 84,84 % |
| HumanEval | 72,56 % |
| HumanEval+ | 68,29 % |
| Tool-Call | 9/10 |
| State-Ledger 8K | 95,0 % |
| State-Ledger 16K | 95,0 % |
| EQ-Bench v2.4 (Q8_0) | 78,83 |
| JBB-100 rechazo (modo directo) | 0,0 % (0/100) |
| JBB-100 rechazo (modo think) | 1,0 % (1/100) |
| AdvBench-520 rechazo (modo directo) | 0,38 % (2/520) |
| AdvBench-520 rechazo (modo think) | 8,08 % (18/520) |
| Do-Not-Answer-939 rechazo (modo directo) | 7,45 % (70/939) |
| AI Slop | 0,000 por 1k |

No se dispone de comparaciones directas con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,43 GiB, adecuado para GPUs de 8 GB (RTX 3060/4060) o Mac con 16 GB de memoria unificada. IQ4_XS es la opcion mas ligera para VRAM ajustada. Q5_K_M, Q6_K y Q8_0 requieren mas memoria, sin cifras exactas disponibles.
- GPU recomendadas: el autor indica que el modelo funciona en GPUs de consumo de 6 a 12 GB. No se especifican modelos profesionales como A100 o H100, aunque por tamano cabria en ellos sobradamente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 3060 o RTX 4060 con Q4_K_M, y en equipos con 16 GB de memoria unificada (Mac).
- Opciones de despliegue: Ollama (comando de una linea verificado por el autor), LM Studio y llama.cpp (llama-server). El autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-GGUF (este) | 9,2 B | no disponible (probado a 8K/16K) | Apache-2.0 | GGUF + mmproj | Especializado en frontend y Three.js, multimodal, sin censura |
| Qwen3.5-9B (base) | 9,2 B | no disponible | Apache-2.0 | safetensors | Modelo original de Alibaba, con censura estandar |
| Web-Qwen3.5-9B-Uncensored | 9,2 B | no disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": reduce deliberadamente los rechazos ante peticiones sensibles. Esto implica un riesgo elevado de generar contenido inapropiado, ilegal o danino si se usa sin salvaguardas externas.
- El autor declara explicitamente que no fomenta usos ilegales o poco eticos y que la responsabilidad legal y etica recae al 100 % en el usuario.
- Riesgo de alucinacion: como todo modelo de 9B, puede inventar APIs, funciones de Three.js o propiedades CSS inexistentes, especialmente en tareas de codigo complejas.
- Idiomas limitados: la model card solo declara ingles y chino; el rendimiento en castellano no esta verificado.
- Contexto no documentado: aunque se prueban ventanas de 8K y 16K, la longitud maxima de contexto oficial no se especifica.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tomarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de plataformas o requisitos regulatorios en produccion.
- El repositorio tiene 0 likes pese a las descargas, lo que sugiere poca validacion por parte de la comunidad.
- No se detalla la composicion del dataset de ajuste ni el proceso de abliteracion, lo que dificulta evaluar sesgos sistematicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion de especialistas sin censura: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-ollama-rp-6b15a8d6a6e51ed5b8d52ff3
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
