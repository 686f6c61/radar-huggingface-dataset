# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantización en formato BFP4 (block floating point de 4 bits, tipo `bfloat4_b`) del modelo Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, una variante sin censura del Qwen3.6-35B-A3B original de Qwen, adaptada por el usuario HauhauCS y posteriormente convertida por hletrd para el stack Tenstorrent (Tensix / tt-metal / TTNN). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos MoE dispersos de gran tamaño pero coste de inferencia reducido.

La relevancia de esta ficha radica en dos factores: por un lado, la variante "Uncensored" elimina o relaja los filtros de seguridad del modelo original, lo que interesa a desarrolladores que necesitan un modelo sin rechazos para investigación, análisis de contenido sensible o aplicaciones con políticas propias; por otro lado, la cuantización BFP4 y el formato Tenstorrent lo orientan a despliegue en hardware acelerador de Tenstorrent (tarjetas Tensix), no en GPU convencionales, lo que condiciona fuertemente los requisitos de hardware.

El repositorio está marcado como acceso restringido (gated) en Hugging Face y su tamaño es de 69,3 GB, coherente con pesos de un modelo de 35B en 4 bits más metadatos y ficheros auxiliares. No se dispone de datos publicados sobre idiomas soportados, benchmarks ni detalles del entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tag `qwen3_5_moe` |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (block floating point, `bfloat4_b`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados BFP4, stack Tenstorrent TTNN) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de la familia Qwen3.6, con 35B parámetros totales y aproximadamente 3B activos por token. Esta configuración permite un coste de cómputo por token cercano al de un modelo denso de ~3B, manteniendo la capacidad representacional de un modelo de 35B. La variante HauhauCS-Aggressive introduce ajustes orientados a eliminar comportamientos de rechazo (uncensored), presumiblemente mediante fine-tuning sobre datasets sin filtrado de seguridad; no se dispone de detalles sobre el dataset, número de tokens ni si se empleó RLHF o DPO.

La conversión de hletrd aplica cuantización BFP4 (block floating point de 4 bits con exponente compartido por bloque) y empaqueta los pesos para el stack Tenstorrent: tt-metal, TTNN y el runtime Tensix. Esta cuantización reduce el peso del modelo a aproximadamente 4 bits por parámetro, pero está diseñada para ejecutarse en aceleradores Tenstorrent (tensores Tensix), no en CUDA. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal en este repositorio.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento multi-paso y modo "thinking" (heredado del modelo base Qwen3.6, no verificado en esta variante).
- Generación de código y matemáticas (capacidades típicas del modelo base Qwen3.6, no verificadas en esta cuantización).
- Capacidad image-text-to-text declarada en los tags del repositorio (entrada multimodal imagen+texto), aunque no se detalla el soporte efectivo tras la cuantización BFP4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (campo de idiomas vacío en el repositorio).
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo del Qwen3.6 original, lo que permite respuestas sin negativas ante contenido sensible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sin censura permite estudiar comportamientos de modelos ante prompts sensibles sin la interferencia de filtros de rechazo, útil para evaluar riesgos y calibrar políticas propias.
- Generación de contenido creativo sin restricciones editoriales: escritura de ficción, guiones o narrativa con temáticas adultas o violentas donde el modelo original rechazaría la petición.
- Análisis de contenido sensible en pipelines de moderación: usar el modelo para clasificar o resumir material que otros modelos censurados se negarían a procesar, con supervisión humana posterior.
- Despliegue en hardware Tenstorrent: el formato BFP4 y el stack TTNN permiten ejecutar el modelo en tarjetas Tensix (por ejemplo, Wormhole o Blackhole) para inferencia de bajo consumo en entornos de borde o servidores dedicados.
- Asistente conversacional con contexto multimodal: el tag image-text-to-text sugiere uso en tareas de descripción de imágenes o diálogo sobre imágenes, siempre que la cuantización BFP4 preserve la torre visual (no verificado).
- Prototipado de agentes y tool calling: si el modelo base conserva las capacidades de function calling de Qwen3.6, podría integrarse en flujos de agentes; requiere validación empírica previa.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad de BFP4 frente a FP16/BF16 en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU convencionales; el formato BFP4 está empaquetado para el stack Tenstorrent (TTNN / tt-metal), no para CUDA. El tamaño del repositorio es de 69,3 GB, lo que da una cota superior del espacio en disco necesario.
- GPU recomendadas: no aplica; el modelo está orientado a aceleradores Tenstorrent (Tensix), no a A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no, ni por formato (BFP4/TTNN) ni por tamaño (35B parámetros totales).
- Opciones de despliegue: runtime Tenstorrent (tt-metal, TTNN) sobre hardware Tensix; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Gated en HF, formato Tenstorrent | Cuantización BFP4 para Tensix |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos | no disponible | Apache 2.0 (heredada) | HF | Modelo base sin cuantizar para GPU |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | HF | Modelo original con filtros de seguridad |

## Limitaciones y advertencias

- La variante "Uncensored" elimina los filtros de rechazo del modelo original; puede generar contenido sensible, ofensivo o inseguro sin advertencia, lo que exige supervisión humana y políticas de uso claras en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad para esta cuantización; la cuantización a 4 bits (BFP4) puede degradar la precisión en tareas de razonamiento y matemáticas respecto al modelo en BF16.
- La cuantización BFP4 está diseñada para el stack Tenstorrent; no es directamente ejecutable en GPU CUDA ni en herramientas estándar como llama.cpp o vLLM, lo que limita su portabilidad.
- El repositorio está marcado como acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni benchmarks; cualquier decisión de producción debe basarse en evaluación empírica propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante sin censura pueden arrastrar obligaciones o consideraciones éticas adicionales no reflejadas en la licencia.
- El recuento de parámetros (35B totales / ~3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (sin cuantizar): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Stack Tenstorrent (tt-metal): https://github.com/tenstorrent/tt-metal
