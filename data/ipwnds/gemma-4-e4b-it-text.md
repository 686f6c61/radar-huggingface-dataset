# iPwnds/gemma-4-E4B-it-text

## Resumen

gemma-4-E4B-it-text es una derivación text-only del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario iPwnds en Hugging Face. El autor ha eliminado los codificadores de visión y audio del modelo original y ha guardado únicamente el modelo de lenguaje bajo la clase `Gemma4ForCausalLM` de transformers. Según la model card, los pesos de texto no se han modificado respecto al modelo base, por lo que se trata de una redistribución recortada, no de un fine-tuning.

El interés práctico de esta variante es que reduce el tamaño del repositorio y simplifica el despliegue cuando solo se necesita generación de texto: elimina las dependencias de los módulos de visión y audio y permite cargar el modelo con `AutoModelForCausalLM` estándar. El repositorio ocupa 15,1 GB y contiene 7.518.069.034 parámetros según los safetensors publicados, un dato que no encaja con la nomenclatura "E4B" del modelo base y que conviene verificar antes de usarlo en producción.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, pero al ser una derivación de un modelo de Google es recomendable contrastar las condiciones del modelo base original. El modelo se publicó el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma4ForCausalLM), derivado del modelo multimodal gemma-4-E4B-it sin codificadores de vision ni audio |
| Parametros totales | 7.518.069.034 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es una versión recortada del gemma-4-E4B-it de Google. El autor indica que se han eliminado los encoders de visión y audio y que el language model se ha exportado como `Gemma4ForCausalLM`, manteniendo los pesos de texto sin cambios. No se trata, por tanto, de un entrenamiento nuevo ni de un fine-tuning: no hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO específicas de esta variante.

La arquitectura subyacente es la del modelo Gemma 4 de Google, un transformer decoder-only con atención por bloques y soporte nativo de tool calling en la familia, aunque la model card de esta derivación no detalla innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). Al haberse eliminado los módulos multimodales, el grafo computacional se simplifica y el modelo puede cargarse con la API estándar de transformers para modelos causales de texto.

## Capacidades

- Generación de texto conversacional en formato chat, heredado del modelo instruct original.
- Razonamiento y respuesta a instrucciones, siempre que el modelo base las soporte.
- Generación de código y matemáticas, en la medida en que el modelo base las tenga.
- Soporte de tool calling y function calling (capacidad del modelo base, no verificada en esta derivación).
- Capacidades multilingües: no disponibles en la información del repo.
- Sin capacidades de visión ni audio: los encoders correspondientes se han eliminado explícitamente.
- No se documenta modo thinking ni etiquetas think en esta variante.

## Casos de uso

- Despliegue de chat de texto en producción: al cargarse con `AutoModelForCausalLM` y no incluir módulos multimodales, reduce dependencias y facilita pipelines de inferencia solo texto.
- Integración en aplicaciones de atención al cliente: el modelo puede gestionar conversaciones multi-turno si el contexto del base es suficiente, sin coste de cargar encoders de imagen o audio.
- Generación de código en asistentes IDE: la variante text-only simplifica el empaquetado en entornos donde no se necesita visión.
- Prototipado rápido con transformers: la API estándar permite sustituir el modelo base multimodal por esta versión sin cambiar el código de inferencia.
- Fine-tuning posterior solo texto: al estar en safetensors y con licencia Apache 2.0, sirve como punto de partida para ajustes específicos de dominio.
- Evaluación comparativa de modelos de texto: permite medir el impacto de eliminar los módulos multimodales frente al gemma-4-E4B-it original.
- Servicio de resumen y extracción de información: uso general de generación de texto en pipelines documentales donde no hay imágenes ni audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones teóricas, no verificadas para este repo).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs de 16 GB para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo según la model card), vLLM y TGI previsiblemente compatibles al ser safetensors estándar; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iPwnds/gemma-4-E4B-it-text | 7.518.069.034 | no disponible | No (recortado) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible | Sí (vision y audio) | según modelo base | Hugging Face (modelo base) |
| Otros Gemma 4 text-only de la comunidad | no disponible | no disponible | No | variable | no disponible |

La comparativa directa más relevante es con el modelo base google/gemma-4-E4B-it: esta variante elimina visión y audio a cambio de un despliegue más ligero y una API de carga estándar. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Es una derivación no oficial de un modelo de Google; no hay garantía de mantenimiento ni soporte.
- Los pesos de texto se declaran sin cambios, pero no se aportan verificaciones de equivalencia frente al modelo base.
- El recuento de parámetros (7,5 mil millones) no concuerda con la nomenclatura "E4B" del modelo base; conviene validar el modelo antes de usarlo en producción.
- Sin capacidades de visión ni audio por diseño; no apto para tareas multimodales.
- Idiomas soportados no documentados en esta variante.
- Posible riesgo de alucinación y sesgos heredados del modelo base, no evaluados aquí.
- Licencia Apache 2.0 declarada, pero debe contrastarse con las condiciones del modelo base de Google para uso comercial.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso en producción.
- No se publican cuantizaciones GGUF ni versiones optimizadas para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iPwnds/gemma-4-E4B-it-text
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
