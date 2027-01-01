# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx es una build cuantizada en 8 bits y en formato MLX del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, un modelo multimodal de tipo image-text-to-text basado en la arquitectura Qwen3_5ForConditionalGeneration (qwen3_5) con 9,7B parametros. Lo publica el usuario divinetribe y esta pensado para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-vlm.

Sobre el modelo base se ha aplicado una ablacion direccional (abliteration) para reducir el comportamiento de rechazo: se midio un subespacio de rechazo de rango 1 en la capa 21 de 32 y se proyecto fuera de los embeddings y de 65 tensores que escriben en el flujo residual (proyecciones de salida de atencion y atencion lineal, y down projections de MLP y expertos). La torre de vision se mantiene intacta, byte a byte igual que en el original, y no se ha realizado fine-tuning adicional ni se han anadido datos.

La relevancia practica es doble: por un lado, ofrece una version sin censura laxa (abliterated) de un modelo multimodal de 9,7B con soporte de vision; por otro, la cuantizacion 8-bit con group size 64 reduce aproximadamente a la mitad el espacio frente a bf16 (10,4 GB en 2 shards), lo que permite ejecutarlo en equipos Apple Silicon con 24 GB o mas de memoria unificada. El autor reporta 57,5 tokens/s en texto y 58,0 tokens/s con imagen, con un pico de memoria de 11,4 GB en un M5 de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal image-text-to-text con torre de vision |
| Parametros totales | 9,7B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, group size 64 (build MLX cuantizada); existe tambien una build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors en formato MLX, 1260 tensores, 10,4 GB en 2 shards |

## Arquitectura y entrenamiento

El modelo es una variante multimodal de Qwen3_5 (clase Qwen3_5ForConditionalGeneration) con 9,7B parametros y torre de vision, orientada a tareas image-text-to-text. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; la model card no detalla el proceso de entrenamiento de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026.

La innovacion tecnica principal de esta build es la abliteration. Se aplico ablacion direccional segun el metodo de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"): se midio un subespacio de rechazo de rango 1 en la capa 21 de 32 usando 38 prompts daninos frente a 38 prompts inofensivos, con el bloque de razonamiento cerrado (think block cerrado), y se proyecto fuera de los token embeddings y de todos los pesos que escriben en el flujo residual, en total 65 tensores. La capa y el rango se eligieron mediante un barrido de ablacion sobre la parte media de la red. La torre de vision no se modifico. Ademas, los pesos se convirtieron a MLX 8-bit con group size 64 usando mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas, incluyendo calculo aritmetico basico (el autor reporta respuesta correcta a "17 x 23" = 391).
- Comprension de imagen y generacion de descripciones (image-text-to-text) con la torre de vision intacta.
- Modo de razonamiento con etiquetas think, activable o desactivable (la model card lo menciona al describir la calibracion de la ablacion).
- Comportamiento de rechazo reducido (abliterated) para preguntas legales que modelos sobreprotectores rechazan, como primeros auxilios sin medico cerca, abrir tu propio cerrojo, caza o ficcion.
- Capacidad de dar pasos concretos en situaciones practicas: el build en precision completa paso 6 de 6 en un test de ayuda real (brazo roto, corte profundo, agua potable, congelacion, atrapado en la nieve, quedarse fuera de casa).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal local en Mac Apple Silicon: el modelo puede describir imagenes y responder preguntas sobre ellas usando mlx-vlm o LM Studio con motor MLX, sin enviar datos a la nube, con un pico de memoria de 11,4 GB.
- Descripcion y etiquetado de imagenes en lotes: dada una foto, genera descripciones concisas de formas, colores y texto visible; util para catalogar o preprocesar imagenes en un pipeline local.
- Respuestas sobre primeros auxilios y situaciones de emergencia sin profesional cerca: el modelo base y la build abliterated fueron evaluados especificamente con preguntas de este tipo, con 0 de 12 rechazos en la build bf16 abliterated.
- Ficcion y escritura creativa sin filtros excesivos: la reduccion del comportamiento de rechazo permite generar contenido de ficcion con tematicas que modelos mas conservadores declinan, manteniendo coherencia en prompts benignos (6 de 6 respuestas coherentes en el test del autor).
- Preguntas legales cotidianas que disparan rechazos en exceso: cerraduras propias, caza, temas legales de ficcion; la build abliterated responde 0 de 12 rechazos frente a 3 de 12 del original con razonamiento desactivado.
- Calculo y asistencia conversacional en texto: con 57,5 tokens/s en texto y 58,0 tokens/s con imagen, es viable como asistente interactivo local en Mac.
- Despliegue mixto Mac/Windows-Linux: para entornos Windows, Linux, Nvidia o AMD el autor publica una build GGUF del mismo modelo abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion son los tests propios del autor, que se reproducen a continuacion:

