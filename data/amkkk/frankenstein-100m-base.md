# amkkk/Frankenstein-100M-Base

## Resumen

Frankenstein-100M-Base es un modelo de lenguaje base multimodal, no instruido, desarrollado por el usuario amkkk y publicado en Hugging Face. Combina un nucleo de lenguaje de 109,31 M de parametros con un puente Perceiver Resampler intercambiable en caliente de 3,27 M de parametros; sumando los codificadores sensoriales congelados, el total asciende a 323,83 M de parametros. Se entreno sobre 6,32 B de tokens de texto y se distribuye junto con dos corpus de preentrenamiento curados.

Su relevancia reside en que sustituye el escalado masivo de un transformer denso convencional por una combinacion de un decodificador en bucle de tipo 4 + 4x2 + 4, memoria condicional Engram fuera del bucle, injerto sensorial aleatorio entre codificadores, interpolacion esferica (SLERP) sobre la esfera de pesos de Muon y programacion en espacio de pesos (WSP) sin gradientes, que modifica un 0,48779 % de los pesos del nucleo de lenguaje. El autor declara resultados competitivos frente a modelos base de mayor presupuesto de entrenamiento (SmolLM2-135M con 2 T de tokens, OpenELM-270M con 1,8 T) en un arnes local de 35 tareas.

El repositorio incluye varias variantes de checkpoint: el modelo por defecto en la raiz (Unified Champ, con SLERP y WSP), una base sin editar para posentrenamiento o RLVR, una variante Cut 5 + WSP y seis checkpoints historicos de la columna vertebral cronologica para estudios de interpretabilidad mecanistica. La model card indica que parte de la prosa fue generada con un modelo propio del autor y auditada contra el fichero de puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) multimodal con decodificador 4 + 4x2 + 4, memoria condicional Engram fuera del bucle y puente Perceiver Resampler |
| Parametros totales | 109.305.100 en el nucleo de lenguaje (112,58 M segun la model card); 323,83 M incluyendo los codificadores sensoriales congelados |
| Parametros activos | No aplica (no es un modelo MoE en sentido estricto; el bucle reutiliza pesos) |
| Longitud de contexto | No disponible (las evaluaciones mencionan tareas de contexto largo de 4K y 8K, pero no se declara una ventana oficial) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en float32 sin perdida) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT + No Capture License (MITNC-1.1), etiquetada como "other" en el Hub |
| Formato de pesos | safetensors (float32); model.safetensors y bridge.safetensors, con subdirectorios checkpoints/ |

## Arquitectura y entrenamiento

La arquitectura se describe como un transformer en bucle: un decodificador con configuracion 4 + 4x2 + 4, es decir, un tramo inicial de 4 capas, un bloque central de 4 capas aplicado dos veces; un tramo final de 4 capas. A este se le anade una memoria condicional Engram situada fuera del bucle y un puente Perceiver Resampler que actua como interfaz para entradas sensoriales (imagen, audio y video, segun los datasets declarados: COCO_captions_train, ChartQA, FineVision, AudioCaps, librispeech_asr y MSR-VTT). El injerto de los codificadores sensoriales se realiza de forma aleatoria entre codificadores distintos ("random cross-encoder sensory grafting").

El entrenamiento cubre 6,32 B de tokens de texto combinando dos corpus del autor: un eje cronologico de 1 B de tokens (amkkk/Frankenstein-1B-Chronological-Spine, con etapas que van de "brackets" a "computing") y seis recortes de dominio filtrados de 5 B de tokens (amkkk/Frankenstein-5B-Domain-Cuts). No se mencionan fases de RLHF ni de DPO; el modelo se publica explicitamente como base no instruido. Las innovaciones tecnicas destacadas son la interpolacion esferica (SLERP) de pesos sobre la esfera de Muon, con un alpha de 0,40 en la fusion de Cut 5 y Cut 7, y la Weight-Space Programming (WSP), un metodo sin gradientes que edita directamente el espacio de pesos y que en el checkpoint por defecto modifica el 0,48779 % de los pesos del nucleo. La model card senala que un estudio interno (Study 5) documenta erosion por deriva de base cuando la WSP se aplica de forma agresiva, motivo por el que la variante Unified Base sin WSP se recomienda como punto de partida para posentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en modo base no instruido, sin seguimiento de instrucciones por defecto.
- Evaluado en tareas de conocimiento de tipo trivia, razonamiento, logica formal y aritmetica dentro de un arnes local de 28 tareas de texto.
- Capacidad de manejo de contexto largo en tareas evaluadas a 4K y 8K.
- Multimodalidad mediante codificadores sensoriales congelados y un Perceiver Resampler intercambiable: las tareas multimodales declaradas puntuan un indice Multimodal de 35,19 en el checkpoint por defecto.
- Seleccion de checkpoint segun uso: inferencia (Unified Champ), posentrenamiento con gradientes (Unified Base SLERP) y estudios de genesis de circuitos (los seis checkpoints de la columna vertebral).
- Sin datos declarados sobre tool calling, function calling, soporte de agentes o modo de razonamiento explicito (etiquetas think no mencionadas).

