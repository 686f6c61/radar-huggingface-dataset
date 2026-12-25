# imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit

## Resumen

Qwen4-35B-A3B-MLX-Imprint-3bit es una cuantizacion mixta de precision calibrada en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por imprintlabs el 13 de diciembre de 2026. El objetivo del autor es ofrecer un modelo MoE de 35.000 millones de parametros totales (3.000 millones activos por token) que quepa completo en Macs de 32 GB de RAM Apple Silicon, manteniendo una calidad cercana a 4 bits y una velocidad superior a las alternativas GGUF.

La propuesta tecnica clave es la asignacion selectiva de bits: los expertos enrutados usan cuantizacion de 3 bits calibrada con un algoritmo propietario (imatrix-OPT, basado en error cuadratico ponderado en GPU) en las proyecciones `gate_proj` y `up_proj`, y 4 bits en `down_proj`. El resultado son 27,0 GB en disco (25,1 GiB en 10 shards) que, gracias al streaming bajo demanda de la tabla Per-Layer Embedding (PLE) de 8,5 GiB, dejan unos 16,5 GiB de pesos en RAM y permiten hasta 548.000 tokens de contexto en RAM con Splash 1.8.0 en modo solo texto (434.000 con vision).

Es relevante ahora porque resuelve un compromiso habitual en inferencia local: el GGUF de 4 bits (UD-IQ4_XS, 32,9 GB) degrada por el coste de las operaciones de tabla de busqueda en la GPU de Apple Silicon, mientras que la cuantizacion MLX oficial de 4 bits (34,8-35,2 GB) no cabe completa con contexto largo en 32 GB. Este build alcanza 83,7 tok/s en modo estandar y 76,1 tok/s en modo thinking, con una perplexidad de 1,551,

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4 (campo `qwen4_moe`), con tabla Per-Layer Embedding (PLE) en streaming |
| Parametros totales | 35B segun id del modelo (recuento sin verificar) |
| Parametros activos | 3B segun id del modelo (recuento sin verificar) |
| Longitud de contexto | Hasta 548K en RAM en modo solo texto; 434K con vision (32 GB) |
| Tipos de cuantizacion | Mixta: 3-bit MLX affine grupo 64 (`af3g64`) en `gate_proj`/`up_proj` de expertos enrutados; 4-bit MLX affine grupo 64 (`af4g64`) en `down_proj`; 10 shards, 27,0 GB en disco / 25,1 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento de un MoE de Qwen4, no de un modelo entrenado desde cero por imprintlabs. La arquitectura hereda el formato `qwen4_moe` del base Qwen/Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token, e incluye una tabla Per-Layer Embedding (PLE) de 8,5 GiB que en Splash se transmite bajo demanda desde SSD. Los expertos enrutados (14,7 GiB) permanecen residentes al 100%, y el resto de pesos suma aproximadamente 16,5 GiB en RAM.

La innovacion de este build es la asignacion de precision guiada por sensibilidad: los pesos `gate_proj` y `up_proj` de los expertos enrutados se cuantizan a 3 bits MLX affine con grupo 64 aplicando calibracion GPU weighted-MSE (`imatrix-OPT`), mientras que `down_proj`, donde el impacto de la cuantizacion es mayor, se mantiene a 4 bits. El autor informa de que una cuantizacion 3-bit sin calibrar produce un 12x mas de deriva de logits frente a Imprint. No se documenta informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO o datos multimodales), por lo que ese detalle queda como no disponible.

## Capacidades

