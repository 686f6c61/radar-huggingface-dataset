# hocky/kairos-qwen3.5-9b-text-lora

## Resumen

Kairos es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario hocky. No es un modelo de proposito general, sino un clasificador especializado: recibe cuatro fragmentos de transcripcion de un mismo directo (live stream) y devuelve la letra del momento en el que el chat del directo se rio con mas intensidad. La tarea es de eleccion multiple entre cuatro opciones, de modo que una respuesta aleatoria acertaria el 25 % de las veces.

El adaptador se desarrollo para la competicion de post-entrenamiento White Circle Halo y se entreno con la herramienta Halo, congelando el modelo base y ajustando unicamente un adaptador de bajo rango. El corpus de entrenamiento procede de transcripciones generadas con ElevenLabs Scribe que conservan risas, pausas, cambios de hablante y lineas con volumen alto, lo que permite al modelo inferir la reaccion del publico a partir de senales paralinguisticas del texto.

Su relevancia es acotada pero ilustrativa: demuestra como un ajuste fino ligero sobre un modelo de 9B puede mejorar marginalmente una tarea de comprension de humor y contexto conversacional en directos, con un incremento de exactitud de 0,416 a 0,435 en el conjunto de evaluacion. Los idiomas declarados son ingles, indonesio y malayo, y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con atencion de regla delta con compuerta (gated-delta-rule) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en), indonesio (id), malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 con alpha 64, aplicado a todas las proyecciones de atencion y MLP |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer de 9.000 millones de parametros cuya arquitectura incluye atencion con regla delta con compuerta; segun la model card, el paso backward de esta capa no funciona en GPUs Hopper, por lo que el entrenamiento se ejecuto en una B200 en Modal con la imagen Blackwell de Halo. El ajuste es de tipo SFT con LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP, tasa de aprendizaje 1e-4 con decaimiento coseno, 2 epocas, batch efectivo de 16 (4 por dispositivo x 4 de acumulacion), perdida calculada solo sobre las completaciones, semilla 0 y el modelo base congelado.

El conjunto de datos consta de 1.172 conjuntos de entrenamiento extraidos de 38 directos con licencia CC BY de 14 canales, transcritos con ElevenLabs Scribe y publicados como dataset hocky/kairos-laugh. Cada ejemplo presenta cuatro momentos de un mismo directo y la etiqueta corresponde al momento en que el chat se rio mas. La receta completa esta en el fichero `kairos/configs/sft-qwen3.5-9b-text-lora.yaml` del fork publico de Halo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de momentos de humor en transcripciones de directos: elige entre cuatro opciones la que provoco mas risas en el chat.
- Comprension de senales paralinguisticas textuales: risas, pausas, cambios de hablante y lineas marcadas como loud.
- Razonamiento sobre contexto conversacional multi-turno dentro de una misma transcripcion.
- Capacidades heredadas del modelo base Qwen3.5-9B (generacion de texto, codigo, matematicas, tool calling), aunque el adaptador no las ha sido entrenado especificamente y su rendimiento en ellas no se ha evaluado.
- Soporte multilingue limitado a ingles, indonesio y malayo.
- No dispone de vision, audio ni modo de razonamiento explicito documentado.

## Casos de uso

- Moderacion y curaduria de clips virales: dado un directo transcrito, el modelo identifica el momento con mayor reaccion del chat para generar clips destacados automaticamente.
- Analisis de engagement en plataformas de streaming: permite medir que segmentos generan mas interaccion emocional y ajustar la programacion de contenido.
- Investigacion sobre humor y dinamica de audiencias: sirve como baseline para estudiar que elementos linguisticos correlacionan con la risa colectiva en chats.
- Herramientas de resumen post-directo: combinado con el modelo base, puede priorizar los momentos mas comentados en un resumen automatico.
- Deteccion de contenido problematico contextualizado: al identificar picos de reaccion, ayuda a revisar manualmente segmentos que podrian requerir moderacion.
- Prototipado rapido de clasificadores de texto con LoRA: el adaptador y su receta sirven como plantilla para tareas de eleccion multiple sobre transcripciones largas.
- Evaluacion comparativa de modelos base: el pipeline `kairos/run_eval.sh` permite medir como distintos modelos base manejan la misma tarea de seleccion.

## Benchmarks y rendimiento

Evaluacion sobre 161 elementos reservados (46 directos, 18 canales nunca vistos en entrenamiento, letras de respuesta balanceadas), decodificacion greedy:

| Modelo | Exactitud (intervalo de confianza del 95 %) | Eligio el senuelo mas concurrido |
|---|---|---|
| Qwen/Qwen3.5-9B | 0,416 (0,343-0,493) | 0,199 |
| + este adaptador | 0,435 (0,361-0,512) | 0,168 |

La model card senala que un modelo base mas fuerte obtiene poco beneficio de 14 canales de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador LoRA, requiere cargar el modelo base Qwen3.5-9B. En cuantizacion de 4 bits, un modelo de 9B suele ocupar en torno a 6-8 GB, pero este dato no se confirma en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia no se documentan GPU concretas.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 12-16 GB o mas segun cuantizacion, aunque no se confirma.
- Opciones de despliegue: la model card proporciona el script `kairos/run_eval.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en la tarea Kairos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | No disponible | 0,416 | Apache 2.0 | Hugging Face |
| Kairos LoRA (este) | 9B + LoRA r=32 | No disponible | 0,435 | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de humor | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Mejora marginal: la exactitud sube solo 0,019 puntos respecto al modelo base, dentro del solapamiento de los intervalos de confianza; la mejora no es concluyente.
- Entrenado con solo 14 canales y 38 directos, lo que limita la generalizacion a otros estilos, idiomas o plataformas de streaming.
- Idiomas restringidos a ingles, indonesio y malayo; no se ha evaluado en castellano.
- Depende de la calidad de la transcripcion de ElevenLabs Scribe; errores de transcripcion o perdida de marcas de risa y pausas degradan el rendimiento.
- Riesgo de alucinacion y de sesgo hacia patrones de los canales de entrenamiento, incluido el sesgo hacia el senuelo mas concurrido (0,168 de las veces).
- El adaptador hereda la licencia Apache 2.0 del modelo base, pero el uso comercial de Qwen3.5-9B debe verificarse en la licencia del modelo base.
- No es un modelo de proposito general: usarlo fuera de la tarea de seleccion multiple puede dar resultados pobres.
- El entrenamiento requiere GPUs Blackwell por limitaciones del backward de la capa de atencion del modelo base, lo que complica la reproducibilidad en hardware Hopper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-qwen3.5-9b-text-lora
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (fork de Halo): https://github.com/hockyy/halo/tree/work/kairos
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