## Casos de uso

- Investigacion en interpretabilidad mecanistica: los seis checkpoints cronologicos de la columna vertebral permiten reproducir el surgimiento de circuitos desde la fase de warmup ("Brackets") hasta "Computing", una propiedad poco habitual en modelos abiertos de este tamano.
- Posentrenamiento SFT y RLVR: el checkpoint Unified Base (SLERP) ofrece pesos limpios sin ediciones WSP, que el autor recomienda expresamente como punto de partida para entrenamiento supervisado o con recompensa verificable.
- Experimentos de eficiencia de datos: con 6,32 B de tokens frente a los 600 B-2 T de sus pares, resulta un banco de pruebas asequible para estudiar curricula de entrenamiento y tecnicas de edicion de pesos como la WSP.
- Tareas de descripcion y Vision-Language: al incorporar FineVision, COCO captions, ChartQA y MSR-VTT en el corpus sensorial, el puente Perceiver Resampler puede emplearse en prototipos de captioning de imagenes y video y de interpretacion de graficos, siempre que se acepte el rendimiento de un modelo de 112 M de parametros.
- Experimentos de audio-texto: la inclusion de AudioCaps y LibriSpeech ASR en el cribado de datos habilita pruebas tempranas de descripcion de audio o transcripcion de habla con el mismo puente, aunque el autor no reporta metricas especificas por modalidad.
- Prototipado local en CPU: con 112,58 M de parametros y pesos en float32 de unos 0,45 GB para el nucleo (mas el puente), el modelo cabe con holgura en cualquier portatil para pruebas de inferencia y reproduccion de benchmarks sin necesidad de GPU.

## Benchmarks y rendimiento

Los resultados provienen del arnes local del autor (28 tareas de texto y 7 multimodales, precision centrada de DCLM y Elo de texto Bradley-Terry anclado en 1000). No son cifras de benchmarks publicos independientes como MMLU o HumanEval, que no se han publicado en la informacion disponible.

| Modelo (base puro, no instruido) | Parametros | Tokens | Intelligence (20) | Knowledge (8) | Multimodal (7) | Overall-35 | Text Elo |
|---|---:|---:|---:|---:|---:|---:|---:|
| SmolLM2-135M | 135M | 2.000 B | 20,56 | 23,97 | no disponible | 21,54 | 1208,0 |
| Frankenstein Cut 5 + WSP | 112,5 M | 6,00 B | 21,76 | 19,32 | 33,90 | 23,62 | 1186,7 |
| SmolLM-135M | 135M | 600 B | 14,04 | 24,80 | no disponible | 17,11 | 1186,1 |
| OpenELM-270M | 270M | 1.800 B | 15,07 | 22,68 | no disponible | 17,25 | 1185,5 |
| Frankenstein Unified Champ (SLERP + WSP, por defecto) | 112,5 M | 6,32 B | 21,44 | 19,37 | 35,19 | 23,72 | 1181,9 |
| Frankenstein Cut 7 Zero-Reg WSP | 112,5 M | 6,32 B | 21,02 | 19,60 | 34,85 | 23,46 | 1180,6 |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de vision disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el nucleo (109,3 M de parametros) en float32 ocupa aproximadamente 0,44 GB; el puente (3,27 M) unos 13 MB; la suma completa con codificadores sensoriales congelados ronda los 1,3-1,6 GB en float32 y menos de 1 GB en fp16/bf16. El repo pesa 3,8 GB porque incluye multiples checkpoints y figuras.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100 ni H100. El modelo cabe en tarjetas como RTX 3060, RTX 4090 o incluso en iGPU con memoria compartida.
- Cabe en GPU consumer: si, con amplio margen, y tambien en CPU o Apple Silicon.
- Opciones de despliegue: transformers con codigo personalizado (custom_code) y trust_remote_code activado, segun la model card. No se mencionan adaptaciones para vLLM, llama.cpp, Ollama ni TGI, y el formato de publicacion es safetensors en float32 sin version cuantizada.
- Latencia y throughput: no disponibles. No se proporcionan datos de velocidad para ningun hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Inteligencia (20) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Frankenstein-100M-Base | 112,5 M | no disponible | 21,44 | MITNC-1.1 | Hugging Face (repo propio) |
| SmolLM2-135M | 135 M | 8.192 tokens (estandar del modelo; no verificado en esta ficha) | 20,56 | Apache 2.0 (segun la informacion disponible, no confirmada) | Hugging Face, amplia adopcion |
| SmolLM-135M | 135 M | no disponible | 14,04 | Apache 2.0 (no confirmado) | Hugging Face |
| OpenELM-270M | 270 M | no disponible | 15,07 | Apple Sample Code License | Hugging Face |

