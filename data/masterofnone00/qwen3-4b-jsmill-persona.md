# masterofnone00/qwen3-4b-jsmill-persona

## Resumen

El repositorio masterofnone00/qwen3-4b-jsmill-persona es un adaptador LoRA sobre Qwen3-4B, publicado en formato PEFT por el usuario masterofnone00, cuyo objetivo es que el modelo responda en primera persona como el filosofo britanico John Stuart Mill (1806-1873). No es un modelo independiente: requiere cargar el adaptador sobre el modelo base cuantizado unsloth/Qwen3-4B-unsloth-bnb-4bit. La arquitectura subyacente es la del Qwen3-4B original, un transformer denso de 4.000 millones de parametros; el adaptador en si ocupa 0,5 GB en el repositorio.

La version 2 se entrena desde cero con 1.800 conversaciones revisadas (frente a las 1.500 de la version 1), incluidas 150 respuestas de debate en las que el personaje replica a otros dos filosofos. El autor reporta mejoras cualitativas tras evaluar 19 preguntas y 2 debates repetidos tres veces a temperatura 0,4: ausencia de avisos fuera de personaje en la version 2 (0 de 63 respuestas frente a 16 en la version 1) y respuestas mas largas (104 palabras de media frente a 82).

Es relevante para quienes exploran tecnicas de role-playing controlado y simulacion de personajes historicos con modelos pequenos, siempre que se asuma que el contenido factual generado no esta verificado y que el autor no aporta puntuaciones de benchmarks. El adaptador tiene un uso muy especifico: personificacion en conversacion de solo texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA (rank 32, alpha 32) sobre el modelo base |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA ocupa 0,5 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; el autor no indica cifra especifica) |
| Tipos de cuantizacion | Base entrenada/inferida en 4 bits (bitsandbytes); disponible tambien version merged en 16 bits y GGUF |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT), merged en 16 bits y GGUF en repositorios separados |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B mediante QLoRA: el modelo base se carga en cuantizacion 4 bits con bitsandbytes y se entrena el LoRA con Unsloth y TRL. Los hiperparametros indicados son rank 32, alpha 32, 3 epocas y tasa de aprendizaje 2e-4, conservando el checkpoint con menor perdida en conversaciones fuera del conjunto de entrenamiento. El modelo tiene etiquetas think disponibles en el tokenizer, pero el ejemplo de inferencia del autor las desactiva con `enable_thinking=False`.

El conjunto de entrenamiento es masterofnone00/js-mill-train, con 1.800 conversaciones en la version 2 (1.500 en la version 1), 150 de ellas centradas en debates contra otros filosofos. El autor advierte explicitamente de que muchas respuestas se escribieron o reescribieron con ayuda de un modelo de IA y que los hechos no se comprobaron uno a uno contra fuentes primarias. No hay datos sobre tipo de optimizacion posterior (RLHF, DPO) ni sobre el volumen de tokens del dataset.

## Capacidades

- Generacion de texto conversacional en primera persona simulando a John Stuart Mill.
- Recurso a ideas del personaje: utilitarismo cualitativo, principio del dano, separacion entre leyes de produccion y de distribucion, libertad de expresion, tirania de la mayoria, gobierno representativo y cooperativas obreras.
- Mantenimiento de rol en debates multi-turno contra otros personajes.
- Respuesta a preguntas modernas aplicando el marco filosofico del personaje.
- Chat con plantilla de tokens de Qwen3 y control opcional de las etiquetas think.
- No hay evidencia declarada de tool calling, function calling, capacidades de vision, audio o agenticia de varios pasos.

## Casos de uso

- Simulacion educativa de historia de la filosofia: el adaptador interpreta a Mill en una clase o chatbot de estudio para discutir utilitarismo y liberalismo con estudiantes.
- Debates academicos automatizados: el autor incluyo debates contra otros filosofos (Marx, Bakunin), lo que permite montar discusiones multi-personaje en un entorno de investigacion.
- Prototipos de personajes historicos para videojuegos o narrativa interactiva, con la advertencia de no tratar sus datos biograficos como fieles.
- Generacion de dialogo de rol para datasets sinteticos de entrenamiento, siempre que se etiquete como contenido ficticio.
- Experimentos de investigacion sobre control de personaje y efecto del system prompt en modelos de 4B.
- Pruebas de deriva de personaje en evaluaciones comparativas entre tecnicas de fine-tuning, usando la propia comparacion v1/v2 del autor.
- Exploracion del coste de entrenar adaptadores LoRA en GPUs de consumo con Unsloth.

## Benchmarks y rendimiento

El autor no publica puntuaciones de benchmarks. La unica comparacion disponible es manual, sobre 19 preguntas y 2 prompts de debate repetidos tres veces a temperatura 0,4:

| Metric | v1 | v2 |
|---|---|---|
| Respuestas con avisos fuera de personaje | 16 de 63 | 0 de 63 |
| Longitud media de respuesta a 19 preguntas | 82 palabras | 104 palabras |

No hay MMLU, HumanEval, GSM8K ni evaluaciones automaticas disponibles. No se han publicado resultados de benchmarks adicionales en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el modelo base en 4 bits para un Qwen3-4B ronda los 3-4 GB en inferencia, pero el autor no da cifras especificas; la carga en 16 bits estaria alrededor de 8 GB sin cuantizar.
- GPU: el autor advierte que el modelo base 4 bits necesita GPU NVIDIA con bitsandbytes. Una RTX 3060/4060 con 8 GB o superior deberia bastar para la version 4 bits; no lo confirma.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado), o bien las versiones merged 16 bits y GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| masterofnone00/qwen3-4b-jsmill-persona | Qwen3-4B | 4B (LoRA de 0,5 GB) | No disponible | No disponible | Publicado, 6 descargas |
| masterofnone00/qwen3-4b-jsmill-persona-merged | Qwen3-4B | 4B | No disponible | No disponible | Publicado |
| masterofnone00/qwen3-4b-jsmill-persona-GGUF | Qwen3-4B | 4B | No disponible | No disponible | Publicado |
| Otros modelos de personaje de Mill en Qwen3-4B | - | - | - | - | No disponibles |

No se dispone de alternativas de referencia comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Inventa detalles, especialmente sobre la vida de Mill: el autor cita un caso en el que afirmo que su madre no tuvo mas hijos cuando era el mayor de nueve.
- Puede desviarse del personaje mas que otros modelos de la misma serie (Marx, Bakunin) y en algunas respuestas pierde el hilo o se contradice.
- Las respuestas no son palabras reales de Mill: muchas se escribieron o reescribieron con IA y no estan verificadas contra fuentes.
- Es un modelo pequeno que defiende un papel y una postura; sus respuestas no deben tomarse como consejo ni como explicacion equilibrada.
- Solo se ha entrenado en ingles; el uso en otros idiomas no esta validado.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- La evaluacion es cualitativa y manual, sin benchmarks reproducibles.
- La version merged y los GGUF pueden responder de forma algo distinta a la del LoRA sobre base 4 bits.
- Requiere un system prompt largo y especifico para funcionar como se entrenó.

## Enlaces

- Repositorio principal: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona
- Modelo merged 16 bits: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-merged
- Version GGUF: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/js-mill-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
