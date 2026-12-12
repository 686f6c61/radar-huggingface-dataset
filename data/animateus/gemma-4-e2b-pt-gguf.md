# Animateus/gemma-4-E2B-pt-GGUF

## Resumen

`Animateus/gemma-4-E2B-pt-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada del modelo Gemma 4 E2B con el vocabulario recortado específicamente para portugués, orientada a la generación de sugerencias de texto en dispositivo (on-device) dentro de la aplicación TypeSeer.

El modelo base cuenta con 2.397.758.499 parámetros (aproximadamente 2,4 mil millones) y un vocabulario original de 262.144 tokens, del cual cerca de la mitad de los parámetros corresponden a tablas de embeddings por token. La modificación principal consiste en conservar únicamente 47.806 tokens del vocabulario, lo que reduce el tamaño del archivo de 3,85 GB a 1,99 GB en cuantización Q6_K, a costa de degradar el rendimiento en idiomas distintos del portugués.

Es relevante porque demuestra una técnica de compresión poco habitual: recortar el vocabulario y las tablas de embeddings en lugar de reducir la precisión de los pesos, manteniendo intactas las capas y los pesos del transformer. El resultado es un modelo base (no ajustado a instrucciones) pensado para autocompletado de texto, no para diálogo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; no disponible el detalle de capas o atención |
| Parametros totales | 2.397.758.499 (2,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, imatrix); unico archivo publicado |
| Idiomas soportados | Portugues (optimizado); otros idiomas funcionan con degradacion notable; lista oficial no disponible |
| Licencia | Apache 2.0, con terminos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp); sin safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 de aproximadamente 2,4 mil millones de parámetros. La model card indica que cerca de la mitad de los parámetros corresponden a tablas con una fila por token (`token_embd` y `per_layer_token_embd`), lo que explica el gran vocabulario original de 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de un checkpoint base, no ajustado a instrucciones.

La innovación técnica de esta ficha es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador y todos los tokens de control, byte y ASCII imprimibles. Se eliminaron las filas restantes de las tablas de embeddings, se renumeraron los ids de token y se remapearon los ids especiales. El proceso se realizó con los scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantización a Q6_K con la misma importance matrix que el repositorio completo. Los codificadores de audio y visión no están incluidos.

## Capacidades

- Generación de texto y continuación de texto sin formato (modelo base, no instruido).
- Autocompletado y sugerencias de texto en dispositivo, caso de uso principal declarado.
- Predicción de siguiente token optimizada para portugués gracias al vocabulario recortado.
- Funcionamiento multilingüe degradado: el texto en otros idiomas se representa con tokens más cortos o bytes, con peor predicción.
- No incluye capacidades de visión ni audio (codificadores excluidos).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (es un checkpoint base).
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Sugerencias de texto en teclados móviles y aplicaciones de escritura: el modelo está diseñado para predecir continuaciones en portugués con bajo consumo de memoria (236 MB de pico en la prueba de 120 pulsaciones), lo que permite ejecutarlo en CPU en dispositivos de gama media.
- Autocompletado en editores de texto o correo en portugués: al ser un modelo base, se le pasa texto en bruto y continúa la frase, integrándose en un campo de entrada sin necesidad de plantilla de chat.
- Procesamiento de texto en el borde (edge computing): su tamaño de 1,99 GB y su ejecución en llama.cpp permiten desplegarlo en portátiles o equipos sin GPU dedicada.
- Generación de texto offline en aplicaciones de escritorio: la licencia Apache 2.0 facilita su empaquetado en productos comerciales, sujeto a los términos de Gemma.
- Prototipado de modelos de lenguaje pequeños en portugués: sirve para experimentar con cuantización y recorte de vocabulario antes de pasar a modelos mayores.
- Filtrado o completado de formularios en portugués: la predicción de la primera palabra alcanza un 40,3% de acierto en la prueba de continuación de TypeSeer, suficiente para sugerencias de bajo riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones propias de la prueba de continuación de texto de TypeSeer:

| Métrica | Completo (Animateus/gemma-4-E2B-GGUF) | Recortado (este repo) |
|---|---|---|
| Mismos tokens, portugués | 100,0% | 100,0% |
| Misma sugerencia, portugués | — | 88,8% |
| Caracteres ahorrados por posición, portugués | 1,57 | 1,62 |
| Primera palabra correcta, portugués | 40,3% | 40,3% |
| Mismos tokens, inglés | 100,0% | 27,7% |
| Misma sugerencia, inglés | — | 52,4% |
| Caracteres ahorrados por posición, inglés | 2,36 | 2,23 |
| Primera palabra correcta, inglés | 56,0% | 53,2% |

Medición de latencia y memoria con 120 pulsaciones: versión completa 2,3 s y 0,9 s de CPU con 373 MB de pico; versión recortada 2,6 s y 0,5 s de CPU con 236 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica estrictamente; el archivo Q6_K ocupa 1,99 GB en disco y el pico de memoria medido en CPU es de 236 MB durante la prueba de continuación.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (1,99 GB) cabría en cualquier GPU con 4 GB o más de VRAM, aunque no se documenta rendimiento en GPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`); compatible con endpoints según los tags del repositorio; otras herramientas (vLLM, Ollama, TGI) no se mencionan.
- Latencia y throughput: 120 pulsaciones en 2,6 s con 0,5 s de CPU en la versión recortada; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gemma-4-E2B-pt-GGUF) | 2,4 mil millones | no disponible | 47.806 tokens (recortado) | Apache 2.0 + términos Gemma | GGUF en Hugging Face |
| Animateus/gemma-4-E2B-GGUF | 2,4 mil millones | no disponible | 262.144 tokens | Apache 2.0 + términos Gemma | GGUF en Hugging Face (3,85 GB) |
| google/gemma-4-E2B | 2,4 mil millones | no disponible | 262.144 tokens | Apache 2.0 + términos Gemma | Modelo base original |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del portugués: en inglés solo el 27,7% de las líneas se tokenizan igual y la primera palabra correcta baja del 56,0% al 53,2%.
- No incluye codificadores de visión ni audio, por lo que no puede procesar imágenes ni sonido.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto; al ser un modelo base, la generación puede ser incoherente o repetitiva.
- La licencia Apache 2.0 no anula los términos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicándose a los pesos.
- No es una versión oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del funcionamiento.
- Los ids de token están renumerados y los ids especiales remapeados: cualquier herramienta que espere el tokenizador original de Gemma 4 fallará.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión completa GGUF: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
