# kigimues/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una cuantización GGUF de un modelo de lenguaje y visión de gran escala derivado de la familia Qwen3.8-Flash-Next, publicada por el usuario kigimues sobre el trabajo de cuantización de ISTA-DASLab. Se trata de una variante "abliterated", es decir, con la dirección de rechazo eliminada del modelo, orientada a tareas de red-teaming y generación sin las restricciones de seguridad habituales. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con aproximadamente 176.900 millones de parámetros totales.

La relevancia de esta ficha radica en que combina tres elementos técnicos poco habituales: una cuantización aprendida (GSQ) con asignación de tipos por tensor bajo restricción de presupuesto (RCO), una operación de "abliteration" aplicada directamente sobre pesos ya cuantizados, y un pipeline declarado de image-text-to-text con ventana de contexto de 262.000 tokens. El repositorio ocupa 217,9 GB e incluye múltiples niveles de cuantización (IQ3_S, IQ3_XXS, IQ2_XS y Q2_0) con verificación blake2b por tensor.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y chino. No obstante, conviene señalar que el repositorio no presenta descargas ni interacciones en el momento de redactar esta ficha, y que parte de los metadatos (por ejemplo, los identificadores arXiv y la nomenclatura de la familia) no son verificables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 48 capas segun la model card |
| Parametros totales | 176.943.899.520 (aprox. 176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |
| Tamano del repositorio | 217,9 GB |
| Modelo base | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| Pipeline declarado | image-text-to-text |
| Verificacion | blake2b por tensor; 144 tensores transplantados en 48 capas |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 48 capas, según indica la model card. El modelo base emplea GSQ (una cuantización aprendida) junto con RCO, un esquema de asignación de tipos de cuantización por tensor sujeto a una restricción de presupuesto de tamaño. Esta combinación permite que cada tensor reciba un tipo de cuantización distinto según su sensibilidad, manteniendo el tamaño total dentro de un objetivo. Los detalles sobre número de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada.

La innovación principal de esta variante concreta es el método de "abliteration" aplicado sobre pesos ya cuantizados: en lugar de reentrenar o recuantizar, se sustituyen 144 tensores de proyección de escritura al flujo residual ("write-to-residual-stream") en las 48 capas por los tensores correspondientes de una versión abliterated ya existente. Según el autor, todos los valores y escalas aprendidos por GSQ se mantienen intactos y la asignación de tipos por tensor del modelo original se restaura exactamente. El build IQ3_S se verifica tensor a tensor mediante blake2b, de modo que solo cambian los tensores previstos.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Razonamiento de contexto largo: ventana de 262.000 tokens.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modo "uncensored" / abliterated: genera contenido sin las restricciones de rechazo del modelo original, orientado a red-teaming.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de filtros y clasificadores de contenido, ya que su dirección de rechazo ha sido eliminada y permite generar respuestas que un modelo alineado bloquearía.
- Investigación sobre abliteration y cuantización: permite estudiar cómo afecta la eliminación de la dirección de rechazo a pesos cuantizados sin recuantizar, comparando el build IQ3_S con el modelo base.
- Procesamiento de documentos largos: con 262.000 tokens de contexto puede analizar contratos, informes o bases de código extensas en una sola pasada.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite tareas de captioning o razonamiento sobre imágenes combinadas con instrucciones en inglés o chino.
- Despliegue local con llama.cpp: al distribuirse en GGUF con niveles desde Q2_0 (38,0 GB) hasta IQ3_S (55,1 GB), puede ejecutarse en estaciones de trabajo con GPU de gran memoria o en configuraciones con offload a CPU.
- Generación de datos sintéticos para entrenamiento: la variante sin rechazo resulta útil para producir corpus diversos en tareas de aumentación de datos, siempre con revisión posterior.
- Experimentación académica con MoE de gran escala: el formato GGUF y la verificación por tensor facilitan reproducir experimentos de cuantización en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el nivel Q2_0 ocupa 38,0 GB y el IQ3_S 55,1 GB; se requiere al menos esa cantidad de memoria si se carga completo en GPU, más overhead de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa; en GPUs consumer de 24 GB (RTX 4090) no cabe el modelo completo y sería necesario offload parcial a CPU o RAM.
- Cabe en consumer GPU: no de forma completa; solo con offload a RAM del sistema o mediante ejecución en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-abliterated (este) | 176,9 B (MoE) | 262K | Apache 2.0 | GGUF | Variante sin rechazo, cuantizacion GSQ/RCO |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 176,9 B (MoE) | 262K | Apache 2.0 | GGUF | Modelo base alineado, misma cuantizacion |
| Modelos Qwen3 de gran escala (familia) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ofensivo o ilegal; no es apto para producción orientada al público sin capas de moderación externas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponible; al derivar de un modelo entrenado principalmente en inglés y chino, el rendimiento en castellano no está garantizado.
- El soporte multilingüe declarado se limita a inglés y chino; el uso en otros idiomas puede degradar la calidad.
- Aunque la licencia es Apache 2.0, la naturaleza "uncensored" puede entrar en conflicto con políticas de uso aceptable de plataformas de despliegue y con normativa aplicable en la UE.
- La verificación blake2b solo se declara para el build IQ3_S; los demás niveles no constan como verificados en la información proporcionada.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia comunitaria de calidad o estabilidad.
- El tamaño del repositorio (217,9 GB) exige almacenamiento considerable y descargas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kigimues/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (GSQ): https://arxiv.org/abs/2604.18556
- Paper referenciado (RCO): https://arxiv.org/abs/2605.00649
