# IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored es una cuantización mixta de precisión del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario IndrasMirror. Se trata de una versión densa de 30 000 millones de parámetros y 52 capas, con una longitud de contexto declarada de 1 millón de tokens, orientada a tareas de imagen-texto-a-texto (visión y lenguaje). El autor la distribuye en formato GGUF combinado con codificación EXL3 (trellis) en un directorio sidecar, con el objetivo de reducir el peso a unos 16 GB y permitir su despliegue en GPUs de consumo de 24 GB con margen para contexto largo.

La ficha corresponde a un repositorio en construcción: en el momento de la consulta no había pesos descargables y la model card indica explícitamente que la cuantización se está generando. La propuesta técnica es relevante porque combina dos esquemas de compresión (tipos XQ de GGUF y EXL3 trellis) elegidos tensor a tensor mediante una ejecución de calibración sobre el modelo original, además de un adaptador de "uncensored" aplicado en tiempo de ejecución en lugar de integrarse en los pesos. El modelo base se distribuye bajo licencia Apache 2.0 y está etiquetado únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, según la model card) |
| Parámetros totales | 30 000 millones (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 000 000 de tokens (declarada para el modelo base) |
| Tipos de cuantización | Mixta: tipos XQ de GGUF y EXL3 trellis, seleccionados por tensor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + tensores EXL3 en carpeta sidecar (no cargable solo con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30 000 millones de parámetros con 52 capas y una ventana de contexto declarada de 1 millón de tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación principal de esta publicación es el esquema de cuantización XQ-EXL3: cada matriz de proyección recibe un tipo XQ (GGUF) o una codificación EXL3 trellis, eligiendo la opción que menor pérdida introduce para su tamaño, decisión tomada por tensor a partir de una ejecución de calibración sobre el modelo sin modificar. El resultado declarado es un peso de aproximadamente 16 GB. La componente "uncensored" se implementa como adaptador en tiempo de ejecución, de modo que el modelo sin modificar sigue accesible con un simple interruptor. La ejecución requiere el runtime Xolotl (`xolotl-glimmer`), ya que los tensores EXL3 residen en una carpeta sidecar junto al GGUF.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 1 millón de tokens (según el modelo base).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte de visión.
- Razonamiento y generación de código: capacidades esperables del modelo base, aunque no se documentan benchmarks específicos en la información disponible.
- Modo "uncensored" mediante adaptador en tiempo de ejecución, reversible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Optimización para GPU de consumo mediante cuantización mixta de ~16 GB.

## Casos de uso

- Asistente visual en GPU de consumo: el peso de ~16 GB permite cargar el modelo en una tarjeta de 24 GB (por ejemplo, RTX 4090) dejando margen para caché KV y contexto extendido, lo que habilita conversaciones imagen-texto en equipos de sobremesa.
- Análisis de documentos largos con imágenes: la ventana de 1 millón de tokens del modelo base permite procesar informes extensos con figuras intercaladas en una sola pasada, útil para extracción de información y resumen.
- Investigación sobre cuantización: el repositorio sirve como referencia reproducible del método XQ-EXL3, con métricas anunciadas de KL, acuerdo top-1 y NLL frente al modelo BF16, lo que lo convierte en material de estudio para quienes evalúan esquemas de compresión mixta.
- Evaluación de adaptadores de desinhibición: al aplicar el modo "uncensored" como adaptador en tiempo de ejecución, permite comparar el comportamiento del modelo con y sin el adaptador en el mismo entorno, útil en estudios de seguridad y alineación.
- Prototipado de agentes visuales: el pipeline `image-text-to-text` sirve para construir agentes que interpretan capturas de pantalla o diagramas y generan acciones, siempre que el runtime Xolotl esté disponible.
- Despliegue en entornos con restricciones de memoria: la reducción a ~16 GB facilita la inferencia en estaciones de trabajo con una única GPU, frente a los requisitos del modelo BF16 de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card anuncia que se medirá la calidad frente al modelo BF16 mediante KL, acuerdo top-1 y NLL de siguiente token, así como en las tareas de agente Gauntlet, comparando con un Q4_K_M simple, pero no incluye cifras en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para los pesos cuantizados, más la caché KV; con contexto muy largo la memoria adicional puede ser considerable.
- GPU recomendadas: tarjetas de 24 GB o más (RTX 4090, RTX 3090, A6000, A100, H100). El autor indica explícitamente que cabe en una GPU de 24 GB con margen para contexto largo.
- GPU de consumo: sí, en modelos de 24 GB; no se garantiza en tarjetas de 16 GB o menos.
- Opciones de despliegue: runtime Xolotl (`xolotl-glimmer`). llama.cpp por sí solo no puede cargar el archivo, porque los tensores EXL3 están en una carpeta sidecar. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored | 30B (denso) | 1M (base) | Apache 2.0 | GGUF + EXL3 sidecar | En construcción, sin pesos |
| Muse-Glimmer-1.5-30B (base) | 30B (denso) | 1M | Apache 2.0 | No disponible en la información | Disponible en HF |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored | No disponible | No disponible | No disponible | GGUF + EXL3 | Mismo autor, misma receta |

La comparativa se limita al modelo base y a la publicación previa del mismo autor que emplea la misma receta XQ-EXL3; no hay datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos descargables en el momento de la consulta: la model card indica "Nothing to download yet" y que la cuantización está en construcción.
- El modelo solo está etiquetado en inglés; el rendimiento en otros idiomas no está garantizado.
- La versión "uncensored" elimina o reduce las barreras de seguridad del modelo base, lo que incrementa el riesgo de generar contenido dañino o inapropiado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- La cuantización mixta introduce pérdida de precisión frente al BF16; el autor anuncia métricas de evaluación, pero aún no están publicadas.
- No es cargable con llama.cpp estándar: requiere el runtime Xolotl y la carpeta sidecar con los tensores EXL3, lo que limita la portabilidad del despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador "uncensored" y el modelo base deben verificarse por separado en cuanto a condiciones de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Publicación previa con la misma receta: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Runtime Xolotl: https://github.com/Indras-Mirror/Xolotl
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
