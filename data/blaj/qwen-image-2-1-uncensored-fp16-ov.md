# blaj/Qwen-Image-2.1-Uncensored-fp16-ov

## Resumen

Regular Uncensored Image 2.1 OpenVINO FP16 es una conversión a formato OpenVINO del modelo de difusión texto-a-imagen Qwen-Image-2.1, publicada por el usuario blaj. El paquete incluye un transformer de difusión en FP16 y dos codificadores de prompt también en FP16, derivados estos últimos del modelo pottokao/Qwen-Image-2.1-Text-Encoder-Heretic, una variante del codificador de texto original con las capas de rechazo eliminadas. El codificador de visión y el VAE se mantienen como los componentes INT8 sin modificar de la release original.

La relevancia de esta ficha es doble: por un lado, documenta una conversión específica para inferencia sobre hardware Intel mediante OpenVINO y Optimum Intel, lo que permite ejecutar el modelo en GPUs integradas y aceleradores Intel sin depender de CUDA; por otro, incorpora un codificador de prompt modificado que elimina los mecanismos de rechazo del modelo base, lo que cambia sustancialmente el perfil de seguridad y de uso aceptable.

El modelo resuelve generación de imágenes a partir de descripciones textuales y edición de imágenes con una referencia visual, con un rendimiento declarado de aproximadamente 0,4 segundos por paso en texto-a-imagen y 0,5 segundos por paso en edición con referencia única, medido a 256x256 con ocho pasos en GPU Intel. La licencia es de tipo research (qwen-research), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image) con codificador de prompt y codificador de visión; exportado a OpenVINO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (transformer de difusión y codificadores de prompt); INT8 (codificador de visión y VAE) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | OpenVINO IR (exportado con Optimum Intel); pesos fuente convertidos a FP16 antes de la exportación |
| Tamano del repositorio | 45,4 GB |
| Modelo base | Qwen/Qwen-Image-2.1 (commit d26bb61231c349cf6b7896fa83353113880e1ba3) y pottokao/Qwen-Image-2.1-Text-Encoder-Heretic (commit 047e54342fc4bfcd2addd54049db9c90bb74731e) |
| Pipeline | text-to-image (con soporte de edición referencia-a-imagen) |
| Libreria | openvino (Optimum Intel OVDiffusionPipeline) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen-Image-2.1, un modelo de difusión para generación de imágenes que combina un transformer de difusión con un codificador de prompt de tipo texto y un codificador de visión, más un VAE para la decodificación a píxeles. En esta conversión concreta, el transformer de difusión y los dos codificadores de prompt se exportan en FP16, mientras que el codificador de visión y el VAE permanecen en INT8 tal como venían en la release original. Los dos codificadores de prompt se han trazado de forma independiente, lo que permite cargar uno u otro según el modo de uso (texto-a-imagen o edición) y liberar memoria entre modos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base Qwen-Image-2.1, ya que la model card proporcionada no los detalla. La modificación principal respecto al modelo original es la sustitución del codificador de texto por la variante Heretic, que elimina las capas de rechazo del codificador original; esta modificación no afecta al transformer de difusión ni al VAE, que se mantienen sin cambios. La exportación se realizó con Optimum Intel, con conversión previa de los pesos fuente a FP16.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) en un solo paso de inferencia.
- Edición de imágenes con una referencia visual (reference editing / PE-I2I), con control de resolución de salida mediante los parámetros `output_resolution`, `width` y `height`.
- Dos codificadores de prompt independientes, uno para texto-a-imagen y otro para edición, que pueden cargarse y liberarse por separado para ajustar el uso de memoria.
- Ejecución sobre hardware Intel mediante OpenVINO y Optimum Intel, con compilación diferida (`compile=False`) y precisión de inferencia configurable (`INFERENCE_PRECISION_HINT=f16`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de ilustraciones para prototipos de producto: el modelo permite obtener imágenes a partir de descripciones textuales en hardware Intel sin GPU dedicada, lo que encaja en entornos de diseño con equipos de sobremesa o portátiles con gráficos integrados.
- Edición de imágenes con referencia visual en flujos de retoque: la variante PE-I2I permite tomar una imagen de referencia y aplicar modificaciones guiadas por texto, útil para variaciones de estilo o composición en estudios pequeños.
- Pruebas de concepto de pipelines de difusión sobre OpenVINO: sirve como banco de pruebas para validar el rendimiento de un transformer de difusión en FP16 sobre GPU Intel antes de invertir en infraestructura.
- Investigación sobre alineación y rechazo en modelos generativos: al incorporar un codificador de prompt sin capas de rechazo, permite estudiar el efecto de estas capas en la salida del modelo, siempre en el marco de la licencia de investigación.
- Generación de material visual para entornos aislados o sin conectividad: al ejecutarse localmente con OpenVINO, puede desplegarse en máquinas sin acceso a servicios en la nube, útil en laboratorios con requisitos de confidencialidad.
- Evaluación comparativa de codificadores de texto en difusión: los dos codificadores trazados de forma independiente permiten comparar el comportamiento del codificador original frente al modificado manteniendo el mismo transformer de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento declarada es la velocidad de denoising en GPU Intel: aproximadamente 0,4 segundos por paso en texto-a-imagen y 0,5 segundos por paso en edición con referencia única, medido a 256x256 con ocho pasos y excluyendo el primer paso por compilación diferida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 45,4 GB, por lo que se requiere espacio en disco equivalente y memoria suficiente para cargar el transformer de difusión en FP16 junto con el codificador de prompt y el VAE.
- GPU recomendadas: hardware Intel con soporte OpenVINO (GPU integradas Intel y aceleradores Intel Arc); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en el ecosistema Intel, siempre que se disponga de memoria suficiente para el transformer en FP16; la model card sugiere liberar los codificadores compilados tras el acondicionamiento si la memoria es escasa.
- Opciones de despliegue: Optimum Intel con `OVDiffusionPipeline`, `compile=False`, `device=GPU` e `INFERENCE_PRECISION_HINT=f16`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,4 s/paso en texto-a-imagen y 0,5 s/paso en edición con referencia única a 256x256 y ocho pasos en GPU Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-Uncensored-fp16-ov | no disponible | no disponible | qwen-research | OpenVINO IR (FP16/INT8) | Conversión para OpenVINO con codificador de prompt modificado |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | qwen-research | no disponible | Modelo base original, sin modificar |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | no disponible | no disponible | no disponible | no disponible | Codificador de texto modificado usado en esta conversión |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es de tipo research (qwen-research), lo que restringe el uso a investigación y evaluación; no se permite uso comercial sin revisar los términos de LICENSE, LICENSE-HERETIC y Notice.
- El codificador de prompt modificado elimina las capas de rechazo del modelo original, por lo que el modelo puede generar contenido que el modelo base rechazaría; esto incrementa el riesgo de producir material inapropiado, ofensivo o ilegal.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación visual ni limitaciones de idioma.
- El modelo está pensado para ejecutarse en hardware Intel con OpenVINO; no se garantiza su funcionamiento en otras plataformas sin conversión adicional.
- La memoria necesaria para cargar simultáneamente el transformer, el codificador de prompt y el codificador de visión puede ser elevada; la model card recomienda liberar los codificadores compilados tras el acondicionamiento si la memoria es escasa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan resultados de benchmarks que permitan evaluar la calidad de las imágenes generadas frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-Uncensored-fp16-ov
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador de texto modificado: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Optimum Intel (documentación de OpenVINO): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