- Generacion de texto, razonamiento, matematicas y codigo (el benchmark del autor cubre coding, prose/math, JSON tool calling y contexto 4K).
- Capacidad multimodelo de imagen y texto (`image-text-to-text` en el pipeline tag), con 434K de contexto en RAM al activar vision en Splash 1.8.0.
- Soporte de tool calling en formato JSON segun el conjunto de prompts evaluado por el autor.
- Modo thinking con nivel `high`, ya que se reportan velocidades especificas para Thinking Speed (`N=5`, `high`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada en el motor Splash 1.8.0 mediante un modelo draft `incoai/Qwen4-35B-A3B-DFlash2`.
- Razonamiento de multiples pasos y flujos agente: el autor recomienda el build 4-bit para planificacion y el build Swift para sub-agentes; este build se posiciona como comportamiento base sin modificar de Qwen4-35B-A3B.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo se sirve con Splash 1.8.0 en Apple Silicon (M3 o posterior, macOS 26.4+) y gestiona conversaciones largas aprovechando los 548K tokens de contexto en RAM en modo texto.
- Programacion asistida con contexto de repositorio: con `--language-only` y contexto de 512K, se pueden cargar ficheros y mensajes de commit extensos; el autor reporta una aceleracion de 19,5x en turnos repetidos de 20K tokens con `--persistent-cache --cached-states exact`.
- Integracion de tool calling en pipelines de datos: el prompt de evaluacion JS intensivo cubre llamadas a herramientas en JSON, lo que permite usarlo como generador de acciones estructuradas para automatizacion.
- Procesamiento de imagenes con texto en entorno local: la pipeline `image-text-to-text` permite flujos de descripcion, extraccion de informacion de capturas o documentos tras retirar `--language-only` (con 434K de contexto en RAM).
- Investigacion academica o prototipado sin GPU dedicada: un MoE de 35B a precision de 3 bits calibrada permitiendo validar tecnicas de cuantizacion sensorial en un portatil; el autor aporta comparativas reproducibles frente a `unsloth/UD-IQ4_XS` y a los builds 4-bit y Swift.
- Evaluacion comparativa de motores de inferencia: los scripts y configuracion de Splash 1.8.0 documentados permiten reproducir exactamente los benchmarks de velocidad y perplexidad para estudiar el impacto del streaming de PLE y de la cuantizacion mixta.

## Benchmarks y rendimiento

Datos publicados por el autor en un M4 MacBook Air de 32 GB sin ventilador, `N=5` promediados con enfriamiento, 30 prompts por categoria (geometric mean equiponderada). El benchmark llama.cpp es `n=1`; contexto medido con `--language-only`.

| Setup | Velocidad estandar (tok/s) | Velocidad thinking `high` (tok/s) | Contexto en RAM | PPL |
|---|---:|---:|---:|---:|
| `llama.cpp` + `unsloth/UD-IQ4_XS` | 21,4 | no disponible | 16K | 1,553 |
| `Splash` + `unsloth/UD-IQ4_XS` | 72,6 | 64,0 | 295K | 1,553 |
| `Splash` + Imprint-3bit (este repo) | 83,7 | 76,1 | 548K | 1,551 |
| `Splash` + Imprint-4bit | 79,6 | 76,1 | 245K-278K | 1,533 |
| `Splash` + Swift-Imprint | 85,8 | 77,4 | 548K | 1,541 |

Perplexidad medida con teacher-forced fp64 sobre 257 posiciones mixtas. El autor indica que este build supera al GGUF en un 15,3% en modo estandar y un 18,9% en modo thinking` y multiplica por 1,9 el contexto en RAM, empatando en perplexidad con UD-IQ4_XS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- RAM: 32 GB de Mac Apple Silicon como objetivo del autor. En disco, 27,0 GB (25,1 GiB); en RAM se cargan unos 16,5 GiB de pesos (14,7 GiB de expertos enrutados residentes), mas la PLE de 8,5 GiB en streaming desde SSD.
- VRAM/RAM del acelerador: el motor Splash exige Apple Silicon M3 o posterior con macOS 26.4 o superior; M1 y M2 no estan soportados por Splash.
- Opciones de despliegue: Splash 1.8.0 (recomendado; incluye decodificacion especulativa con `incoai/Qwen4-35B-A3B-DFlash2`) y decodificadores MLX que soporten `qwen4_moe` y grupos mixtos por capa. `mlx-lm 0.31.3` no lo soporta; `oMLX` no ha sido probado por el autor.
- Contexto: hasta 512K configurados via `--max-context 512K`, con `--max-concurrent-requests 4`, `--state-format bf16`, `--cached-states exact`, `--max-cache-disk 8G`, `--cache-history-spacing 4K` y `--persistent-cache`.
- Latencia y throughput: 83,7 tok/s en modo estandar y 76,1 tok/s en modo thinking `high` sobre M4 MacBook Air de 32 GB; los datos por categoria no se reportan individualmente.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto en RAM (32 GB) | Velocidad estandar | PPL | Licencia | Soporte Apple Silicon |
|---|---:|---:|---:|---:|---|---|
| Imprint-3bit (este) | 27,0 GB | 548K (434K vision) | 83,7 tok/s | 1,551 | Apache 2.0 | Splash 1.8.0 (M3+) |
| `unsloth/UD-IQ4_XS` (GGUF) | 32,9 GB | 295K (Splash); 16K (llama.cpp) | 72,6 tok/s (Splash); 21,4 (llama.cpp) | 1,553 | Apache 2.0 segun base (no verificado en el card) | Splash 1.8.0 |
| MLX oficial 4-bit (Qwen4-35B-A3B) | 34,8-35,2 GB | no cabe completo con contexto largo en 32 GB | no disponible | no disponible | Apache 2.0 | MLX, no requerido M3+ por Splash |
| Build Imprint-4bit | no tiene dato de tamano | 245K-278K | 79,6 tok/s | 1,533 | Apache 2.0 | Splash 1.8.0 |
| Build Swift-Imprint | no tiene dato de tamano | 548K | 85,8 tok/s | 1,541 | Apache 2.0 | Splash 1.8.0 |

Segun el autor, Imprint-3bit es la opcion que preserva el comportamiento base de Qwen4 a 548K de contexto en RAM; Imprint-4bit es la recomendada para razonamiento profundo por su menor PPL (1,533); Swift-Imprint sacrifica profundidad en planificacion abierta (-68,5% de longitud en etiquetas think) por velocidad. No se dispone de comparativas frente a otros modelos de la misma categoria (otras familias MoE de 35B) en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de 3 bits: aunque esta calibrada, es inferior a Precision 4-bit completa en perplexidad (1,551 frente a 1,533 en Imprint-4bit); el autor advierte que una cuantizacion 3-bit sin calibrar tendria 12x mas deriva de logits.
- La tabla PLE (8,5 GiB) se transmite desde SSD: el rendimiento depende de la velocidad y estado del disco; no se comparten pruebas en discos externos lentos.
- Contexto: solo 434K con vision activada frente a 548K en modo texto; el estado en RAM no escala con multiples usuarios sin `--max-concurrent-requests` acorde.
- Dependencia estricta del runtime: Splash 1.8.0 exige M3+, macOS 26.4+; `mlx-lm 0.31.3` no soporta el formato y `oMLX` esta sin probar, por lo que no existe ruta directa a vLLM, llama.cpp ni Ollama.
- Recuento de parametros no verificado por la plataforma: los 35B/3B provienen del id del modelo y no de la inspeccion de pesos.
- Idiomas y sesgos: no disponibles. Se desconoce que sesgos, degradacion multilingual o tasas de alucinacion presenta el base Qwen4-35B-A3B; los intentos de benchmark estandar (MMLU, HumanEval, GSM8K) no se proporcionan.
- Licencia Apache 2.0 del quantized build; las Obligaciones y restricciones del modelo base Qwen4-35B-A3B no se reproducen en el README y conviene consultarlas antes de uso comercial en produccion.
- Los resultados aseguran ser medidos con prompts propios del autor y `N=5`; son reproducibles con la configuracion indicada, pero el propio autor solicita benchmarks comunitarios en M3/M4 Pro/Max y M5/M6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Imprint-4bit: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit
- Build Swift-Imprint: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Motor de inferencia Splash: https://github.com/incoai/splash
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Referencia de cuantizacion GGUF comparada: `unsloth/UD-IQ4_XS` (referenced in model card, sin URL literal)
- Papers, blogs y demos adicionales: no disponibles
