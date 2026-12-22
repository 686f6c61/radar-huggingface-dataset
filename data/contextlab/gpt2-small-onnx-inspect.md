# contextlab/gpt2-small-onnx-inspect

## Resumen

`contextlab/gpt2-small-onnx-inspect` es una exportación a ONNX del modelo GPT-2 small original de OpenAI (124 millones de parámetros), publicada por el usuario contextlab. Su particularidad es que el grafo ONNX no solo devuelve los logits de siguiente token, sino también valores intermedios de la red: embeddings, consultas/claves/valores de atención, matrices de pesos de atención, activaciones del feed-forward, salidas de cada bloque y resultados de logit lens en 13 puntos del recorrido. Los pesos no se han reentrenado.

El objetivo declarado es didáctico: servir de base a páginas web que muestran cómo funciona un transformer por dentro, ejecutándose en el navegador mediante Transformers.js sobre ONNX Runtime (WASM o WebGPU). Incluye tres interruptores de entrada (`use_positions`, `use_attention`, `use_feedforward`) que permiten desactivar componentes para observar su efecto, lo que lo convierte en una herramienta de interpretabilidad y docencia más que en un modelo de generación de producción.

Es relevante ahora porque permite inspeccionar el interior de un transformer real, no sintético, con cuantización de 8 bits en los pesos y una fidelidad medida alta frente a los pesos originales, todo dentro del navegador y con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), exportado como grafo ONNX |
| Parámetros totales | 124 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2 small); sin caché KV en el grafo exportado |
| Tipos de cuantización | Pesos en enteros de 8 bits con una escala por cada 128 pesos consecutivos (`MatMulNBits`); 16 de las 768 columnas del embedding de tokens y todos los embeddings posicionales en float16; sesgos, layer norm y cómputo en float32 |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo único con salidas internas), compatible con Transformers.js |

## Arquitectura y entrenamiento

La arquitectura subyacente es GPT-2 small: 12 bloques transformer decoder-only, dimensión de modelo 768, 12 cabezas de atención, dimensión de feed-forward 3072 y vocabulario de 50257 tokens. No se ha reentrenado: los pesos provienen de `openai-community/gpt2` y la exportación solo cambia el formato y añade salidas de inspección.

La innovación técnica está en la exportación: el grafo ONNX expone `logits` (1 × T × 50257), embeddings de token, posición y su suma, queries/keys/values por cabeza (1 × 12 × T × 64), pesos de atención (1 × 12 × T × T), salida de la proyección de atención, activaciones del MLP tras GELU (1 × T × 3072), salida de cada bloque y resultados de logit lens (`lens_probabilities`, `lens_tokens`, `lens_final_probabilities`, con forma 13 × T × 10). La cuantización usa `MatMulNBits` de 8 bits con escala por bloque de 128 pesos, y conserva en float16 las 16 columnas del embedding de tokens de mayor magnitud y todos los embeddings posicionales. La precisión medida frente a los pesos originales en aritmética de 64 bits, sobre 72 textos cortos de hasta 16 tokens con ONNX Runtime 1.32 en CPU, es de 0,4 puntos porcentuales de error medio en probabilidad de siguiente token (2,2 en el peor caso), mismo token más probable en 71 de 72 textos, 98,6% de coincidencia en la mejor predicción del logit lens y 0,29% de desviación media en la atención por cabeza (3,5% en el peor caso). No se midieron textos más largos.

## Capacidades

- Generación de texto autoregresiva con GPT-2 small (inglés), sin reentrenamiento.
- Inspección de valores internos: embeddings, queries/keys/values, pesos de atención, activaciones del MLP y salida de cada uno de los 12 bloques.
- Logit lens en 13 puntos (tras los embeddings y tras cada bloque), con los 10 tokens más probables y sus probabilidades.
- Interruptores de ablación por componente (`use_positions`, `use_attention`, `use_feedforward`) para estudiar el efecto de desactivar partes de la red; `use_feedforward` no afecta al primer bloque.
- Ejecución en navegador con Transformers.js 4.3.2 sobre `wasm` y `webgpu` (probado en Chrome).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- No incluye máscara de atención ni caché KV como entradas, por lo que no es apto para pipelines de generación de texto estándar.

## Casos de uso

