# leonChen/OphthUS-GPT-Qwen

## Resumen

OphthUS-GPT-Qwen es un modelo multimodal de tipo imagen-texto a texto, desarrollado por el usuario leonChen y publicado en Hugging Face, especializado en oftalmología y ecografía ocular. Su propósito es la generación automática de informes clínicos a partir de imágenes de ultrasonido oftálmico, una tarea que tradicionalmente requiere interpretación experta y que este modelo busca automatizar o asistir.

El modelo está construido sobre la familia Qwen (etiquetado como qwen3.5 en los metadatos) y se distribuye en formato safetensors con un tamaño de repositorio de 58,0 GB, lo que sugiere un modelo de gran escala, probablemente en el rango de decenas de miles de millones de parámetros. Soporta inglés y chino, y su acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

Su relevancia radica en que combina capacidades multimodales con conocimiento médico especializado en un dominio concreto y de alta demanda clínica, aunque su licencia restringida a investigación académica limita su uso en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como qwen3.5, multimodal imagen-texto a texto) |
| Parámetros totales | No disponible (tamaño de repo de 58,0 GB en safetensors) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Academic research only (licencia "other", restringida a investigación académica) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los metadatos indican que se basa en la familia Qwen (qwen3.5) y que tiene una arquitectura multimodal de tipo imagen-texto a texto, orientada a la generación de informes a partir de imágenes de ecografía oftálmica. El tamaño del repositorio (58,0 GB) es consistente con un modelo de gran escala, pero no se especifica el número exacto de parámetros ni si emplea mezcla de expertos (MoE).

Tampoco hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Dado el dominio especializado (oftalmología y ultrasonido ocular) y la tarea de generación de informes, es razonable inferir que el modelo fue ajustado con datos clínicos anotados, pero esta información no está confirmada en la documentación disponible.

## Capacidades

- Generación de informes clínicos a partir de imágenes de ecografía oftálmica (pipeline image-text-to-text).
- Procesamiento multimodal de imagen y texto, con entrada de imágenes de ultrasonido ocular.
- Soporte multilingüe limitado a inglés y chino.
- Capacidades generales heredadas del modelo base Qwen (generación de texto, razonamiento), aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión general más allá del dominio oftálmico: no disponible.

## Casos de uso

- Generación automática de informes de ecografía ocular: el modelo recibe una imagen de ultrasonido oftálmico y produce un informe textual estructurado, reduciendo el tiempo de redacción del especialista y estandarizando el formato de los informes.
- Asistencia en diagnóstico preliminar en oftalmología: como herramienta de apoyo para radiólogos y oftalmólogos, el modelo puede generar descripciones iniciales de hallazgos que el profesional revisa y valida antes de emitir un diagnóstico definitivo.
- Triaje de estudios de imagen ocular: en entornos con alto volumen de ecografías, el modelo puede priorizar casos según la descripción generada, ayudando a identificar estudios que requieren revisión urgente.
- Formación y docencia médica: el modelo puede utilizarse para generar descripciones explicativas de imágenes de ultrasonido ocular con fines educativos, ayudando a estudiantes a comprender la interpretación de hallazgos.
- Investigación en procesamiento de imagen médica: como base para experimentos de investigación académica sobre generación de informes médicos multimodales y evaluación de modelos en dominios especializados.
- Estandarización de informes en ensayos clínicos: en estudios de investigación que requieren descripciones homogéneas de imágenes oculares, el modelo puede generar informes consistentes según criterios predefinidos.
- Procesamiento de documentación clínica bilingüe: gracias a su soporte de inglés y chino, puede emplearse en entornos clínicos o de investigación que requieran informes en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un repositorio de 58,0 GB en safetensors, la inferencia en precisión completa requeriría al menos ~60-70 GB de VRAM, lo que implica GPUs de gama alta como A100 80GB o H100.
- GPU recomendadas: A100 80GB, H100 80GB para inferencia en precisión completa; GPUs con menos VRAM requerirían cuantización, cuyos formatos no están documentados.
- ¿Cabe en GPU de consumo? No en precisión completa. Con cuantización agresiva (no documentada) podría ser posible en GPUs de 24 GB como la RTX 4090, pero no hay datos confirmados.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de modelos multimédicos médicos especializados en oftalmología, pero no se han identificado alternativas concretas en la información disponible para establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OphthUS-GPT-Qwen | No disponible | No disponible | Academic research only | Gated en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restringida exclusivamente a investigación académica: no está permitido el uso comercial sin autorización expresa, lo que limita su despliegue en entornos clínicos productivos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar el modelo.
- Dominio muy especializado (oftalmología y ecografía ocular): su rendimiento fuera de este dominio no está documentado y probablemente sea limitado.
- Idiomas limitados a inglés y chino: no hay soporte documentado para español ni otros idiomas.
- Riesgo de alucinación en generación de informes médicos: como todo modelo generativo, puede producir descripciones inexactas o inventadas, lo que es especialmente crítico en un contexto clínico. Requiere supervisión profesional obligatoria.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto: no disponible.
- Caveat para producción: la combinación de licencia académica, acceso restringido y ausencia de benchmarks publicados hace que el modelo no sea apto para uso clínico real sin validación exhaustiva y autorización legal.
- No se documentan medidas de seguridad clínica ni validación regulatoria (marcado CE, FDA, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/leonChen/OphthUS-GPT-Qwen
