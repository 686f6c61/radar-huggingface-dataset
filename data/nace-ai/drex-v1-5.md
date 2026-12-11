# nace-ai/drex-v1.5

## Resumen

Drex v1.5 es un modelo de decisión desarrollado por Nace.AI que, en lugar de generar texto, lee un estado (en texto plano o JSON) junto con preguntas tipadas (`choice`, `noul`, `score` ordinal) y devuelve una probabilidad calibrada para cada opción en un único paso forward por pregunta. No hay decodificación autoregresiva: el modelo puntúa alternativas mediante una cabeza de puntero (`head.pt`) que opera sobre los estados ocultos del backbone. Se sirve a través de la API `/v1/systemone`, compatible con TypeSafe, mediante el código Kev incluido en el repositorio.

El modelo parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un backbone `Qwen3_5ForCausalLM` de 32 capas con atención híbrida (tres capas de atención lineal por cada capa de atención completa), y cuenta con aproximadamente 8,95 mil millones de parámetros en bf16 (unos 18 GB en disco). Su contexto por defecto es de 16.384 tokens, ampliable hasta 131.072, con precisión reportada en documentos largos de hasta 128k tokens.

Su relevancia actual radica en que ocupa el primer puesto entre modelos de menos de 10B parámetros en el Decision Index 0.3.1 público con una puntuación de 58,08, por delante de Jev 1.13.0 (57,96) y Bespoke Nimble 9B v3 (57,19). Está pensado para integrarse en pipelines de agentes y sistemas de recomendación donde se necesita una decisión puntuada y calibrada en lugar de una respuesta generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM`, 32 capas, atención híbrida (3 capas de atención lineal por cada capa de atención completa) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens por defecto, hasta 131.072; precisión reportada hasta 128k tokens |
| Tipos de cuantizacion | bf16 (pesos originales, unos 18 GB); GGUF Q8_0 (unos 9,5 GB); otras cuantizaciones GGUF no documentadas |
| Idiomas soportados | no disponible |
| Licencia | nace-ai-open-rail-m (licencia `other`, definida en el fichero LICENSE del repositorio) |
| Formato de pesos | safetensors (backbone) + `head.pt` (cabeza de puntero); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone `Qwen3_5ForCausalLM` de 32 capas con un esquema de atención híbrida en el que tres de cada cuatro capas usan atención lineal, lo que reduce el coste computacional en contextos largos. Sobre los estados ocultos del backbone se añade una cabeza de puntero (`head.pt`) que puntúa cada opción de una pregunta tipada, produciendo una distribución de probabilidad calibrada en un solo paso forward por pregunta. El modelo no genera tokens: la salida es directamente la puntuación de las alternativas.

El punto de partida es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo destilado de la familia Qwen. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO para el ajuste de la cabeza de decisión. Tampoco se documentan innovaciones adicionales como decodificación especulativa, más allá del propio paradigma de decisión en un paso y la atención lineal del backbone.

## Capacidades

- Puntuación de decisiones tipadas: responde a preguntas de tipo `choice` (elección entre opciones), `noul` y `score` ordinal, devolviendo una probabilidad calibrada por opción.
- Procesamiento de estados en texto plano o JSON, lo que permite alimentar el modelo con observaciones estructuradas de un entorno o de un sistema.
- Modo de decisión en un único paso forward por pregunta, sin generación autoregresiva.
- Soporte de múltiples decisiones en una sola llamada mediante el formato `{"requests": [...]}`.
- Capacidad de contexto largo: hasta 131.072 tokens, con precisión reportada en documentos de 32k a 128k tokens.
- Integración con agentes: el repositorio incluye una agent skill y el código Kev para servir la API `/v1/systemone`.
- Compatibilidad con llama.cpp y Ollama para ejecución en Apple silicon (Metal) y CPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni tool calling en el sentido habitual de generación de llamadas a funciones.

## Casos de uso

- Toma de decisiones en agentes autónomos: el modelo recibe el estado actual del entorno (en JSON) y una pregunta tipada sobre la siguiente acción, devolviendo la probabilidad de cada opción para que el planificador del agente elija. Su formato de un paso forward lo hace adecuado para bucles de decisión con latencia baja.
- Sistemas de recomendación con puntuación calibrada: dado un perfil de usuario y un conjunto de ítems candidatos, el modelo puntúa cada opción como pregunta `choice`, aprovechando las probabilidades calibradas para ordenar resultados.
- Clasificación zero-shot de documentos: con contexto de hasta 128k tokens, puede clasificar documentos largos (contratos, informes, artículos) respondiendo a preguntas tipadas sobre su contenido sin necesidad de fine-tuning.
- Enrutamiento y triaje en pipelines de atención al cliente: el modelo decide a qué cola, departamento o respuesta predefinida corresponde una consulta, usando preguntas `choice` sobre el texto del ticket.
- Evaluación de alternativas en sistemas de soporte a la decisión: preguntas `score` ordinales permiten puntuar opciones en una escala, útil para priorización de incidencias o ranking de propuestas.
- Moderación y verificación de contenido estructurado: dado un estado JSON con metadatos y texto, el modelo responde a preguntas tipadas sobre si el contenido cumple políticas, con probabilidad calibrada en lugar de una etiqueta binaria opaca.
- Servicio local de decisiones vía API: el servidor `serve.py` o `llama-server` expone `POST /v1/systemone`, lo que permite desplegar el modelo en infraestructura propia y consumirlo desde otros servicios con el mismo contrato que la API alojada de Drex.

## Benchmarks y rendimiento

Decision Index 0.3.1 (solo suite pública, 37 benchmarks en cinco áreas; columnas de área como habilidad corregida por azar × 100):

| Modelo | Índice público | Raw | Knowledge & Reasoning | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|---|
| Drex v1.5 (9B) | 58,08 | 68,08 | 44,6 | 60,4 | 61,7 | 75,0 | 48,8 |
| Jev 1.13.0 | 57,96 | 68,55 | 53,9 | 59,2 | 55,4 | 75,1 | 39,1 |
| Bespoke Nimble 9B v3 | 57,19 | 68,38 | 41,0 | 60,7 | 55,5 | 84,2 | 44,0 |
| Cloudflare clef-flash | 56,15 | 66,53 | 53,0 | 47,2 | 52,2 | 81,9 | 48,4 |
| ezjev 4B s2 | 50,82 | 63,16 | 31,0 | 60,5 | 56,3 | 69,9 | 31,1 |

JevBench (231 elementos públicos):

| Modelo | Precisión | Fácil | Estándar | Difícil |
|---|---|---|---|---|
| Jev 1.13.0 | 87,0% | 100,0% | 98,6% | 73,9% |
| Drex v1.5 | 86,2% | 100,0% | 95,8% | 73,9% |
| decider-4b v2.1 | 83,1% | 100,0% | 98,6% | 65,8% |

Contexto largo (documentos largos con preguntas tipadas):

| Longitud de contexto | Precisión | Truncado a 8k | Latencia mediana |
|---|---|---|---|
| 8k – 32k tokens | 89,5% | 76,5% | 0,65 s |
| 32k – 128k tokens | 93,4% | 78% | 2,0 s |

Arena de juego contra Jev (ocho juegos de OpenSpiel, 32 partidas cada uno, 16 aperturas × ambos colores): 122 victorias, 47 tablas y 87 derrotas (56,8%).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB para los pesos, con consumo creciente según la longitud del documento.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU CUDA para `inference.py` y `serve.py`. Con 18 GB de pesos en bf16, encajan GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100).
- Consumer GPU: sí, con la cuantización GGUF Q8_0 de unos 9,5 GB, que cabe en GPUs de 12-16 GB; en bf16 requiere al menos 24 GB.
- Apple silicon (Metal) y CPU: soportados mediante llama.cpp u Ollama.
- Opciones de despliegue: `inference.py` (script de línea de comandos), `serve.py` (servidor HTTP con `POST /v1/systemone` y `GET /health`), llama.cpp (rama `drex-v1.5`, con `llama-server`, `--embedding --pooling none`, `-np 2` para compartir la codificación del estado entre preguntas) y Ollama.
- Latencia: mediana de 0,65 s para contextos de 8k a 32k tokens y de 2,0 s para 32k a 128k tokens, según los datos del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público (0.3.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex v1.5 | ~8,95B | 16k por defecto, hasta 131k | 58,08 | nace-ai-open-rail-m | Hugging Face, API alojada, llama.cpp, Ollama |
| Jev 1.13.0 | no publicado | no disponible | 57,96 | no disponible | leaderboard de Decision Index |
| Bespoke Nimble 9B v3 | 9B | no disponible | 57,19 | no disponible | leaderboard de Decision Index |
| Cloudflare clef-flash | no disponible | no disponible | 56,15 | no disponible | leaderboard de Decision Index |

Drex v1.5, Jev y Nimble se sitúan dentro de la banda de empate de 0,9 puntos del leaderboard; Drex v1.5 supera a Jev en 20 de los 37 benchmarks. En JevBench, Jev mantiene una ventaja de 0,8 puntos porcentuales en precisión global, aunque ambos empatan en la categoría difícil (73,9%).

## Limitaciones y advertencias

- El modelo no genera texto: solo puntúa opciones de preguntas tipadas. No es adecuado para tareas de generación, resumen o diálogo abierto.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades son calibradas según los benchmarks del autor, pero no se documenta su comportamiento en dominios muy distintos.
- Idiomas soportados no documentados; no hay garantías de rendimiento multilingüe más allá de lo que herede del modelo base.
- La licencia `nace-ai-open-rail-m` es de tipo `other` y se define en el fichero LICENSE del repositorio; es necesario revisarla antes de cualquier uso comercial, ya que la model card no detalla sus restricciones.
- El servidor `serve.py` escucha en `127.0.0.1` y no requiere cabecera `Authorization`; el autor recomienda mantenerlo en local salvo que se añada autenticación por delante.
- El consumo de memoria crece con la longitud del documento; en contextos largos la latencia mediana sube de 0,65 s a 2,0 s.
- Los datos del Decision Index corresponden a la suite pública; los tests privados no se incluyen en las cifras reportadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v1.5
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Drex DLM: https://huggingface.co/nace-ai/drex-dlm
- Documentación de la API alojada: https://drex.nace.ai/docs
- Agent skill: https://github.com/nace-ai/drex-agent-skill
- Leaderboard del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Sitio de Nace.AI: https://www.nace.ai/
- Rama de llama.cpp para Drex v1.5: https://github.com/nace-ai/llama.cpp
