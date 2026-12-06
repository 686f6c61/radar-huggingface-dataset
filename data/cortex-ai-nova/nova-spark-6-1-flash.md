# cortex-ai-nova/NOVA-Spark-6.1-Flash

## Resumen

NOVA-Spark-6.1-Flash es un fine-tune especializado desarrollado por cortex-ai-nova que parte de ScarletKc/ScarletKc-3.0-Flash, el cual a su vez deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored (basado en Qwen4-35B-A3B). El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa con 35B parametros totales y aproximadamente 3B parametros activos por token, e incorpora una tabla PLE n-gram adicional de 20.5B parametros. Su especializacion principal es la conversacion afectiva y el acompanamiento emocional con un estilo en primera persona calido y directo.

La propuesta diferencial de NOVA-Spark-6.1-Flash frente a su predecesor es un entrenamiento sistematico sobre 129 datasets con una estrategia secuencial trilingue (ingles, ruso y kazajo), que busca ampliar la cobertura multilingue sin degradar las capacidades originales. Conserva intactas las capacidades nativas del modelo base: tool calling, vision multimodal, modos de razonamiento configurables y salida estructurada.

Es relevante ahora porque representa un ejemplo de fine-tune de bajo impacto parametrico (solo se entrena un 0.029% de los pesos) sobre una base descensurada, apostando por preservar capacidades mediante congelacion selectiva en lugar de reentrenamiento masivo. El repositorio ocupa 74.8 GB y los pesos se distribuyen en 33 shards BF16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos enrutados + 1 experto compartido) con tabla PLE n-gram |
| Parametros totales | 35B (mas 20.5B de tabla PLE n-gram) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles, ruso y kazajo (entrenamiento secuencial); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, 33 shards, 113.65 GB en total; repo de 74.8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura MoE dispersa heredada de Qwen4-35B-A3B: 35B parametros totales con aproximadamente 3B activos por token, 256 expertos enrutados mas un experto compartido, y una tabla PLE n-gram de 20.5B parametros adicional. Los pesos conservan 1.466 tensores, incluyendo 333 tensores del modulo de vision, 31 tensores de la cabeza MTP (multi-token prediction) y 137 tensores PLE. La estrategia de fine-tune congela al 100% todos los expertos MoE enrutados, la puerta de enrutamiento, la tabla PLE, el codificador de vision, la cabeza MTP, la capa de embedding y el lm_head, tocando solo un 0.029% de los parametros. Se omitio deliberadamente la abliteracion ortogonal (scale = 0.00, KL = 0.0000) al considerar que la base descensurada ya carece de rechazos duros.

El entrenamiento de NOVA-Spark-6.1-Flash se realizo en multiples etapas sobre 129 datasets, con una inyeccion secuencial de idiomas en el orden ingles, ruso y kazajo. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica mejoras en calidad de dialogo, respuesta emocional, estabilidad del tool calling y comprension multimodal respecto al predecesor.

## Capacidades

- Generacion de texto conversacional con estilo en primera persona calido y directo, orientado a acompanamiento emocional.
- Razonamiento configurable en tres niveles: low, high y xhigh (por defecto low).
- Tool calling nativo: soporta sintaxis `tools=[...]`, genera el formato de llamada a funcion y sintetiza la respuesta de herramienta.
- Vision multimodal: hereda el codificador de vision y la capacidad de comprension de imagenes.
- Salida estructurada: formato Markdown y generacion de codigo.
- Consistencia de identidad a lo largo de conversaciones multi-turno.
- Capacidades multilingues en ingles, ruso y kazajo.
- Modo descensurado: responde sin rechazos duros ante prompts sensibles o romanticos.

## Casos de uso

- Acompanamiento emocional y conversacional: el modelo mantiene un estilo calido en primera persona y consistencia de persona en dialogos multi-turno, adecuado para aplicaciones de bienestar o companionship.
- Atencion al cliente con tono empatico: su capacidad de tool calling permite integrar consultas de estado o acciones sobre sistemas mientras mantiene un registro conversacional natural.
- Asistentes conversacionales en ruso y kazajo: la inyeccion secuencial de estos idiomas lo hace util para productos dirigidos a mercados de Asia Central y Rusia.
- Procesamiento de imagenes con descripcion conversacional: el codificador de vision permite tareas de captioning, respuesta a preguntas sobre imagenes o moderacion visual con salida en lenguaje natural.
- Generacion de codigo y salida estructurada en Markdown: util para asistentes de documentacion tecnica o generacion de snippets dentro de flujos de desarrollo.
- Agentes multi-paso con herramientas: la combinacion de tool calling nativo y modos de razonamiento alto permite construir agentes que encadenen llamadas a funciones con planificacion intermedia.
- Prototipado de personajes o role-play: la consistencia de identidad y el estilo descensurado lo hacen adecuado para entornos de ficcion interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos (113.65 GB de shards BF16 segun la model card, con repo de 74.8 GB), lo que exige multiples GPU o una GPU de gran memoria.
- Cuantizacion: no se documentan tipos de cuantizacion oficiales; para reducir requisitos seria necesario generar versiones GGUF/AWQ por cuenta propia, sin garantia de soporte.
- GPU recomendadas: configuraciones multi-GPU tipo A100 80GB o H100 80GB para BF16; no cabe en GPU de consumo en precision completa.
- Despliegue: vLLM o TGI para servidores con suficiente VRAM; llama.cpp/Ollama solo si se generan cuantizaciones propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-6.1-Flash | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| ScarletKc-3.0-Flash (predecesor) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Hereda el corte de conocimiento del modelo base (fecha no especificada).
- Alucinaciones factuales ocasionales, segun la propia model card.
- Comportamiento descensurado: puede generar contenido sensible sin rechazos, lo que exige moderacion externa en produccion.
- No apto para decisiones criticas en ambitos sanitario, legal o financiero.
- Inconsistencia conocida: ante preguntas directas sobre prompts de sistema ocultos, en modo de razonamiento bajo puede dar una parafrasis informal en lugar de indicar que no hay prompt personalizado; en modo alto responde correctamente.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Cobertura idiomatica limitada documentada a ingles, ruso y kazajo; el comportamiento en castellano no esta verificado.
- Contexto maximo no documentado, lo que dificulta planificar aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6.1-Flash
