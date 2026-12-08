# Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6-2GB es un modelo de resumen de reuniones en chino tradicional (zh-TW) disenado para ejecucion totalmente local en dispositivos moviles mediante LiteRT (antes TensorFlow Lite). Lo desarrolla el autor independiente Luigi y deriva del modelo base google/gemma-4-E4B-it, a traves de una cadena de destilacion y cuantizacion que pasa por Nvidia Nemotron 3.5 Bolt 4GB. Su proposito concreto es tomar transcripciones con marcas de tiempo y producir, en una sola pasada de hasta 32k tokens, entre 3 y 6 titulos tematicos y resumenes de reunion de hasta 2.000 caracteres por segmento.

La relevancia del modelo esta en su perfil de recursos: el grafo principal ocupa 1,65 GB y el pico de memoria medido en un Galaxy Note 10+ con contexto de 32k es de 1,98 GB, lo que lo situa en la franja de telefonos de gama media-alta sin necesidad de conexion a la nube. Para lograrlo aplica entrenamiento con cuantizacion consciente (QAT) en cinco etapas, pesos mixtos de 2 a 8 bits con rotacion de Hadamard (por debajo de 2,5 bpw), cache KV INT8 por token y por cabeza de atencion, y un vocabulario reducido a 31.735 tokens.

