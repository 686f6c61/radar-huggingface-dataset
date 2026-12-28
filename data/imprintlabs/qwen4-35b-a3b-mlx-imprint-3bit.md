# imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit

## Resumen

Qwen4-35B-A3B-MLX-Imprint-3bit es una cuantizacion mixta de precision calibrada, en formato MLX, del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos). La publica imprintlabs y esta disenada especificamente para Macs de Apple Silicon con 32 GB de RAM unificada, donde otras alternativas no caben o pierden calidad de forma silenciosa.

El problema que resuelve es un compromiso habitual en Apple Silicon: los GGUF de 4 bits (`UD-IQ4_XS`, 32,9 GB) tienen buena calidad pero penalizan el rendimiento por el coste de las tablas de consulta y dejan poco contexto en memoria; el MLX oficial de 4 bits (34,8-35,2 GB) no cabe con contexto largo; y el MLX estandar de 3 bits (25,2 GB) pierde calidad de forma notable (deriva de logits 12 veces mayor segun el autor). Imprint combina 4 bits donde el modelo es sensible con 3 bits calibrados donde no lo es, en un repositorio de 27,0 GB.

La relevancia actual radica en su rendimiento medido en un MacBook Air M4 de 32 GB: 87,9 tok/s en modo estandar y 81,4 tok/s en modo thinking (geometrica de 6 prompts, N=5), con hasta 548K de contexto en RAM (434K con vision) mediante streaming de la tabla PLE desde el SSD, igualando la perplejidad de UD-IQ4_XS (1,551 frente a 1,553).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `qwen4_moe`), transformer con Per-Layer Embedding (PLE) y vision (pipeline image-text-to-text) |
| Parametros totales | 35B (nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | 3B (nombre del modelo; no disponible desglose oficial) |
| Longitud de contexto | 548K en RAM (modo solo lenguaje); 434K con vision habilitada en 32 GB; configuracion de ejemplo con `--max-context 512K` |
| Tipos de cuantizacion | MLX mixta de 3/4 bits (calibrada con imatrix); peso del repo: 27,0 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), 3-bit mixto |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que incluye una tabla de Per-Layer Embedding (PLE) de 8,5 GiB y capacidad de vision (pipeline `image-text-to-text`). Sobre el se aplica una cuantizacion mixta de precision: expertos enrutados a 4 bits donde la sensibilidad es mayor y 3 bits calibrados (con matriz de importancia, `imatrix`) en el resto. Segun el autor, esto reduce la deriva de logits 12 veces respecto a una cuantizacion de 3 bits sin calibrar, manteniendo una perplejidad de 1,551 (medida teacher-forced en fp64 sobre 257 posiciones mixtas), practicamente identica a la de `unsloth/UD-IQ4_XS` (1,553).

La innovacion operativa clave es el streaming de la tabla PLE: en Splash, el motor de inferencia Metal 4 usado, los 8,5 GiB de PLE se cargan bajo demanda desde el SSD, de modo que solo unos 16,5 GiB de pesos permanecen en RAM (14,7 GiB de expertos enrutados siempre residentes), dejando mas de 10 GiB libres para la cache KV en int8. El autor no proporciona detalles sobre los datos de entrenamiento del modelo base ni sobre fases de RLHF/DPO; toda la informacion disponible se refiere a la cuantizacion y su evaluacion.

## Capacidades

- Generacion de texto conversacional en conversaciones multi-turno.
- Entrada de imagen y texto (vision), verificada en Splash 1.8.0; deshabilitada con `--language-only` (que libera el contexto hasta 548K).
- Razonamiento con modo thinking (`high`) mediante las etiquetas think, con velocidad medida de 81,4 tok/s.
- Llamada a herramientas en formato JSON (tool calling), incluida en el benchmark del autor.
- Programacion y generacion de codigo, con escenarios de turnos de codigo de 20K.
- Matematicas y prosa, evaluadas en el conjunto de 6 prompts del benchmark.
- Contexto extremadamente largo (hasta 548K tokens en RAM), habilitado por el streaming de PLE y la cache KV int8.
- Decodificacion especulativa mediante el modelo draft`incoai/Qwen4-35B-A3B-DFlash2` en Splash.
- Caching persistente de estados (`--persistent-cache --cached-states exact`) que acelera turnos repetidos con salidas identicas bit a bit.

## Casos de uso

- Asistente de programacion local en Mac: con 548K de contexto en RAM y caching persistente, los turnos repetidos de 20K en tareas de codigo son 19,5 veces mas rapidos (261 s a 13,4 s) con salidas identicas, lo que permite mantener sesiones largas sin reenviar ni reprocesar contexto.
- Agentes con llamada a herramientas: el modelo es compatible con tool calling en JSON y mantiene el comportamiento base sin modificar, adecuado para pipelines de agentes locales que necesitan fidelidad al modelo original.
- Analisis de documentos extensos: los 548K de ventana permiten procesar libros completos, bases de codigo o expedientes largos sin trocear, siempre que se use modo solo lenguaje.
- Asistencia con imagenes: con la vision habilitada (434K de contexto en 32 GB), admite preguntas sobre capturas, diagramas o documentos escaneados; util para trabajo local en portatil sin conexion.
- Razonamiento asistido y planificacion de tareas: el modo thinking (`high`) esta soportado y evaluado en el benchmark del autor, para problemas de varias etapas.
- Procesamiento de bajo coste en investigacion: ejecutable en un MacBook Air M4 de 32 GB sin GPU dedicada, permite experimentacion local reproducible con un modelo de 35B (3B activos) sin infraestructura en la nube.
- Servidor local multiusuario: la configuracion de ejemplo admite 4 peticiones concurrentes con 512K de contexto, util para un pequeno equipo en una maquina compartida.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en un MacBook Air M4 de 32 GB (sin ventilador, en corriente), con el mismo conjunto de 6 prompts (codigo, prosa/matematicas, tool calling JSON y contexto de 4K), N=5 en orden aleatorio:

