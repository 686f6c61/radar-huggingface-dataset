# mradermacher/medgemma-2-E4B-it-GGUF

## Resumen

medgemma-2-E4B-it-GGUF es la versión cuantizada en formato GGUF del modelo google/medgemma-2-E4B-it, un modelo multimodal especializado en el ámbito médico desarrollado por Google. Esta ficha corresponde concretamente a la conversión realizada por mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, que pone a disposición del modelo en múltiples niveles de compresión para su uso en entornos con recursos limitados.

El modelo base es un transformer multimodal de aproximadamente 7.500 millones de parámetros totales, según los datos reales de safetensors, con capacidad para procesar texto e imágenes (de ahí la presencia de ficheros mmproj en el repositorio). Está diseñado para tareas de comprensión y generación de contenido clínico, como interpretación de imágenes médicas, respuesta a preguntas de salud y asistencia en documentación clínica.

La relevancia de esta versión radica en que permite ejecutar un modelo médico de tamaño medio en hardware de consumo mediante cuantizaciones que van desde 4,5 GB (Q2_K) hasta 15,1 GB (f16), facilitando el despliegue local con llama.cpp u Ollama sin depender de infraestructura en la nube. La licencia Health AI Developer Foundations de Google impone condiciones específicas de uso que deben revisarse antes de cualquier aplicación en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), no disponible el detalle exacto |
| Parámetros totales | 7.518.069.290 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (más mmproj-f16 y mmproj-Q8_0 para la parte multimodal) |
| Idiomas soportados | inglés (en) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations, Google) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer multimodal capaz de procesar texto e imágenes, tal como evidencia la inclusión de ficheros mmproj (proyección multimodal) en el repositorio GGUF. El número de parámetros totales asciende a 7.518.069.290, lo que sitúa al modelo en la franja de los 7-8 mil millones de parámetros.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Esta ficha corresponde únicamente a la cuantización; para detalles de entrenamiento y arquitectura del modelo original debe consultarse la model card de google/medgemma-2-E4B-it.

## Capacidades

- Generación de texto y respuesta conversacional en el ámbito médico y de salud.
- Procesamiento de imágenes médicas gracias al componente multimodal (ficheros mmproj), lo que permite tareas de interpretación visual clínica.
- Comprensión y generación de documentación clínica y terminología médica.
- Respuesta a preguntas de salud y asistencia en razonamiento clínico.
- Capacidad conversacional multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su integración en servicios de inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistencia en interpretación de imágenes médicas: el modelo puede recibir una radiografía o imagen diagnóstica junto con una consulta textual y generar una descripción o respuesta orientativa, aprovechando el componente mmproj de la versión GGUF para ejecución local en entornos con requisitos de privacidad.
- Documentación clínica automatizada: generación de resúmenes de historiales, notas de consulta o informes a partir de texto clínico en inglés, con despliegue en servidores internos del hospital mediante llama.cpp.
- Formación médica y simulación de casos: creación de escenarios clínicos y preguntas de práctica para estudiantes, ejecutando la cuantización Q4_K_M (5,4 GB) en una estación de trabajo con GPU de consumo.
- Triaje conversacional y orientación sanitaria: chatbot de primera línea que responde preguntas de salud en inglés, con la ventaja de poder ejecutarse íntegramente en local y evitar el envío de datos de pacientes a terceros.
- Investigación en procesamiento de lenguaje clínico: uso del modelo como base para experimentos de extracción de información o clasificación de textos médicos, aprovechando las distintas cuantizaciones para comparar calidad frente a coste computacional.
- Prototipado rápido en entornos con hardware limitado: la cuantización Q2_K (4,5 GB) permite probar el modelo en portátiles con 8 GB de RAM, útil para validar ideas antes de escalar a infraestructura mayor.
- Integración en pipelines de inferencia compatibles con endpoints: despliegue mediante servidores que acepten GGUF para ofrecer respuestas médicas asistidas dentro de una aplicación de salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M (5,4 GB de pesos más overhead de contexto), unos 4,5-5 GB para Q2_K, y en torno a 8-9 GB para Q8_0.
- La versión f16 (15,1 GB) requiere al menos 16 GB de VRAM o memoria unificada para cargarse completa.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores; A100 o H100 para despliegues de alta concurrencia con f16.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_M y Q5_K_M caben en tarjetas de 8-12 GB; las versiones Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it (este, GGUF) | 7.518 M | no disponible | Health AI Developer Foundations | GGUF | Hugging Face |
| google/medgemma-2-E4B-it (base) | 7.518 M | no disponible | Health AI Developer Foundations | safetensors | Hugging Face |
| Modelos médicos comparables de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada, por lo que la comparativa cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado y orientado al inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto médico: las respuestas no deben considerarse consejo médico ni sustituir el criterio de un profesional sanitario.
- La licencia Health AI Developer Foundations de Google impone restricciones específicas de uso; es obligatorio revisar los términos (https://developers.google.com/health-ai-developer-foundations/terms) antes de cualquier uso comercial o clínico.
- No se documentan sesgos conocidos ni evaluaciones de seguridad clínica en la información disponible.
- No se especifica la longitud de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de las respuestas, algo especialmente sensible en dominios médicos.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.
- El tamaño del repositorio (76,7 GB) incluye todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/medgemma-2-E4B-it-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#medgemma-2-E4B-it-GGUF
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