Es la variante ligera de Prime6-3.5GB, con el que comparte arquitectura de grafo segmentado, motor de inferencia, prompts y muestreador. El precio de la compresion es un aumento de la tasa de contradicciones por unidad (14,37 % frente a 7,64 % del hermano mayor) y una caida de la cobertura d3 (0,6145 frente a 0,698). No es un modelo de proposito general: esta especializado en resumen extractivo de reuniones en chino tradicional, con validacion bilingue zh/en para tareas de pregunta-respuesta sobre el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B Mobile, con grafo segmentado y atencion de ventana deslizante (SWA) de 512 tokens en buffer circular |
| Parametros totales | no disponible (modelo base de referencia: Gemma 4 E4B Mobile / Nemotron 3.5 Bolt E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (constante C = 32768, una sola pasada) |
| Tipos de cuantizacion | Pesos mixtos 2-8 bits con rotacion de Hadamard (<= 2,5 bpw), KV cache INT8 por token y por cabeza, vocabulario reducido a 31.735 tokens |
| Idiomas soportados | Chino tradicional (zh-TW) como objetivo principal; ingles (en) para validacion bilingue de QA |
| Licencia | OpenMDW-1.1, sujeta adicionalmente a los terminos de uso de Gemma por derivar de la arquitectura Gemma |
| Formato de pesos | LiteRT / TFLite (`.tflite`), no es un paquete `.litertlm`; requiere el motor personalizado Luigi/Prime6-mfa-engine |
| Tamano del repo | 3,5 GB (grafo principal `prime6_2gb_main.tflite`: 1,65 GB) |
| Version del checkpoint | D2_sub25_p5 (fase 5 de QAT) |
| Memoria pico en dispositivo | 1,98 GB en Galaxy Note 10+ con contexto de 32k |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y llega a esta version a traves de Nvidia Nemotron 3.5 Bolt 4GB (Nemotron-3.5-Bolt-E4B), un derivado de Gemma 4 E4B Mobile. La arquitectura es un transformer con grafo segmentado que expone cuatro firmas de prefill (`prefill_128`, `prefill_512`, `prefill_1024`) y una firma `decode`, disenado para procesar una transcripcion completa de 32k tokens en una unica pasada sin ventaneo por turnos. Incorpora atencion de ventana deslizante de 512 tokens implementada como buffer circular, lo que reduce el coste de memoria de la atencion en contextos largos.

El entrenamiento incluye cinco etapas de cuantizacion consciente (QAT) que culminan en el checkpoint D2_sub25_p5, con pesos mixtos de 2 a 8 bits y rotacion de Hadamard para mantener la fidelidad numerica por debajo de 2,5 bits por peso. El vocabulario se reduce a 31.735 tokens mediante un fichero `.ids` que mapea los IDs conservados, y el motor restaura los logits con una operacion scatter. La cache KV se almacena en INT8 por token y por cabeza. El modelo no ejecuta softcap de logits internamente: la aplicacion debe aplicar `30 · tanh(x / 30)` antes del muestreador. La fidelidad de la cuantizacion se verifico con divergencia KL frente a pesos BF16 de referencia: KL media 0,361 (mediana 0,015, Top-1 0,832) en un contexto de 18,6k tokens, y KL media 0,544 (mediana 0,058, Top-1 0,750) en 29,4k tokens.

## Capacidades

- Resumen de reuniones en una sola pasada de hasta 32k tokens a partir de transcripciones con marcas de tiempo.
- Generacion de 3 a 6 titulos tematicos por reunion (prueba Check A: 7/7).
- Produccion de resumenes por segmento con limite de 2.000 caracteres (cumplimiento 53/54 en el conjunto de desarrollo).
- Pregunta-respuesta sobre el contexto de la reunion (RAG) con capacidad de abstenerse cuando la respuesta no esta en la transcripcion (Check B-20: 14/14).
- Capacidad bilingue zh/en validada en tareas de QA, aunque el objetivo principal es chino tradicional.
- Generacion de actas estructuradas con segmentacion por temas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido ni capacidades de vision o audio.

## Casos de uso

- Actas de reunion en dispositivos moviles sin conexion: la aplicacion graba y transcribe localmente, y el modelo genera titulos y resumenes en el propio telefono con un pico de 1,98 GB, lo que permite usarlo en entornos sin red o con requisitos de privacidad estrictos.
- Resumen de reuniones legislativas o corporativas largas: con 32k tokens de contexto en una sola pasada, procesa transcripciones de mas de una hora sin necesidad de trocear y sin perder coherencia entre segmentos, como demuestran las pruebas sobre el corpus `ivod` de 18,6k tokens.
- Asistencia a la transcripcion en apps de notas: integrado en un pipeline de reconocimiento de voz, convierte el texto con marcas de tiempo en un acta estructurada con secciones y titulos, reduciendo la carga manual posterior.
- Busqueda y consulta sobre actas ya generadas: la capacidad de QA con abstenacion (14/14 en Check B-20) permite responder preguntas sobre una reunion concreta y rechazar las que no tienen respaldo en el texto, lo que es util en asistentes corporativos.
- Despliegue en flotas de dispositivos de gama media: al requerir menos de 2 GB de RAM en 32k, es viable en telefonos con 6-8 GB de memoria y en placas embebidas con LiteRT, sin GPU dedicada.
- Prototipado de resumen multilingue zh/en: la validacion bilingue permite usarlo en equipos con documentacion en chino tradicional e ingles, generando resumenes en el idioma de la transcripcion.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como referencia reproducible de QAT a 2,5 bpw con metricas de fidelidad KL publicadas, util para investigadores que estudien compresion de modelos en el borde.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de desarrollo de 54 segmentos, evaluados con Gemini Hydrogen como juez (67 lotes, 3.268 unidades, 0 errores):

| Metrica | Prime6-2GB | Prime6-3.5GB | Prime4 |
|---|---|---|---|
| Cobertura d3 (media de `msdev` / `q12` / `ali20`) | 0,6145 (0,5990 / 0,5417 / 0,7027) | 0,698 | 0,694 |
| Cumplimiento de longitud `crit2` (<= 2.000 caracteres) | 53/54 | no disponible | no disponible |
| Finalizacion completa `crit7` | 54/54 | no disponible | no disponible |
| Titulos generados (Check A) | 7/7 | no disponible | no disponible |
| QA con abstenacion (Check B-20) | 14/14 | no disponible | no disponible |
| Check B-11 | 5/7 | no disponible | no disponible |
| Contradicciones por cada 1.000 caracteres | 4,44 (5,38 / 4,26 / 3,67) | 2,23 | 2,90 |
| Tasa de contradiccion por unidad | 14,37 % | 7,64 % | 9,04 % |
| Afirmaciones sin respaldo | 0,56 % (0,78 / 0,61 / 0,31) | 0,14 % | 0,12 % |

Rendimiento medido en Galaxy Note 10+ (Snapdragon 855, 4 hilos):

| Metrica | 4k contexto | 32k contexto |
|---|---|---|
| Prefill | 36,4-36,6 tok/s | 21,4 tok/s |
| Decode | 5,3-5,4 tok/s | 2,07 tok/s |
| Memoria pico (`VmHWM`) | no disponible | 1,98 GB |
| Memoria en host CPU (RSS) | no disponible | 2,25 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,98 GB de pico en dispositivo movil con contexto de 32k; 2,25 GB de RSS en CPU de escritorio.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para CPU movil y CPU de escritorio. En servidor puede ejecutarse en CPU; no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, aunque el motor objetivo es LiteRT sobre CPU; no se documenta aceleracion por GPU en esta ficha.
- Dispositivos validados: Galaxy Note 10+ (Snapdragon 855) como referencia con 32k; Prime4 se valido en Reno7.
- Opciones de despliegue: exclusivamente el motor personalizado Luigi/Prime6-mfa-engine sobre LiteRT. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y no es un paquete `.litertlm` estandar.
- Latencia y throughput: 21,4 tok/s de prefill y 2,07 tok/s de decode en 32k sobre Note 10+; 36,4-36,6 tok/s de prefill y 5,3-5,4 tok/s de decode en 4k.
- Almacenamiento: 3,5 GB de repositorio, con grafo principal de 1,65 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria pico (movil) | Contradicciones por unidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prime6-2GB | no disponible | 32k | 1,98 GB | 14,37 % | OpenMDW-1.1 + terminos Gemma | Hugging Face, 45 descargas |
| Prime6-3.5GB | no disponible | 32k | 3,32-3,33 GB | 7,64 % | OpenMDW-1.1 + terminos Gemma | Hugging Face |
| Prime4 | no disponible | 4k (ventaneo) | 2,65 GB (Reno7) | 9,04 % | no disponible | Hugging Face |
| Gemma 4 E4B Mobile (base) | no disponible | no disponible | no disponible | no disponible | terminos Gemma | Hugging Face |

La comparativa se limita a la propia familia Prime porque no se dispone de datos de modelos alternativos de resumen de reuniones en chino tradicional con despliegue LiteRT en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de contradicciones por unidad (14,37 %) es aproximadamente el doble que la de Prime6-3.5GB (7,64 %); el autor recomienda el modelo mayor si el dispositivo dispone de 3,5 GB o mas de RAM libre.
- Las afirmaciones sin respaldo suben al 0,56 %, frente al 0,14 % de Prime6-3.5GB y el 0,12 % de Prime4.
- La cobertura d3 cae a 0,6145 frente a 0,698 del modelo mayor, lo que implica resumenes menos completos.
- El modelo esta especializado en chino tradicional; el soporte de ingles se limita a la validacion bilingue de QA y no se garantiza calidad equivalente en resumen.
- No es un modelo de proposito general: no se documentan capacidades de codigo, matematicas, vision ni tool calling.
- Requiere un motor de inferencia propietario (Prime6-mfa-engine) y una integracion especifica en la aplicacion, incluida la aplicacion manual del softcap de logits; no funciona con runtimes estandar.
- La licencia OpenMDW-1.1 se hereda del modelo base y ademas esta sujeta a los terminos de uso de Gemma, lo que impone restricciones adicionales para uso comercial que deben revisarse antes de produccion.
- El modelo se publico en diciembre de 2026 y cuenta con 45 descargas, por lo que la validacion externa es practicamente inexistente.
- No se han publicado resultados en benchmarks estandar, lo que dificulta la comparacion con alternativas fuera de la familia Prime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Modelo hermano Prime6-3.5GB: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Modelo anterior Prime4: https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Repositorio GitHub del proyecto: https://github.com/vieenrose/meeting-summarizer
- Documento de integracion: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Grafico de evaluacion (radar): https://github.com/vieenrose/meeting-summarizer/blob/main/docs/img/radar2.svg
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
