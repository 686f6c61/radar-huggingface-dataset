# mradermacher/RadarMind-3B-GGUF

## Resumen

RadarMind-3B es un modelo multimodal especializado en teledetección (remote sensing) e imágenes de radar de apertura sintética (SAR), desarrollado originalmente por el usuario zhtstar y distribuido en formato GGUF por mradermacher. El modelo parte de la base de Qwen2.5-VL-3B-Instruct y se ha ajustado para tareas de visión-lenguaje aplicadas a imágenes satelitales y de radar, incluyendo respuesta visual a preguntas (visual question answering) y generación de descripciones de imágenes (image captioning).

Con aproximadamente 3.086 millones de parámetros (3B), RadarMind-3B se posiciona como una alternativa ligera para procesamiento de imágenes de teledetección en entornos con recursos limitados. Su relevancia radica en la especialización vertical: frente a modelos de visión generalistas, incorpora conocimiento específico sobre interpretación de imágenes SAR, un dominio técnico con escasez de modelos abiertos.

Esta ficha cubre la versión cuantizada GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo. El modelo base es zhtstar/RadarMind-3B y hereda la licencia qwen-research del modelo Qwen2.5-VL-3B-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (basado en Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, ademas de mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

RadarMind-3B se construye sobre la arquitectura de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje. El ajuste específico se orienta a dominios de teledetección e imágenes SAR, con tareas de VQA y captioning. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, que incluye archivos separados de proyección multimodal (mmproj) necesarios para el procesamiento de imágenes. No se han publicado (por este autor) cuantizaciones ponderadas o con imatrix para este modelo.

## Capacidades

- Generación de texto y respuestas conversacionales en inglés.
- Respuesta visual a preguntas (visual question answering) sobre imágenes de teledetección.
- Generación de descripciones de imágenes (image captioning) de escenas SAR y satelitales.
- Procesamiento de imágenes de radar de apertura sintética (SAR).
- Comprensión multimodal imagen-texto.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes SAR en investigación: el modelo permite formular preguntas en lenguaje natural sobre imágenes de radar para identificar patrones, lo que resulta útil en estudios de teledetección donde se necesita interpretación asistida.
- Generación automática de descripciones de escenas satelitales: útil para catalogar grandes volúmenes de imágenes de observación de la Tierra mediante captioning automatizado.
- Análisis de cambios en superficies: combinado con pipelines de imágenes multitemporales, el modelo puede responder preguntas sobre diferencias entre capturas, apoyando tareas de monitorización ambiental.
- Asistencia en anotación de datasets: el modelo puede preetiquetar imágenes SAR con descripciones y respuestas, acelerando la creación de datasets supervisados para otros modelos.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M (2,0 GB) y Q5_K_M (2,3 GB), puede ejecutarse en GPUs de consumo para prototipado rápido.
- Educación y formación en teledetección: sirve como herramienta interactiva para que estudiantes consulten imágenes SAR en lenguaje natural y comprendan sus características.
- Integración en aplicaciones de escritorio o edge: el formato GGUF permite su uso con llama.cpp en estaciones de trabajo sin GPU dedicada de alta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones Q4_K_M/Q5_K_M, y hasta 6-7 GB para f16 (incluyendo el archivo mmproj).
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 para mayor velocidad; A100/H100 no necesarias por el tamaño reducido.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama (si se adapta el formato), y otros runners compatibles con GGUF multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| RadarMind-3B (este) | ~3,09B | no disponible | qwen-research | SAR / teledeteccion |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | qwen-research | Vision-lenguaje general |
| Otros modelos de teledeteccion | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con benchmarks frente a alternativas especializadas en teledetección.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5-VL, puede heredar sesgos del corpus original.
- Riesgo de alucinación: presente como en todo modelo generativo, especialmente en interpretación de imágenes SAR donde la ambigüedad visual es alta.
- Limitaciones de idioma: la model card indica únicamente inglés; el soporte multilingüe no está garantizado.
- Restricciones de licencia: licencia qwen-research, que puede restringir el uso comercial; es necesario revisar los términos del enlace de licencia de Qwen2.5-VL-3B-Instruct.
- Es una cuantización estática: no hay versiones ponderadas/imatrix disponibles por parte de este autor, lo que puede afectar la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- El tamaño del repositorio (30,1 GB) incluye todos los archivos; la descarga selectiva es necesaria.
- No hay información sobre el contexto máximo soportado, lo que limita la planificación de despliegues con documentos largos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/RadarMind-3B-GGUF
- Modelo base: https://huggingface.co/zhtstar/RadarMind-3B
- Página de descargas del autor: https://hf.tst.eu/model#RadarMind-3B-GGUF
- Licencia Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
