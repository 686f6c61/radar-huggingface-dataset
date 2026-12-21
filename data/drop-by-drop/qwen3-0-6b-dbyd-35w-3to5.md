# Drop-by-Drop/Qwen3-0.6B-DbyD-35W-3to5

## Resumen

Qwen3-0.6B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen3-0.6B de Alibaba, publicado por el proyecto Drop-by-Drop (DbyD). Su característica principal es que implementa una cuantización aditiva de precisión variable: un único conjunto de pesos puede ejecutarse a 3, 4 o 5 bits por peso sin necesidad de recuantizar, ya que las precisiones menores son prefijos de las mayores. El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parámetros con capacidad conversacional y de razonamiento.

La relevancia de esta ficha radica en que ilustra una técnica emergente de cuantización multi-bitwidth que permite adaptar el coste computacional en tiempo de ejecución sin duplicar checkpoints. El checkpoint ocupa 0,6 GB en el repositorio y sus pesos completos suman 433.537.024 parámetros según los metadatos del Hub. El método procede del artículo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) |
| Parametros totales | 433.537.024 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 (contexto de evaluacion; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso con codebooks aditivos de 8 bits; FP16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso. Sobre él se aplica una cuantización aditiva con 5 codebooks aditivos de códigos de 8 bits y grupos de 8 pesos. Se emplea una rotación Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atípicos antes de cuantizar. La calibración se realizó sobre WikiText-2 train (1024 secuencias de 4096 tokens) y es únicamente capa por capa, sin ajuste fino end-to-end.

La innovación clave es la propiedad de prefijo: los pesos cuantizados a 3 bits son un prefijo de los de 4 bits, y estos de los de 5 bits, lo que permite cambiar la precisión en tiempo de ejecución mediante `set_bits()` sin recargar el modelo. El checkpoint se carga con la librería `hf.dbyd_hf` del repositorio GitHub del proyecto.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas básicas heredadas del modelo base Qwen3-0.6B.
- Generación de código (capacidad del base Qwen3, no verificada específicamente en este checkpoint).
- Ejecución a precisión variable (3, 4 o 5 bits) con cambio dinámico sin recarga.
- Compatible con text-generation-inference y endpoints (según tags del Hub).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo con presupuesto de VRAM ajustado: al ejecutarse a 3 bits, el checkpoint reduce el uso de memoria frente a FP16, permitiendo inferencia en tarjetas de gama media.
- Servicios con presupuesto de latencia variable: el cambio dinámico entre 3, 4 y 5 bits permite degradar la precisión bajo carga alta y recuperarla cuando hay holgura, sin recargar pesos.
- Prototipado de investigación en cuantización multi-bitwidth: sirve como referencia reproducible para comparar perplejidad entre precisiones en un mismo checkpoint.
- Evaluación de trade-offs precisión/calidad en pipelines de generación de texto: la tabla de perplejidad publicada permite seleccionar el nivel de bits según la tolerancia de calidad.
- Inferencia en entornos con almacenamiento limitado: un único checkpoint de 0,6 GB cubre tres configuraciones de precisión, simplificando la gestión de artefactos.
- Integración en pipelines de transformers: al usar el formato safetensors y la librería estándar, puede incorporarse a flujos existentes con el cargador `load_dbyd`.

## Benchmarks y rendimiento

Perplejidad medida a contexto 4096 (menor es mejor), según la model card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 19,17 | 23,83 |
| 5 | 5,09 | 19,80 | 24,51 |
| 4 | 4,07 | 23,24 | 27,94 |
| 3 | 3,06 | 45,64 | 50,52 |

Los datos provienen de una única ejecución; la model card remite al artículo para la varianza entre ejecuciones y comparaciones con métodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en 5 bits, ~0,5 GB en 4 bits y ~0,4 GB en 3 bits para los pesos, más overhead de activaciones y contexto (no cuantificado en la información disponible).
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, cabe en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores (estimación por tamaño, no confirmada por el autor).
- Opciones de despliegue: transformers con el cargador `hf.dbyd_hf`; tags indican compatibilidad con text-generation-inference y endpoints. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-DbyD-35W-3to5 | 433,5 M | 4096 (evaluacion) | 3/4/5 bits dinámicos | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | ~0,6 B | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-0.6B (p. ej. GPTQ/AWQ) | ~0,6 B | no disponible | fija (4 u 8 bits) | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a cuantizaciones estándar es la precisión variable en un solo checkpoint; el coste es que a 3 bits la perplejidad aumenta notablemente (45,64 frente a 19,17 en FP16).

## Limitaciones y advertencias

- A 3 bits la degradación de perplejidad es sustancial (WikiText-2 pasa de 19,17 a 45,64), por lo que ese nivel debe usarse solo cuando la calidad sea secundaria.
- Los resultados de perplejidad proceden de una única ejecución; existe varianza no cuantificada en la model card.
- Requiere código externo (`hf.dbyd_hf` del repositorio GitHub) para cargar el modelo; no funciona con `AutoModelForCausalLM` estándar.
- No se especifican idiomas soportados ni capacidades de tool calling o agentes en la información disponible.
- Riesgo de alucinación inherente a un modelo base de 0,6 B parámetros; no apto para tareas de alta fiabilidad sin validación.
- La calibración se hizo solo capa por capa, sin ajuste fino end-to-end, lo que puede limitar la recuperación de calidad en dominios distintos de WikiText-2.
- Licencia Apache 2.0 permite uso comercial, pero los pesos fueron modificados por cuantización; conviene citar el artículo si se usa el método.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-0.6B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio GitHub: https://github.com/liza-babaoglu/Drop-by-Drop
- Artículo (arXiv): https://arxiv.org/abs/2606.12876
