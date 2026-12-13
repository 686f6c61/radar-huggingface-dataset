# BH-Language-AI/bh-vision-1-2b

## Resumen

BH-Vision-1-2B es un adaptador multimodal experimental desarrollado por BH-Language-AI, una iniciativa centrada en modelos de IA en lengua bosnia. Se construye sobre el modelo base SmolVLM2-2.2B-Instruct de Hugging Face mediante QLoRA, con el codificador de visión congelado en esta primera iteración de desarrollo. Su objetivo declarado es el OCR y la comprensión de documentos en bosnio: lectura de texto en imágenes, extracción de información de tablas, análisis de gráficos y respuesta a preguntas sobre contenido visual.

El modelo se distribuye como adaptador PEFT (no como pesos fusionados), lo que implica que para usarlo hay que cargar el base SmolVLM2-2.2B-Instruct y aplicar el adaptador encima. El autor lo etiqueta explícitamente como "experimental adapter v3" y advierte de que no está terminado ni aprobado para uso en producción.

La relevancia de esta ficha es más documental que práctica: ilustra el estado del arte en adaptación de modelos pequeños a lenguas de bajos recursos y sirve como referencia de las limitaciones reales de un fine-tuning QLoRA sobre 2B parámetros. Sus resultados en el conjunto de validación (46,1 %) contrastan con el bajo rendimiento en documentos reales (23,3 %), lo que evidencia una brecha de generalización importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (SmolVLM2: codificador de visión + LLM decoder), adaptado con QLoRA (adaptador PEFT) |
| Parametros totales | 2,2B (modelo base SmolVLM2-2.2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el base por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA aplicado sobre SmolVLM2-2.2B-Instruct, un modelo multimodal de tipo image-text-to-text que combina un codificador de visión con un decoder de lenguaje. En esta iteración v3 el codificador de visión permanece congelado, de modo que el entrenamiento se concentra en la adaptación del componente de lenguaje a la tarea de OCR y comprensión documental en bosnio. El adaptador corresponde al checkpoint ckpt-30.

El autor documenta que se probaron diez recetas de entrenamiento distintas, combinando datos reales y sintéticos, y que las versiones restantes se descartaron por resultados inferiores o por degradación de capacidades del modelo. El conjunto de desarrollo empleado para la medición de validación consta de 217 muestras, mientras que la evaluación independiente se realizó sobre 73 documentos bosnios reales (dataset `bs-vision-ocr-heldout-v01`), nunca usado en entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

Una innovación destacable es la transparencia metodológica: el autor publica tanto el resultado de validación como el de held-out, y advierte de que las mejoras en desarrollo no se trasladan a documentos reales. La model card también señala requisitos de versionado estrictos (`transformers==5.22.2`, `peft==0.21.2`) porque versiones superiores rompen la fusión de SmolVLM2.

## Capacidades

- Generación de texto y respuesta conversacional en bosnio, heredada del base SmolVLM2-2.2B-Instruct.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- OCR y lectura de documentos en bosnio, objetivo principal del adaptador.
- Extracción de información de tablas y análisis de gráficos, según la model card.
- Respuesta a preguntas sobre contenido visual (visual question answering).
- Conversión de información visual en datos estructurados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al bosnio según la etiqueta de idioma; el base soporta más idiomas, pero el adaptador no está evaluado en ellos.
- Modo thinking, visión avanzada o audio: no disponible.

## Casos de uso

- Digitalización de documentos bosnios: el adaptador puede leer texto en imágenes de documentos y devolver el contenido transcrito, aprovechando su entrenamiento específico en OCR bosnio, aunque con la advertencia de su bajo rendimiento en documentos reales (23,3 %).
- Extracción de datos de facturas y albaranes: se usaría para convertir tablas y campos visuales en JSON estructurado; adecuado por su orientación a tablas y documentos de negocio, pero requiere validación humana por su tasa de error.
- Procesamiento local de documentación empresarial: al ser un modelo de 2,2B, puede ejecutarse en hardware modesto, lo que lo hace apto para entornos con requisitos de privacidad donde no se quiere enviar documentos a la nube.
- Asistencia en lectura de gráficos: análisis de gráficos e informes visuales en bosnio, una de las tareas declaradas, con la salvedad de que el propio autor reconoce dificultades para lograr comprensión estable de gráficos y documentos a la vez.
- Prototipado e investigación en lenguas de bajos recursos: sirve como base para experimentar con QLoRA sobre SmolVLM2 en bosnio y como referencia de recetas de entrenamiento documentadas.
- Evaluación comparativa de adaptadores: útil para investigadores que quieran reproducir la brecha entre validación y held-out y estudiar técnicas de generalización.
- No se recomienda para atención al cliente automatizada ni para pipelines de producción críticos, dado el estado experimental y la falta de aprobación para producción.

## Benchmarks y rendimiento

| Benchmark | BH-Vision-1-2B (v3) | SmolVLM2-2.2B-Instruct (base) | Diferencia |
|---|---|---|---|
| Desarrollo (217 muestras) | 46,1 % | 37,3 % | +8,8 pp (≈ +23,6 % relativo) |
| Held-out documentos reales (73 muestras) | 23,3 % | 21,9 % | +1,4 pp |

Los resultados de la serie completa, según la model card:

| Modelo | Desarrollo | Held-out |
|---|---|---|
| bh-vision-1-2b | 46,1 % | 23,3 % |
| bh-vision-1-4b | 90,3 % | 49,3 % |
| bh-vision-1-8b | 93,5 % | 58,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras de ScreenSpot-Pro (85,71 %) y el DOI de `gama-mandate` que aparecen en la model card corresponden a la línea de computer-use del autor y no son atribuibles a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2,2B más el adaptador, en FP16 requiere aproximadamente 4,5-5 GB; en cuantización de 4 bits puede situarse en torno a 1,5-2 GB (estimación no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (5.22.2) y `peft` (0.21.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de adaptador PEFT complica el despliegue directo en algunos de estos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Desarrollo / held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-1-2B | 2,2B | no disponible | 46,1 % / 23,3 % | Apache-2.0 | Hugging Face (adaptador) |
| BH-Vision-1-4B | no disponible | no disponible | 90,3 % / 49,3 % | no disponible | Hugging Face |
| BH-Vision-1-8B | no disponible | no disponible | 93,5 % / 58,6 % | no disponible | Hugging Face |
| SmolVLM2-2.2B-Instruct | 2,2B | no disponible | 37,3 % / 21,9 % | no disponible | Hugging Face |

Dentro de la propia serie BH-Vision, las variantes de 4B y 8B superan ampliamente al modelo de 2B tanto en desarrollo como en held-out, y el autor recomienda usarlas para aplicaciones más serias. Frente al base SmolVLM2-2.2B-Instruct, la mejora es modesta y solo consistente en el conjunto de desarrollo.

## Limitaciones y advertencias

- Estado experimental: el autor declara explícitamente que el modelo no está terminado ni aprobado para uso en producción.
- Brecha de generalización: la mejora de +8,8 pp en desarrollo se reduce a +1,4 pp en documentos reales, lo que indica sobreajuste al conjunto de desarrollo.
- Rendimiento bajo en documentos reales: 23,3 % de acierto en held-out es insuficiente para automatización sin revisión humana.
- Dependencia del modelo base: se distribuye como adaptador PEFT, no como pesos fusionados; requiere cargar SmolVLM2-2.2B-Instruct por separado.
- Versiones frágiles: requiere `transformers==5.22.2` y `peft==0.21.2`; versiones superiores rompen la fusión de SmolVLM2.
- Idiomas: solo bosnio; no hay evaluación en otros idiomas pese a que el base es multilingüe.
- Codificador de visión congelado: limita la adaptación visual y puede explicar parte de la dificultad con gráficos y tablas.
- Riesgo de alucinación: no cuantificado por el autor; en tareas de OCR y extracción de datos estructurados es un riesgo relevante.
- Sesgos: no documentados en la información disponible.
- Licencia: Apache-2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base SmolVLM2-2.2B-Instruct antes de explotación comercial.
- Los espejos (GitCode, AtomGit, CSDN) no se actualizan; la única versión con correcciones, como el tokenizer de 2026-12-05, es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-1-2b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Repositorio del proyecto: https://github.com/BH-Language-AI/bh-vision
- Registro de entrenamiento: https://github.com/BH-Language-AI/bh-vision/blob/main/docs/TRAINING.md
- Dataset held-out: https://huggingface.co/datasets/BH-Language-AI/bs-vision-ocr-heldout-v01
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo bh-vision-1-4b: https://huggingface.co/BH-Language-AI/bh-vision-1-4b
- Modelo bh-vision-1-8b: https://huggingface.co/BH-Language-AI/bh-vision-1-8b
- Benchmark computer-use (línea separada): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
