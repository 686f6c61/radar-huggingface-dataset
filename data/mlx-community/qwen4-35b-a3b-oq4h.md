# mlx-community/Qwen4-35B-A3B-oQ4h

## Resumen

Qwen4-35B-A3B-oQ4h es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El checkpoint lo publica la organizacion comunitaria mlx-community y esta pensado para ejecutarse en el runtime oMLX sobre hardware Apple Silicon. El modelo base combina 35B parametros totales con 3B activos por token, e incorpora un encoder de vision y una tabla de embeddings n-gram de 20B parametros.

La relevancia de esta ficha es doble: por un lado, documenta una variante de cuantizacion que reduce el checkpoint completo a 34,7 GB (4,956 bits por peso de media), lo que permite servir un MoE vision-lenguaje de 35B en equipos con memoria unificada de gama alta. Por otro, la model card es inusualmente transparente sobre las limitaciones del formato oQh y del tokenizer empaquetado, lo que resulta critico para evaluar su idoneidad en produccion.

El formato oQh almacena las capas lineales del decodificador como codigos uniformes rotados (Hadamard) que solo puede cargar el runtime oMLX v0.8.5 o superior; ni mlx-lm ni mlx-vlm estandar pueden leerlo. El modelo no incluye cabeza de prediccion multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con encoder de vision y embeddings n-gram |
| Parametros totales | 28.525.684.627 (pesos reales en safetensors); 55.965B logicos incluyendo embeddings n-gram |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 4-bit y 5-bit rotados grupo 128, affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16; media efectiva 4,956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh propietario de oMLX |

## Arquitectura y entrenamiento

El modelo base es un MoE vision-lenguaje con 35B parametros totales y 3B activos, al que se anade una tabla de embeddings n-gram de 20,48B parametros logicos (almacenada en affine 4-bit grupo 32). El checkpoint cuantizado incluye el modelo de lenguaje (35,038B logicos), el embedding n-gram (20,480B) y el encoder de vision (0,447B), y prescinde de la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica del checkpoint es la cuantizacion oQh: las lineales del decodificador se guardan como codigos uniformes rotados con Hadamard y se cuantizan contra la matriz de Gram de su entrada, reutilizando la calibracion de oQe (matriz de importancia de 1024 muestras x 512 tokens). La distribucion de bits concentra el 43,6% de los pesos logicos en 4-bit rotado y el 13,9% en 5-bit rotado, reservando 8-bit y BF16 para capas sensibles. El tokenizer empaquetado es una version plana (tokenizer.json y plantilla Jinja) que evita Trust Remote Code, con divergencias documentadas frente al tokenizer Python de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable y desactivable (etiquetas think).
- Entrada image-text-to-text: procesa imagenes junto con texto mediante el encoder de vision.
- Tool calling / function calling, con la restriccion de que los argumentos deben pasarse como objeto JSON, no como cadena.
- Razonamiento multi-paso y uso en agentes, segun el pipeline image-text-to-text y las pruebas de conversaciones con herramientas citadas en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion acelerada mediante embeddings n-gram (sin cabeza MTP en este checkpoint).

## Casos de uso

- Asistente conversacional con imagenes en estacion de trabajo Apple Silicon: el checkpoint de 34,7 GB cabe en equipos con memoria unificada de 48 GB o mas y permite conversaciones multi-turno con entrada visual sin GPU dedicada.
- Automatizacion de soporte tecnico con documentos escaneados: el encoder de vision y el contexto conversacional permiten extraer datos de capturas o PDFs renderizados y responder en el mismo hilo.
- Generacion de codigo en pipelines locales: HumanEval de 90,9 en la evaluacion del autor lo hace util para autocompletado y revision en entornos de desarrollo sobre macOS, con tool calling para invocar linters o tests.
- Prototipado de agentes con function calling: la plantilla Jinja admite herramientas; conviene pasar los argumentos como objeto parseado y sanear el texto no confiable antes de construir prompts.
- Evaluacion de razonamiento matematico: GSM8K de 95,6 en la evaluacion interna permite usarlo como tutor o verificador de problemas en entornos educativos.
- Investigacion sobre cuantizacion: sirve como referencia para comparar oQh frente a oQe y oQ en precision y velocidad (el autor reporta ~15% menos tok/s en 3 y 4 bits).
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

Evaluacion del autor en oMLX v0.8.5, decodificacion greedy, thinking off, misma muestra sembrada (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas):

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h (este modelo) | 72,0 | 94,0 | 95,6 | 90,9 |

Prueba de fidelidad frente a oQ8h sobre 1.214 preguntas: oQ4h coincide en el 89,6% de respuestas (oQ4 plano, 89,5%). Rendimiento de decodificacion con MTP off: oQ4h a 79,7 tok/s frente a 93,1 tok/s de oQ4 en una prueba de un solo prompt.

## Requisitos de hardware

- VRAM/memoria estimada: 34,7 GB de checkpoint; con overhead de runtime, se recomienda memoria unificada de 48 GB o superior en Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; el formato oQh solo lo carga oMLX v0.8.5+ sobre Apple Silicon (mlx-lm y mlx-vlm estandar no pueden).
- Cabe en consumer GPU: no en el sentido convencional; requiere equipos Apple con memoria unificada alta (M-series Pro/Max/Ultra).
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~79,7 tok/s en decodificacion (MTP off, prueba del autor); aproximadamente 15% mas lento que oQe/oQ a 3 y 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h | 35B (3B activos) + 20B n-gram | no disponible | 72,0 | 90,9 | Apache 2.0 | Solo oMLX |
| Qwen4-35B-A3B-oQ4e-mtp | 35B (3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | oMLX con tokenizer Qwen |
| Qwen4-35B-A3B-oQ8h | 35B (3B activos) | no disponible | 69,2 | 92,1 | Apache 2.0 | oMLX |
| Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | no disponible | 72,2 | 89,6 | Apache 2.0 | oMLX |

El propio autor recomienda oQ4e-mtp (35,2 GB) como mejor opcion al mismo tamano, salvo que se requiera especificamente el formato oQh.

## Limitaciones y advertencias

- El tokenizer empaquetado convierte texto con tokens especiales (por ejemplo, marcadores de turno de sistema o asistente) en tokens de control reales: cualquiera que pueda inyectar texto en el prompt puede falsificar turnos. Sanear el texto no confiable o usar la variante oQ4e-mtp.
- Los argumentos de tool calling deben ser un objeto JSON; pasar una cadena (formato OpenAI) provoca error en la plantilla.
- Mensajes que empiezan o terminan con espacios pueden tokenizarse de forma distinta en los bordes.
- El formato oQh solo es cargable por oMLX v0.8.5+; no hay portabilidad a otros runtimes.
- oQh no es mas preciso que oQe u oQ al mismo tamano y decodifica ~15% mas lento a 3 y 4 bits.
- Sin cabeza MTP en este checkpoint, se pierde la aceleracion de decodificacion especulativa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no disponibles; verificar cobertura antes de desplegar en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones del tokenizer y del runtime condicionan el despliegue seguro.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada por el autor: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Variante 8-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Variante 6-bit con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
