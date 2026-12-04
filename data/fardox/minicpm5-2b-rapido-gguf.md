# FardoX/MiniCPM5-2B-rapido-GGUF

## Resumen

MiniCPM5-2B-rapido-GGUF es una cuantización experimental a 2 bits del modelo openbmb/MiniCPM5-2B, publicada por el usuario FardoX. El objetivo declarado es reducir el peso del modelo original de 5,04 GB en bf16 a 0,63 GB, un factor de compresión de 8,1x, empleando una técnica de rotación block-Hadamard (512) combinada con GPTQ vectorial sobre la rejilla IQ2_XXS. El autor es explícito al señalar que el resultado no es apto para producción: la pérdida de calidad en un modelo de 2B es severa.

El modelo base, MiniCPM5-2B, cuenta con 2.516.756.480 parámetros totales según los safetensors del repositorio original. Esta ficha describe exclusivamente la derivada cuantizada, que hereda la licencia Apache-2.0 del modelo original y se distribuye en formato GGUF para llama.cpp.

La relevancia de esta publicación es fundamentalmente metodológica: documenta con mediciones propias el punto en el que la cuantización agresiva a 2 bits deja de ser viable en modelos pequeños. El autor compara sistemáticamente contra bf16 y contra Q4_0, y prueba varias estrategias de mitigación (embeddings y cabeza en Q8_0, primeras y últimas capas en Q4_0, FFN gate/up en Q4_0) sin lograr acercarse a la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM5-2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit: ECTV (1,99 bits/peso, requiere patch propio de llama.cpp) e IQ2_XXS (2,08 bits/peso, compatible con llama.cpp estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La derivada cuantizada no introduce entrenamiento nuevo: es un proceso de post-training quantization sobre los pesos de MiniCPM5-2B. El método combina una rotación block-Hadamard de tamaño 512 con GPTQ vectorial aplicado sobre la rejilla IQ2_XXS, con escalas de 4 bits por cada 64 pesos y calibración generada por el propio modelo. El tipo de peso ECTV es una novedad introducida por el autor mediante un patch de llama.cpp, descrito como un reempaquetado sin pérdida del fichero IQ2_XXS, con soporte para CPU y CUDA.

El recuento de "modelo completo" incluye embeddings, cabeza de salida y normas, de modo que todas las matrices quedan efectivamente a 2 bits. El autor probó varias mitigaciones parciales con mediciones de perplejidad sobre wikitext-2 (8 fragmentos, bf16 de referencia 15,4 frente a 30,5 de la cuantización): embeddings y cabeza en Q8_0 baja a 25,9; primeras y últimas 4 capas en Q4_0 baja a 25,5; todas las FFN gate/up en Q4_0 baja a 23,2. Ninguna se aproxima al bf16. Asimismo, el autor confirma que la pérdida reside en los propios pesos a 2 bits y no en el lector: los mismos pesos cuantizados ejecutados mediante un GGUF bf16 reconstruido en PyTorch dan GSM8K 0,29.

## Capacidades

- Generación de texto conversacional: el repositorio incluye la etiqueta `conversational` y el autor indica `--jinja` para el servidor, lo que sugiere soporte de plantilla de chat.
- Razonamiento matemático: capacidad presente en el modelo base, pero gravemente degradada en esta cuantización (GSM8K 0,32 frente a 0,91 del original).
- Resolución de problemas de matemáticas avanzadas: también degradada (MATH-500 0,13 frente a 0,56).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la API compatible de llama-server.
- Modo thinking: el autor especifica que las mediciones se hicieron sin modo thinking, lo que implica que el modelo base lo soporta; las etiquetas think no se detallan en la información disponible.
- Tool calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con cuantización extrema: el escenario principal y explícitamente recomendado por el autor. Sirve para estudiar el comportamiento de la rejilla IQ2_XXS y del tipo de peso ECTV en modelos pequeños, midiendo perplejidad y benchmarks frente a bf16 y Q4_0.
- Pruebas de despliegue en hardware muy limitado: con 0,63 GB, permite validar pipelines de llama.cpp, plantillas Jinja y la API de llama-server en entornos con restricciones de disco o memoria, aceptando la pérdida de calidad.
- Benchmarking de métodos de cuantización: la model card aporta una comparativa reproducible (100 ítems, greedy, mismo script) que puede reutilizarse como línea base para evaluar técnicas alternativas de compresión a 2 bits.
- Docencia y divulgación: ilustra de forma cuantitativa por qué la cuantización a 2 bits no es adecuada para modelos de 2B, con cifras concretas de GSM8K, MATH-500 y perplejidad.
- Pruebas de latencia y throughput: permite medir velocidad de generación (213,3 tok/s en RTX A5000 con ECTV) y de preprocesado de prompt (9606 tok/s) en un modelo mínimo antes de escalar a modelos mayores.
- Validación de parches de llama.cpp: útil para verificar la compilación y el funcionamiento del patch `ectv-cuda-mmq-llamacpp.patch` en un commit concreto (`ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e`) antes de aplicarlo a otros modelos.
- No recomendado para atención al cliente, generación de código en producción, agentes autónomos ni cualquier tarea donde la precisión sea requisito, dado el nivel de degradación medido.

## Benchmarks y rendimiento

Mediciones del autor: 100 ítems por benchmark, decodificación greedy, sin modo thinking, mismo script para todas las columnas.

| Métrica | bf16 (original) | Esta cuantización (ECTV) | Q4_0 |
|---|---|---|---|
| GSM8K | 0,91 | 0,32 | 0,78 |
| MATH-500 (100 muestreados) | 0,56 | 0,13 | 0,40 |
| bits/peso, modelo completo | 16,02 | 1,99 | 4,74 |
| Tamaño | 5,04 GB | 0,63 GB | 1,49 GB |
| Perplejidad wikitext-2 (24 x 512) | 14,42 | 31,53 | 16,08 |

Rendimiento en NVIDIA RTX A5000, batch 1:

| Variante | Generación (tok/s) | Prompt (tok/s) |
|---|---|---|
| ECTV | 213,3 (0,78x Q4_0) | 9606 (0,79x Q4_0) |
| IQ2_XXS en llama.cpp estándar | 217,8 (0,81x Q4_0) | 9654 (0,84x Q4_0) |

El autor advierte que 100 ítems implican aproximadamente ±5 puntos de ruido. Solo se probó CUDA de NVIDIA; la velocidad en CPU no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,63 GB de pesos más overhead de contexto y caché KV; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: el autor midió en NVIDIA RTX A5000; cualquier GPU CUDA compatible con llama.cpp debería funcionar. Solo se validó CUDA de NVIDIA.
- GPU consumer: sí, cabe en GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU y CPU, aunque la velocidad en CPU no se midió.
- Opciones de despliegue: llama.cpp con `llama-server`. El fichero ECTV requiere compilar el patch `ectv-cuda-mmq-llamacpp.patch` sobre el commit `ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e` con `-DGGML_CUDA=ON` y `-DLLAMA_USE_PREBUILT_UI=OFF`. El fichero `MiniCPM5-2B-rapido.gguf` (mismos pesos que IQ2_XXS) carga en llama.cpp estándar en ese commit o posterior.
- Latencia y throughput: 213,3 tok/s de generación y 9606 tok/s de prompt con ECTV en RTX A5000, batch 1.
- Muestreo sugerido por la model card original: temperature 1.0, top_p 0.95, min_p 0.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | GSM8K | MATH-500 | Tamaño | Licencia |
|---|---|---|---|---|---|---|
| MiniCPM5-2B (bf16, original) | 2,52B | bf16 | 0,91 | 0,56 | 5,04 GB | Apache-2.0 |
| MiniCPM5-2B Q4_0 | 2,52B | 4,74 bits/peso | 0,78 | 0,40 | 1,49 GB | Apache-2.0 |
| Esta cuantización (ECTV) | 2,52B | 1,99 bits/peso | 0,32 | 0,13 | 0,63 GB | Apache-2.0 |
| Esta cuantización (IQ2_XXS) | 2,52B | 2,08 bits/peso | no medido en la model card | no medido | no disponible | Apache-2.0 |

No se dispone en la información proporcionada de comparaciones con otros modelos de 2B de la misma categoría (por ejemplo, Qwen2.5-1.5B o Gemma-2-2B); no disponible.

## Limitaciones y advertencias

- Calidad gravemente degradada: GSM8K cae al 35 % del original y MATH-500 al 23 %. El autor califica el resultado como "experimental, no recomendado".
- No apta para producción: cualquier tarea que requiera precisión matemática, razonamiento o generación fiable de código queda fuera de su ámbito.
- Mayor riesgo de alucinación: la perplejidad en wikitext-2 se duplica con creces (31,53 frente a 14,42), lo que se traduce en mayor propensión a texto incoherente.
- Requiere compilación manual para el fichero ECTV: patch propio, commit concreto de llama.cpp y flags específicos; no funciona con builds estándar.
- Solo probada en CUDA de NVIDIA: la velocidad en CPU no se midió y el rendimiento en otras plataformas es desconocido.
- Ruido de medición: los benchmarks con 100 ítems tienen aproximadamente ±5 puntos de variación, por lo que las cifras deben interpretarse como orientativas.
- Idiomas soportados no documentados en esta derivada: se desconoce el comportamiento multilingüe tras la cuantización.
- Licencia Apache-2.0: permite uso comercial, pero el autor desaconseja explícitamente su uso en producción por la pérdida de calidad, no por restricciones legales.
- Derivada no oficial: no está publicada por openbmb; es una cuantización de terceros.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/FardoX/MiniCPM5-2B-rapido-GGUF
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
