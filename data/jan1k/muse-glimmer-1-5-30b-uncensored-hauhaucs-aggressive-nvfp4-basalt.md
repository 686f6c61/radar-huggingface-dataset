# jan1k/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt es un paquete de pesos cuantizados en formato NVFP4 `.basalt` derivado del modelo multimodal HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16, publicado por el usuario jan1k. No es un modelo entrenado desde cero, sino una conversión de cuantización a 4 bits en formato NVFP4 orientada a GPUs Blackwell, que empaqueta en un único archivo de aproximadamente 19,31 GB el decodificador de texto cuantizado, el vision tower de Meta, el tokenizador y un borrador especulativo DFlash-2 de Meta.

El paquete resuelve el problema de desplegar un modelo multimodal de 30.000 millones de parámetros con requisitos de memoria reducidos y con decodificación especulativa integrada, algo especialmente relevante para entornos con GPUs Blackwell donde NVFP4 ofrece aceleración nativa. Se publican dos variantes de cuantización: una con escalas de bloque UE4M3 optimizadas por error cuadrático medio (MSE) y otra con GPTQ calibrado por activaciones.

La relevancia actual radica en la combinación de cuantización de 4 bits, multimodalidad (image-text-to-text), decodificación especulativa incluida en el propio archivo y una variante "uncensored" con ajuste agresivo, lo que lo hace interesante para investigación en alineación y para despliegues con restricciones de VRAM. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creó el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + vision tower de Meta); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (UE4M3 block-scale, MSE-optimal; GPTQ con Cholesky inverse Hessian y calibracion en ultrachat_200k) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other" en metadatos) |
| Formato de pesos | Basalt (`.basalt`), 2 archivos de ~19,31 GB cada uno; el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30.000 millones de parámetros con pipeline image-text-to-text, que combina un decodificador de texto con un vision tower de Meta. El paquete incluye además un borrador especulativo DFlash-2 de Meta en NVFP4, lo que permite decodificación especulativa sin cargar un modelo auxiliar separado. Los detalles concretos de la arquitectura interna (número de capas, dimensiones, mecanismo de atención) no están disponibles en la información proporcionada.

El proceso de cuantización se realizó con la herramienta `jesdga95/basalt` (`tools/convert/convert.py`) y ofrece dos variantes: una MSE-optimal con escalas de bloque UE4M3 NVFP4 (error relativo medio ~0,083) y otra GPTQ con calibración por activaciones usando el conjunto `ultrachat_200k`. No se dispone de información sobre el entrenamiento original del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La variante "Uncensored-HauhauCS-Aggressive" sugiere un ajuste de alineación reducido o modificado, pero no se detallan los métodos empleados.

## Capacidades

- Generación de texto multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Razonamiento y generación de texto en general, heredados del modelo base de 30B.
- Decodificación especulativa integrada mediante el borrador DFlash-2 incluido en el paquete, orientada a reducir latencia.
- Cuantización NVFP4 optimizada para GPUs Blackwell.
- Variante "uncensored" con ajuste agresivo, pensada para reducir rechazos en generación.
- Soporte de tool calling, agentes, modo thinking o capacidades de audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en alineación y seguridad: la variante uncensored permite estudiar el comportamiento de modelos con restricciones reducidas, comparando respuestas frente a versiones alineadas en tareas de evaluación de sesgos y rechazos.
- Despliegue multimodal con VRAM limitada: el empaquetado NVFP4 de ~19,31 GB permite cargar un modelo de 30B con visión en GPUs Blackwell de gama alta con menos memoria que la versión BF16, útil para prototipos de descripción de imágenes o VQA.
- Inferencia de baja latencia: el borrador DFlash-2 incluido en el mismo archivo permite activar decodificación especulativa sin gestionar un modelo draft separado, adecuado para servicios interactivos donde importa el tiempo por token.
- Evaluación de técnicas de cuantización: al publicarse dos variantes (MSE y GPTQ) con checksums SHA-256, es un caso práctico para comparar degradación de calidad entre métodos de cuantización NVFP4 sobre el mismo modelo base.
- Pipelines de visión-lenguaje en investigación: el pipeline image-text-to-text permite tareas de captioning, respuesta a preguntas sobre imágenes y extracción de información de documentos escaneados en entornos de laboratorio.
- Benchmarking de hardware Blackwell: la combinación NVFP4 más decodificación especulativa sirve para medir throughput y latencia de kernels NVFP4 en GPUs Blackwell frente a formatos como FP8 o BF16.
- Generación de contenido sin filtros restrictivos en entornos controlados: la variante uncensored puede emplearse en experimentos de escritura creativa o generación de datos sintéticos donde se requiere menor tasa de rechazo, siempre bajo revisión de licencia y políticas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada archivo `.basalt` ocupa ~19,31 GB, por lo que se necesita al menos esa cantidad de VRAM más overhead de contexto y activaciones; una estimación razonable es de 22 a 26 GB según longitud de contexto.
- GPU recomendadas: GPUs Blackwell con soporte nativo NVFP4 (por ejemplo, serie B200/RTX 50), ya que el formato está orientado a esa arquitectura; el tag "blackwell" confirma esta orientación.
- Compatibilidad con GPUs consumer: no disponible de forma explícita; las RTX 50 (Blackwell) serían las candidatas naturales, pero no se confirma en la información.
- Opciones de despliegue: librería `basalt` (según `library_name: basalt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; se espera mejora por la decodificación especulativa DFlash-2, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt | 30B | no disponible | Basalt NVFP4 | apache-2.0-with-hauhaucs-attribution | Multimodal, uncensored, DFlash-2 incluido |
| HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16 | 30B | no disponible | BF16 | no disponible | Modelo base sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | Variante NVFP4 de Meta referenciada como base |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | NVFP4 | no disponible | Modelo asistente/draft de Meta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión; el error relativo medio reportado para la variante MSE es ~0,083, lo que puede degradar tareas sensibles a precisión numérica.
- La variante "Uncensored" y el ajuste "Aggressive" implican una reducción de filtros de seguridad; puede generar contenido inapropiado y requiere supervisión en producción.
- La licencia es "apache-2.0-with-hauhaucs-attribution" (etiquetada como "other"), con requisito de atribución a HauhauCS; conviene revisar los términos exactos antes de uso comercial.
- El formato `.basalt` y la dependencia de la librería `basalt` limitan la portabilidad frente a formatos estándar como GGUF o safetensors.
- La orientación a GPUs Blackwell restringe el despliegue en hardware anterior.
- No hay información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- No se han publicado benchmarks que permitan verificar la calidad tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt
- Modelo base BF16: https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Herramienta de conversión Basalt: https://github.com/jesdga95/basalt
