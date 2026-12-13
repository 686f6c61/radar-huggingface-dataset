# Animateus/gemma-4-E4B-fr-GGUF

## Resumen

Animateus/gemma-4-E4B-fr-GGUF es una conversión a formato GGUF del checkpoint base google/gemma-4-E4B de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación del checkpoint original de 4.692.623.914 parámetros en la que se ha recortado el vocabulario para conservar únicamente los tokens relevantes para el francés, reduciendo el tamaño del archivo de 6,22 GB a 3,89 GB. El resultado se distribuye en cuantización Q6_K con importance matrix, lista para su uso con llama.cpp.

El modelo está pensado para el motor de sugerencias de texto en dispositivo TypeSeer (typeseer.com), de ahí la poda agresiva del vocabulario: se mantienen 49.896 tokens de los 262.144 originales. Esto lo hace especialmente adecuado para entornos con recursos limitados donde el tamaño del archivo y el consumo de memoria importan, aunque degrada notablemente el rendimiento en idiomas distintos del francés.

Es relevante ahora porque demuestra una técnica práctica de reducción de modelos (vocabulary trimming) aplicada a un checkpoint base moderno, con mediciones concretas de impacto en calidad y latencia. No es una versión oficial de Google ni está afinado para instrucciones: es un modelo base que continúa texto, no un asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; no se detalla la variante exacta en la información disponible |
| Parámetros totales | 4.692.623.914 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (único archivo publicado) |
| Idiomas soportados | Francés (optimizado); otros idiomas funcionan con degradación, según el autor |
| Licencia | Apache 2.0, sujeta además a los términos de uso de Gemma de Google |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva directamente de google/gemma-4-E4B, un checkpoint base de Google con 4,69 mil millones de parámetros. La model card no detalla la arquitectura interna más allá de identificarlo como Gemma 4, ni especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Al ser un checkpoint base, no está afinado para instrucciones.

La innovación principal de esta publicación no está en el entrenamiento sino en el postprocesado: se convirtió el checkpoint a bf16 con convert_hf_to_gguf.py (build b11115 de llama.cpp), se recortó el vocabulario conservando los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), más los tokens necesarios para construir esos tokens, todos los de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de token_embd y per_layer_token_embd, se renumeraron los ids y se remapearon los tokens especiales. Posteriormente se cuantizó a Q6_K usando la misma importance matrix que Animateus/gemma-4-E4B-GGUF. Los codificadores de audio y visión no están incluidos.

## Capacidades

- Generación de texto y continuación de texto sin formato (modelo base, sin formato de chat).
- Predicción de siguiente token optimizada para francés, orientada a sugerencias de escritura en dispositivo.
- Soporte de otros idiomas con degradación: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- No incluye capacidades de visión ni audio en este archivo, pese a que el checkpoint original podría tenerlas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; al ser un modelo base, no se espera.
- Capacidades multilingües limitadas por la poda del vocabulario.

## Casos de uso

- Sugerencias de texto en dispositivo para francés: es el caso de uso original (TypeSeer); el modelo predice continuaciones con una ventana de contexto adecuada y un consumo de memoria contenido (397 MB de pico en la prueba de 120 pulsaciones).
- Autocompletado en aplicaciones de escritura o editores: gracias a su tamaño reducido (3,89 GB en Q6_K) y a la poda del vocabulario, puede ejecutarse en local con latencia baja.
- Prototipado de funciones de continuación de texto en francés: útil para validar pipelines de generación antes de invertir en modelos mayores.
- Investigación sobre poda de vocabulario: sirve como referencia medible del impacto de reducir el vocabulario en calidad y rendimiento, con métricas publicadas de tokens idénticos y caracteres ahorrados.
- Despliegue en entornos con restricciones de memoria: al ocupar menos que la versión completa (3,89 GB frente a 6,22 GB), encaja en dispositivos con RAM limitada.
- Evaluación comparativa de cuantizaciones Q6_K con importance matrix: permite estudiar el equilibrio entre tamaño y fidelidad en llama.cpp.
- Generación de texto en francés para tareas de completado sin instrucciones, como rellenar plantillas o generar borradores a partir de un prefijo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones propias de la prueba de continuación de texto de TypeSeer:

| Idioma | Poda para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| fr | sí | 100,0% | 94,0% | 2,07 → 2,08 | 49,7% → 49,8% |
| en | no | 22,9% | 50,4% | 2,36 → 2,25 | 56,6% → 54,3% |

Medición de latencia y memoria con 120 pulsaciones: versión completa 3,3 s, 1,0 s de CPU, 535 MB de pico; versión recortada 4,1 s, 0,6 s de CPU, 397 MB de pico.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 3,89 GB; se necesita al menos esa cantidad de memoria más overhead para el contexto y el runtime.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 (8 GB) y superiores, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (probado con build b11115); compatible con endpoints según los tags.
- Latencia y throughput: en la prueba del autor, 4,1 s para 120 pulsaciones con 0,6 s de CPU y 397 MB de pico; no se ofrece throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-fr-GGUF | 4,69 B | no disponible | Apache 2.0 + términos Gemma | GGUF Q6_K | Vocabulario recortado a francés, 3,89 GB |
| Animateus/gemma-4-E4B-GGUF | 4,69 B | no disponible | Apache 2.0 + términos Gemma | GGUF | Versión completa, 6,22 GB, vocabulario íntegro |
| google/gemma-4-E4B | 4,69 B | no disponible | Apache 2.0 + términos Gemma | safetensors (presumiblemente) | Checkpoint base original de Google |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin afinado para instrucciones: no debe usarse con formato de chat; hay que alimentarlo con texto sin formato para continuar.
- Degradación multilingüe: en inglés solo el 22,9% de las líneas se tokenizan igual y la primera palabra correcta baja del 56,6% al 54,3%; el rendimiento en idiomas distintos del francés es notablemente peor.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un checkpoint base entrenado con texto web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo base, la generación puede divergir del texto de entrada.
- Restricciones de licencia: aunque se distribuye como Apache 2.0, los términos de uso de Gemma, la política de usos prohibidos y la declaración de uso previsto de Google siguen aplicándose y no quedan anulados por la etiqueta Apache.
- No incluye codificadores de visión ni audio, por lo que no puede procesar imágenes ni sonido.
- No es una versión oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-fr-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Versión completa GGUF: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
