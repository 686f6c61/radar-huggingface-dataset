# luxfi/zen3

## Resumen

Zen 3 (8B) en su variante MLX 8-bit es un modelo de lenguaje denso de 8.000 millones de parametros publicado por luxfi, derivado por ajuste fino (finetune) del checkpoint canonico zenlm/zen3 de Hanzo AI y la Zoo Labs Foundation. Se distribuye como una cuantizacion afin de 8 bits para Apple Silicon en formato MLX (`group_size=64`), con un peso total de 9,87 GB repartido en 5 shards `.safetensors`, y se presenta como "Lux Network Edition" para nodos L0/L1, atestacion post-cuantica e inferencia verificable on-chain.

El modelo es un transformer denso de 36 capas y 4.096 de dimension oculta, con una ventana de contexto nativa de 40.960 posiciones RoPE y un modo de razonamiento (thinking) conmutable. Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 con soporte de primera clase para el stack `mlx-lm`, lo que permite ejecutar un modelo de 8B en equipos Mac con memoria unificada sin depender de GPUs dedicadas.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con razonamiento (Zen 3 Dense Reasoning Transformer) |
| Parametros totales | 8B (denso) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones RoPE nativas |
| Tipos de cuantizacion | 8-bit afin de MLX (`group_size=64`) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 9,87 GB), libreria `mlx` |
| Capas / dimension oculta | 36 capas / 4.096 |
| Modelo base | zenlm/zen3 (relacion: finetune) |

## Arquitectura y entrenamiento

Zen 3 emplea una arquitectura transformer densa de 36 capas con 4.096 de dimension oculta, descrita por el autor como "Dense Reasoning Transformer". Incluye un modo de razonamiento conmutable, lo que implica que el modelo puede operar en un regimen de respuesta directa o en un regimen de razonamiento extendido. La ventana de contexto nativa es de 40.960 posiciones RoPE. Esta variante de luxfi es una cuantizacion de 8 bits en formato MLX (`group_size=64`) generada a partir del checkpoint canonico en BF16 de 16 bits de zenlm/zen3, y se distribuye en 5 shards `.safetensors` que suman 9,87 GB.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, ni la existencia de fases de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona contexto de "atestacion post-cuantica" e "inferencia verificable on-chain" como parte del proposito de la edicion Lux Network, pero no aporta especificaciones tecnicas sobre esos mecanismos.

## Capacidades

- Generacion de texto en ingles y chino, con soporte declarado para uso multilingue.
- Modo de razonamiento (thinking) conmutable, segun la descripcion del autor ("switchable thinking mode").
- Uso conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- Verificacion de integridad de los pesos mediante el archivo `SHA256SUMS` incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` o `hanzo-engine serve` sobre memoria unificada de Apple Silicon, lo que permite desplegar un asistente de 8B sin GPU dedicada y con una ventana de 40.960 tokens para conversaciones multi-turno largas.
- Generacion de codigo en entornos de desarrollo para macOS: la model card incluye como ejemplo de prompt el diseno de una cache LRU thread-safe en Rust, lo que indica que el modelo esta orientado a tareas de programacion; puede integrarse en editores o scripts locales via `mlx-lm`.
- Procesamiento de documentos largos en ingles y chino: con 40.960 posiciones de contexto nativas, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o documentacion tecnica de hasta decenas de miles de tokens.
- Razonamiento con modo thinking para tareas analiticas: el modo de razonamiento conmutable permite activar cadenas de pensamiento en tareas de matematicas, logica o planificacion, y desactivarlo cuando se prioriza la latencia.
- Nodos de inferencia en redes distribuidas: la edicion Lux Network esta pensada para nodos L0/L1 con atestacion post-cuantica e inferencia verificable on-chain, por lo que encaja en arquitecturas de computo descentralizado que requieren pesos verificables mediante SHA256.
- Prototipado e investigacion en local: al ser Apache 2.0 y estar cuantizado a 8 bits, el modelo es adecuado para experimentacion academica o de desarrollo sin costes de API y sin restricciones de licencia para uso comercial.
- Traduccion y atencion multilingue ingles-chino: el soporte declarado de ambos idiomas permite tareas de traduccion y generacion bilingue en flujos de trabajo internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: los pesos en 8-bit MLX ocupan 9,87 GB; se necesita memoria adicional para el contexto KV, que escala con los 40.960 tokens de ventana. Como referencia practica, conviene disponer de al menos 16 GB de memoria unificada en Apple Silicon para contextos moderados y de 24-32 GB para aprovechar ventanas largas.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Compatibilidad con GPU de consumo: si, en Mac con chip Apple Silicon y memoria unificada suficiente; no hay datos sobre GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `hanzo-engine serve --model luxfi/zen3` y descarga mediante `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion posible es con el checkpoint base del que deriva:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen3 | 8B denso | 40.960 | MLX 8-bit (`group_size=64`) | Apache 2.0 | Hugging Face (repo propio, 5 shards, 9,87 GB) |
| zenlm/zen3 (base) | 8B denso | 40.960 | BF16 (16-bit) | Apache 2.0 | Hugging Face (checkpoint canonico) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como todo modelo generativo de 8B, requiere validacion en tareas factuales.
- Limitaciones de contexto o idioma: la ventana nativa es de 40.960 posiciones RoPE; no se documenta extension sino a traves de tecnicas externas. Los idiomas declarados son ingles, chino y multilingue generico, sin evaluaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; deben conservarse los avisos del archivo NOTICE.
- Deposito sin traccion verificada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad del ajuste fino.
- Dependencia de MLX: los pesos estan en formato MLX 8-bit, lo que limita su uso a entornos Apple Silicon o a herramientas que soporten conversion desde MLX; no hay GGUF ni safetensors estandar listados para otros backends.
- Recuento de parametros sin verificar: los metadatos de Hugging Face senalan que el recuento de parametros no esta verificado, por lo que el tamano "8B" procede de la model card del autor.
- Contexto de la edicion Lux Network: las afirmaciones sobre atestacion post-cuantica e inferencia verificable on-chain no van acompanadas de especificaciones tecnicas ni de auditorias en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen3
- Modelo base canonico: https://huggingface.co/zenlm/zen3
- Licencia: https://huggingface.co/zenlm/zen3/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen3/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
