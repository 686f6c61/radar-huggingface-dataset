# imprintlabs/Qwen4-35B-A3B-MLX-Imprint

## Resumen

Qwen4-35B-A3B-MLX-Imprint es una cuantizacion mixta de precision calibrada del modelo Qwen/Qwen4-35B-A3B, publicada por imprintlabs en formato MLX para Apple Silicon. El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura del modelo base. El repositorio ocupa 27,0 GB en disco, distribuidos en 10 shards en formato safetensors.

El objetivo de esta build es resolver un compromiso habitual en Macs de 32 GB de RAM: las cuantizaciones GGUF de 4 bits ofrecen buena calidad pero ralentizan las GPU de Apple Silicon por el uso de tablas de busqueda, mientras que las cuantizaciones MLX oficiales de 4 bits (34,8-35,2 GB) no caben completamente en memoria con contexto largo. Imprint aplica 4 bits donde el modelo es sensible y 3 bits calibrados donde no lo es, logrando una calidad comparable a UD-IQ4_XS con un rendimiento superior y 548K de contexto en RAM (434K con vision) en un Mac de 32 GB.

Es relevante porque demuestra que una cuantizacion calibrada con imatrix y asignacion selectiva de precision puede igualar la fidelidad de una cuantizacion de 4 bits con un 20-25% menos de peso, habilitando contexto muy largo en hardware consumer de Apple Silicon mediante el motor de inferencia Splash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con Per-Layer Embedding (PLE) y atencion GDN/QSA |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 548K en RAM (language-only); 434K con vision, en Mac de 32 GB con Splash 1.8.0 |
| Tipos de cuantizacion | Mixta: af3g64 (3-bit MLX affine, grupo 64), af4g64 (4-bit MLX affine, grupo 64), af4g32 (4-bit MLX affine, grupo 32), y BF16/FP32 sin cuantizar para routers, gates, indexer, normas y vision tower |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 27,0 GB en disco (25,1 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parametros totales y 3B activos, que incluye una tabla de Per-Layer Embedding (PLE) de 8,5 GiB que Splash transmite bajo demanda desde SSD. La arquitectura incorpora atencion GDN (Gated Delta Net) y QSA (Query-Selective Attention), routers, hyper-connection gates e injectors, y una torre de vision para entradas image-text-to-text.

La cuantizacion Imprint asigna precision de forma selectiva: los expertos enrutados `gate_proj` y `up_proj` se cuantizan a 3 bits (af3g64) con calibracion GPU weighted-MSE (imatrix-OPT); los `down_proj` de expertos enrutados, las proyecciones densas de atencion, GDN, experto compartido y PLE se cuantizan a 4 bits (af4g64) con la misma calibracion; `lm_head` usa 4 bits con grupo 32 (af4g32) mediante RTN; `embed_tokens` usa 4 bits grupo 64 con RTN; y routers, gates, indexer, normas y la torre de vision permanecen en BF16/FP32 sin cuantizar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking configurable (high).
- Generacion de codigo y matematicas, con benchmarks propios del autor sobre prompts de codigo y matematicas.
- Soporte de tool calling y salida JSON estructurada (el benchmark del autor incluye JSON tool calling).
- Capacidades multimodales image-text-to-text: acepta entradas de imagen y texto (pipeline image-text-to-text), con 434K de contexto en RAM con vision activada.
- Contexto muy largo: 548K tokens en RAM en modo language-only sobre un Mac de 32 GB.
- Decodificacion especulativa mediante el modelo draft incoai/Qwen4-35B-A3B-DFlash2 en Splash 1.8.0.
- Sesiones multi-turno aceleradas con cache persistente y estados exactos (19,5x mas rapido en turnos repetidos de 20K, con salidas bit-identicas).
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo de codigo en local sobre Mac: el modelo soporta tool calling y JSON estructurado, y con 548K de contexto en RAM puede mantener repositorios o sesiones de codigo extensas en un Mac de 32 GB sin depender de la nube.
- Asistentes conversacionales multi-turno con contexto largo: la cache persistente con estados exactos reduce el tiempo de turnos repetidos de 20K de 261 s a 13,4 s con salidas bit-identicas, adecuado para sesiones de trabajo prolongadas.
- Analisis de documentos extensos: los 548K tokens de contexto en RAM permiten procesar libros, informes o bases de codigo completas en una sola pasada sin fragmentacion.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text con 434K de contexto permite tareas de descripcion, extraccion de informacion o pregunta-respuesta sobre imagenes y documentos escaneados.
- Razonamiento con modo thinking en local: el modo thinking high alcanza 76,1 tok/s en un M4 MacBook Air de 32 GB, util para tareas de matematicas y logica que requieren cadena de razonamiento.
- Despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada: con Splash 1.8.0 sobre M3 o superior y macOS 26.4+, el modelo cabe completamente en 32 GB de RAM con contexto largo, evitando costes de infraestructura cloud.
- Generacion de codigo en pipelines de CI/CD: la salida JSON y el tool calling permiten integrar el modelo en automatizaciones de revision o generacion de codigo ejecutadas en runners Mac.

## Benchmarks y rendimiento

Datos publicados por el autor en un M4 MacBook Air de 32 GB (sin ventilador, con corriente), benchmark de 6 prompts (codigo, prosa/matematicas, JSON tool calling y contexto de 4K), 5 ejecuciones en orden aleatorio, con Splash 1.8.0 y draft model incoai/Qwen4-35B-A3B-DFlash2:

| Configuracion | Velocidad estandar (N=5) | Velocidad thinking (N=5, high) | Contexto en RAM | Fidelidad (PPL) |
|---|---:|---:|---:|---:|
| llama.cpp + unsloth/UD-IQ4_XS | 21,4 tok/s (n=1) | no disponible | 16K | 1,553 |
| Splash + unsloth/UD-IQ4_XS | 72,6 tok/s | 64,0 tok/s | 295K | 1,553 |
| Splash + Imprint (este repo) | 83,7 tok/s | 76,1 tok/s | 548K | 1,551 |
| Splash + Swift-Imprint | 85,8 tok/s | 77,4 tok/s | 548K | 1,541 |

La perplejidad (PPL) se mide en fp64 con teacher-forcing sobre 257 posiciones mixtas; menor es mejor. El autor indica que Imprint mejora un 15,3% en velocidad estandar y un 18,9% en thinking respecto a GGUF, con 1,9x mas contexto en RAM y perplejidad comparable a UD-IQ4_XS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 27,0 GB en disco (25,1 GiB); en RAM quedan aproximadamente 16,5 GiB de pesos con la tabla PLE de 8,5 GiB transmitida desde SSD, y unos 10+ GiB libres para cache KV int8 en un Mac de 32 GB.
- GPU recomendadas: Apple Silicon M3 o superior (requisito de Splash 1.8.0); M1 y M2 no estan soportados por Splash. Probado en M4 MacBook Air de 32 GB.
- Cabe en GPU consumer: si, en Macs Apple Silicon de 32 GB con Splash; no aplica a GPU NVIDIA/AMD.
- Opciones de despliegue: Splash 1.8.0 (motor Metal 4 para M3+ con decodificacion especulativa DFlash2 y streaming PLE desde SSD); otros motores MLX requieren soporte de qwen4_moe y group-size mixto por capa, no disponible en mlx-lm 0.31.3; oMLX sin probar.
- Latencia y throughput: 83,7 tok/s en estandar y 76,1 tok/s en thinking high en M4 MacBook Air de 32 GB; turnos repetidos de 20K acelerados 19,5x con cache persistente (261 s a 13,4 s).
- Sistema operativo: macOS 26.4 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en RAM | Velocidad estandar | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| llama.cpp + unsloth/UD-IQ4_XS | 35B MoE (3B activos) | 16K | 21,4 tok/s (n=1) | 1,553 | Apache 2.0 (base) | GGUF |
| Splash + unsloth/UD-IQ4_XS | 35B MoE (3B activos) | 295K | 72,6 tok/s | 1,553 | Apache 2.0 (base) | GGUF |
| Splash + Imprint (este repo) | 35B MoE (3B activos) | 548K | 83,7 tok/s | 1,551 | Apache 2.0 | MLX safetensors |
| Splash + Swift-Imprint | 35B MoE (3B activos) | 548K | 85,8 tok/s | 1,541 | Apache 2.0 | MLX safetensors |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B; no se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon M3 o superior con macOS 26.4+ mediante Splash 1.8.0; M1 y M2 no estan soportados por Splash.
- Otros motores MLX requieren soporte de qwen4_moe y group-size mixto por capa; mlx-lm 0.31.3 no lo soporta y oMLX no ha sido probado.
- La cuantizacion de 3 bits en expertos enrutados puede introducir perdida de calidad silenciosa si no se usa la calibracion imatrix-OPT; el autor reporta 12x peor deriva de logits en 3-bit MLX estandar sin calibrar.
- El contexto de 548K depende de que la tabla PLE de 8,5 GiB se transmita desde SSD; el rendimiento puede degradarse si el almacenamiento es lento.
- El contexto con vision se reduce a 434K en RAM en un Mac de 32 GB.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Los benchmarks publicados son del autor y se limitan a un unico hardware (M4 MacBook Air de 32 GB) y a un benchmark propio de 6 prompts; no hay resultados de benchmarks academicos estandar.
- El modelo es una cuantizacion, no un modelo entrenado desde cero; su comportamiento depende del modelo base y de la calibracion aplicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Swift-Imprint: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Motor Splash: https://github.com/incoai/splash
- Draft model: incoai/Qwen4-35B-A3B-DFlash2 (referenciado en la model card, sin URL directa en la informacion disponible)
- Cuantizacion GGUF comparada: unsloth/UD-IQ4_XS (referenciada en la model card, sin URL directa en la informacion disponible)
