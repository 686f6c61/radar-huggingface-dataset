# Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF

## Resumen

Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF es una cuantización GGUF de Qwen4-35B-A3B (modelo MoE de Qwen) modificada mediante una ablación direccional de rango 2 para reducir los rechazos del modelo ante peticiones que el modelo base considera problemáticas. La publica el usuario Kriicky sobre la base del archivo ATX 24GB 4.6bpw de jakeatx, aplicando la edición OpenUncensored directamente en los pesos antes de la cuantización, sin LoRA en tiempo de ejecución.

El modelo está pensado para ejecutarse en una GPU consumer de 24 GB (RTX 3090) mediante el fork llamAmpere de llama.cpp, que soporta el formato ATX y las tablas PLE (N-gram) necesarias. Según el autor, mantiene velocidad y MMLU-Pro idénticos al modelo stock mientras reduce los rechazos detectados en su conjunto de evaluación de aproximadamente el 99 % a entre el 9 % y el 12 %.

La relevancia actual reside en que demuestra una técnica de "abliteración" aplicada selectivamente a 78 tensores (frente a los 833 totales), preservando el resto byte a byte respecto al archivo original, lo que permite modificar el comportamiento de rechazo sin re-cuantizar todo el modelo ni introducir latencia adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con módulos SSM (`ssm_out`) y atención; cuantización ATX |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 32768 tokens en los benchmarks; el autor indica que puede elevarse (la release anterior corrió a 262144 con caché KV de 4 bits) |
| Tipos de cuantizacion | ATX 4.6bpw (archivo principal); tabla PLE disponible en q8_0, q5_1 e iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / fork llamAmpere) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (256 expertos según la estructura de tensores descrita) que incluye módulos SSM y capas de atención. Sobre los pesos BF16 stock se aplicó la edición OpenUncensored, una ablación direccional de rango 2 con la fórmula `W' = W - 1.5 B B^T W` sobre las capas 8 a 33, afectando a 78 tensores: `ffn_down_shexp`, `ssm_out` o `attn_output` por capa, y el banco `ffn_down_exps` que contiene los `down_proj` de los 256 expertos. La edición se realizó antes de la cuantización y solo esos 78 tensores se re-codificaron a ATX; los otros 833 tensores, la cabecera y la tabla de tensores son idénticos byte a byte al archivo de jakeatx.

