# Apostate-Research/Witness-0.6B

## Resumen

Witness-0.6B es un modelo experimental de clasificacion de texto desarrollado por Apostate-Research, construido mediante ajuste fino del reranker Qwen3-Reranker-0.6B de Qwen. Su tarea consiste en predecir si un pasaje corto respalda o no una respuesta propuesta a una pregunta concreta; es decir, funciona como un filtro de evidencia para preguntas y respuestas extractivas.

El modelo mantiene congelado el backbone Qwen3 y anade una cabeza de clasificacion de secuencia nativa (`Qwen3ForSequenceClassification`) con 1.024 coeficientes aprendidos sobre 768 parrafos seleccionados de SQuAD 2.0. La salida es un margen de logits (logit de soporte menos logit de no soporte), no una probabilidad calibrada.

Es relevante ahora como caso de estudio sobre verificacion de evidencia local y sobre las limitaciones de los filtros de evidencia basados en clasificadores pequenos: el propio autor documenta que el modelo no alcanzo su criterio de recomendacion, con 39 falsas aprobaciones adicionales en preguntas modificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con cabeza de clasificacion de secuencia (`Qwen3ForSequenceClassification`) |
| Parametros totales | 595.778.560 (aprox. 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y probado con hasta 512 tokens incluyendo la plantilla; longitud maxima nativa no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; se puede cuantizar con herramientas externas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (el helper de Apostate Research es AGPL-3.0-or-later) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del reranker Qwen3-Reranker-0.6B, que se mantiene congelado durante el ajuste. Sobre su ultima representacion de token se ajusta un unico vector con dos filas opuestas para las dos clases (soporta / no soporta), lo que produce 1.024 coeficientes aprendidos. La puntuacion es el logit de soporte menos el logit de no soporte; un margen positivo predice soporte y un valor de cero rechaza.

Los datos de entrenamiento proceden de 768 parrafos seleccionados de SQuAD 2.0, con 128 parrafos adicionales para elegir hiperparametros y 218 parrafos de 28 articulos distintos como conjunto de prueba. En todos los casos la respuesta candidata aparece en el pasaje. Las etiquetas negativas adicionales son construidas por el autor, por lo que algunas pueden ser alternativas validas. No se indica el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el ajuste es supervisado y muy acotado en datos.

## Capacidades

- Clasificacion binaria de soporte de evidencia: dado un pasaje, una pregunta y una respuesta propuesta, predice si el pasaje respalda esa respuesta.
- Ranking forzado entre dos candidatos: en pruebas de eleccion forzada, el modelo situo la respuesta anotada por delante del otro span 211 veces.
- Inferencia local con Transformers y codigo remoto desactivado, usando la plantilla de tres campos suministrada.
- Idiomas: solo ingles.
- Longitud de entrada: hasta 512 tokens incluyendo la plantilla.
- Capacidades no soportadas: generacion de texto libre, razonamiento generativo, tool calling, function calling, agentes, vision, audio, matemáticas y modo de pensamiento. Es un clasificador, no un asistente conversacional.

## Casos de uso

- Estudio de errores en filtros de evidencia: el modelo permite inspeccionar sistematicamente falsos positivos y falsos negativos sobre pares pasaje-pregunta-respuesta, comparando el margen de logits entre ejemplos correctos e incorrectos.
- Investigacion academica sobre calibracion de clasificadores pequenos: su salida de logits (soporte menos no soporte) es util para analizar como se distribuye el margen en ejemplos positivos y negativos de SQuAD 2.0.
- Inspeccion de rankings de candidatos: en tareas de seleccion entre alternativas, puede ordenar dos spans candidatos para comprobar cual puntua mas alto.
- Construccion de datasets de verificacion de evidencia: usar el modelo para preetiquetar pares y revisar manualmente las discrepancias antes de incorporarlos a un dataset.
- Educacion sobre QA extractiva: con la demo del Space y el script local, sirve para ilustrar como un clasificador de 0,6B valora el respaldo de evidencia en tareas de lectura comprensiva.
- Prototipado de pipelines de verificacion en local: como clasificador ligero de 0,6B, puede ejecutarse en CPU o GPU de consumo pequena para explorar umbrales de aceptacion antes de pasar a un sistema de verificacion mas robusto.
- Controles negativos (withheld-passage): el propio estudio del autor lo usa como referencia para comprobar si el modelo depende realmente del pasaje o de sesgos superficiales.

## Benchmarks y rendimiento

Datos de la evaluacion del autor sobre 218 parrafos retenidos, comparando Qwen3-Reranker-0.6B con umbral ajustado frente a Witness-0.6B:

| Metrica (218 parrafos retenidos) | Qwen con umbral ajustado | Witness |
|---|---:|---:|
| Todas las tres decisiones correctas | 28 | 81 |
| Acepto respuesta soportada | 76 | 157 |
| Acepto respuesta para pregunta sin respuesta | 31 | 70 |
| Acepto respuesta distinta a la pregunta original | 48 | 28 |

Resultados adicionales del estudio:

| Prueba | Resultado Witness |
|---|---:|
| Eleccion forzada: respuesta anotada por delante del otro span (sobre 218 parrafos) | 211 |
| Eleccion forzada con pasaje sustituido por un marcador | 65 |
| Registros ficticios (8) con las cuatro decisiones correctas | 0 |
| Falsas aprobaciones adicionales en preguntas modificadas (umbral por defecto) | 39 |
| Falsas aprobaciones adicionales en preguntas modificadas (umbral 37) | 39 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,2 GB en safetensors (pesos en fp32/bf16, aproximadamente 0,6B parametros); en `bfloat16` el peso efectivo ronda 1,2 GB y en cuantizacion de 8 bits aproximadamente 0,6 GB. La VRAM total depende del framework y del batch; el autor ejecuto inferencia en CPU con `torch==2.16.0+cpu`.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para un modelo de 0,6B en precision completa; GPUs de consumo como RTX 3060, RTX 4060 o superiores son mas que suficientes. No es necesario A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers con la plantilla de tres campos y el helper `witness.py`; inferencia local con codigo remoto desactivado; el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con TGI y endpoints. No hay confirmacion de soporte GGUF/llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Witness-0.6B | 595,8M | 512 tokens de entrada efectivos | Clasificacion de soporte de evidencia (en) | Apache 2.0 (backbone) | Hugging Face, autor experimental |
| Qwen3-Reranker-0.6B | aprox. 0,6B | no disponible en la informacion | Reranking de pasajes | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-0.6B | aprox. 0,6B | no disponible en la informacion | Generacion de lenguaje | Apache 2.0 | Hugging Face (Qwen) |
| Clasificadores NLI/evidencia basados en BERT o DeBERTa | 100M-400M | 512 tokens | NLI / verificacion | variable | Hugging Face |

Witness-0.6B es un caso particular de fine-tuning con un unico vector de clasificacion, por lo que su coste computacional es similar al de cualquier clasificador de 0,6B. Su rendimiento en verificacion de evidencia no supera el criterio de recomendacion fijado por el propio autor.

## Limitaciones y advertencias

- Modelo experimental: el autor indica de forma explicita que no alcanzo su criterio para recomendar el modelo como filtro de evidencia.
- Falsos positivos en preguntas modificadas: registra 39 falsas aprobaciones adicionales cuando la pregunta cambia respecto a la original, tanto con umbral por defecto como con un umbral mas estricto de 37.
- Confunde menciones con evidencia: el propio autor senala que a menudo confunde una mencion con evidencia.
- Limitaciones linguisticas: solo entrenado y evaluado en ingles; no se garantiza comportamiento en otros idiomas.
- Limitacion de contexto: probado hasta 512 tokens incluyendo la plantilla; no se documenta comportamiento con entradas mas largas.
- Mala transferencia en registros ficticios: en 8 registros ficticios nunca acerto las cuatro decisiones de un registro, y el ranking con pasaje sustituido por un marcador cayo a 65 (frente a 211).
- Etiquetas negativas construidas: las etiquetas negativas adicionales son artificiales, por lo que algunas pueden ser alternativas validas y contaminar la evaluacion.
- Posible contaminacion de datos: los articulos publicos de SQuAD 2.0 podrian estar presentes en el pretraining del backbone, lo que no se ha medido.
- No mide veracidad: el modelo no puede establecer si una fuente es verdadera, ni fue evaluado en veracidad general ni en disposicion a discutir un tema.
- Sensibilidad a negacion y parafrasis: el autor advierte de que puede fallar ante negaciones y reformulaciones.
- Calibracion: el score es un margen de logits, no una probabilidad; su tamano no debe interpretarse como confianza.
- Licencia: pesos y tokenizer bajo Apache 2.0; el script auxiliar de Apostate Research es AGPL-3.0-or-later, con implicaciones distintas para distribucion de obras derivadas.
- Uso en produccion: no apto como filtro de evidencia sin verificacion humana de la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Witness-0.6B
- Space de demostracion: https://huggingface.co/spaces/Apostate-Research/Witness
- Repositorio de investigacion y codigo: https://github.com/amiriteorg/apostate/tree/main/research/witness
- Dataset de reconstruccion del clasificador: https://huggingface.co/datasets/Apostate-Research/Witness
- Protocolo y criterio de recomendacion: https://github.com/amiriteorg/apostate/blob/10c8a80452f1c90b1f9cc6077d06ea4db01db021/research/witness/PROTOCOL.md
- Aviso de modificaciones y creditos: https://huggingface.co/Apostate-Research/Witness-0.6B/blob/main/NOTICE
- Backbone Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