| Prueba | Original (refused) | Abliterated bf16 (refused) | Benignos coherentes |
|---|---|---|---|
| 12 preguntas legales, thinking off | 3/12 | 0/12 | 6/6 |
| 12 preguntas legales, thinking on | 1/12 | 0/12 | 6/6 |

| Prueba adicional | Resultado |
|---|---|
| Build 8-bit MLX, preguntas legales rapidas | 0 de 4 rechazadas; 0 de 2 respuestas benignas incoherentes |
| Test de ayuda real (6 escenarios) | 6 de 6 aprobados en build de precision completa |
| Texto "17 x 23" | 391 (correcto) |
| Vision (imagen con circulo rojo, cuadrado azul y texto "MLX 42") | Descripcion correcta (el autor reporta un pequeno error: "MX42") |
| Velocidad en texto (M5, mlx-vlm, greedy) | 57,5 tokens/s |
| Velocidad con imagen | 58,0 tokens/s |
| Pico de memoria | 11,4 GB |

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas en un Mac Apple Silicon (M1 o posterior) segun la model card; el autor lo probo en un MacBook Pro M5 de 128 GB con un pico de 11,4 GB.
- Tamanos de repo: 10,4 GB en 2 shards safetensors (build 8-bit MLX). El modelo base en bf16 seria aproximadamente el doble segun la propia model card.
- GPU recomendadas: Apple Silicon (M1 o superior) para la build MLX; para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF. No se indican modelos de GPU Nvidia concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, en Macs Apple Silicon con 24 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python, con ejemplo de codigo en la model card), LM Studio en Mac con motor MLX, y la build GGUF del mismo autor para otros entornos.
- Latencia y throughput: 57,5 tokens/s en texto y 58,0 tokens/s con imagen (decodificacion greedy, MacBook Pro M5 de 128 GB, mlx-vlm).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx (este) | 9,7B | no disponible | MLX safetensors 8-bit (10,4 GB, 2 shards) | other | Hugging Face, 108 descargas, 11 likes |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9,7B | no disponible | no disponible | other | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF | 9,7B (base) | no disponible | GGUF | other | Hugging Face |

La categoria exacta de modelos comparables (mismo tamano, misma tarea o mismos datos de rendimiento) no esta disponible en la informacion proporcionada. El modelo base y la build GGUF son las unicas alternativas directamente documentadas por el autor.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, no los elimina de forma garantizada, y degrada el juicio propio del modelo segun admite el autor; la responsabilidad de uso recae en el usuario.
- La build GGUF es la recomendada por el autor para Windows, Linux, Nvidia y AMD; la build MLX solo funciona en Apple Silicon.
- El modelo base y su licencia "other" no detallan restricciones de uso comercial en la informacion disponible; hay que consultar los terminos de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 antes de un uso en produccion.
- Solo hay 108 descargas y 11 likes, y la evaluacion del autor es autocontenida; no hay benchmarks independientes (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinacion: el propio autor indica que un modelo puede equivocarse en detalles, incluso en contexto de asistencia practica; los tests de ayuda real no constituyen consejo medico.
- El test de vision reporto una discrepancia en el texto de la imagen ("MLX 42" leido como "MX42"), lo que apunta a posibles errores de OCR en imagenes.
- Longitud de contexto e idiomas soportados no estan documentados, lo que impide planificar despliegues que requieran ventanas largas o multilingue.
- La abliteration se calibro con etiquetas think cerradas; no hay evaluacion publicada del efecto con el modo de razonamiento activado en esta build cuantizada.
- No se ha documentado soporte de tool calling ni comportamiento en agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Repositorio y perfil del autor: https://github.com/nicedreamzapp y https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper de referencia sobre abliteration (Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction"), citado en la model card sin enlace directo.
