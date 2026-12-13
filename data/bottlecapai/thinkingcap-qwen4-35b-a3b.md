# bottlecapai/ThinkingCap-Qwen4-35B-A3B

## Resumen

ThinkingCap-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B del equipo Qwen, desarrollado por BottleCap AI. Su objetivo no es mejorar la precisión bruta del modelo base, sino reducir de forma drástica la verbosidad del razonamiento: según la model card, recorta los tokens de salida un 29% de media (entre un 19% y un 47% según el benchmark) manteniendo una precisión media del 76,7% frente al 77,9% del modelo base.

El modelo hereda la arquitectura MoE multimodal del Qwen4-35B-A3B (pipeline image-text-to-text) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Está pensado para despliegues agénticos y de razonamiento donde el coste por token de salida es un factor crítico: menos tokens de pensamiento se traducen directamente en menor latencia y menor factura de inferencia.

Es relevante ahora porque el cuello de botella económico de los modelos de razonamiento no está en la calidad sino en la longitud de las cadenas de pensamiento. ThinkingCap propone un compromiso explícito y medido entre precisión y coste, con curvas de accuracy frente a tokens de salida para distintos niveles de esfuerzo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), familia Qwen4 |
| Parametros totales | 56.823.261.843 (~56,8 mil millones; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el identificador sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, según los tags del repositorio (`qwen4_moe`, `image-text-to-text`). ThinkingCap se construye como un finetune sobre esa base, orientado a eficiencia de tokens en el razonamiento (`token-efficient`, `efficient-thinking`), sin cambiar la arquitectura subyacente.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación declarada es el control de la verbosidad del razonamiento: el modelo mantiene el rendimiento en tareas difíciles y agénticas mientras genera cadenas de pensamiento más cortas, con curvas de accuracy frente a tokens de salida evaluadas por nivel de esfuerzo de razonamiento. No se especifican detalles sobre decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadenas de pensamiento más compactas que el modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): respuesta a preguntas sobre imágenes, como refleja la evaluación en RealWorldQA.
- Razonamiento científico y de conocimiento experto, evaluado en GPQA-Diamond.
- Ejecución de tareas agénticas y de razonamiento complejo, según el enfoque declarado del finetune.
- Control del nivel de esfuerzo de razonamiento, con distintos puntos de operación entre precisión y tokens de salida.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integración con infraestructura de inferencia estándar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de resolución de tareas: la reducción de tokens de pensamiento (hasta un 47% en GPQA-Diamond) abarrona cada paso de razonamiento, lo que se acumula en pipelines con muchas iteraciones y reduce la latencia total del agente.
- Asistentes de atención al cliente con razonamiento interno: el modelo puede razonar antes de responder sin inflar el coste por conversación, manteniendo una precisión media del 76,7%.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede responder preguntas sobre capturas, diagramas o documentos escaneados con un coste de salida contenido.
- Razonamiento científico asistido: con un 84,22% en GPQA-Diamond, es adecuado para asistentes de investigación que necesitan respuestas fundadas con cadenas de pensamiento más cortas y auditables.
- Despliegue en producción con presupuesto de tokens ajustado: la curva accuracy-tokens permite elegir el nivel de esfuerzo que maximiza la relación calidad/coste para cada tarea.
- Evaluación comparativa de eficiencia: útil como referencia para estudiar el compromiso entre verbosidad de razonamiento y precisión en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión y tokens de salida medios):

| Benchmark | Base (accuracy) | ThinkingCap (accuracy) | Base (tokens) | ThinkingCap (tokens) | Reducción |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | no disponible en el extracto | no disponible en el extracto |

Promedio declarado por el autor: 76,7% de precisión frente a 77,9% del base, con una reducción media de tokens del 29% (rango 19%-47% según benchmark).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~56,8 mil millones de parámetros totales y pesos en safetensors (repo de 113,7 GB), la inferencia en precisión completa requiere múltiples GPU de alta capacidad; en cuantización de 4 bits el peso rondaría los 28-30 GB, aunque el fabricante no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar A100/H100 de 80 GB o configuraciones multi-GPU para pesos sin cuantizar.
- ¿Cabe en GPU de consumo? No confirmado. En cuantización agresiva podría aproximarse a los 24 GB de una RTX 4090, pero no hay dato oficial.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints. vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible; la reducción de tokens de salida (29% de media) implica menor tiempo de generación por respuesta, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B | ~56,8B totales (MoE) | no disponible | 76,7% (media propia) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | ~56,8B totales (MoE) | no disponible | 77,9% (media propia) | no disponible en la información | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base: ThinkingCap sacrifica ~1,2 puntos de precisión media a cambio de un 29% menos de tokens de salida. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión respecto al base: 76,7% frente a 77,9% de media, con caídas notables en benchmarks individuales (GPQA-Diamond: 84,22 frente a 86,99).
- Sesgos conocidos: no documentados en la model card; al heredar el modelo base, arrastra los sesgos de Qwen4-35B-A3B, que no se detallan.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Idiomas soportados: no especificados; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar cargas con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Los datos de eficiencia provienen del propio autor; no hay replicación independiente en la información proporcionada.
- El nombre comercial (35B-A3B) no coincide con los parámetros totales reales de safetensors (~56,8B), lo que puede generar confusión en el dimensionamiento de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del autor: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