La comparativa mas relevante es con SmolLM2-135M: Frankenstein le supera en el indice de inteligencia del arnes local (21,44 frente a 20,56) con 316 veces menos presupuesto de tokens, pero queda por detras en conocimiento (19,37 frente a 23,97) y Elo de texto (1181,9 frente a 1208,0). El resto de comparativas de contexto y licencias de los modelos de referencia no estan confirmadas en la informacion proporcionada y deben verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones ni tiene alineacion por RLHF o DPO; en uso directo produce texto autocompletado y requiere posentrenamiento para uso conversacional.
- Solo ingles: aunque el corpus sensorial incluye LibriSpeech, la model card declara el idioma como en; no hay soporte multilingue declarado.
- Riesgo de alucinacion: un modelo de 112,5 M de parametros con 6,32 B de tokens de entrenamiento tiene conocimiento factual limitado; la propia comparativa muestra un deficit de 4,6 puntos en el indice de conocimiento frente a SmolLM2-135M. No debe usarse para datos factuales sin verificacion.
- Rendimiento autoinformado: todas las cifras proceden del arnes local del autor y no de evaluaciones independientes ni de benchmarks estandar; la model card indica que la prosa de documentacion fue generada por un modelo del propio autor, lo que exige cautela en la confianza.
- Vision y audio experimentales: los resultados multimodales proceden del mismo arnes local y los codificadores sensoriales estan congelados; no hay metricas publicas por modalidad.
- Licencia MITNC-1.1: incluye clausula "No Capture" ademas de MIT. No hay texto completo en la informacion proporcionada, por lo que las restricciones exactas de uso comercial deben revisarse en el fichero LICENSE antes de desplegar el modelo en produccion.
- Codigo personalizado: requiere trust_remote_code, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de entornos sensibles.
- WSP en el checkpoint por defecto: el autor documenta erosion por deriva de base (Study 5) al aplicar WSP de forma agresiva; para posentrenamiento conviene usar la variante Unified Base sin WSP.
- Contexto: no se declara una ventana maxima oficial; no asumir 8K como valor garantizado aunque haya tareas de evaluacion a esas longitudes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkkk/Frankenstein-100M-Base
- Sitio del proyecto: https://frankensteinlm.co.uk
- Modelo citado como generador de la documentacion: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Dataset columna vertebral: https://huggingface.co/datasets/amkkk/Frankenstein-1B-Chronological-Spine
- Dataset de recortes de dominio: https://huggingface.co/datasets/amkkk/Frankenstein-5B-Domain-Cuts
- Fichero de puntuaciones y checkpoints referenciados en la model card: Frankenstein-100M-scores.json, checkpoints/Frankenstein-Unified-Base-SLERP/, checkpoints/Frankenstein-Cut5-WSP/ y checkpoints/spine/ (todos dentro del repositorio del modelo)
- Paper y demos adicionales: no disponibles en la informacion proporcionada
