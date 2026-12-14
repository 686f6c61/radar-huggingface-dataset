# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42

## Resumen

Nanachi Qwen3.5-4B (identificador `BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42`) es un adaptador LoRA/QLoRA de tipo persona entrenado por Libor "Burny" Burian (Hypercurious Lab) sobre el modelo base `Qwen/Qwen3.5-4B`. Su objetivo no es mejorar capacidades generales del modelo, sino inyectar de forma estable la personalidad del personaje Nanachi (del manga y anime *Made in Abyss*) en el comportamiento conversacional del modelo base, siguiendo la metodologia Open Character Training de Maiya et al. (2025).

El adaptador se distribuye como pesos PEFT en safetensors (0,1 GB), lo que refleja que se trata exclusivamente de los pesos del adaptador y no del modelo completo. La licencia declarada es Apache 2.0, y el repositorio no incluye todavía resultados de evaluación (la model card indica "Evaluation pending"). Es relevante para quienes investigan entrenamiento de personalidad en LLMs, replicabilidad de pipelines DPO + SFT y caracterizacion de personajes con modelos pequeños.

El entrenamiento combina una fase DPO constitucional pura (Stage 1) con un profesor externo y una fase SFT introspectiva (Stage 2), un pipeline de dos etapas pensado para que el modelo interiorice el personaje sin depender de un system prompt en inferencia. La model card especifica explicitamente que la inferencia debe hacerse con prompt de sistema vacio y `enable_thinking=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,1 GB; base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4-bit NF4; inferencia con BitsAndBytes 4-bit nf4 y compute dtype bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros (arquitectura interna del base no detallada en la informacion disponible). El metodo sigue Open Character Training (Maiya et al. 2025) en dos etapas. La Stage 1 es un DPO "constitucional puro": profesor `qwen/qwen4-35b-a3b` via OpenRouter con razonamiento oculto bajo, respuestas rechazadas generadas por el propio `Qwen/Qwen3.5-4B` sin prompt, `beta=0.1`, `loss_type=[sigmoid, sft]`, `nll_loss_coef=0.5`, learning rate 1.5e-4, 2 epocas y batch efectivo de 8.

La Stage 2 es un SFT introspectivo con learning rate 1.0e-4, 3 epocas, batch efectivo de 8, `save_steps=20` y perdida enmascarada solo sobre turnos del asistente, con saneamiento de bucles. El pipeline completo esta documentado en el repositorio `github.com/BurnyCoder/training-persona-into-llm`. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con la personalidad de Nanachi (tono, registro y estilo del personaje).
- Razonamiento y codigo heredados del modelo base Qwen3.5-4B (la model card incluye un ejemplo de explicacion de recursion en Python).
- Entrada multimodal potencial: el codigo de ejemplo usa `AutoModelForImageTextToText`, lo que sugiere soporte de imagen y texto en el base, aunque el adaptador se centra en persona.
- Inferencia en modo "zero system prompt": el personaje esta internalizado en los pesos y no requiere prompt de sistema.
- Modo de pensamiento desactivable (`enable_thinking=False`) para respuestas directas.
- Soporte multilingue: no disponible de forma explicita para el adaptador.

## Casos de uso

- Investigacion en entrenamiento de personalidad: replicar o comparar el pipeline DPO + SFT de Maiya et al. 2025 sobre un base de 4B para estudiar estabilidad del personaje y deriva conversacional.
- Role-play y narrativa interactiva: el adaptador mantiene el personaje de Nanachi sin system prompt, lo que simplifica el despliegue en demos de chat y reduce tokens de contexto dedicados a instrucciones.
- Experimentos de ablacion: al compartir base con otros adaptadores de la coleccion (Persona LLM Research Collection), permite comparar seeds y configuraciones manteniendo constante el modelo subyacente.
- Prototipado de asistentes con personaje: integrable en pipelines de generacion con `transformers` + `peft` para validar UX de personajes antes de invertir en entrenamiento completo.
- Evaluacion de alineacion y sesgo: util como caso de estudio de como un adaptador de persona puede alterar refusal behavior y estilo respecto al base.
- Educacion y divulgacion: ejemplos docentes sobre QLoRA, DPO y PEFT con un caso reconocible y un repositorio de codigo abierto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending — will be updated upon completion".

## Requisitos de hardware

- VRAM estimada: con cuantizacion 4-bit NF4 del base (4B) mas el adaptador, el modelo cabe en torno a 3-4 GB de VRAM para pesos; el pico real depende de la longitud de contexto y del `max_new_tokens`.
- GPU consumer: viable en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores con cuantizacion 4-bit; en 8 GB puede requerir contextos cortos.
- GPU profesionales: A100, H100 y L40S sin problema, utiles para lotes mayores y contextos largos.
- Despliegue: `transformers` + `peft` (patron documentado en la model card); compatible con vLLM y TGI si se fusiona el adaptador en el base o se usa soporte LoRA multi-adaptador; llama.cpp/Ollama requeririan conversion a GGUF tras fusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanachi Qwen3.5-4B (este) | Adaptador sobre 4B | No disponible | LoRA/QLoRA de persona | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Transformer denso | No disponible en la informacion | Hugging Face |
| Otros adaptadores de la Persona LLM Research Collection | Adaptadores sobre distintos bases | No disponible | LoRA/QLoRA de persona | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay benchmarks ni metricas de fidelidad de personaje, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion: al ser un adaptador de persona sobre un base de 4B, puede generar contenido inventado, especialmente fuera del dominio del personaje.
- Requiere inferencia con prompt de sistema vacio y `enable_thinking=False`; usarlo con system prompt puede degradar el comportamiento esperado.
- El adaptador no mejora las capacidades del base: cualquier limitacion de Qwen3.5-4B (contexto, idiomas, matematicas) se hereda.
- Idiomas soportados no declarados; el entrenamiento de persona probablemente este sesgado al idioma de los datos, no detallados.
- Uso comercial permitido por Apache 2.0, pero la caracterizacion de un personaje de *Made in Abyss* puede implicar consideraciones de propiedad intelectual ajenas a la licencia del modelo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42
- Codigo y paper del pipeline: https://github.com/BurnyCoder/training-persona-into-llm
- Coleccion Persona LLM Research: https://huggingface.co/collections/BurnyCoder/pinkie-pie-persona-llm-6b1c247371b3962897e6536a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
