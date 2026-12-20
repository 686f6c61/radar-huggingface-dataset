# leonChen/OphthUS-GPT-Qwen

## Resumen

OphthUS-GPT-Qwen es un modelo multimodal de tipo image-text-to-text especializado en ecografía oftálmica (ultrasonido ocular) y en la generación automática de informes clínicos. Lo desarrolla el usuario leonChen y se distribuye a través de Hugging Face con acceso restringido (gated) y licencia academic-research-only, lo que limita su uso a investigación académica. El modelo está construido sobre la base de Qwen3.5, según indica la model card, y se publica en formato safetensors con un tamaño de repositorio de 9,8 GB.

El modelo resuelve un problema concreto del ámbito clínico: transformar imágenes de ecografía oftálmica en texto descriptivo o informes estructurados, una tarea que tradicionalmente requiere interpretación de un especialista. Al soportar inglés y chino, cubre los dos idiomas de publicación clínica e investigación más relevantes en este dominio. Su relevancia actual radica en la creciente demanda de asistentes de diagnóstico multimodal en especialidades con alta carga de imagen, como la oftalmología, donde la ecografía se usa para evaluar retina, vítreo, nervio óptico y órbita.

No obstante, la información pública disponible es muy escasa: el repositorio no registra descargas ni likes, no se han publicado benchmarks en la información proporcionada y la licencia restringe el uso comercial, por lo que debe evaluarse como un modelo de investigación más que como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen3.5 (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | academic-research-only |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema multimodal image-text-to-text derivado de Qwen3.5, orientado a la generación de informes clínicos a partir de ecografías oftálmicas. La información proporcionada no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica si la arquitectura interna es un transformer denso, un modelo de mezcla de expertos (MoE) o una variante híbrida, ni si incorpora mecanismos de atención lineal o decodificación especulativa.

La única referencia arquitectónica explícita es la etiqueta "qwen3.5" y la modalidad image-text-to-text, lo que sugiere un codificador de visión acoplado a un modelo de lenguaje Qwen3.5, pero no hay documentación pública que confirme el diseño exacto, el preentrenamiento visual ni el proceso de ajuste fino específico para el dominio oftálmico. El tamaño del repositorio (9,8 GB) es coherente con un modelo de varios miles de millones de parámetros en safetensors, pero no permite inferir el número exacto de parámetros.

## Capacidades

- Generación de texto descriptivo e informes clínicos a partir de imágenes de ecografía oftálmica.
- Comprensión de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés y chino.
- Especialización de dominio en oftalmología y ultrasonido ocular.
- Generación de informes estructurados orientados a documentación clínica.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento extendido.
- No se ha documentado soporte de audio ni de otras modalidades distintas de imagen y texto.

## Casos de uso

- Generación automática de informes de ecografía oftálmica: el modelo recibe una imagen de ultrasonido ocular y produce un texto descriptivo que puede servir como borrador de informe para revisión del especialista, reduciendo el tiempo de documentación.
- Asistencia en cribado de patologías oculares: en un flujo de investigación, el modelo puede priorizar imágenes con hallazgos anómalos para que el clínico las revise antes, dado que el dominio oftálmico está codificado en su ajuste.
- Docencia y formación médica: permite generar descripciones de casos de ecografía ocular para material didáctico en inglés y chino, aprovechando el bilingüismo del modelo.
- Investigación en visión por computador médica: sirve como línea base multimodal para experimentos de image-text-to-text en oftalmología, comparando su salida con anotaciones de expertos.
- Anonimización y estructuración de historiales: a partir de imágenes y texto asociado, el modelo puede ayudar a convertir notas clínicas dispersas en informes estructurados dentro de un pipeline de investigación.
- Soporte a sistemas de triaje en entornos con escasez de especialistas: en países con recursos limitados, un borrador automático de informe en chino o inglés puede acelerar la derivación de casos de ecografía ocular.
- Integración en plataformas de revisión clínica: como componente de un sistema mayor que recibe imágenes DICOM convertidas y devuelve texto para revisión humana, siempre bajo supervisión y con fines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,8 GB en safetensors, lo que sugiere que la inferencia en precisión completa o media precisión requiere una GPU con al menos 16-24 GB de VRAM, aunque no hay confirmación oficial.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cabría esperar GPU de gama alta como A100, H100 o RTX 4090, pero no está documentado.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que una RTX 4090 (24 GB) podría ser el mínimo razonable, pero no hay datos oficiales.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo multimodal en safetensors, probablemente requiera frameworks de inferencia multimodal, pero no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OphthUS-GPT-Qwen | no disponible | no disponible | image-text-to-text (ecografía oftálmica) | academic-research-only | Hugging Face, acceso restringido |
| Qwen3.5 (base) | no disponible | no disponible | texto/multimodal general | no disponible | no disponible |
| Alternativas médicas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. El modelo es de nicho (ecografía oftálmica) y no se han encontrado en la información proporcionada modelos comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia academic-research-only: no permite uso comercial; cualquier despliegue en producción o en entornos clínicos remunerados queda fuera de los términos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a la evaluación y reproducibilidad.
- Riesgo de alucinación: como modelo generativo de texto, puede producir descripciones clínicas plausibles pero incorrectas; no debe usarse como diagnóstico autónomo.
- Dominio muy específico: su utilidad fuera de la ecografía oftálmica no está documentada y probablemente sea limitada.
- Idiomas limitados a inglés y chino; no hay soporte documentado de español ni de otras lenguas.
- Ausencia de benchmarks públicos: no hay evidencia cuantitativa de precisión clínica ni de rendimiento comparado.
- Sin documentación de arquitectura, entrenamiento ni datos: dificulta la auditoría técnica y la reproducibilidad.
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni validación externa que respalde su fiabilidad.
- Caveat para producción: la combinación de licencia restrictiva, acceso gated y falta de benchmarks lo hace inadecuado para uso clínico real sin validación exhaustiva adicional.

## Enlaces

- Hugging Face: https://huggingface.co/leonChen/OphthUS-GPT-Qwen
