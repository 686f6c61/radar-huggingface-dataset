# Cao1412/mmbu-qwen35-2b-f3

## Resumen

Cao1412/mmbu-qwen35-2b-f3 es un checkpoint de investigación del equipo AIO_VISHC_NCU para la MMBU Challenge (Track 3), un modelo multimodal de tipo image-text-to-text construido sobre Qwen/Qwen3.5-2B. Se ha obtenido mediante fine-tuning con LoRA (rango 64, una época) sobre 237.903 registros supervisados de una sola imagen procedentes de 74 fuentes, seguido de 480 actualizaciones adicionales sobre datos de replay y ejemplos derivados de anotaciones públicas de TotalSegmentator.

El modelo recibe una imagen y un prompt de tarea y devuelve texto, incluyendo clasificación de hallazgos, conteo de objetos y cajas delimitadoras. Su relevancia es acotada: se trata de un checkpoint de evaluación para verificar los resultados de una submission a la MMBU Challenge, no de un modelo listo para producción. El autor declara explícitamente que no existe validación clínica y que el modelo no es apto para atención a pacientes.

El checkpoint tiene 2.213.241.664 parámetros, un repositorio de 4,4 GB, está en formato safetensors con la librería transformers y hereda la licencia Apache 2.0 del modelo base Qwen, mientras que las contribuciones de fine-tuning quedan bajo una licencia propia de evaluación (AIO_VISHC_NCU MMBU Evaluation License 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen/Qwen3.5-2B; detalle de arquitectura interna no disponible) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponibles (metadatos del Hub: no disponibles) |
| Licencia | Fine-tuning: AIO_VISHC_NCU MMBU Evaluation License 1.0; base: Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Autores | Cao1412 / equipo AIO_VISHC_NCU |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado detalle de la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` y del pipeline image-text-to-text; el autor no describe bloques, mecanismos de atención ni codificador visual. Lo que sí se especifica es el proceso de adaptación: partiendo de Qwen/Qwen3.5-2B con su preentrenamiento original (sin preentrenamiento continuado), se entrenó un adaptador LoRA de rango 64 durante una época, con 14.869 actualizaciones, sobre 237.903 registros supervisados de una sola imagen procedentes de 74 fuentes.

El muestreo se hizo por fuente y por tarea, con un tope de 250 grupos de grounding de una sola clase. Los prompts y el texto objetivo se generaron a partir de anotaciones y metadatos mediante plantillas. Posteriormente se continuó el adaptador de 2 B durante 480 actualizaciones sobre 6.144 registros de replay y 1.536 ejemplos generados a partir de anotaciones públicas de TotalSegmentator: un conjunto de 80 volúmenes de CT y 120 de MRI, con 256 registros de detección, 256 de clasificación condicionada por caja y 256 de clasificación condicionada por máscara por modalidad. Los objetivos se derivaron de las máscaras publicadas sobre cortes 2D, sin profesor 3D en esta etapa. El adaptador LoRA se fusionó con escala 0,75. El checkpoint final excluye las actualizaciones experimentales de replay y de conteo de cajas probadas después de la selección del modelo, y no se emplearon logits, características ni respuestas generadas por un profesor.

## Capacidades

- Comprensión de imagen única acompañada de un prompt de tarea (image-text-to-text).
- Detección de hallazgos sobre imagen médica, con salida de cajas delimitadoras.
- Clasificación condicionada por caja y por máscara, según el entrenamiento con datos de TotalSegmentator.
- Conteo de objetos, con la advertencia del autor de que puede contarlos de forma incorrecta.
- Generación de texto y de respuestas conversacionales como modelo base multimodal.
- Soporte de tool calling / function calling: no disponible en la documentación del checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se documentan idiomas soportados.
- Modo de razonamiento explícito (etiquetas think): no documentado para este checkpoint.
- Capacidades de visión general fuera del dominio médico: no documentadas.

## Casos de uso

- Evaluación de la submission a la MMBU Challenge Track 3: el checkpoint se distribuye precisamente para descargar y verificar resultados de evaluación. Es su uso declarado y el único respaldado por el autor.
- Reproducción de experimentos de fine-tuning LoRA multimodal: sirve como referencia de receta (rango 64, una época, fusión a escala 0,75) sobre un modelo Qwen de 2,2 B.
- Análisis de pipelines de etiquetado de datos: el autor generó prompts y objetivos con plantillas a partir de anotaciones, lo que permite estudiar cómo se comporta el modelo con distintos formatos de prompt.
- Investigación en grounding de estructuras en imagen médica: el modelo produce cajas delimitadoras y conteos que, dentro de un entorno de investigación, permiten comparar estrategias de detección 2D sobre cortes de CT y MRI.
- Benchmark interno de modelos de evaluación: al tener 2,2 B de parámetros y pesos safetensors, puede emplearse como línea base cuantificada contra otros checkpoints de la misma familia.
- Docencia y experimentación en transformers: la carga sigue el flujo estándar de la librería transformers con el pipeline image-text-to-text, lo que facilita demostraciones en un entorno de laboratorio.
- Cualquier uso en producción sanitaria o asistencia clínica: descartado; el autor indica que el modelo no tiene validación clínica y no es apto para cuidado de pacientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,4 GB solo de pesos, más memoria para el activaciones y el procesador de imagen; en la práctica se necesita una GPU con 8 GB o más para trabajar con comodidad.
- Cuantización a 8 bits: en torno a 2,2-2,4 GB de pesos, viable en GPU de 6 GB o en Apple Silicon con memoria unificada.
- Cuantización a 4 bits: en torno a 1,2-1,4 GB de pesos; requiere generar los pesos GGUF/otros formatos, ya que el repositorio solo publica safetensors.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para evaluaciones por lotes; RTX 3090/4080 y GPUs de 12-16 GB son suficientes para inferencia individual.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, incluso sin cuantizar si se dispone de 8-10 GB libres.
- Opciones de despliegue: transformers (vía declarada por el autor), vLLM o TGI si el modelo base Qwen3.5-2B es compatible, llama.cpp/Ollama solo si se convierte a GGUF; no se documenta ninguna conversión oficial.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cao1412/mmbu-qwen35-2b-f3 | 2,2 B | no disponible | Image-text-to-text médico (fine-tuning LoRA) | Evaluación MMBU + base Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | ~2 B (no confirmado en la información) | no disponible | Modelo base multimodal Qwen | Apache 2.0 | Hugging Face (modelo base citado) |
| Otros checkpoints MMBU Track 3 | no disponible | no disponible | Evaluación de imagen biomédica | no disponible | no disponible |

No se dispone de datos de benchmark ni de especificaciones de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sin validación clínica: el autor indica expresamente que el modelo no es apto para atención al paciente ni para toma de decisiones clínicas.
- Riesgo de error en etiquetas: puede confundir etiquetas similares y clasificar hallazgos de forma incorrecta.
- Conteo y detección: puede predecir demasiadas pocas regiones o continuar generando cajas hasta alcanzar el límite de tokens.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento procede de 74 fuentes con muestreo y topes por clase (250 grupos por clase), lo que introduce desbalance y sesgo de selección.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados.
- Licencia: las contribuciones del equipo están bajo la AIO_VISHC_NCU MMBU Evaluation License 1.0, orientada a evaluación y verificación de resultados; no se garantiza uso comercial de las modificaciones. El modelo base conserva Apache 2.0.
- Exclusiones del checkpoint final: las actualizaciones experimentales de replay y de conteo de cajas probadas tras la selección del modelo no están incluidas, por lo que el comportamiento puede diferir del reportado en la submission.
- Sin profesor 3D: los objetivos se derivaron de máscaras 2D sobre cortes, sin supervisión volumétrica.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de creación; sin evidencia comunitaria de funcionamiento.
- Despliegue: solo se publican pesos safetensors; no hay versiones GGUF ni cuantizadas listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/Cao1412/mmbu-qwen35-2b-f3
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Instrucciones de carga y salidas de ejemplo: MMBU_EVAL.md (en el repositorio del modelo)
- Divulgación de entrenamiento: disclosure.md (en el repositorio del modelo)
- Licencia de evaluación: LICENSE (en el repositorio del modelo)
- Licencia upstream Apache 2.0: LICENSE.base (en el repositorio del modelo)
- Registro de cambios: CHANGES.md (en el repositorio del modelo)
- Atribuciones de datasets: ATTRIBUTIONS.md (en el repositorio del modelo)
- Aclaraciones de fuentes: DISCLOSURE_ADDENDUM.md (en el repositorio del modelo)
