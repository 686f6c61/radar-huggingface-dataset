# hamzah0asadullah/Schauspieler-1B

## Resumen

Schauspieler-1B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B orientado especificamente a roleplay conversacional en ingles. Lo desarrolla el usuario de Hugging Face hamzah0asadullah y se entrena sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, un corpus de tarjetas de personaje y conversaciones de rol. El modelo se publica bajo licencia Apache 2.0 y esta pensado como un modelo de lenguaje pequeno (SLM) para personajes interactivos.

El entrenamiento se realizo durante aproximadamente 26 horas en una unica GPU AMD RX 7900 XT, tres epocas, con una longitud de contexto de unos 10.240 tokens y una precision media de token en evaluacion que paso de ~0,5 a ~0,7. El autor advierte de que el dataset solo cubre roleplay, por lo que el razonamiento general puede no funcionar bien, y de que el modelo usa un estilo de prompt concreto basado en ChatML.

Su relevancia radica en que demuestra que es posible obtener un modelo de rol funcional con hardware de consumo (una GPU de gama alta para escritorio) y en un tamano de 752 millones de parametros, lo que facilita despliegues locales y experimentacion rapida en comparacion con modelos de rol de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~10.240 tokens durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. El ajuste fino se realizo sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, compuesto por tarjetas de personaje y dialogos de rol, usando un formato de prompt ChatML con etiquetas `<|im_start|>` y `<|im_end|>` y una plantilla especifica de system prompt que incluye etiquetas de genero, escenario y personalidad del personaje.

El entrenamiento duro unas 26 horas en una AMD RX 7900 XT, tres epocas, con contexto de aproximadamente 10.240 tokens. La precision media de token en evaluacion paso de ~0,5 a ~0,7. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa. El autor indica que el dataset no cubre tareas fuera del roleplay, por lo que las capacidades de razonamiento general no estan garantizadas.

## Capacidades

- Generacion de texto conversacional orientada a interpretacion de personajes (roleplay) en ingles.
- Mantenimiento de personajes con personalidad, descripcion y contexto definidos en el system prompt.
- Conversaciones multi-turno con acciones narradas (convencion de asteriscos) y dialogo en texto plano.
- Soporte de contexto de hasta ~10.240 tokens durante el entrenamiento, util para tarjetas de personaje extensas e historial de conversacion.
- Capacidad de razonamiento general: no garantizada; el autor indica que puede o no funcionar.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Personajes interactivos en juegos de texto o novelas visuales: el modelo consume una tarjeta de personaje en el system prompt y mantiene coherencia de personalidad en conversaciones multi-turno gracias a su contexto de ~10.240 tokens.
- Chatbots de rol para comunidades de fans: se puede desplegar localmente para simular personajes ficticios con personalidad definida, sin costes de API y con licencia Apache 2.0.
- Prototipado rapido de experiencias conversacionales: al ser un SLM de 752 M de parametros, permite iterar sobre prompts y tarjetas de personaje en hardware de consumo.
- Educacion y formacion en escritura creativa: sirve como companero de escritura para generar dialogos y escenas con un personaje consistente.
- Investigacion sobre fine-tuning de SLMs: el modelo documenta un flujo completo (dataset, hiperparametros, tiempo de entrenamiento en GPU AMD) replicable para estudiar ajuste de modelos pequenos.
- Evaluacion de tecnicas de prompting en ChatML: su dependencia de una plantilla concreta lo convierte en un caso de estudio sobre sensibilidad al formato de prompt.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, es adecuado para demos locales o aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la precision media de token en evaluacion, que paso de ~0,5 a ~0,7 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en FP16/BF16 para los 752 M de parametros; alrededor de 0,5-1 GB en cuantizacion de 4-8 bits (estimacion a partir del tamano del repo de 1,5 GB).
- GPU recomendadas: cualquiera con 4 GB o mas de VRAM; el autor lo entreno en una AMD RX 7900 XT (20 GB), pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes AMD.
- Opciones de despliegue: transformers (libreria declarada), y en principio llama.cpp, Ollama o vLLM si se generan/convierten pesos a GGUF, aunque el autor no publica cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler-1B | ~0,75 B | ~10.240 tokens (entrenamiento) | Roleplay en ingles | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Gryphe/Sonnet3.5-Charcard-Roleplay | no aplica (dataset) | no aplica | Dataset de roleplay | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de rol comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de roleplay: el razonamiento general, matematicas, codigo y otras tareas pueden degradarse respecto al modelo base.
- Solo ingles: no hay soporte multilingue documentado.
- Dependencia fuerte del formato de prompt: el autor indica que se entreno con ChatML y una plantilla especifica; prompts fuera de ese formato pueden dar resultados pobres.
- Riesgo de alucinacion: al ser un modelo pequeno (752 M) y orientado a ficcion, puede generar contenido inconsistente o inventado.
- Sesgos: no se documentan sesgos especificos, pero el dataset de tarjetas de personaje puede contener sesgos de genero, edad o estereotipos propios de la ficcion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset Gryphe/Sonnet3.5-Charcard-Roleplay.
- Caveat de produccion: el autor advierte de que el tamano pequeno se nota rapidamente y de que existe una version basada en LFM3-1.7B en desarrollo.
- No se publican cuantizaciones oficiales ni resultados de benchmarks, lo que dificulta la evaluacion previa a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamzah0asadullah/Schauspieler-1B
- Modelo base: https://hf.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Apoyo al autor: https://ko-fi.com/hamzah0asadullah
