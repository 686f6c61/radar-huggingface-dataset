# mradermacher/Vidya-4B-v1-GGUF

## Resumen

Vidya-4B-v1 es un modelo de lenguaje orientado a educación y tutoría multilingüe, desarrollado originalmente por vedantjadhav701 y publicado con licencia Apache 2.0. La versión aquí descrita es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está especializado en contenido educativo del sistema NCERT (India) y en lenguas índicas, lo que lo hace relevante para aplicaciones de tutoría en inglés, hindi, maratí, bengalí, tamil, telugu, nepalí, urdu y otras lenguas minoritarias del subcontinente.

A pesar de la denominación "4B" en el nombre, el repositorio de safetensors declara 7.463.013.674 parámetros totales, lo que sugiere que el modelo base podría tener aproximadamente 7.000 millones de parámetros o que la nomenclatura del autor no refleja el tamaño real. El repositorio GGUF incluye además ficheros mmproj, lo que indica capacidades multimodales (visión) en el modelo base. La cuantización estática ofrecida cubre desde Q2_K (4,5 GB) hasta f16 (15 GB), con opciones intermedias recomendadas como Q4_K_M (5,4 GB) y Q8_0 (8,1 GB).

La relevancia actual del modelo radica en su enfoque específico hacia la educación en lenguas índicas, un nicho poco cubierto por los grandes modelos generalistas, y en la disponibilidad de cuantizaciones GGUF que facilitan su despliegue en entornos con recursos limitados, como centros educativos o dispositivos de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer multimodal por la presencia de mmproj, sin confirmación) |
| Parámetros totales | 7.463.013.674 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, hi, mr, bn, ta, te, ne, ur, mai, doi, ks |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La presencia de ficheros mmproj en el repositorio GGUF indica que el modelo incorpora un proyector multimodal, probablemente para entrada de imágenes, lo que sugiere una arquitectura tipo vision-language model. El tamaño declarado de 7.463.013.674 parámetros en safetensors contrasta con el nombre "4B", por lo que el tamaño real del modelo base debe tomarse con cautela.

Tampoco se especifican en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. Los tags del modelo (education, ncert, indic, multilingual, tutoring) indican un enfoque en contenido educativo del sistema NCERT indio y en lenguas índicas, pero no se detalla la metodología de entrenamiento ni el proceso de alineación.

## Capacidades

- Generación de texto conversacional y tutoría educativa, con especial orientación a contenido del currículo NCERT.
- Soporte multilingüe en once idiomas: inglés, hindi, maratí, bengalí, tamil, telugu, nepalí, urdu, maithili, dogri y cachemir.
- Capacidades multimodales (visión) inferidas por la presencia de ficheros mmproj en el repositorio GGUF; no confirmadas explícitamente en la model card.
- Uso conversacional (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Tutoría educativa en hindi y otras lenguas índicas: el modelo puede responder preguntas sobre materias del currículo NCERT, explicar conceptos y resolver dudas en la lengua del estudiante, aprovechando su entrenamiento específico en contenido educativo indio.
- Asistencia a estudiantes en zonas con conectividad limitada: las cuantizaciones Q4_K_M (5,4 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, facilitando su despliegue en entornos escolares con hardware modesto.
- Traducción y explicación de conceptos entre inglés y lenguas índicas: útil para estudiantes que estudian en inglés pero necesitan apoyo en su lengua materna (maratí, tamil, telugu, etc.).
- Generación de material didáctico multilingüe: el modelo puede redactar resúmenes, preguntas de práctica y explicaciones en varias lenguas índicas para profesores que preparan material.
- Atención a padres y estudiantes en lenguas minoritarias: con soporte para maithili, dogri y cachemir, cubre comunidades lingüísticas poco atendidas por modelos generalistas.
- Procesamiento de documentos educativos con imágenes: si se confirma la capacidad multimodal mediante los ficheros mmproj, podría extraer y explicar contenido de diagramas y figuras de libros de texto.
- Despliegue en dispositivos de borde para aplicaciones educativas offline: la cuantización Q2_K (4,5 GB) permite inferencia en hardware limitado, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M, 8-9 GB para Q8_0, 15-16 GB para f16 (más overhead de contexto y, si se usa visión, el mmproj adicional de 0,7-1,1 GB).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q8_0; RTX 4090 o A100/H100 para f16 y contextos largos.
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB de VRAM usando cuantizaciones Q4_K_S/Q4_K_M o Q5; Q8_0 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama-server); para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas índicos | Licencia | Formato |
|---|---|---|---|---|---|
| Vidya-4B-v1 (este) | 7,46 B (según safetensors) | no disponible | 11 idiomas (en, hi, mr, bn, ta, te, ne, ur, mai, doi, ks) | Apache 2.0 | GGUF, safetensors |
| Modelos generalistas tipo Llama 3.1 8B | 8 B | 128k | Limitado (principalmente en, algo de hi) | Llama license | GGUF, safetensors |
| Modelos tipo Qwen2.5 7B | 7,6 B | 128k | Multilingüe amplio, hindi incluido | Apache 2.0 | GGUF, safetensors |
| Modelos tipo Gemma 2 9B | 9 B | 8k | Multilingüe, cobertura índica parcial | Gemma license | GGUF, safetensors |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Vidya-4B-v1 que permitan una comparación cuantitativa con estas alternativas. Su ventaja diferencial es la cobertura de lenguas índicas minoritarias (maithili, dogri, cachemir) y el enfoque educativo NCERT, frente a modelos generalistas con mayor contexto pero menor especialización.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; al entrenarse con contenido educativo NCERT, podría reflejar sesgos culturales o curriculares de la India.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas que permitan estimar la fiabilidad factual.
- Longitud de contexto no documentada, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- La discrepancia entre el nombre "4B" y los 7,46 B parámetros declarados en safetensors debe tenerse en cuenta al estimar requisitos de hardware y al comparar con otros modelos.
- La capacidad multimodal (mmproj) no está confirmada explícitamente en la model card; su uso requiere verificación empírica.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda para pipelines que dependan de function calling sin validación previa.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la licencia del modelo base original y de los datos de entrenamiento.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas educativas que requieren precisión factual.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación, según indica el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Vidya-4B-v1-GGUF
- Modelo base: https://huggingface.co/vedantjadhav701/Vidya-4B-v1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Vidya-4B-v1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
