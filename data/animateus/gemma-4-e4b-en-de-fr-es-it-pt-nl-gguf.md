# Animateus/gemma-4-E4B-en-de-fr-es-it-pt-nl-GGUF

## Resumen

`Animateus/gemma-4-E4B-en-de-fr-es-it-pt-nl-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus (responsable también de `Animateus/gemma-4-E4B-GGUF`). No es una release oficial de Google: se trata de una conversión a llama.cpp con el vocabulario recortado a los tokens que usan el inglés americano, alemán, francés, español, italiano, portugués y neerlandés. El objetivo declarado es servir de motor de sugerencias de texto en dispositivo para el producto TypeSeer.

El modelo base cuenta con 5.613.920.810 parámetros reales según los safetensors, y el vocabulario original de `google/gemma-4-E4B` es de 262.144 tokens. El recorte conserva 119.104 tokens, lo que reduce el fichero de 6,22 GB a 4,65 GB en Q6_K. El resultado es un modelo de continuación de texto (no instruction-tuned) pensado para autocompletado de baja latencia, no para conversación con formato de chat.

La relevancia de esta ficha es doble: por un lado ilustra una técnica poco habitual de compresión de vocabulario aplicada a un modelo multimodal de Google; por otro, documenta con mediciones propias el coste en calidad que ese recorte introduce en idiomas no cubiertos, como el polaco. Es un caso práctico de especialización de un modelo generalista para un dominio de idiomas concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E4B`), convertido a GGUF para llama.cpp; sin encoders de audio ni visión |
| Parametros totales | 5.613.920.810 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (único fichero publicado) |
| Idiomas soportados | Inglés americano, alemán, francés, español, italiano, portugués y neerlandés (vocabulario recortado a estos idiomas); otros idiomas funcionan degradados |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (fichero `gemma-4-E4B-en-de-fr-es-it-pt-nl.Q6_K.gguf`, 4,65 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-4-E4B`, por lo que hereda la arquitectura del modelo original de Google (transformer, con embeddings por capa `per_layer_token_embd` y `token_embd`). El autor no detalla en la model card el número de capas, la dimensión oculta ni el contexto nativo; tampoco se documentan los datos de entrenamiento ni si hubo RLHF o DPO, porque se trata de un checkpoint base y no de una variante instruct.

La innovación técnica de esta publicación es el recorte de vocabulario. Se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizer y sus merges; los ids de token se renumeran y los ids de tokens especiales se remapean. El flujo de conversión fue: `convert_hf_to_gguf.py` (build b11115) a bf16, recorte con scripts propios de TypeSeer y cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. Las capas y los pesos no se tocan.

## Capacidades

- Generación y continuación de texto sin formato de chat: es un checkpoint base, se le pasa texto en crudo y continúa.
- Autocompletado y sugerencias de texto en dispositivo: caso de uso principal declarado (TypeSeer).
- Cobertura multilingüe de siete idiomas con vocabulario nativo: inglés americano, alemán, francés, español, italiano, portugués y neerlandés.
- Texto en otros idiomas: sigue funcionando mediante tokens más cortos o bytes, pero con calidad notablemente inferior.
- No incluye tool calling ni function calling documentados.
- No incluye modo thinking ni etiquetas think documentadas.
- No incluye visión ni audio: los encoders correspondientes del modelo base no se incluyen en el GGUF.
- No es un modelo de agentes ni de razonamiento multi-paso por diseño; su orientación es la predicción de siguiente token en contextos cortos y medios.

## Casos de uso

- Sugerencias de texto en editores y teclados móviles: es el propósito original del autor (TypeSeer). El modelo predice continuaciones a partir de texto en crudo y su tamaño de 4,65 GB en Q6_K permite ejecución local con consumo de memoria contenido.
- Autocompletado en aplicaciones de escritorio con llama.cpp: el binario `llama-cli` y la integración `-hf` permiten desplegar el modelo sin infraestructura de servidor, útil para herramientas de escritura offline.
- Procesamiento de texto multilingüe europeo en local: al conservar vocabulario nativo para alemán, francés, español, italiano, portugués y neerlandés, es adecuado para pipelines que procesan documentación en esos idiomas sin depender de la nube.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja en sectores regulados que no pueden enviar texto a APIs externas.
- Prototipado rápido de tareas de continuación de texto: la instalación con `brew install llama.cpp` y una sola línea de comando permite evaluar el modelo en minutos, útil para validar ideas antes de invertir en infraestructura.
- Investigación sobre compresión de vocabulario: el repositorio documenta el método de recorte y sus mediciones, lo que lo convierte en una referencia práctica para estudiar el impacto del tamaño de vocabulario en la calidad por idioma.
- Filtrado y clasificación de texto ligera: la reducción de tamaño (de 6,22 GB a 4,65 GB) y del uso de CPU (de 1,1 s a 0,8 s en la prueba de 120 pulsaciones) permite integrarlo en dispositivos con recursos limitados donde el modelo completo no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de su test de continuación de texto (longitud media, temperatura 0), comparando el modelo completo con el recortado:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en | sí | 97,6% | 72,7% | 2,36 → 2,38 | 56,6% → 56,4% |
| de | sí | 100,0% | 83,1% | 2,26 → 2,26 | 53,2% → 52,9% |
| fr | sí | 100,0% | 94,4% | 2,07 → 2,08 | 49,7% → 49,9% |
| es | sí | 100,0% | 93,3% | 2,13 → 2,13 | 51,3% → 51,0% |
| it | sí | 100,0% | 95,5% | 2,10 → 2,10 | 50,3% → 50,2% |
| pt | sí | 100,0% | 93,1% | 1,70 → 1,73 | 43,6% → 43,8% |
| nl | sí | 100,0% | 90,4% | 2,16 → 2,16 | 53,9% → 53,8% |
| pl | no | 1,2% | 18,5% | 1,84 → 0,59 | 42,8% → 21,1% |

Además, el autor reporta que en una prueba de 120 pulsaciones el modelo completo tarda 3,4 s con 1,1 s de CPU y 537 MB de pico de memoria, frente a 3,4 s con 0,8 s de CPU y 440 MB de pico en la versión recortada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q6_K ocupa 4,65 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) más el overhead del contexto.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cabe en GPUs de consumo con 8 GB o más de VRAM si se descarga completamente en GPU, aunque el autor no lo confirma.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más, pero no está verificado en la model card.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli` y la build b11115 de `convert_hf_to_gguf.py`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: el autor reporta 3,4 s para 120 pulsaciones (con 0,8 s de CPU y 440 MB de pico en la versión recortada) en su entorno de prueba, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E4B-en-de-fr-es-it-pt-nl-GGUF` (este) | 5.613.920.810 | no disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 4,65 GB | Vocabulario recortado a 7 idiomas |
| `Animateus/gemma-4-E4B-GGUF` | no disponible | no disponible | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB | Vocabulario completo, mismo modelo base |
| `google/gemma-4-E4B` | no disponible | no disponible | Apache 2.0 + restricciones Gemma | Pesos originales de Google | Modelo base oficial, incluye encoders de audio y visión |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con otras alternativas de la misma categoría; la única comparación documentada es la del propio autor entre la versión completa y la recortada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto en crudo para continuar.
- El recorte de vocabulario degrada gravemente idiomas no cubiertos: en polaco, solo el 1,2% de las líneas se tokenizan igual y la primera palabra correcta cae del 42,8% al 21,1%.
- No incluye los encoders de audio ni de visión del modelo base, por lo que no puede procesar imágenes ni audio.
- Riesgo de alucinación inherente a un modelo de lenguaje base; el autor no documenta mitigaciones.
- Sesgos conocidos: no documentados en la model card; al derivar de un checkpoint de Google entrenado con datos web, es previsible que herede sesgos de esos datos, pero no hay análisis publicado.
- Restricciones de licencia: aunque la licencia es Apache 2.0, Google aplica además los Términos de Uso de Gemma, la Política de Uso Prohibido y la Declaración de Uso Previsto, que siguen vigentes independientemente de quién redistribuya los pesos.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026; no hay evidencia de uso en producción por terceros.
- No se documenta la longitud de contexto nativa ni el número de capas del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-en-de-fr-es-it-pt-nl-GGUF
- Repositorio del modelo completo: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer (producto del autor): https://typeseer.com
- Términos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Política de Uso Prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de Uso Previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
