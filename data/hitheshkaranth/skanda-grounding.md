# hitheshkaranth/skanda-grounding

## Resumen

Skanda-0 es un modelo multimodal de imagen médica desarrollado por el usuario independiente hitheshkaranth (marca Skanda), diseñado para leer radiografías de tórax, tomografías computarizadas (CT) y resonancias magnéticas (MRI), redactar hallazgos radiológicos y, además, delimitar con cajas (bounding boxes) los hallazgos que reporta. Combina un backbone de lenguaje-visión Qwen3-VL-30B-A3B-Instruct con un módulo de segmentación y grounding basado en SAM 2.1 a través del framework Sa2VA, cuyo modelo de referencia es ByteDance/Sa2VA-Qwen3-VL-4B.

El modelo aborda un problema concreto en el ámbito del reporting radiológico asistido: los modelos de visión-lenguaje médicos suelen generar informes textuales razonables pero no localizan espacialmente lo que describen. Skanda-0 añade esa capacidad de localización, con mejoras notables frente a MedGemma 27B en precisión y recall de cajas, especialmente en CT y MRI.

Es relevante ahora porque demuestra que un fine-tuning sobre un backbone MoE de Qwen3-VL puede superar a modelos médicos especializados de mayor tamaño en tareas de grounding, aunque con limitaciones importantes: la licencia es CC BY-NC 4.0 (solo uso no comercial), está pensado exclusivamente para investigación y no ha sido aprobado por ningún regulador como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje con backbone Qwen3-VL-30B-A3B (MoE) y módulo de segmentación SAM 2.1 vía Sa2VA |
| Parametros totales | 30B (backbone Qwen3-VL-30B-A3B) |
| Parametros activos | 3B (backbone MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (32,8 GB) e int4 (18,2 GB) publicados como builds separados; pesos originales en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors; builds int8 e int4 en repositorios separados |

## Arquitectura y entrenamiento

Skanda-0 se construye sobre Qwen3-VL-30B-A3B-Instruct, un modelo de mezcla de expertos (MoE) con 30B parámetros totales y 3B activos por token, orientado a tareas de imagen-texto a texto. Sobre ese backbone se integra la capacidad de segmentación y grounding de SAM 2.1 mediante el framework Sa2VA, tomando como referencia ByteDance/Sa2VA-Qwen3-VL-4B. El resultado es un pipeline image-text-to-text que emite texto descriptivo y cajas delimitadoras asociadas a los hallazgos.

La model card indica que el entrenamiento utilizó únicamente datos con licencia comercial y que el checkpoint publicado corresponde al "run 3" (1 de noviembre de 2026). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La librería declarada en Hugging Face es sam2, lo que confirma la integración del módulo de segmentación.

## Capacidades

- Lectura e interpretación de radiografías de tórax, CT y MRI.
- Generación de informes radiológicos en texto con hallazgos descriptivos.
- Grounding visual: emisión de bounding boxes que localizan los hallazgos reportados.
- Segmentación de lesiones apoyada en SAM 2.1.
- Clasificación de estudios como normales o anormales.
- Identificación del tipo de hallazgo (finding type) en las tres modalidades.
- Procesamiento de imagen-texto a texto (pipeline image-text-to-text).
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Redacción asistida de informes radiológicos: el modelo genera un borrador de hallazgos a partir de una radiografía, CT o MRI, que el radiólogo revisa y valida, reduciendo el tiempo de dictado inicial.
- Localización de hallazgos para revisión: las cajas generadas permiten al clínico verificar rápidamente dónde ha detectado el modelo la anomalía, algo que los modelos puramente textuales no ofrecen.
- Triaje de estudios normales: con un 91% de CT y un 94% de MRI correctamente clasificados como libres de lesión, puede emplearse en investigación para priorizar casos anómalos en grandes volúmenes.
- Investigación en grounding médico: sirve como base para estudiar la alineación entre texto radiológico y localización espacial, comparando con MedGemma o MAIRA-2.
- Anotación asistida de datasets: las cajas y descripciones pueden proponerse como preanotaciones para que anotadores humanos las corrijan, acelerando la creación de corpus etiquetados.
- Evaluación comparativa de modelos médicos: al publicar métricas por modalidad y por tipo de hallazgo, permite reproducir y contrastar resultados frente a otros modelos de la categoría.
- Docencia y simulación: generación de descripciones y localizaciones sobre casos de archivo para formación de residentes, siempre en entorno de investigación.

## Benchmarks y rendimiento

Resultados en porcentaje sobre casos de test reservados (ningún paciente de test visto en entrenamiento). Se compara con MedGemma 27B, MedGemma + MAIRA-2 y el checkpoint de desarrollo run 2 de Skanda.

| Modalidad | Métrica | MedGemma 27B | MedGemma + MAIRA-2 | Skanda run 2 | Skanda-0 |
|---|---|---|---|---|---|
| Rayos X (111 films) | Anormal detectado | 90 | 91 | 85 | 84 |
| Rayos X | Normales llamados normales | 72 | 72 | 83 | 69 |
| Rayos X | Tipo de hallazgo correcto | 41 | 47 | 37 | 40,5 |
| Rayos X | Precisión de caja | 6 | – | 28 | 25,5 |
| Rayos X | Recall de caja | 4 | – | 15,5 | 10 |
| CT (340 casos) | Anormal detectado | 97 | – | 80 | 82 |
| CT | Normales llamados normales | 6 | – | 88 | 91 |
| CT | Tipo de hallazgo correcto | 49 | – | 69 | 72 |
| CT | Precisión de caja | 1 | – | 20 | 22 |
| CT | Recall de caja | 3 | – | 14 | 16 |
| MRI (240 casos) | Anormal detectado | 99 | – | 89 | 89 |
| MRI | Normales llamados normales | 2 | – | 97 | 94 |
| MRI | Tipo de hallazgo correcto | 42 | – | 87 | 89 |
| MRI | Precisión de caja | 6 | – | 64 | 70 |
| MRI | Recall de caja | 8 | – | 59 | 65 |

Lectura de los datos: Skanda-0 supera ampliamente a MedGemma en CT y MRI tanto en identificación del tipo de hallazgo como en localización, y multiplica por 4 (rayos X), 22 (CT) y 12 (MRI) la precisión de caja. En rayos X, sin embargo, MedGemma mantiene ventaja en detección de anormalidad y en clasificación de normales, y el run 2 de Skanda supera al run 3 en varias métricas de rayos X.

## Requisitos de hardware

- Pesos originales en safetensors: el repositorio ocupa 62,6 GB, lo que exige al menos 64 GB de VRAM o descarga en CPU con offloading.
- Build int8: 32,8 GB, viable en GPUs de 40-48 GB (A100 40GB, A6000, L40S) o en configuraciones multi-GPU.
- Build int4: 18,2 GB, permite inferencia en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80GB o H100 para pesos completos; A100 40GB, L40S o RTX 4090 para las versiones cuantizadas.
- Despliegue: la librería declarada es sam2, por lo que la integración con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible; conviene verificar compatibilidad antes de producción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding (cajas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skanda-0 | 30B (3B activos, MoE) | no disponible | Sí (SAM 2.1) | CC BY-NC 4.0 | Hugging Face (repo principal + int8/int4) |
| MedGemma 27B | 27B | no disponible | No documentado | no disponible en esta ficha | Hugging Face |
| MedGemma + MAIRA-2 | 27B + MAIRA-2 | no disponible | Solo rayos X | no disponible en esta ficha | Hugging Face |
| Sa2VA-Qwen3-VL-4B | 4B | no disponible | Sí (Sa2VA) | no disponible en esta ficha | Hugging Face |

Skanda-0 se posiciona como alternativa con grounding nativo en tres modalidades, frente a MedGemma que destaca en detección textual y MAIRA-2 que se limita a rayos X con localización.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico ni ha sido aprobado por ningún regulador para uso clínico.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier aplicación clínica o de producto requiere licencia adicional.
- Solo inglés: no soporta castellano ni otros idiomas.
- Riesgo de alucinación: como modelo generativo, puede describir hallazgos inexistentes o localizar cajas en regiones sin patología; requiere supervisión de un radiólogo.
- En rayos X, el rendimiento en detección de anormalidad y clasificación de normales es inferior a MedGemma 27B, y el run 3 empeora algunas métricas respecto al run 2.
- Sesgos desconocidos: la información disponible no documenta la composición demográfica del dataset ni análisis de sesgo por sexo, edad o etnia.
- Contexto máximo no documentado: no se especifica la longitud de contexto soportada.
- Compatibilidad de despliegue no verificada con frameworks de inferencia estándar (vLLM, TGI, llama.cpp).
- El repositorio de 62,6 GB exige infraestructura de almacenamiento y memoria considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitheshkaranth/skanda-grounding
- Build int8: https://huggingface.co/hitheshkaranth/Skanda-0-int8
- Build int4: https://huggingface.co/hitheshkaranth/Skanda-0-int4
- Modelo base Qwen3-VL-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Modelo base Sa2VA-Qwen3-VL-4B: https://huggingface.co/ByteDance/Sa2VA-Qwen3-VL-4B
