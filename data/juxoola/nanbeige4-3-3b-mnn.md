# Juxoola/Nanbeige4.3-3B-MNN

## Resumen

Nanbeige4.3-3B-MNN es una conversión al formato MNN del modelo Nanbeige4.3-3B, un transformer de 3.000 millones de parámetros desarrollado por Nanbeige. El repositorio, publicado por el usuario Juxoola, no entrena ni modifica el modelo original: lo empaqueta para inferencia en dispositivo (on-device) mediante MNN LLM, el runtime de Alibaba pensado para móviles y entornos con recursos limitados.

La relevancia de esta ficha radica en su formato: frente a los pesos habituales en safetensors o GGUF, aquí se distribuye un grafo `llm.mnn` con pesos cuantizados en HQQ INT4 (~3,83 GB) y embeddings BF16 separados, lo que permite ejecutar un modelo de 3B en Android o en equipos sin GPU dedicada. La arquitectura subyacente es un transformer con bucles ("looped transformer"): 22 capas físicas recorridas dos veces, desplegadas como 44 bloques lógicos con compartición de pesos modular.

El modelo original está sujeto a la licencia `nanbeige-community`, por lo que cualquier uso y redistribución de esta conversión hereda esas condiciones. El repositorio tiene un tamaño total de 4,9 GB y no declara idiomas soportados ni pipeline en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas físicas × 2 bucles, 44 bloques lógicos |
| Parametros totales | 3B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HQQ INT4 (pesos en `llm.mnn.weight`); embeddings en BF16 |
| Idiomas soportados | No disponible |
| Licencia | nanbeige-community (hereda la del modelo original) |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `embeddings_bf16.bin`, `tokenizer.mtok`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: 22 capas físicas que se aplican dos veces, lo que da 44 bloques lógicos. Entre bucles se aplica una RMSNorm intermedia (`loop_norm_after`) y existe compartición de pesos modular, de modo que el fichero de pesos almacena cada capa física una sola vez. El modelo original declara `tie_word_embeddings: false`, por lo que los embeddings de entrada y salida no están atados y se exportan por separado en BF16 con forma `[166144, 3072]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La conversión a MNN se realizó con una versión parcheada de `llmexport.py` de MNN master, con un mapeador específico para el tipo de modelo `nanbeige`. La cuantización aplicada es HQQ INT4.

## Capacidades

- Generación de texto autoregresiva en formato MNN LLM.
- Plantilla de chat ChatML con bloque de razonamiento vacío antes de cada turno del asistente (semántica `enable_thinking=false` de la plantilla oficial); es decir, el modo de razonamiento extendido no está activado en esta exportación.
- Inferencia en dispositivo mediante `llm_demo` y la aplicación Android MNN LLM.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional en Android: el paquete MNN con pesos INT4 (~3,83 GB) permite integrar un chatbot de 3B en una aplicación móvil mediante MNN LLM, sin depender de la nube.
- Procesamiento de texto en el borde (edge computing): en dispositivos industriales o embebidos con CPU ARM, el formato MNN evita la necesidad de GPU y reduce el consumo de memoria frente a pesos BF16.
- Prototipado rápido de aplicaciones de escritorio: `llm_demo config.json` arranca el modelo con la configuración de backend y sampler incluida en `config.json`, útil para validar ideas antes de montar un servidor.
- Generación de texto offline en entornos sin conectividad: al ejecutarse localmente, el modelo puede redactar resúmenes o respuestas en escenarios con requisitos de privacidad de datos.
- Evaluación comparativa de runtimes: sirve para medir el rendimiento de MNN LLM frente a GGUF/llama.cpp en el mismo modelo de 3B, dado que ambos formatos están disponibles para la familia Nanbeige.
- Integración en pipelines de CI para pruebas de regresión de inferencia: el tamaño manejable y la ausencia de GPU permiten ejecutar comprobaciones de generación en runners estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos HQQ INT4 ocupan ~3,83 GB; sumando embeddings BF16 `[166144, 3072]` (~1 GB) y el grafo, el repositorio completo son 4,9 GB. Se recomienda al menos 5-6 GB de memoria disponible para la ejecución.
- GPU recomendadas: no disponibles en la información proporcionada; el formato MNN está orientado a CPU y aceleradores móviles.
- Cabe en GPU de consumo: no hay datos específicos, pero el tamaño de pesos INT4 es compatible con GPUs de 6-8 GB si el runtime MNN soporta el backend correspondiente.
- Opciones de despliegue: MNN LLM (`llm_demo`, Android MNN LLM). No se distribuyen pesos GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MNN (este) | 3B | No disponible | MNN (HQQ INT4) | nanbeige-community | Hugging Face, 13 descargas |
| Nanbeige/Nanbeige4.3-3B (original) | 3B | No disponible | No disponible en esta ficha | nanbeige-community | Hugging Face |
| Alternativas de 3B en formato GGUF | 3B | No disponible | GGUF | Variable | No disponible en la información proporcionada |

La única comparación directa posible con los datos disponibles es frente al modelo original Nanbeige4.3-3B, del que esta exportación hereda arquitectura y licencia, diferenciándose únicamente en el formato de despliegue (MNN con cuantización HQQ INT4 frente a los pesos originales).

## Limitaciones y advertencias

- El fichero `embeddings_bf16.bin` es obligatorio: sin él, todos los tokens de salida son `<unk>`. Cualquier despliegue que omita este archivo fallará silenciosamente.
- La licencia `nanbeige-community` impone restricciones que deben revisarse antes de cualquier uso comercial; esta conversión no relaja esas condiciones.
- El modo de razonamiento extendido está desactivado en la plantilla exportada (`enable_thinking=false`); no debe esperarse comportamiento de modelo "thinking".
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; deben evaluarse empíricamente antes de producción.
- Al ser una conversión comunitaria (autor Juxoola, 13 descargas, 0 likes), no cuenta con validación oficial de Nanbeige ni de Alibaba/MNN.
- El repositorio se actualizó por última vez en diciembre de 2026 según los metadatos; conviene verificar la vigencia de la conversión frente a versiones más recientes de MNN.
- La cuantización HQQ INT4 introduce pérdida de precisión respecto al modelo original en BF16; no se han publicado métricas de degradación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Juxoola/Nanbeige4.3-3B-MNN
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Licencia: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Runtime MNN: https://github.com/alibaba/MNN