- Visualización educativa del funcionamiento de un transformer: una página web puede cargar el modelo con Transformers.js y mostrar en tiempo real cómo evolucionan las predicciones de siguiente token tras cada bloque usando `lens_probabilities` y `lens_tokens`.
- Demostraciones de logit lens: comparar la distribución de los 10 tokens más probables en los 13 puntos de profundidad para ilustrar cómo el modelo refina su predicción capa a capa.
- Análisis de mecanismos de atención: extraer las matrices `Softmax_output_0` por cabeza y token para estudiar patrones de atención (copiar, atender al token anterior, etc.) en textos cortos.
- Ablaciones controladas en docencia o investigación: desactivar atención, posiciones o feed-forward con los interruptores de entrada y medir el impacto en los logits y en las salidas intermedias.
- Estudio de cuantización en transformers pequeños: comparar las salidas internas del grafo cuantizado a 8 bits con las del modelo original para evaluar el impacto de `MatMulNBits` en cada capa.
- Prototipado de herramientas de interpretabilidad en el navegador sin backend: al ejecutarse en WASM/WebGPU, permite crear demos interactivas que no requieren GPU ni servidor.
- Análisis de embeddings de token y posición: las salidas `wte`, `wpe` y su suma permiten estudiar la geometría de los embeddings de GPT-2 small directamente en el grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la exportación frente a los pesos originales en aritmética de 64 bits, medidas sobre 72 textos cortos de hasta 16 tokens con ONNX Runtime 1.32 en CPU:

| Medida | Resultado |
|---|---|
| Error máximo en probabilidad de siguiente token | 0,4 puntos porcentuales de media; 2,2 en el peor caso |
| Mismo token más probable | 71 de 72 textos |
| Misma mejor predicción en logit lens | 98,6% |
| Atención por cabeza sobre otros tokens | 0,29% de media; 3,5% en la peor cabeza y texto |

No se midieron textos más largos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer; en la práctica puede ejecutarse en CPU o en el navegador.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime y en navegador con WASM o WebGPU (probado en Chrome).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y también en CPU.
- Opciones de despliegue: Transformers.js 4.3.2 (WASM y WebGPU), ONNX Runtime (versión 1.30 o superior; la 1.21 de Node rechaza el archivo por `MatMulNBits` de 8 bits). No es compatible con pipelines de generación estándar de Transformers.js porque el grafo no acepta máscara de atención ni caché KV.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salidas internas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `contextlab/gpt2-small-onnx-inspect` | 124 M | 1024 tokens (sin caché KV en el grafo) | Sí (embeddings, atención, MLP, logit lens) | MIT | ONNX para Transformers.js |
| `openai-community/gpt2` | 124 M | 1024 tokens | No | MIT | PyTorch/safetensors |
| GPT-2 small en ONNX estándar (exportaciones de la comunidad) | 124 M | 1024 tokens | No | MIT | ONNX |

La diferencia principal frente a las exportaciones ONNX convencionales de GPT-2 small es la exposición de valores internos y los interruptores de ablación; en parámetros, contexto y licencia son equivalentes al modelo original.

## Limitaciones y advertencias

- No es un modelo de generación de producción: el grafo no acepta máscara de atención ni caché KV, por lo que los pipelines de generación de texto estándar no pueden usarlo.
- Solo inglés; hereda los sesgos y limitaciones del GPT-2 original descritos en su model card.
- Riesgo de alucinación propio de GPT-2 small, agravado por su tamaño reducido y su entrenamiento antiguo.
- Las métricas de fidelidad solo se midieron en textos de hasta 16 tokens; el comportamiento en secuencias más largas no está verificado.
- La cuantización a 8 bits introduce errores de hasta 2,2 puntos porcentuales en probabilidades de siguiente token y hasta 3,5% en atención en el peor caso.
- Requiere ONNX Runtime 1.30 o superior para `MatMulNBits` de 8 bits; versiones antiguas (como la 1.21 de Node) rechazan el archivo.
- Licencia MIT: uso comercial permitido, pero el modelo base conserva las advertencias de su model card original.
- El repositorio tiene pocas descargas (38) y ningún like, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/contextlab/gpt2-small-onnx-inspect
- Modelo base: https://huggingface.co/openai-community/gpt2
- Transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
