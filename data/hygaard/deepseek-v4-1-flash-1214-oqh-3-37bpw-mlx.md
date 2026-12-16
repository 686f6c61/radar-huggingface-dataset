# Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX

## Resumen

DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX es una cuantizacion de precision mixta del modelo DeepSeek-V4.1-Flash-1214, desarrollada por el usuario Hygaard con la herramienta oMLX de Jundot, y pensada para ejecutarse en Macs con Apple Silicon y 256 GB de memoria unificada. El modelo base lo publica DeepSeek y es un transformer de tipo MoE (mixture of experts) con arquitectura multimodal image-text-to-text, tablas Engram y prediccion multi-token (MTP). La cuantizacion reduce el peso a 3,37 bits por parametro excluyendo Engram, con un total de 411,10 GiB repartidos en 26 ficheros de pesos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 258.314.847.266 parametros (segun metadatos del Hub) en hardware de consumo de gama alta con memoria unificada, manteniendo las tablas Engram en FP8 para que oMLX las lea desde SSD sin recuantizar. El contexto declarado por el autor para sus pruebas es de 1.048.576 tokens por peticion, con cuatro peticiones concurrentes.

Es importante distinguir entre el modelo base (DeepSeek-V4.1-Flash-1214, publicado por DeepSeek) y esta conversion (obra de Hygaard, bajo licencia MIT). Los datos de entrenamiento, benchmarks y capacidades del modelo base no se detallan en la informacion disponible; esta ficha se centra en lo que documenta la model card de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tablas Engram y prediccion multi-token (MTP); multimodal image-text-to-text |
| Parametros totales | 258.314.847.266 (metadatos del Hub); 566.591.466.194 contados en la cuantizacion segun el autor |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion (limite usado por el autor en sus pruebas) |
| Tipos de cuantizacion | Precision mixta oQh v2 trellis (T3, T3.5, T6), MXFP8, MXFP4, 8-bit affine, BF16, F32; 3,37 bits por peso excluyendo Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (26 ficheros, 411,10 GiB), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion estandar y una arquitectura auxiliar denominada Engram, cuyas tablas se mantienen en FP8 (188,83 GiB) para que oMLX las lea desde SSD sin una nueva ronda de cuantizacion. La conversion conserva los expertos enrutados (routed experts) en formatos trellis T3 y T3.5 tras medir la sensibilidad en las 40 capas del modelo; los expertos compartidos usan T6 y el resto de tensores (atencion, embeddings, router, encoder de vision, proyector de vision) permanecen en BF16, F32, MXFP8 o 8-bit affine segun el componente. El desglose por componente en GiB es: expertos enrutados 204,660; tablas Engram 188,833; MTP 7,495; atencion 5,155; embeddings y salida 2,466; expertos compartidos 0,990; encoder de vision 0,767; proyecciones y normas de Engram 0,302; otros tensores 0,147; router 0,147; proyector de vision 0,137.

