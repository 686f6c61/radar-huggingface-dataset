# hocky/kairos-qwen3.5-9b-vl-lora

## Resumen

Kairos es un adaptador LoRA de tipo SFT publicado por el usuario hocky (equipo liderado por @hockyy) sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo generalista, sino un adaptador especializado en una tarea muy concreta: dado un conjunto de cuatro momentos de un directo (live stream) anteriores, representados tanto por transcripciones como por imagenes (contact sheets de seis fotogramas), el adaptador debe identificar en cual de los cuatro momentos se rio mas el chat del directo. La tarea es de clasificacion multiple con cuatro opciones, por lo que el azar rinde un 25%.

El adaptador se entreno con Halo, un framework de post-entrenamiento, mediante supervised fine-tuning de un LoRA pequeno sobre el modelo base congelado. El modelo base Qwen3.5-9B es un transformer multimodal de aproximadamente 9.000 millones de parametros, aunque la informacion disponible no detalla su arquitectura interna ni su ventana de contexto. El adaptador pesa 0,4 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy especifico (analisis de humor y reacciones del publico en directos); por otro, y mas importante para evaluadores, reporta un resultado negativo honesto. Segun la propia model card, el adaptador no mejora al modelo base en esta tarea (0,404 frente a 0,416 de accuracy), lo que lo convierte en un ejemplo util de como se publican y comunican resultados que no funcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer multimodal Qwen3.5-9B; arquitectura interna del base no disponible |
| Parametros totales | Adaptador LoRA: no disponible (rango 32, alpha 64); base: ~9B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en), indonesio (id), malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | 32 / 64 |
| Modulos adaptados | Todas las proyecciones de atencion y MLP |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen3.5-9B, que permanece congelado. El entrenamiento se realizo con Halo SFT, con perdida solo sobre las completaciones (completions-only loss), learning rate de 1e-4 con decaimiento coseno, 2 epocas, batch efectivo de 8 (1 por dispositivo x 8 de acumulacion) y semilla 0. Se ejecuto en una GPU B200 en Modal con la imagen Blackwell de Halo, ya que segun la model card el backward de la regla gated-delta de Qwen3.5 no funciona en Hopper.

Los datos de entrenamiento consisten en 1.172 conjuntos de entrenamiento extraidos de 38 directos con licencia CC BY de 14 canales. Las transcripciones provienen de ElevenLabs Scribe y conservan risas, pausas, hablantes y lineas con volumen alto; cada imagen es una hoja de contactos de seis fotogramas del momento, con el chat en pantalla eliminado. El dataset se publica como hocky/kairos-laugh. La receta de entrenamiento esta disponible en el fork publico de Halo (kairos/configs/sft-qwen3.5-9b-vl-lora.yaml).

## Capacidades

- Clasificacion de momentos de un directo: dada una tarea con cuatro opciones (transcripcion + hoja de contactos por momento), devuelve la letra del momento en el que el chat se rio mas.
- Procesamiento multimodal conjunto de texto (transcripciones con marcas de risa, pausas y hablantes) e imagen (contact sheets de seis fotogramas).
- Razonamiento sobre humor y reacciones del publico en contenido de directos.
- Capacidad multilingue limitada a ingles, indonesio y malayo.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se documentan capacidades de codigo, matematicas o audio mas alla de las transcripciones de entrada.

## Casos de uso

- Analisis de engagement en directos: el adaptador puede usarse para identificar automaticamente los momentos de mayor reaccion del chat en grabaciones, ayudando a creadores a localizar clips virales potenciales.
- Curacion de highlights para plataformas de streaming: integrado en un pipeline que segmenta un directo en momentos candidatos y selecciona los mas probables de generar risa, reduciendo el trabajo manual de edicion.
- Investigacion sobre humor y reacciones colectivas: como herramienta de anotacion asistida en estudios de interaccion social en directos, con la salvedad de su rendimiento cercano al azar.
- Clasificacion de contenido para moderacion o recomendacion: util como componente de un sistema que puntua momentos por su carga emocional positiva, siempre combinado con otros modelos.
- Evaluacion de frameworks de post-entrenamiento: sirve como caso de referencia para comparar recetas SFT y configuraciones LoRA en tareas multimodales de clasificacion.
- Prototipado de asistentes para creadores: un asistente que, dado un directo, proponga los momentos mas divertidos para republicar en redes, usando el adaptador como clasificador de candidatos.
- Docencia y divulgacion: ejemplo realista de resultado negativo en fine-tuning, util para formar a desarrolladores en la interpretacion de metricas y en la publicacion honesta de resultados.

## Benchmarks y rendimiento

Evaluacion sobre 161 elementos retenidos (46 directos, 18 canales nunca vistos en entrenamiento, letras de respuesta balanceadas), decodificacion greedy:

| Modelo | Accuracy (intervalo 95%) | Eligio el senuelo mas concurrido |
|---|---|---|
| Qwen/Qwen3.5-9B | 0,416 (0,343-0,493) | 0,205 |
| + este adaptador | 0,404 (0,331-0,481) | 0,236 |

Segun la model card, la receta no mejoro a Qwen3.5-9B con imagenes y se reporta como resultado negativo. El azar se situa en el 25%.

## Requisitos de hardware

- El adaptador en si ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3.5-9B completo para la inferencia.
- VRAM estimada para el base en precision completa (fp16/bf16): aproximadamente 18-20 GB, sin contar el adaptador ni el procesamiento de imagenes.
- VRAM estimada con cuantizacion de 8 bits: en torno a 10-12 GB; con 4 bits, en torno a 6-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en una B200; para inferencia se puede usar A100, H100 o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPUs consumer como RTX 4090 (24 GB) en fp16/bf16, y en RTX 3090 o similares con cuantizacion.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria transformers/peft; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA especializados en analisis de humor en directos). Como referencia interna, la unica comparacion disponible es frente al propio modelo base Qwen/Qwen3.5-9B, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no supera al modelo base en la tarea objetivo (0,404 frente a 0,416 de accuracy), por lo que no se recomienda su uso en produccion para esta tarea.
- Rendimiento cercano al azar: con un 25% de azar, la accuracy de ambos modelos ronda el 40%, lo que indica una capacidad limitada para la tarea.
- Sesgo hacia el senuelo concurrido: el adaptador elige el senuelo mas concurrido en el 23,6% de los casos, ligeramente mas que el base (20,5%).
- Idiomas limitados a ingles, indonesio y malayo; el castellano no esta soportado de forma documentada.
- Riesgo de alucinacion y de respuestas no validas en un formato de clasificacion de cuatro opciones.
- Dependencia del modelo base: hereda sus sesgos y limitaciones, y requiere cargarlo completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador sigue la licencia del modelo base; conviene verificar los terminos de Qwen3.5-9B.
- Datos de entrenamiento de dominio muy acotado (38 directos de 14 canales), lo que limita la generalizacion a otras plataformas o formatos.
- No se documentan benchmarks estandar (MMLU, HumanEval, GSM8K) ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-qwen3.5-9b-vl-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (fork de Halo): https://github.com/hockyy/halo/tree/work/kairos
- Framework Halo: https://github.com/whitecircle/halo