| Configuracion | Velocidad estandar | Velocidad thinking (high) | Contexto en RAM | Perplejidad (PPL) |
|---|---:|---:|---:|---:|
| `llama.cpp` + `unsloth/UD-IQ4_XS` | 21,4 tok/s (n=1) | no disponible | 16K (slot probado) | 1,553 |
| Splash + `unsloth/UD-IQ4_XS` | 73,5 tok/s | 66,6 tok/s | 295K | 1,553 |
| **Splash + Imprint-3bit (este repo)** | **87,9 tok/s** | **81,4 tok/s** | **548K** | **1,551** |
| Splash + Imprint-4bit | 79,6 tok/s | 78,6 tok/s | 245K-278K | 1,533 |
| Splash + Swift-Imprint | 86,7 tok/s | 78,5 tok/s | 548K | 1,541 |

PPL medida en modo teacher-forced en fp64 sobre 257 posiciones mixtas (menor es mejor). El autor indica que este build obtiene +19,5 % en velocidad estandar y +22,1 % en thinking respecto a GGUF, y 1,9 veces mas contexto en RAM. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pesos del repo de 27,0 GB; el autor estima unos 16,5 GiB residentes en RAM (14,7 GiB de expertos enrutados) tras el streaming de PLE de 8,5 GiB, mas 10+ GiB libres para cache KV int8.
- Hardware objetivo: Macs Apple Silicon con 32 GB de memoria unificada; las mediciones son en MacBook Air M4 de 32 GB.
- Requisito del motor: stock Splash 1.9.2+ exige Apple Silicon M3 o posterior y macOS 26.4 o posterior; los Macs M1/M2 no son compatibles con Splash.
- Otros motores MLX: requieren soporte de `qwen4_moe` y de group-size mixto por capa, aun no disponible en `mlx-lm 0.31.3`; `oMLX` segun el autor, sin probar.
- Opcion GGUF alternativa: `unsloth/UD-IQ4_XS` con `llama.cpp` (21,4 tok/s, 16K de contexto en la configuracion probada).
- Despliegue: `splash serve` con `--draft-model incoai/Qwen4-35B-A3B-DFlash2`, `--max-context 512K`, `--max-concurrent-requests 4`, `--state-format bf16`, `--cached-states exact`, `--max-cache-disk 8G`, `--cache-history-spacing 4K`, `--persistent-cache`, `--activations bf16`.
- Latencia: turnos repetidos de 20K en codigo pasan de 261 s a 13,4 s con caching persistente exacto.
- No hay datos de requisitos en GPU CUDA/consumer ni en servidores A100/H100, dado que el formato es exclusivo de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en RAM (32 GB) | Velocidad estandar | PPL | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Imprint-3bit (este repo) | 35B totales / 3B activos | 548K | 87,9 tok/s | 1,551 | Apache 2.0 | MLX mixto 3/4-bit |
| Imprint-4bit | 35B / 3B | 245K-278K | 79,6 tok/s | 1,533 | Apache 2.0 | MLX 4-bit |
| Swift-Imprint | 35B / 3B | 548K | 86,7 tok/s | 1,541 | Apache 2.0 | MLX mixto (razonamiento conciso) |
| unsloth UD-IQ4_XS | 35B / 3B | 295K (Splash) | 73,5 tok/s | 1,553 | Apache 2.0 | GGUF IQ4_XS |
| MLX 4-bit oficial | 35B / 3B | no cabe completo en 32 GB con contexto largo | no disponible | no disponible | Apache 2.0 | MLX 4-bit (34,8-35,2 GB) |

Segun el autor, el build Imprint 4-bit es el recomendado como planificador y asistente de investigacion (menor perplejidad), y Swift-Imprint como sub-agente rapido (68,5 % menos longitud de etiquetas think). No se dispone de comparativas con modelos de 35B de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de plataforma: solo MLX en Apple Silicon; stock Splash exige M3+ y macOS 26.4+. `mlx-lm 0.31.3` no lo soporta; `oMLX` no esta probado.
- 3 bits en parte de los pesos: aunque calibrado, la cuantizacion es agresiva; el autor reporta deriva de logits 12 veces menor que un 3-bit sin calibrar, pero no publica evaluaciones academicas de calidad que lo respalden.
- Contexto con vision reducido a 434K y vision verificada solo en Splash 1.8.0; con `--language-only` se recupera 548K.
- El rendimiento medido es del autor en un equipo concreto (MacBook Air M4 de 32 GB); puede variar en otros chips y configuraciones; se piden benchmarks comunitarios de M3/M4 Pro/Max y M5/M6.
- `--activations auto` (por defecto en Splash 1.9.2) ejecuta prefill INT8 en M5 y posteriores; el autor recomienda `--activations bf16`.
- No se informan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion propio de un modelo de 35B con 3B activos y cuantizacion de 3 bits: no disponible evaluacion especifica.
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Imprint-4bit: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit
- Build Swift-Imprint: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo draft DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor de inferencia Splash: https://github.com/incoai/splash
- Cuantizacion GGUF de referencia: `unsloth/UD-IQ4_XS` (via `llama.cpp`; sin URL directa en la informacion proporcionada)
