# mradermacher/SixanAI-Fast-1-i1-GGUF

## Resumen

SixanAI-Fast-1-i1-GGUF es la versión cuantizada con GGUF del modelo SixanAI-Fast-1, publicada por el cuantizador mradermacher. El modelo original lo desarrolla SixanAI y se etiqueta internamente como perteneciente a la familia "gemma4", lo que sugiere que deriva de la arquitectura Gemma de Google. Se trata de un modelo de 4.647.450.147 parámetros (aproximadamente 4,65 mil millones) orientado a generación de texto conversacional y con soporte multilingüe.

La relevancia de esta publicación radica en que ofrece el modelo original en múltiples niveles de cuantización GGUF (desde IQ1_S de 2,4 GB hasta Q6_K de 3,9 GB), lo que permite ejecutarlo en hardware de consumo. La model card indica además que es un modelo de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor. La licencia es Apache 2.0, lo que facilita su uso comercial.

Esta ficha se centra en la versión GGUF cuantizada, si bien la mayoría de las especificaciones de arquitectura y entrenamiento provienen del modelo base SixanAI-Fast-1, sobre el que la información pública disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como "gemma4", probablemente transformer derivado de Gemma) |
| Parametros totales | 4.647.450.147 (~4,65 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SixanAI-Fast-1. La etiqueta "gemma4" en los tags de Hugging Face sugiere que se trata de una variante o fine-tuning sobre la familia Gemma de Google, con aproximadamente 4,65 mil millones de parámetros. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones técnicas.

Respecto al entrenamiento, los tags incluyen "unsloth" y "trl", lo que indica que el modelo base probablemente se afinó utilizando estas herramientas de fine-tuning eficiente (Unsloth para optimización de memoria y TRL para entrenamiento con refuerzo o supervisado). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las cuantizaciones publicadas por mradermacher utilizan ficheros imatrix (importance matrix), generados a partir de datos de calibración, para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional y mantenimiento de diálogos multi-turno.
- Capacidades de visión: la model card indica explícitamente que es un modelo de visión, con posibles archivos mmproj en el repositorio estático.
- Soporte multilingüe (idioma declarado como "multilingual").
- Compatibilidad con text-generation-inference (TGI) y transformers, según los tags.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta explícitamente soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Asistente conversacional local: con cuantizaciones de 3,5 GB (Q4_K_M) puede desplegarse en equipos de consumo para mantener conversaciones multi-turno sin conexión, adecuado para prototipos y demos.
- Procesamiento de imágenes con descripción textual: al ser un modelo de visión, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes, cargando los archivos mmproj junto con los pesos cuantizados.
- Traducción y atención multilingüe: su naturaleza multilingüe permite construir servicios de traducción o atención al cliente en varios idiomas sobre una única instancia.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (2,5-3,4 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU mediante llama.cpp.
- Experimentación e investigación: al ser Apache 2.0 y de tamaño contenido, es útil para estudiar el efecto de distintas cuantizaciones sobre la calidad en tareas generativas.
- Integración en pipelines de generación de texto con TGI: los tags indican compatibilidad con text-generation-inference, lo que facilita su uso en servicios de inferencia estandarizados.
- Fine-tuning posterior: aunque esta versión es GGUF (no entrenable directamente), el modelo base en safetensors puede servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ~2,4 GB; IQ2_M ~2,7 GB; IQ3_M ~3,2 GB; Q4_K_M ~3,5 GB; Q5_K_M ~3,7 GB; Q6_K ~3,9 GB. Añadir margen para el contexto y, en su caso, los archivos mmproj de visión.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones IQ2/IQ3; 6-8 GB para Q4/Q5 con contexto amplio. Para el modelo en precisión completa (safetensors, ~9,3 GB en fp16) se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090, e incluso en GPUs de 4-6 GB con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI) y transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SixanAI-Fast-1-i1-GGUF | ~4,65 B | No disponible | Apache 2.0 | GGUF | Modelo de visión multilingüe, cuantizaciones imatrix |
| Gemma 3 4B (referencia de familia) | ~4 B | No disponible en esta ficha | Gemma license | Safetensors, GGUF | Familia base probable; licencia más restrictiva |
| Phi-3.5-mini | ~3,8 B | 128K | MIT | Safetensors, GGUF | Alternativa de tamaño similar con contexto largo |
| Qwen2.5-3B | ~3 B | 32K | Apache 2.0 | Safetensors, GGUF | Alternativa Apache 2.0 multilingüe |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo SixanAI-Fast-1 para contrastar con estas alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se documentan medidas de mitigación.
- La longitud de contexto no está especificada, lo que dificulta planificar aplicaciones con documentos largos.
- Aunque se declara multilingüe, no se detalla el nivel de cobertura ni la calidad por idioma; el castellano podría no estar óptimamente representado.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "para desesperados" y Q2_K_S de "muy baja calidad".
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base no arrastre restricciones adicionales de la familia Gemma.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- La información sobre arquitectura y entrenamiento es muy limitada; no se recomienda su uso en producción crítica sin una evaluación propia.

## Enlaces

- Repositorio Hugging Face (GGUF imatrix): https://huggingface.co/mradermacher/SixanAI-Fast-1-i1-GGUF
- Repositorio Hugging Face (GGUF estático): https://huggingface.co/mradermacher/SixanAI-Fast-1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Página de descargas del cuantizador: https://hf.tst.eu/model#SixanAI-Fast-1-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
