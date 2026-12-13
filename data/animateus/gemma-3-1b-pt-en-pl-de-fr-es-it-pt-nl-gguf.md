# Animateus/gemma-3-1b-pt-en-pl-de-fr-es-it-pt-nl-GGUF

## Resumen

Este repositorio contiene una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación del modelo Gemma 3 de 1.000 millones de parámetros (850.839.040 parámetros reales según safetensors) en la que se ha recortado el vocabulario del tokenizador y la matriz de embeddings para conservar únicamente los tokens relevantes en inglés, polaco, alemán, francés, español, italiano, portugués y neerlandés. El resultado es un fichero Q6_K de 0,85 GB frente a los 1,01 GB de la conversión GGUF completa del mismo autor.

El objetivo declarado es el uso en sugerencias de texto en dispositivo (on-device) dentro de la aplicación TypeSeer, donde el tamaño del vocabulario impacta directamente en el consumo de memoria y en la latencia. Al eliminar aproximadamente la mitad de las filas de la tabla de embeddings, se reduce el peso del modelo y se acelera la inferencia en CPU, manteniendo una calidad prácticamente idéntica en los ocho idiomas para los que se ha recortado.

Es relevante para desarrolladores que necesiten un modelo generativo de texto muy ligero, ejecutable en hardware modesto mediante llama.cpp, con licencia Gemma y enfocado a continuación de texto en varios idiomas europeos. Conviene subrayar que es un checkpoint base, no ajustado a instrucciones, por lo que no está pensado para diálogo con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), según el checkpoint base `google/gemma-3-1b-pt` |
| Parametros totales | 850.839.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix); única cuantización publicada en el repo |
| Idiomas soportados | Inglés (británico y americano), polaco, alemán, francés, español, italiano, portugués y neerlandés (vocabulario recortado para ellos); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (etiqueta `license:gemma`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google, en su variante de 1.000 millones de parámetros y en estado base (preentrenado, sin ajuste a instrucciones). Este repositorio no reentrena ni modifica los pesos de las capas: conserva las mismas capas y los mismos pesos que el checkpoint original. La intervención consiste en convertir el modelo a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que la conversión GGUF completa del mismo autor.

El recorte del vocabulario es la innovación técnica central. El tokenizador original de Gemma 3 tiene 262.144 tokens, y cerca de un tercio de los parámetros del modelo corresponde a la tabla de embeddings (una fila por token). Se conservan 132.763 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (y merges cuando existen); los ids de token se renumeran y los ids de tokens especiales se remapean. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que se trata de un checkpoint base de Google sin datos publicados en esta ficha.

## Capacidades

- Generación y continuación de texto en estado base: el modelo predice el siguiente token, por lo que se usa con texto plano como prompt, no con formato de chat.
- Capacidades multilingües en inglés (británico y americano), polaco, alemán, francés, español, italiano, portugués y neerlandés, con vocabulario optimizado para estos idiomas.
- Sugerencia de texto en dispositivo (autocompletado, continuación de frases) para la que fue diseñado por TypeSeer.
- Funcionamiento aceptable en otros idiomas (por ejemplo, checo) mediante tokens más cortos o bytes, aunque con calidad notablemente inferior.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible; al ser un checkpoint base, estas capacidades no están garantizadas.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones de escritorio o móviles: el modelo está pensado para continuar texto en tiempo real con bajo consumo de memoria (273 MB de pico en la prueba de 120 pulsaciones), lo que encaja en editores y teclados predictivos.
- Procesamiento de texto en local sin conexión: al ejecutarse con llama.cpp en CPU, permite integraciones en dispositivos sin GPU y sin enviar datos a la nube, útil para aplicaciones con requisitos de privacidad.
- Generación de texto multilingüe ligera en español, francés, alemán, italiano, portugués, neerlandés y polaco: sirve para prototipos de redacción o expansión de frases en estos idiomas con un modelo de menos de 1 GB.
- Filtrado y etiquetado de texto en pipelines de bajo coste: la ventana de contexto no está documentada, pero el tamaño reducido permite desplegar muchas instancias en paralelo en servidores modestos para tareas de clasificación o normalización de texto.
- Base para ajuste fino (fine-tuning) en tareas concretas: al ser un checkpoint base, es un punto de partida razonable para adaptar a dominios específicos en los idiomas cubiertos, con la ventaja de un vocabulario más pequeño que reduce el coste de la capa de embeddings.
- Evaluación y experimentación académica: útil para estudiar el impacto del recorte de vocabulario en la calidad de la generación, ya que el autor publica métricas comparativas entre el modelo completo y el recortado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones propias de su prueba de continuación de texto de TypeSeer, comparando el modelo completo con el recortado:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en | sí | 100,0% | 79,7% | 2,26 → 2,26 | 55,3% → 55,3% |
| pl | sí | 100,0% | 93,9% | 1,27 → 1,26 | 35,9% → 35,8% |
| de | sí | 100,0% | 91,5% | 1,82 → 1,82 | 50,4% → 50,4% |
| fr | sí | 100,0% | 97,3% | 1,79 → 1,79 | 47,0% → 46,9% |
| es | sí | 100,0% | 97,1% | 1,75 → 1,75 | 45,5% → 45,5% |
| it | sí | 100,0% | 99,6% | 1,72 → 1,72 | 44,2% → 44,2% |
| pt | sí | 100,0% | 97,7% | 1,47 → 1,47 | 37,5% → 37,8% |
| nl | sí | 100,0% | 93,9% | 1,81 → 1,81 | 47,9% → 47,9% |
| cs | no | 0,0% | 22,4% | 1,01 → 0,65 | 32,9% → 22,1% |

Además, para 120 pulsaciones: el modelo completo tarda 2,3 s con 0,7 s de CPU y 334 MB de pico; el recortado tarda 2,0 s con 0,4 s de CPU y 273 MB de pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 0,85 GB; en inferencia con llama.cpp el pico medido en CPU es de 273 MB en la prueba del autor, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de memoria libre es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4090, A100, H100), aunque el modelo no aprovecha la potencia de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales, e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: llama.cpp (probado con `llama-cli -hf ...:Q6_K`); al ser GGUF, es compatible con otros runners basados en llama.cpp como Ollama o servidores compatibles con la API de llama.cpp.
- Latencia y throughput: para 120 pulsaciones, 2,0 s de tiempo total y 0,4 s de CPU con 273 MB de pico en la prueba del autor; no se dispone de datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-en-pl-de-fr-es-it-pt-nl-GGUF | 850.839.040 | no disponible | Gemma | GGUF Q6_K | Vocabulario recortado a 132.763 tokens; 0,85 GB |
| Animateus/gemma-3-1b-pt-GGUF | no disponible (checkpoint base de 1B) | no disponible | Gemma | GGUF | Vocabulario completo; 1,01 GB; referencia de comparación del autor |
| google/gemma-3-1b-pt | no disponible (checkpoint base de 1B) | no disponible | Gemma | safetensors | Modelo original de Google, sin cuantizar |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas no cubiertos (por ejemplo, checo: 22,4% de misma sugerencia y caída de la primera palabra correcta del 32,9% al 22,1%).
- Riesgo de alucinación y de generar contenido incorrecto inherente a un modelo base de 1B; no se han publicado evaluaciones de sesgo ni de seguridad.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el comportamiento en contextos largos.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy de la sección 3.2; es necesario revisarlas antes de un uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su calidad.
- Los ids de token están renumerados y los tokens especiales remapeados: hay que usar el tokenizador incluido en el GGUF y no mezclarlo con el tokenizador original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-pl-de-fr-es-it-pt-nl-GGUF
- Conversión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
