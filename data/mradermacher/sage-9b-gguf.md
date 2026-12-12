# mradermacher/SAGE-9B-GGUF

## Resumen

SAGE-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal yujl24/SAGE-9B, publicada por el usuario mradermacher, conocido por generar cuantizaciones estáticas de modelos abiertos. El modelo base es un transformer multimodal de aproximadamente 9.200 millones de parámetros orientado a tareas de pregunta-respuesta visual (visual question answering), es decir, responder a preguntas formuladas en lenguaje natural sobre el contenido de imágenes. La cuantización permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El modelo se distribuye bajo una licencia propia denominada "sage-research-use", orientada a uso de investigación, y está etiquetado como conversacional y compatible con endpoints. El repositorio incluye tanto los pesos del modelo de lenguaje cuantizados en distintos niveles (desde Q2_K hasta f16) como los ficheros del proyector multimodal (mmproj) necesarios para el procesamiento de imágenes. El modelo base está referenciado en el arXiv con el identificador 2612.11154.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar localmente un modelo multimodal de 9B con requisitos de VRAM moderados, algo poco habitual en modelos de visión-lenguaje de este tamaño. No obstante, la información pública disponible sobre el modelo base es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | sage-research-use (licencia propia de uso de investigación) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base yujl24/SAGE-9B más allá de que se trata de un modelo multimodal de tipo vision-lenguaje (etiquetado como visual-question-answering). El recuento de parámetros de safetensors confirma un total de 9.197.093.888 parámetros. No se especifica si emplea atención estándar, atención lineal u otra variante, ni la composición del codificador visual.

En cuanto al entrenamiento, la model card únicamente referencia el dataset yujl24/SAGE-SFT-8K, lo que sugiere una fase de ajuste supervisado (SFT) sobre un conjunto de 8.000 ejemplos, presumiblemente orientado a tareas de pregunta-respuesta visual. No se dispone de información sobre el número de tokens de preentrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa.

## Capacidades

- Respuesta a preguntas visuales (visual question answering): el modelo acepta imágenes y preguntas en lenguaje natural, y genera respuestas textuales sobre el contenido visual.
- Generación de texto conversacional: etiquetado como "conversational", apto para diálogos multi-turno.
- Procesamiento multimodal: requiere el fichero mmproj (proyector multimodal) para integrar las representaciones visuales con el modelo de lenguaje.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructuras de inferencia estándar.
- Idiomas: únicamente inglés según la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia en accesibilidad: describir imágenes a personas con discapacidad visual, respondiendo a preguntas sobre el contenido de fotografías o capturas mediante el modelo multimodal.
- Análisis de documentos escaneados: extraer información de facturas, formularios o tickets respondiendo a preguntas concretas sobre su contenido visual, desplegando el modelo en local con llama.cpp.
- Moderación de contenido visual: clasificar y describir imágenes en pipelines de revisión, aprovechando la inferencia local para evitar enviar datos sensibles a servicios en la nube.
- Prototipado de investigación en visión-lenguaje: servir como base para experimentos académicos dado su licencia de uso de investigación y su tamaño manejable de 9B.
- Soporte en comercio electrónico: responder preguntas de clientes sobre productos a partir de sus imágenes (color, componentes, estado), con despliegue en GPU de consumo.
- Etiquetado asistido de datasets: generar descripciones y respuestas de referencia para conjuntos de imágenes en inglés, acelerando la anotación manual.
- Educación interactiva: responder preguntas de estudiantes sobre diagramas, gráficos o ilustraciones en entornos con recursos limitados gracias a las cuantizaciones Q4_K_M de 5,9 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB (Q2_K), 5,6-5,9 GB (Q4_K_S / Q4_K_M, recomendados), 7,7 GB (Q6_K), 9,9 GB (Q8_0) y 18,5 GB (f16), más 0,7-1,0 GB adicionales para el proyector multimodal mmproj.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para cuantizaciones altas; A100/H100 para f16 o servicio concurrente.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en tarjetas de 8 GB o más (incluyendo el mmproj).
- Opciones de despliegue: llama.cpp, Ollama y otras herramientas compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SAGE-9B-GGUF | 9,2B | no disponible | sage-research-use | GGUF | Multimodal VQA, solo inglés |
| Modelos VLM de ~7-9B (p. ej. familia LLaVA o Qwen-VL) | ~7-9B | no disponible en esta ficha | variable (a menudo Apache 2.0 o similar) | safetensors, GGUF | Ecosistema más documentado y benchmarks públicos |
| Modelos de texto de ~9B cuantizados (p. ej. Qwen3-8B) | ~8-9B | no disponible | variable | GGUF | Solo texto, sin capacidades visuales |

No se dispone de datos de rendimiento comparativo del modelo SAGE-9B frente a alternativas, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Licencia "sage-research-use": restringe el uso, probablemente a fines de investigación; conviene revisar LICENSE.md antes de cualquier despliegue comercial.
- Idiomas: únicamente inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede describir elementos inexistentes en la imagen o responder con confianza a preguntas sobre detalles no visibles.
- Información técnica escasa: sin datos de contexto, benchmarks ni composición del entrenamiento, la evaluación en producción requiere pruebas propias.
- Sesgos: no documentados; al desconocerse la composición del dataset SFT-8K, no pueden evaluarse sesgos demográficos o culturales.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para tareas de precisión visual.
- Requiere el fichero mmproj correspondiente para el procesamiento de imágenes; sin él, el modelo solo opera como modelo de lenguaje.
- Es una cuantización estática de terceros: no hay garantía de paridad exacta con el modelo base en todos los casos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAGE-9B-GGUF
- Modelo base: https://huggingface.co/yujl24/SAGE-9B
- Dataset de SFT: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Página de conveniencia del cuantizador: https://hf.tst.eu/model#SAGE-9B-GGUF
- Referencia arXiv: arxiv:2612.11154
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
