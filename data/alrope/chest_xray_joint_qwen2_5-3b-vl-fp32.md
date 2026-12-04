# alrope/chest_xray_joint_qwen2_5-3b-vl-fp32

## Resumen

El modelo `alrope/chest_xray_joint_qwen2_5-3b-vl-fp32` es un ajuste fino del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por el usuario alrope, especializado en la interpretación de radiografías de tórax. Se trata de un modelo denso de tipo vision-language (image-text-to-text) que acepta imágenes junto con instrucciones en lenguaje natural y genera respuestas conversacionales en inglés. Su propósito es servir como base experimental para tareas de descripción y razonamiento sobre imágenes de rayos X de tórax.

El ajuste se ha realizado sobre un corpus conjunto de 419.176 registros de instrucciones derivados de tres datasets públicos: PadChest (101.301), ReXGradient (136.217) y CheXpert (181.658). El modelo conserva la arquitectura original de Qwen2.5-VL-3B, con 3.754.622.976 parámetros totales, y se distribuye en formato safetensors con pesos en BF16 (el sufijo `fp32` del nombre hace referencia a las actualizaciones del optimizador maestro durante el entrenamiento, no a los pesos exportados).

Es relevante como ejemplo de adaptación de un modelo generalista de visión-lenguaje a un dominio médico concreto mediante ajuste supervisado, aunque el propio autor advierte que no se ha realizado ninguna evaluación con benchmarks ni validación clínica. El repositorio tiene un uso muy limitado (34 descargas) y no cuenta con validación externa, por lo que debe considerarse un artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto. El ajuste fino se realizó durante una época sobre 419.176 registros de instrucciones de radiografías de tórax, con un tamaño de lote global de 192 y una tasa de aprendizaje de 2e-5 con warmup y decaimiento lineal. Se completó en el paso de optimizador 2.184.

El entrenamiento utilizó pesos de trabajo en BF16 con actualizaciones del optimizador maestro en FP32, empleando DeepSpeed ZeRO-1. La pérdida de entrenamiento final registrada fue de 0,9508, que el autor señala explícitamente como métrica de entrenamiento y no como puntuación de evaluación. El repositorio contiene únicamente el modelo final, el tokenizer y el processor, sin estado del optimizador ni del trainer. Se empleó Transformers 4.57.6.

## Capacidades

- Generación de texto conversacional a partir de imágenes de radiografías de tórax e instrucciones en lenguaje natural.
- Descripción y razonamiento sobre hallazgos visuales en imágenes médicas de tórax (según el dominio de los datos de ajuste).
- Procesamiento multimodal imagen-texto mediante la interfaz estándar de Qwen2.5-VL (`AutoProcessor` y `Qwen2_5_VLForConditionalGeneration`).
- Soporte de conversación multi-turno heredado de la arquitectura base.
- Capacidades de tool calling y function calling: no confirmadas en la información disponible para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión adicional o audio: no disponibles.

## Casos de uso

- Investigación en visión-lenguaje médico: servir como punto de partida para experimentos de ajuste fino sobre radiografías de tórax, comparando estrategias de instrucción con los datasets PadChest, ReXGradient y CheXpert.
- Generación de descripciones asistidas de radiografías: el modelo puede producir texto descriptivo a partir de una imagen de tórax y una instrucción, útil como borrador en entornos de investigación, nunca como diagnóstico.
- Prototipado de asistentes conversacionales radiológicos: permite construir demos multi-turno donde el usuario adjunta una imagen y formula preguntas sucesivas sobre ella.
- Evaluación de pipelines multimodales: útil para probar la integración de `AutoProcessor` y `Qwen2_5_VLForConditionalGeneration` en flujos de inferencia con imágenes médicas.
- Educación y formación: puede emplearse para generar explicaciones textuales de imágenes de ejemplo en materiales docentes, con revisión humana obligatoria.
- Análisis comparativo de datasets: al haberse entrenado con tres fuentes distintas, permite estudiar cómo influye la composición del corpus en el comportamiento del modelo ante distintos estilos de informe.
- Base para ajustes posteriores: al ser un modelo pequeño (3B) y denso, es adecuado como punto de partida para experimentos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se proporciona evaluación con benchmarks ni validación clínica en el repositorio. La única métrica reportada es la pérdida de entrenamiento final (0,9508), que no constituye una medida de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 7,5 GB (3.754.622.976 parámetros × 2 bytes), más el overhead del codificador visual y del contexto, por lo que se recomienda al menos 10-12 GB de VRAM en BF16.
- En cuantización de 8 bits, la VRAM estimada ronda los 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX A6000 para investigación.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en cuantización 4/8 bits podría caber en GPUs de 8 GB.
- Opciones de despliegue: Transformers (interfaz nativa de Qwen2.5-VL), text-generation-inference (el modelo está etiquetado como compatible con endpoints), y potencialmente vLLM si soporta la arquitectura Qwen2.5-VL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alrope/chest_xray_joint_qwen2_5-3b-vl-fp32 | 3,75B | No disponible | Radiografía de tórax | qwen-research | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3,75B | No disponible | Generalista multimodal | qwen-research | Hugging Face |
| Otros ajustes médicos de Qwen2.5-VL | No disponible | No disponible | Médico | Variable | No disponible |

La comparación con alternativas específicas de radiografía de tórax no está disponible en la información proporcionada. El modelo base Qwen2.5-VL-3B-Instruct es el referente directo, del que este ajuste hereda arquitectura, tokenizer y processor, diferenciándose únicamente por el corpus de ajuste fino.

## Limitaciones y advertencias

- No se ha realizado ninguna evaluación con benchmarks ni validación clínica; el modelo no debe usarse para diagnóstico ni toma de decisiones médicas.
- La pérdida de entrenamiento (0,9508) no es una medida de calidad ni de rendimiento en evaluación.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente agravado en dominio médico donde las consecuencias de un error son graves.
- Sesgos desconocidos: no se documenta análisis de sesgos demográficos, de equipamiento ni de adquisición de imagen en los datasets de entrenamiento.
- Idiomas: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto: no documentada en la información disponible.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos de la Qwen Research License antes de cualquier despliegue productivo.
- Los datasets de entrenamiento (PadChest, ReXGradient, CheXpert) conservan sus propios términos de uso, que no se incluyen en el repositorio.
- El modelo tiene un uso muy limitado (34 descargas, 0 likes) y no cuenta con validación de la comunidad.
- El sufijo `fp32` del nombre puede inducir a error: los pesos exportados son BF16, no FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alrope/chest_xray_joint_qwen2_5-3b-vl-fp32
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Dataset PadChest: no disponible en la información proporcionada
- Dataset ReXGradient: no disponible en la información proporcionada
- Dataset CheXpert: no disponible en la información proporcionada
