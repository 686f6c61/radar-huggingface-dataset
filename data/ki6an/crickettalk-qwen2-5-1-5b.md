# ki6an/CricketTalk-Qwen2.5-1.5B

## Resumen

CricketTalk-Qwen2.5-1.5B es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario ki6an sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es ajustar el comportamiento conversacional del modelo base hacia un estilo "inspirado en el cricket" (termino que en la model card no se define con precision: puede referirse al deporte o a un estilo de respuesta conciso; el autor solo indica "cricket-inspired conversational language model"). El repositorio contiene unicamente el adaptador PEFT, no los pesos completos del modelo base.

El ajuste se realizo con un conjunto de datos sintetico muy pequeno (120 ejemplos de entrenamiento, 25 de validacion y 50 de test), generado con ayuda de ChatGPT, durante 3 epocas con rango LoRA 16 y cuantizacion 4-bit NF4 sobre una NVIDIA Tesla T4 en 2,3 minutos. El modelo resultante mantiene la arquitectura y el contexto del Qwen2.5-1.5B-Instruct original, por lo que hereda sus capacidades generales de generacion de texto, codigo y multilingue, con un sesgo estilistico leve hacia respuestas mas concisas.

Es relevante como ejemplo reproducible de un pipeline de fine-tuning QLoRA de bajo coste (pico de 2,02 GB de VRAM) y como caso de estudio de evaluacion con juez LLM, aunque su utilidad en produccion es limitada por el tamano del dataset y la ausencia de verificacion humana de las metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado a Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros. El entrenamiento empleo QLoRA con cuantizacion 4-bit NF4, tasa de aprendizaje 0,0002, 3 epocas y un conjunto de 120 ejemplos de entrenamiento y 25 de validacion. Todo el proceso se ejecuto en una NVIDIA Tesla T4 con un pico de memoria GPU asignada de 2,02 GB y una duracion total de 2,3 minutos.

Los datos de entrenamiento son sinteticos y fueron generados con asistencia de ChatGPT, lo que implica que el estilo objetivo del adaptador deriva de un profesor LLM y no de datos humanos curados. La evaluacion se realizo sobre 50 preguntas reservadas usando un unico juez basado en ChatGPT, con metricas de estilo, correccion y utilidad en escala 0-2, ademas de latencia media. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (idioma de los datos de entrenamiento; no se declaran otros idiomas).
- Estilo de respuesta conciso: la model card indica que el modelo ajustado produce respuestas breves.
- Hereda del modelo base Qwen2.5-1.5B-Instruct las capacidades generales de generacion, razonamiento basico y codigo, aunque el adaptador no fue entrenado especificamente para estas tareas.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Prototipado de chatbots de nicho: el adaptador puede cargarse sobre Qwen2.5-1.5B-Instruct para experimentar con estilos conversacionales personalizados en entornos de bajo recursos, dado que el entrenamiento cabe en 2 GB de VRAM.
- Educacion y demostraciones de QLoRA: sirve como ejemplo reproducible de un pipeline completo de fine-tuning con PEFT, util en talleres y cursos sobre ajuste eficiente de LLM.
- Generacion de respuestas breves en asistentes internos: su tendencia a respuestas concisas puede encajar en interfaces donde se prioriza la brevedad sobre la profundidad.
- Evaluacion comparativa de metodos de ajuste: el repositorio incluye metricas antes/despues (estilo, correccion, utilidad, latencia) que permiten reproducir y contrastar el efecto de un LoRA de rango 16 sobre un modelo base pequeno.
- Investigacion sobre datos sinteticos: permite estudiar como un dataset sintetico de 120 ejemplos afecta al estilo y la latencia de un modelo de 1,5B, con resultados medibles y acotados.
- Base para iteraciones de fine-tuning: al ser un adaptador PEFT, puede combinarse o sustituirse por otros adaptadores entrenados sobre el mismo modelo base para experimentar con estilos o dominios distintos.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre 50 preguntas reservadas con un juez basado en ChatGPT (escala 0-2):

| Metrica | Original | Prompted | Fine-Tuned |
|---|---:|---:|---:|
| Estilo (0-2) | 0,00 | 0,44 | 0,32 |
| Correccion (0-2) | 1,74 | 1,58 | 1,70 |
| Utilidad (0-2) | 1,64 | 1,50 | 1,66 |
| Latencia media | 8,00 s | 6,97 s | 2,83 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores provienen de un unico juez LLM y no han sido verificadas por evaluadores humanos, segun reconoce el propio autor.

## Requisitos de hardware

- VRAM para inferencia: el adaptador es minimo; el modelo base Qwen2.5-1.5B-Instruct en precision completa (fp16/bf16) requiere aproximadamente 3-4 GB de VRAM, y en cuantizacion 4-bit puede bajar a unos 1-2 GB (estimacion basada en el tamano del modelo base, no en datos del repositorio).
- Entrenamiento: el autor reporta un pico de 2,02 GB de memoria GPU asignada con QLoRA 4-bit NF4 en una NVIDIA Tesla T4.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia; para entrenamiento QLoRA, una T4 o superior.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto al modelo base mediante la libreria peft/transformers; el modelo base puede servirse con vLLM, TGI, Ollama o llama.cpp si se fusiona el adaptador y se convierte a GGUF (conversion no documentada en el repositorio).
- Latencia y throughput: la model card reporta una latencia media de 2,83 s para el modelo ajustado frente a 8,00 s del original en su evaluacion; no se especifica el hardware de inferencia ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CricketTalk-Qwen2.5-1.5B (adaptador) | 1,5B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face (adaptador PEFT) | Fine-tuning QLoRA con 120 ejemplos; metricas propias con juez LLM |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Modelo base oficial; capacidades generales y multilingues |
| Otros adaptadores LoRA sobre Qwen2.5-1.5B | 1,5B (base) + LoRA | no disponible | variable | Hugging Face | Existen multiples adaptadores comunitarios; no se dispone de datos comparativos verificados |

No se dispone de datos de benchmarks estandar que permitan una comparativa cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA, no el modelo completo; es obligatorio cargar Qwen/Qwen2.5-1.5B-Instruct para usarlo.
- Dataset de entrenamiento muy pequeno (120 ejemplos) y sintetico, generado con ChatGPT; el riesgo de sobreajuste y de sesgos heredados del profesor LLM es alto.
- La consistencia del estilo "cricket" es limitada segun el propio autor, y la metrica de estilo del modelo ajustado (0,32) es inferior a la del modelo con prompting (0,44).
- Las metricas de evaluacion provienen de un unico juez basado en ChatGPT y no han sido verificadas por humanos; deben interpretarse con cautela.
- Riesgo de alucinacion propio de un modelo de 1,5B, no mitigado por el ajuste.
- Idiomas soportados no declarados; los datos de entrenamiento parecen estar en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir conjuntamente dicha licencia.
- No hay documentacion sobre tool calling, agentes, contexto extendido ni cuantizaciones de inferencia; no se recomienda su uso en produccion sin evaluacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ki6an/CricketTalk-Qwen2.5-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