El proceso de calibracion partio de las 128 muestras estandar de oMLX y anadio 56 muestras adicionales (28.672 tokens) que incluyen codigo Rust, Lean, TypeScript y C++, ademas de logs de CI, trazas de Python, esquemas JSON y salida estructurada. La conversion se realizo con oMLX 0.8.6rc2 o superior, que introduce el formato trellis oQh v2. No se documentan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline image-text-to-text.
- Procesamiento de imagenes: el modelo incluye encoder de vision y proyector de vision en BF16.
- Razonamiento y generacion de codigo, segun el enfasis de las muestras de calibracion (Rust, Lean, TypeScript, C++, trazas de Python, esquemas JSON).
- Prediccion multi-token (MTP) activada en la configuracion de ejecucion del autor.
- Ejecucion con tablas Engram descargadas desde SSD (Engram SSD offload activado).
- Contexto largo: hasta 1.048.576 tokens por peticion en las pruebas del autor.
- Concurrencia: cuatro peticiones simultaneas a 512K y dos a 1M en pruebas sobre la release 1017.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con un contexto de 1.048.576 tokens por peticion, el modelo permite cargar libros, expedientes o repositorios completos en una sola ventana sin trocear, lo que resulta adecuado para tareas de resumen y extraccion sobre corpus largos en un Mac con 256 GB de memoria unificada.
- Asistencia a la programacion en lenguajes de sistemas: las muestras de calibracion incluyen Rust, Lean, TypeScript y C++, y las tablas de precision por bloque priorizan los expertos enrutados, lo que hace al modelo util para generacion y revision de codigo en estos lenguajes en un entorno local sin dependencia de la nube.
- Procesamiento de logs de CI y trazas de error: la calibracion incorpora logs de CI y trazas de Python, de modo que el modelo puede analizar fallos de integracion continua y proponer correcciones a partir de la traza completa.
- Generacion de salida estructurada: la inclusion de esquemas JSON en la calibracion sugiere que el modelo mantiene la fidelidad de formato, lo que lo hace apto para extraer datos de documentos e imagenes hacia JSON validable.
- Servidor de inferencia dedicado en Mac: la configuracion documentada (Engram SSD offload, MTP activado, limite de contexto de 1M, cuatro peticiones concurrentes, guardas de memoria de 246-252 GiB) describe un uso real como servidor de inferencia para un unico usuario o un equipo pequeno.
- Flujos multimodales imagen-texto: al ser un modelo image-text-to-text con encoder de vision en BF16, permite describir imagenes, responder preguntas sobre capturas o extraer informacion de diagramas en local.
- Evaluacion de modelos y experimentos de cuantizacion: el repositorio incluye precision.csv y precision.json con formatos, formas y tamanos por tensor, lo que facilita estudios de precision mixta y comparaciones de calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 411,10 GiB de pesos en disco; el autor recomienda un Mac con 256 GB de memoria unificada y las tablas Engram en SSD (188,83 GiB) para que no ocupen RAM.
- GPU recomendadas: Apple Silicon con 256 GB de memoria unificada, con el limite de memoria cableada de GPU configurado como `iogpu.wired_limit_mb=258048` (252 GiB).
- Cabe en GPU de consumo: no, el tamano de los pesos (411,10 GiB) y los requisitos de memoria lo descartan en GPUs consumer convencionales.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requisito explicito del autor); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo documenta concurrencia (cuatro peticiones a 512K y dos a 1M en la release 1017).
- Guardas de memoria recomendadas: techo personalizado de 252 GiB, limite blando de 246 GiB, limite duro de 248 GiB, con prefill memory guard activado y un watchdog externo para detener el servidor si el proceso alcanza 252 GiB o macOS reporta presion de memoria sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX (esta conversion) | 258.314.847.266 (metadatos Hub) | 1.048.576 tokens por peticion | MIT | Hugging Face, formato safetensors para MLX |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | Hugging Face, checkpoint original en FP4 para expertos enrutados |
| Otras cuantizaciones MLX de modelos MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar esta conversion con su modelo base: la conversion pasa los expertos enrutados de FP4 a T3/T3.5, mantiene Engram en FP8 y conserva atencion, embeddings y vision en BF16/F32, reduciendo el peso a 411,10 GiB para ejecucion en Apple Silicon. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior: versiones anteriores no leen el formato trellis oQh v2.
- Hardware muy especifico: pensado para Macs con 256 GB de memoria unificada usados en exclusiva como servidor de inferencia; no es viable en equipos de consumo estandar.
- Discrepancia de parametros: los metadatos del Hub indican 258.314.847.266 parametros, mientras que el autor cuenta 566.591.466.194 parametros en la cuantizacion; conviene verificar esta cifra antes de planificar recursos.
- Las tablas Engram se mantienen en FP8 y se leen desde SSD: el rendimiento depende de la velocidad del almacenamiento local.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, con copyright de DeepSeek (2023); el uso comercial esta permitido por la licencia, pero deben conservarse los avisos de copyright.
- La calibracion se realizo con 184 muestras (128 estandar de oMLX mas 56 adicionales, 28.672 tokens); la calidad en dominios no representados en esa calibracion puede degradarse respecto al modelo base.
- El autor advierte de que los limites de memoria son agresivos y que el servidor debe vigilarse con un watchdog externo para evitar presion de memoria sostenida en macOS.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision concreta del modelo base usada en la conversion: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- Fichero de precision por tensor (CSV): https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX/blob/main/precision.csv
- Fichero de precision por tensor (JSON): https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX/blob/main/precision.json
- Licencia MIT del repositorio: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX/blob/main/LICENSE