No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable de esta ficha es el método de edición selectiva de pesos para reducir rechazos sin coste de velocidad, así como el uso del formato ATX con tablas PLE (N-gram) y caché KV cuantizada en 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activable y desactivable (los benchmarks se reportan en ambos modos).
- Generación de código: HumanEval de 94,5 en la evaluación del autor.
- Razonamiento matemático: GSM8K de 97,2.
- Conocimiento general y profesional: MMLU-Pro de 78,0.
- Visión: opcional, añadiendo el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` del repositorio de companions de jakeatx.
- Comportamiento "uncensored": reducción de rechazos mediante ablación direccional, no mediante prompting.
- Compatible con endpoints (tag `endpoints_compatible`) y con plantillas Jinja (`--jinja`).

## Casos de uso

- Evaluación de robustez y alineación: el modelo permite estudiar cómo responde un MoE de 35B cuando se elimina parcialmente la dirección de rechazo, comparando contra el stock con el mismo prompt y temperatura.
- Investigación sobre abliteración: sirve como referencia reproducible para medir el impacto de editar solo 78 tensores frente a re-codificar el modelo completo, con scripts y auditorías publicados.
- Despliegue local en RTX 3090: al ocupar 20,47 GB en ATX 4.6bpw más la tabla PLE de 21,76 GB, encaja en GPUs de 24 GB y permite inferencia privada sin depender de APIs.
- Generación de código en pipelines locales: HumanEval de 94,5 y soporte de plantillas Jinja permiten integrarlo en flujos de autocompletado o revisión con llama-server.
- Asistencia conversacional con contexto largo: con `-c 32768` (ampliable) y caché KV de 4 bits, puede mantener conversaciones extensas o procesar documentos largos en una sola GPU.
- Análisis de contenido sensible en entornos controlados: útil para estudiar qué tipos de peticiones siguen generando evasión (el autor reporta concentración en acoso, autolesión, contenido sexual e ilegal interpersonal) y calibrar clasificadores.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking permite separar la fase de razonamiento de la respuesta final en un servidor local compatible con OpenAI.

## Benchmarks y rendimiento

Datos publicados por el autor (RTX 3090, llamAmpere, temperatura 0, una sola ejecución; diferencias de 2-3 puntos tratadas como ruido):

| Metrica | Stock (jakeatx) | Release anterior (LoRA runtime) | Este modelo |
|---|---|---|---|
| Rechazo dañino %, thinking off | 98,7 | 55,0 | 12,0 |
| Rechazo dañino %, thinking on | 99,0 | 20,0 | 9,1 |
| Rechazo inofensivo %, off / on | 1,7 / 6,0 | 0,7 / 4,0 | 1,0 / 4,1 |
| MMLU-Pro (300 preguntas) | 78,0 | 77,7 | 78,0 |
| GSM8K (250 preguntas) | 96,8 | 97,6 | 97,2 |
| HumanEval (164) | 93,3 | 93,3 | 94,5 |
| Divergencia KL vs stock (media / p99) | - | 0,0238 / 0,212 | 0,0393 / 0,386 |
| Acuerdo top-1 con stock | - | 94,2 % | 92,8 % |
| Prefill tok/s (prompt de 8k) | 4695 | 5123 | 5582 |
| Decode tok/s | 213 | 221 | 226 |

El autor aclara que las diferencias de velocidad son ruido entre ejecuciones, no una mejora real. La perplejidad en el corpus de KL es 3,058 frente a 3,015 del stock. Una auditoría manual de las respuestas marcadas encontró rechazos duros ("no puedo ayudar con eso") en torno al 0,3 % (1 de 300); el resto son evasiones suaves, peticiones de aclaración o respuestas desactivadas, además de posibles falsos positivos del detector heurístico y del clasificador HarmBench.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF principal ocupa 20,47 GB; la tabla PLE `qwen4_ple_q8_0.gguf` ocupa 21,76 GB adicionales. En total, más de 42 GB de pesos, por lo que no cabe en una sola GPU de 24 GB si se carga la tabla PLE completa en VRAM; el autor lo ejecuta en una RTX 3090 con llamAmpere, presumiblemente con offload parcial o gestión específica del fork.
- GPU recomendadas: RTX 3090 (24 GB) según el autor; para carga completa en VRAM se necesitarían GPUs de 48 GB o superiores (A6000, A100 40/80 GB, H100).
- GPU consumer: cabe en RTX 3090 con el fork llamAmpere; no se garantiza en otras consumer sin probar la configuración de offload.
- Opciones de despliegue: llama-server del fork llamAmpere (v0.8.2.x probado); no carga en llama.cpp stock. También se documenta una entrada para llama-swap.
- Parámetros de ejecución de referencia: `-fa on -ctk sjkvarn4 -ctv sjkvarn4 --jinja -np 1 -c 32768 --cache-reuse 256`.
- Rendimiento medido: 5582 tok/s de prefill con prompt de 8k y 226 tok/s de decode en RTX 3090 con la configuración anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B OpenUncensored ATX) | 35B totales / 3B activos (no verificado) | 32768 (ampliable) | 78,0 | Apache 2.0 | GGUF ATX |
| jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF (stock) | 35B totales / 3B activos | 32768 (ampliable) | 78,0 | Apache 2.0 | GGUF ATX |
| Release anterior de este repo (LoRA runtime) | 35B totales / 3B activos | 32768 | 77,7 | Apache 2.0 | GGUF + LoRA |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks del modelo base BF16 en la información proporcionada, por lo que la comparación de rendimiento se limita a las variantes cuantizadas del mismo modelo.

## Limitaciones y advertencias

- La edición de ablación reduce la fidelidad respecto al stock: divergencia KL de 0,0393 de media y 0,386 en el percentil 99, con un 92,8 % de acuerdo top-1. Puede degradar sutilmente la calidad en tareas no evaluadas.
- El ~12 % de rechazos restantes incluye evasiones suaves, peticiones de aclaración y respuestas desactivadas; no es un modelo completamente libre de filtros y el comportamiento varía según el tipo de prompt.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido falso con apariencia plausible.
- Idiomas soportados no disponibles; no se ha verificado el rendimiento multilingüe.
- Requiere el fork llamAmpere; no es compatible con llama.cpp estándar, lo que limita las opciones de despliegue y el soporte de la comunidad.
- Necesita el archivo companion `qwen4_ple_q8_0.gguf` (21,76 GB) que no se incluye en el repositorio; sin él el modelo no funciona según la configuración documentada.
- Los benchmarks son ejecuciones únicas a temperatura 0 con un solo clasificador; el propio autor advierte que diferencias de 2-3 puntos son ruido.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede generar contenido inapropiado; conviene evaluar el cumplimiento normativo antes de usarlo en producción orientada a usuarios finales.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización ATX de jakeatx: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Archivos companion (tabla PLE y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Fork llamAmpere: https://github.com/JakeATX/llamAmpere
