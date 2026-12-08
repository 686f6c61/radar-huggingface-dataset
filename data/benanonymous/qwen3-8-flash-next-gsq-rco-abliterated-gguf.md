# benANONYMOUS/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una compilación en formato GGUF de un modelo de lenguaje de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text), derivada del modelo base ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF. El autor de esta ficha, benANONYMOUS, aplica una técnica de "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) sobre los pesos ya cuantizados del modelo original, sustituyendo 144 tensores de proyección de escritura al stream residual en las 48 capas del transformer por pesos abliterados preexistentes, sin recalcular ninguno de los tensores cuantizados aprendidos por GSQ.

El modelo conserva la asignación de tipos por tensor del upstream y mantiene intactos los valores y escalas aprendidos por la cuantización GSQ (Global Scale Quantization) y la asignación de presupuesto de tipos RCO. El resultado es una variante "sin censura" (uncensored) del modelo original, pensada para tareas de red-teaming, investigación de seguridad y generación sin restricciones de rechazo, con una ventana de contexto de 262.144 tokens y licencia Apache 2.0.

Con 176.943.899.520 parámetros totales (unos 177.000 millones) y un tamaño de repositorio de 217,9 GB, el modelo se distribuye en múltiples niveles de cuantización GGUF que van desde 38,0 GB (Q2_0) hasta 55,1 GB (IQ3_S), lo que lo sitúa en el rango de modelos que requieren hardware de gama alta para su despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE); multimodal image-text-to-text |
| Parámetros totales | 176.943.899.520 (~177.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | Q2_0, IQ2_XS, IQ3_XXS, IQ3_S (según la model card) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mixture-of-experts, tal como indican las etiquetas del repositorio (moe, mixture-of-experts) y la referencia a 48 capas en la model card. El modelo incorpora capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), aunque la model card no detalla la composición exacta del codificador visual ni el número de expertos por capa. El contexto máximo declarado es de 262.144 tokens.

La innovación técnica central de esta ficha no reside en el entrenamiento original, sino en el procedimiento de cuantización y modificación posterior. El upstream aplica GSQ (Global Scale Quantization), una cuantización aprendida, junto con RCO (asignación de tipos con presupuesto restringido). Sobre esos pesos ya cuantizados, el autor realiza un "tensor transplant": sustituye 144 tensores de proyección de escritura al stream residual en las 48 capas por los correspondientes de una versión abliterada preexistente, preservando los valores y escalas de GSQ y restaurando exactamente la asignación de tipos por tensor del upstream. La build IQ3_S se verifica tensor a tensor mediante blake2b, de modo que solo cambian los tensores previstos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (reasoning) según las etiquetas del repositorio.
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Soporte de contexto largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento "uncensored" / abliterated: se elimina la dirección de rechazo, lo que reduce las negativas del modelo ante peticiones que el modelo base rechazaría.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta endpoints_compatible).
- Uso previsto en red-teaming y evaluación de seguridad, según las etiquetas del autor.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de filtros y salvaguardas en pipelines de moderación, ya que su naturaleza abliterated permite generar respuestas que un modelo alineado rechazaría, facilitando la construcción de conjuntos de datos adversarios.
- Investigación sobre alineación y direcciones de rechazo: permite estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo en distintas capas, comparando con el upstream GSQ-RCO sin modificar.
- Procesamiento de documentos largos: con 262K tokens de contexto, puede analizar informes, expedientes o bases de código extensas en una sola pasada, resumiendo o extrayendo información estructurada.
- Análisis de imágenes con texto asociado: al ser image-text-to-text, puede describir, clasificar o extraer información de imágenes acompañadas de instrucciones textuales, en flujos de documentación técnica o inspección visual.
- Generación de contenido en inglés y chino: útil para equipos bilingües que necesitan redacción, traducción asistida o generación de texto en ambos idiomas.
- Despliegue local con llama.cpp: los niveles Q2_0 (38 GB) e IQ3_S (55 GB) permiten ejecutar el modelo en estaciones de trabajo con suficiente memoria, sin depender de servicios en la nube, para prototipado e investigación offline.
- Experimentación con cuantización extrema: los formatos IQ2_XS e IQ3_XXS permiten estudiar la degradación de calidad en modelos MoE de gran tamaño bajo presupuestos de memoria muy ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38 GB para Q2_0, en torno a 55 GB para IQ3_S; los niveles IQ2_XS e IQ3_XXS se sitúan entre ambos, aunque la model card no detalla sus tamaños exactos.
- GPU recomendadas: para IQ3_S se requiere una GPU con 80 GB (A100 80GB, H100) o varias GPU consumer agregadas; para Q2_0, una RTX 4090 (24 GB) no es suficiente por sí sola y se necesitan configuraciones multi-GPU o offloading a RAM.
- ¿Cabe en GPU consumer? No en una sola unidad de 24 GB; requiere al menos dos RTX 4090/3090 con reparto de capas o una GPU profesional de 80 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (etiqueta endpoints_compatible). vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF (este) | ~177.000 M | 262K | Apache 2.0 | GGUF | Abliterated, multimodal, MoE |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (upstream) | ~177.000 M | 262K | Apache 2.0 | GGUF | Sin abliterar, cuantización GSQ-RCO original |
| Qwen3.8-Flash-Next (modelo original, presumiblemente) | no disponible | no disponible | no disponible | no disponible | Referencia de la familia Qwen3.8; datos no confirmados en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto; no debe desplegarse en producción orientada a usuarios sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- La cuantización agresiva (Q2_0, IQ2_XS) puede degradar la calidad del razonamiento y la coherencia en comparación con los pesos originales.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated conlleva riesgos reputacionales y de cumplimiento que deben evaluarse legalmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El proceso de transplant se verificó con blake2b tensor a tensor solo para la build IQ3_S según la model card; la verificación de los demás niveles no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base (upstream): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Paper de referencia (arxiv:2604.18556): no disponible como enlace directo en la información proporcionada
- Paper de referencia (arxiv:2605.00649): no disponible como enlace directo en la información proporcionada
