# jke-kang/showme-1.5b-v4-gguf

## Resumen

ShowMe-1.5B-v4 GGUF es una version cuantizada en formato Q8_0 del modelo jke-kang/showme-1.5b-v4, desarrollado por Null Labs y publicado por el usuario jke-kang en Hugging Face. El modelo esta disenado para interpretar preguntas ambiguas sobre hojas de calculo y proponer posibles significados en forma de lecturas y programas, en lugar de devolver una unica respuesta final. Por ejemplo, ante "quien gasto mas", el modelo puede plantear tanto el cliente con la compra individual mayor como el de mayor gasto acumulado.

El modelo deriva de Qwen2.5-Coder-1.5B-Instruct, tiene 1.543.714.304 parametros y se distribuye en llama.cpp bajo licencia Apache 2.0, lo que permite ejecucion en CPU sin GPU. Su relevancia actual radica en que aborda la desambiguacion semantica de consultas sobre tablas, un problema frecuente en analitica de datos donde el lenguaje natural es impreciso, y lo hace con un modelo de 1.5B ejecutable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-Coder-1.5B-Instruct (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano de archivo 1.646.572.864 bytes |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q8_0 de los pesos fusionados en fp16 del modelo ShowMe-1.5B-v4, que a su vez parte de Qwen2.5-Coder-1.5B-Instruct. La conversion se realizo con `convert_hf_to_gguf.py --outtype q8_0` sobre el checkpoint del paso 374 (jobs `job_077` y `job_089`), sin entrenamiento adicional tras la cuantizacion. Segun la model card, el entrenamiento sintetico del modelo upstream se detalla en la ficha de ShowMe-1.5B-v4: el modelo se entrena para generar arrays JSON de lecturas y programas que interpretan preguntas sobre una tabla.

La innovacion tecnica del sistema no reside en la arquitectura (un transformer denso convencional de Qwen2) sino en la tarea: el modelo explora interpretaciones alternativas de una pregunta y formula programas en un lenguaje de formulas limitado (agregados, comparaciones de grupo, filtros, aritmetica y busquedas de valor unico). La aplicacion ShowMe busca previsualizaciones donde las formulas candidatas discrepan para que el usuario elija la interpretacion correcta.

## Capacidades

- Generacion de lecturas alternativas y programas en JSON para preguntas sobre hojas de calculo.
- Produccion de arrays de candidatos; un array vacio indica ausencia de sugerencias.
- Soporte de un unico valor y una unica tabla por consulta.
- Lenguaje de formulas con agregados, comparaciones de grupo, filtros, aritmetica y busquedas de valor unico.
- Uso conversacional a traves de `/v1/chat/completions` en llama-server.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles (la model card no los menciona).

## Casos de uso

- Desambiguacion de preguntas analiticas: el modelo genera interpretaciones candidatas de una pregunta ambigua sobre una tabla y el usuario elige la que refleja su intencion.
- Generacion de pruebas de aceptacion para hojas de calculo: tras elegir una lectura, la aplicacion exporta un libro con tests que se ejecutan contra el evaluador de ShowMe.
- Analisis de conjuntos WikiTableQuestions: en el conjunto de entrenamiento, el modelo respondio a 30 preguntas numericas y 30 de texto con medianas de 5,94 y 3,71 segundos por peticion en una CPU AMD Ryzen 9 9900X.
- Asistencia local sin GPU: investigaciones o pruebas en equipos de escritorio donde no hay acelerador, usando llama-server con `--n-gpu-layers 0`.
- Integracion en pipelines de validacion de modelos: los arrays JSON de lecturas y programas permiten automatizar comprobaciones de interpretacion en sistemas de QA sobre tablas.
- Prototipos de interfaz web locales: con ShowMe v0.2 y `python -m showme.web --llama-port 8788` se puede pegar una tabla pequena y obtener sugerencias interactivas en `http://127.0.0.1:8765/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tiempos de ejecucion en CPU: medianas de 5,94 segundos para preguntas numericas y 3,71 segundos para preguntas de texto sobre WikiTableQuestions (split de entrenamiento), tras el calentamiento del ejemplo, en un AMD Ryzen 9 9900X con llama.cpp b13747.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo GGUF Q8_0 ocupa 1,646,572,864 bytes (aproximadamente 1,6 GB), y la ejecucion documentada es en CPU con `--n-gpu-layers 0` y `-t 4`.
- GPU recomendadas: no disponibles; la model card solo documenta ejecucion en CPU.
- Cabe en GPU consumer: no disponible como requisito; por tamano (1,5B parametros en Q8_0) seria compatible con GPUs consumer, aunque no hay datos de la model card al respecto.
- Opciones de despliegue: llama.cpp b13747 con llama-server (`-c 8192 -np 1 -t 4 --n-gpu-layers 0 --host 127.0.0.1 --port 8788 --cors-origins localhost`) y la aplicacion ShowMe v0.2 mediante `python -m showme.web --llama-port 8788`.
- Latencia y throughput: medianas de 5,94 s (numericas) y 3,71 s (texto) por peticion en AMD Ryzen 9 9900X con llama.cpp b13747; los tiempos dependen del hardware y de la longitud de la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jke-kang/showme-1.5b-v4-gguf | 1.543.714.304 | 8192 | Apache 2.0 | GGUF Q8_0 | Version cuantizada para CPU de ShowMe-1.5B-v4 |
| jke-kang/showme-1.5b-v4 | no disponible | no disponible | Apache 2.0 | Hugging Face Transformers (fp16 fusionado) | Modelo upstream; rendimiento distinto al GGUF |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B (aproximado, segun nombre del modelo) | no disponible | no disponible en la informacion | Hugging Face | Modelo base sobre el que se construye ShowMe |

## Limitaciones y advertencias

- Una sola tabla y un solo valor por consulta; no cubre operaciones arbitrarias de hoja de calculo.
- Las propuestas pueden ser incompletas, no soportadas o incorrectas incluso si pasan los tests guardados; hay que verificar el significado y recalcular el libro independientemente.
- La cuantizacion y el runtime difieren del modelo Transformers original: no debe asumirse el mismo rendimiento.
- Las comprobaciones de formulas durante el entrenamiento no equivalen a verificacion en Microsoft Excel.
- El ejemplo incluido en el repositorio ilustra la interfaz y no la calidad del modelo.
- El servidor llama-server de loopback no esta autenticado: solo debe ejecutarse en una maquina de un unico usuario de confianza, porque el servidor ve el prompt y los datos de muestra y puede registrarlos o almacenarlos en cache.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la model card, aunque la propia advertencia indica que las propuestas pueden ser erroneas.
- Restricciones de licencia: Apache 2.0; se requiere conservar LICENSE y NOTICE para atribucion y modificaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jke-kang/showme-1.5b-v4-gguf
- Modelo base ShowMe-1.5B-v4: https://huggingface.co/jke-kang/showme-1.5b-v4
- Modelo base original Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Aplicacion ShowMe: https://huggingface.co/spaces/jke-kang/showme
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
