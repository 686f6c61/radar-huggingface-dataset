# Drop-by-Drop/gemma-2b-DbyD-24W-2to4-FT

## Resumen

`gemma-2b-DbyD-24W-2to4-FT` es una versión cuantizada con precisión variable (any-precision) del modelo `google/gemma-2b`, publicada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que un único checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las representaciones de menor precisión son prefijos de las de mayor precisión, lo que permite cambiar de nivel de compresión en tiempo de ejecución con `set_bits()`.

El modelo está pensado para escenarios en los que se quiere ajustar el compromiso entre consumo de memoria y calidad de forma dinámica, sin mantener varias copias cuantizadas del mismo modelo base. La cuantización se basa en cuatro codebooks aditivos con códigos de 8 bits en grupos de 8 pesos, una rotación Block-Hadamard (bloque 256 con signos aleatorios), calibración con WikiText-2 y un ajuste fino con KL fine-tuning de tipo Matryoshka a 2 y 4 bits.

El checkpoint ocupa 2,1 GB en el Hub y declara 1.517.526.016 parámetros. La model card reporta la perplejidad medida a cada nivel de bits sobre WikiText-2 y C4, con un contexto de evaluación de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2b) |
| Parametros totales | 1.517.526.016 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluación de la model card) |
| Tipos de cuantizacion | Any-precision aditiva: 2, 3 y 4 bits por peso; 4 codebooks aditivos, códigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (etiqueta Hub: `gemma`) |
| Formato de pesos | safetensors (librería `transformers`, con módulo auxiliar `dbyd_hf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-2b`, un transformer decoder-only denso de aproximadamente 1.500 millones de parámetros. Sobre ese modelo base, DbyD aplica una cuantización aditiva con cuatro codebooks y códigos de 8 bits en grupos de 8 pesos, combinada con una rotación Block-Hadamard de bloque 256 con signos aleatorios. Esta rotación reduce los valores atípicos antes de cuantizar, lo que mejora la calidad a bajas precisiones.

El proceso de preparación incluye calibración sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y, después, una calibración capa por capa seguida de un ajuste fino con KL de tipo Matryoshka a 2 y 4 bits. El resultado es un único checkpoint con la propiedad de prefijo: el nivel de 2 bits es un prefijo del de 3, y este del de 4, de modo que la inferencia puede cambiar de precisión sin recargar pesos. No se dispone de información sobre el dataset de preentrenamiento original de gemma-2b ni sobre el uso de RLHF o DPO, más allá de lo que documenta la model card del modelo base.

## Capacidades

- Generación de texto autoregresiva en el pipeline `text-generation`.
- Ejecución con precisión seleccionable en tiempo de ejecución: 2, 3 o 4 bits por peso mediante `load_dbyd(..., bits=..., max_bits=...)` y `model.set_bits(...)`.
- Compatibilidad con `transformers`, `safetensors` y `huggingface_hub`, además de `text-generation-inference` y endpoints compatibles según las etiquetas del Hub.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, modo de razonamiento o agentes: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada (el modelo base es solo de texto).

## Casos de uso

- Despliegue con presupuesto de memoria ajustado: cargar el checkpoint a 4 bits para máxima calidad y bajar a 3 o 2 bits en caliente cuando la VRAM disponible se reduce, sin recargar el modelo ni mantener copias separadas.
- Servicios de generación de texto en GPU de gama media: a 2 bits por peso, los 1.517 millones de parámetros ocupan aproximadamente 0,4 GB de pesos, lo que permite ejecutar el modelo en tarjetas consumer con poca VRAM.
- Experimentación con cuantización any-precision: usar el checkpoint como referencia para reproducir la curva de perplejidad a 2, 3 y 4 bits sobre WikiText-2 y C4 y comparar con otros métodos de cuantización.
- Evaluación de calidad frente a compresión: comparar la perplejidad medida (8,81 a 4 bits, 11,22 a 3 bits, 18,22 a 2 bits en WikiText-2) con la del modelo base en FP16 (8,34) para decidir el nivel de bits adecuado en producción.
- Prototipado de aplicaciones de texto con contexto de hasta 4096 tokens: tareas de resumen, generación asistida o clasificación de texto en entornos de desarrollo con recursos limitados.
- Integración en pipelines de `transformers` y endpoints compatibles con TGI: servir el modelo a través de la infraestructura estándar del ecosistema Hugging Face aprovechando la etiqueta `endpoints_compatible`.

## Benchmarks y rendimiento

La model card reporta perplejidad (menor es mejor) con contexto de 4096 tokens, en una única ejecución:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8,34 | 11,57 |
| 4 | 4,01 | 8,81 | 12,42 |
| 3 | 3,01 | 11,22 | 15,56 |
| 2 | 2,01 | 18,22 | 25,84 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La propia model card advierte de que los números provienen de una sola ejecución y remite al paper para métricas adicionales y comparaciones con métodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 0,4 GB a 2 bits, 0,6 GB a 3 bits y 0,8 GB a 4 bits, más las activaciones y el overhead de inferencia (el checkpoint en el Hub ocupa 2,1 GB, pero incluye los cuatro niveles de precisión).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para los niveles bajos; A100, H100 o RTX 4090 para mayor throughput y contexto completo de 4096 tokens.
- Cabe en GPU consumer: sí, en tarjetas con 6-8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) a 2 o 3 bits; a 4 bits conviene disponer de 8-12 GB para trabajar con comodidad.
- Opciones de despliegue: `transformers` con el módulo `dbyd_hf` incluido en el repositorio, `text-generation-inference` y endpoints compatibles. No se documenta soporte para llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-2b-DbyD-24W-2to4-FT | 1.517 M | 4096 | 2/3/4 bits any-precision | Gemma Terms of Use | Hugging Face (Drop-by-Drop) |
| google/gemma-2b | ~2.500 M | 8192 (según model card del base) | FP16/BF16 | Gemma Terms of Use | Hugging Face (Google) |
| Versiones GGUF de gemma-2b | ~2.500 M | 8192 | 2-8 bits fijos (Q2_K a Q8_0) | Gemma Terms of Use | Hugging Face / llama.cpp |

La diferencia principal frente a las alternativas es que este checkpoint permite cambiar entre 2, 3 y 4 bits sin recuantizar ni mantener copias separadas, mientras que las versiones GGUF requieren un archivo distinto por nivel de cuantización. Los datos de parámetros y contexto del modelo base se indican según la información pública de `google/gemma-2b`; no se dispone de comparativas de rendimiento con otros métodos de cuantización en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad a 2 bits (18,22 en WikiText-2) es más del doble que la del modelo base en FP16 (8,34), por lo que la calidad se degrada de forma notable a esa precisión.
- Los resultados publicados provienen de una única ejecución y no incluyen benchmarks de tareas (razonamiento, código, matemáticas), solo perplejidad.
- El modelo hereda los sesgos y riesgos de alucinación de `google/gemma-2b`; no se documentan evaluaciones de seguridad específicas para esta versión cuantizada.
- Idiomas soportados no documentados en la información disponible; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google (`ai.google.dev/gemma/terms`), y los pesos han sido modificados mediante cuantización.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, y la propia model card contiene campos de cita sin completar (título, autores, venue y año del paper como TODO), lo que indica un estado de publicación preliminar.
- El uso requiere cargar el módulo auxiliar `dbyd_hf` desde el propio repositorio, no solo `transformers` estándar; no se documenta compatibilidad con otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/google/gemma-2b
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Paper de DbyD: no disponible (la model card contiene la cita sin completar)
