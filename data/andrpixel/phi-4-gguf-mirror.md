# AndrPixel/phi-4-GGUF-mirror

## Resumen

AndrPixel/phi-4-GGUF-mirror es un espejo no oficial del archivo cuantizado `phi-4-Q4_K.gguf` publicado por Microsoft en el repositorio `microsoft/phi-4-gguf`. No se trata de un modelo nuevo ni de un ajuste fino: es una copia byte a byte del fichero original en la revisión `6edc2ef6664b739a8e11e62f2672ff6afe0c15ac`, con un SHA-256 declarado que coincide con el del artefacto de origen. El autor del espejo, AndrPixel, lo publica como material de prueba para una aplicación propia denominada «Mi servidor con IA».

El modelo subyacente es Phi-4, un transformer decoder-only de Microsoft Research con 14.659.507.200 parámetros totales (aproximadamente 14,7 mil millones) y una ventana de contexto de 16.384 tokens. Está orientado a razonamiento, matemáticas y generación de código, y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales relevantes.

La relevancia de este repositorio es limitada y de naturaleza práctica: sirve como punto de descarga alternativo de un GGUF Q4_K de Phi-4 (unos 9,1 GB) cuando el repositorio oficial no está accesible, y como referencia de integridad gracias al hash publicado. Para cualquier uso en producción conviene acudir al repositorio oficial de Microsoft, que es la fuente autoritativa y la que recibe actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4 de Microsoft Research) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K (unico fichero incluido en el espejo); el repo original ofrece otras variantes |
| Idiomas soportados | no disponible en la informacion proporcionada (Phi-4 esta entrenado principalmente en ingles, con capacidades multilingues limitadas) |
| Licencia | MIT |
| Formato de pesos | GGUF (`phi-4-Q4_K.gguf`) |
| Tamano del repositorio | 9,1 GB |
| SHA-256 del fichero | 5652b9be0ea4ae2842130d04fe31bc869fcb99a2b7106c53b4e754a343fd688f |
| Revision de origen | 6edc2ef6664b739a8e11e62f2672ff6afe0c15ac |

## Arquitectura y entrenamiento

El modelo subyacente, Phi-4, es un transformer decoder-only denso de 14,7 mil millones de parámetros desarrollado por Microsoft Research. La model card de este espejo no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens procesados ni las etapas de alineación (RLHF, DPO u otras); esa información debe consultarse en la documentación oficial de Phi-4. Lo que sí se deduce de la información disponible es que el artefacto es una cuantización Q4_K del modelo original, es decir, pesos de 4 bits con escalas de bloque, generada con las herramientas estándar de llama.cpp.

La innovación técnica de este repositorio concreto no está en el modelo, sino en la trazabilidad del artefacto: el autor documenta la revisión exacta de origen y el hash SHA-256 del fichero, lo que permite verificar que la copia no ha sido alterada. No hay ajuste fino, mezcla ni modificación de pesos; cualquier diferencia de comportamiento respecto al original sería un indicio de manipulación.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial énfasis en problemas matemáticos y de lógica.
- Generación y explicación de código en lenguajes habituales (Python, JavaScript, C++, etc.).
- Respuestas conversacionales multi-turno dentro de la ventana de 16.384 tokens.
- Razonamiento con cadena de pensamiento; la model card original de Phi-4 menciona el uso de etiquetas think para separar el razonamiento de la respuesta final.
- Capacidad multilingüe limitada: el modelo está entrenado principalmente en inglés y su rendimiento en castellano es notablemente inferior.
- No se documenta soporte nativo de tool calling ni de function calling en la información disponible.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Razonamiento matemático asistido: resolución de problemas de álgebra, cálculo y estadística paso a paso, aprovechando el énfasis del modelo en tareas STEM. Adecuado para entornos educativos o de análisis interno.
- Generación de código en local: el GGUF Q4_K cabe en GPUs de consumo con 12 GB o más de VRAM, lo que permite autocompletado y explicación de código sin enviar datos a la nube.
- Prototipado de asistentes conversacionales: con 16.384 tokens de contexto se pueden mantener conversaciones multi-turno con documentos de referencia de tamaño medio.
- Evaluación de infraestructura de inferencia: el espejo se publicó precisamente para probar una aplicación de servidor de IA; sirve como artefacto de prueba reproducible gracias al hash verificado.
- Análisis de textos técnicos en inglés: resumen y extracción de conclusiones de documentación, papers o informes dentro de la ventana de contexto.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT permite integrar el modelo en productos comerciales sin obligaciones de atribución más allá del aviso de copyright.
- Verificación de integridad en pipelines de MLOps: el SHA-256 publicado permite comprobar que el fichero descargado coincide con el original antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas y la información proporcionada no recoge los resultados oficiales de Phi-4. Para datos de MMLU, GSM8K, HumanEval y similares debe consultarse la documentación de Microsoft Research sobre Phi-4.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K incluido: en torno a 9-10 GB solo para pesos, más 1-2 GB adicionales para caché KV con contexto de 16K, lo que sitúa el total práctico en 11-13 GB.
- GPU de consumo compatibles: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y RTX 3090 (24 GB) pueden ejecutar el modelo con contexto completo. Tarjetas de 12 GB (RTX 3060, RTX 4070) funcionan con contexto reducido.
- GPU profesionales: A100, H100 y L40S ejecutan el modelo con amplio margen y permiten mayor paralelización.
- Despliegue: llama.cpp, Ollama y LM Studio son las opciones naturales para GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían los pesos safetensors del repositorio original.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4 (este espejo, Q4_K) | 14,7 B | 16.384 | MIT | GGUF | Copia verificada del oficial |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 | Apache 2.0 | safetensors, GGUF | Mayor contexto y mejor multilingüe |
| Mistral-Nemo-12B-Instruct | 12 B | 128.000 | Apache 2.0 | safetensors, GGUF | Contexto muy superior, licencia permisiva |
| Llama-3.1-8B-Instruct | 8 B | 128.000 | Llama 3.1 Community | safetensors, GGUF | Menor tamaño, requiere aceptar licencia de Meta |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no es el desarrollador del modelo y no hay garantía de mantenimiento ni de actualizaciones.
- Solo se distribuye la cuantización Q4_K; no hay versiones Q5, Q6, Q8 ni FP16 en este repositorio.
- La cuantización Q4_K introduce una pérdida de precisión respecto a los pesos originales, perceptible sobre todo en tareas matemáticas y de código.
- El modelo subyacente está entrenado principalmente en inglés; el rendimiento en castellano es limitado y no debe asumirse paridad con el inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala, especialmente en dominios especializados y con contexto largo.
- No se documenta soporte de tool calling ni de agentes; integrarlo en pipelines que dependan de function calling requiere validación previa.
- Aunque la licencia es MIT, conviene conservar el aviso de copyright original y verificar la licencia en la revisión de origen antes de redistribuir.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su correcto funcionamiento.
- Para producción se recomienda descargar desde `microsoft/phi-4-gguf` y verificar el hash contra el publicado aquí.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/phi-4-GGUF-mirror
- Repositorio oficial del GGUF: https://huggingface.co/microsoft/phi-4-gguf
- Repositorio oficial de Phi-4 (pesos safetensors): https://huggingface.co/microsoft/phi-4
- Anuncio de Phi-4 en Microsoft Research: https://www.microsoft.com/en-us/research/blog/phi-4-technical-report/
- Paper técnico de Phi-4: https://arxiv.org/abs/2412.08905
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
