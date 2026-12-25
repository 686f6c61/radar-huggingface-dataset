# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT es una versión cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicada por el autor Drop-by-Drop. Se trata de un checkpoint único que puede ejecutarse a 2, 3 o 4 bits por peso gracias al método Drop-by-Drop (DbyD) de cuantización aditiva con códebooks, desarrollado por Liza Babaoglu, Shuangyi Chen y Ashish Khisti y aceptado en ICLR 2027.

La relevancia del modelo radica en su propiedad de "any-precision": las precisiones bajas son prefijos de las altas, de modo que se puede cambiar entre 2, 3 y 4 bits sin recuantizar ni recargar los pesos. Esto permite ajustar dinámicamente el compromiso entre calidad y memoria en tiempo de ejecución, algo útil en entornos con restricciones de VRAM.

El modelo conserva la arquitectura transformer de Qwen2.5-0.5B-Instruct (317 millones de parámetros totales según los metadatos del Hub) y la licencia Apache 2.0 del modelo base. El repositorio ocupa aproximadamente 0.5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5, derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 317.045.632 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto evaluado en la model card) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (cuantizacion aditiva con 4 codebooks de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parámetros. Sobre él se aplica el método Drop-by-Drop: cuantización aditiva con 4 códebooks de 8 bits y grupos de 8 pesos, combinada con una rotación Block-Hadamard (bloque de 128, signos aleatorios). El proceso de calibración se realiza sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibración por capas, se aplica un ajuste fino con Matryoshka KL en 2, 3 y 4 bits simultáneamente. Esta técnica es la que permite que un único checkpoint opere a varias precisiones anidadas: los bits de menor precisión son prefijos de los de mayor precisión, habilitando el cambio de bitwidth en tiempo de ejecución sin recuantizar. El método y sus resultados se describen en el artículo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876).

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-0.5B-Instruct (etiqueta `conversational`).
- Ejecución a precisión variable (2, 3 o 4 bits por peso) con un único checkpoint y cambio dinámico mediante `set_bits()`.
- Razonamiento básico y generación de código y matemáticas en la medida en que lo permite el modelo base de 0.5B.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según las etiquetas del Hub.
- Soporte multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Tool calling, agentes y modos de razonamiento extendido: no disponibles en la información proporcionada para esta ficha.

## Casos de uso

- Despliegue en dispositivos con VRAM muy limitada: el checkpoint a 2 bits (2.04 bits/peso medidos) permite ejecutar el modelo en GPUs de gama baja o incluso en CPU, sacrificando calidad de perplejidad a cambio de memoria.
- Servicios con presupuesto de memoria variable: al poder cambiar entre 2, 3 y 4 bits sin recargar pesos, un servidor puede adaptar la precisión según la carga o el SLA de calidad de cada petición.
- Prototipado rápido de asistentes conversacionales: el modelo base Instruct está orientado a diálogo y su tamaño reducido permite iterar en local con requisitos mínimos.
- Evaluación de técnicas de cuantización: investigadores que comparan métodos (GPTQ, AWQ, etc.) pueden usar este checkpoint como referencia reproducible del método DbyD con métricas de perplejidad publicadas.
- Fine-tuning ligero sobre modelos cuantizados: al cargarse con `load_dbyd` y mantener los pesos a 4 bits, sirve como punto de partida para experimentos de ajuste con presupuesto reducido.
- Inferencia en entornos de CI/CD o pruebas automatizadas: el tamaño de 0.5 GB del repositorio y la baja huella de memoria facilitan ejecutar pruebas de generación de texto en runners con recursos limitados.

## Benchmarks y rendimiento

Perplejidad publicada en la model card (contexto 4096, valores más bajos son mejores):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13.06 | 17.41 |
| 4 | 4.08 | 13.77 | 18.86 |
| 3 | 3.06 | 16.26 | 22.85 |
| 2 | 2.04 | 33.30 | 48.33 |

Los datos provienen de una única ejecución según el autor. No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); el artículo de arXiv:2606.12876 incluye métricas adicionales y comparaciones con métodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.1 GB de pesos a 2 bits (317M × 2.04 bits), 0.12 GB a 3 bits y 0.16 GB a 4 bits, más el overhead de activaciones y KV cache para contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Opciones de despliegue: el código de carga está en el repositorio GitHub liza-babaoglu/Drop-by-Drop (`load_dbyd` con `bits` y `max_bits`), usando transformers; las etiquetas del Hub indican compatibilidad con text-generation-inference y endpoints. No se indica soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT | 317M | 4096 | 2/3/4 bits (any-precision) | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | 32K (según modelo base) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-0.5B (GPTQ, AWQ) | 0.5B | según base | 4 u 8 bits fijos | Apache 2.0 | Hugging Face |

La diferencia clave frente a cuantizaciones estándar es la precisión variable en un único checkpoint; frente al modelo base, el coste es la degradación de perplejidad (13.06 a 4 bits frente a 13.77 en WikiText-2). No se dispone de comparativas de rendimiento en tareas con otros métodos en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad a 2 bits se degrada notablemente (33.30 en WikiText-2 frente a 13.06 en FP16); 2 bits debe considerarse una opción de emergencia por memoria, no de calidad.
- Los resultados publicados provienen de una única ejecución; la reproducibilidad no está garantizada.
- El modelo hereda los sesgos y riesgos de alucinación de Qwen2.5-0.5B-Instruct, un modelo pequeño con capacidad de razonamiento limitada.
- Los idiomas soportados no están documentados en la ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- La carga requiere código externo del repositorio GitHub (no es un `AutoModelForCausalLM` estándar), lo que añade una dependencia de mantenimiento.
- Licencia Apache 2.0: permite uso comercial, pero los pesos han sido modificados por cuantización y conviene conservar la atribución al modelo base y al método.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido en esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio GitHub del método: https://github.com/liza-babaoglu/Drop-by-Drop
- Artículo (ICLR 2027): https://arxiv.org/abs/2606.12876
