# mradermacher/Vigil-4B-GGUF

## Resumen

Vigil-4B-GGUF es la versión cuantizada en formato GGUF del modelo Vigil-4B, desarrollado por yearningLab y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) orientado a tareas de auditoría SQL, gobernanza de bases de datos y generación de salidas estructuradas, con capacidades de razonamiento. La información disponible indica que está construido sobre una arquitectura de la familia Qwen 3.5, según las etiquetas del repositorio.

El modelo está pensado para su uso en conversación y generación de texto con énfasis en dominios técnicos relacionados con SQL y auditoría de bases de datos. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La relevancia de esta versión GGUF radica en que facilita el despliegue local en hardware de consumo mediante herramientas como llama.cpp u Ollama, ofreciendo cuantizaciones desde 2,1 GB (Q2_K) hasta 8,5 GB (f16).

La ficha se centra en la versión cuantizada GGUF publicada por mradermacher, que es un repositorio de cuantizaciones estáticas del modelo base yearningLab/Vigil-4B. No se dispone de información detallada sobre el entrenamiento, la longitud de contexto ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiquetas del repositorio) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh (chino), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a la familia Qwen 3.5. Se trata de un modelo transformer de aproximadamente 4,2 mil millones de parámetros, sin indicios de que sea un modelo de mezcla de expertos (MoE), ya que no se proporcionan parámetros activos. El modelo está orientado a tareas de razonamiento, generación de salidas estructuradas y auditoría SQL, según las etiquetas `reasoning`, `structured-output`, `sql`, `sql-audit` y `database-governance`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La versión publicada por mradermacher es una cuantización estática del modelo base yearningLab/Vigil-4B, realizada con `convert_type: hf` y `output_tensor_quantised: 1`. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think para modos de razonamiento según las etiquetas del repositorio.
- Generación de salidas estructuradas (structured output), útil para tareas que requieren formatos estrictos como JSON o SQL.
- Auditoría SQL y gobernanza de bases de datos, según las etiquetas del modelo.
- Capacidades conversacionales multi-turno (etiqueta `conversational`).
- Soporte multilingüe limitado a chino (zh) e inglés (en).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Auditoría de consultas SQL: el modelo puede revisar consultas SQL generadas o existentes para detectar problemas de seguridad, rendimiento o cumplimiento de políticas de gobernanza de datos, gracias a su especialización declarada en `sql-audit`.
- Generación de consultas SQL estructuradas: útil para asistentes que traducen requisitos en lenguaje natural a SQL válido, aprovechando su orientación a salidas estructuradas.
- Gobernanza de bases de datos: revisión de esquemas, políticas de acceso y documentación de bases de datos en entornos empresariales.
- Asistentes conversacionales técnicos: atención a desarrolladores y administradores de bases de datos en conversaciones multi-turno sobre consultas y buenas prácticas.
- Despliegue local en hardware de consumo: al estar disponible en GGUF con cuantizaciones desde 2,1 GB, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Pipelines de validación automatizada: integración en flujos de CI/CD para validar consultas SQL antes de su despliegue, usando la cuantización Q4_K_M o Q5_K_M como equilibrio entre calidad y velocidad.
- Prototipado de herramientas de análisis de datos: generación de consultas y explicaciones en entornos de análisis exploratorio con requisitos de privacidad que impiden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K aproximadamente 2,1 GB; Q3_K_S 2,2 GB; Q3_K_M 2,4 GB; Q3_K_L 2,6 GB; Q4_K_S e IQ4_XS 2,7 GB; Q4_K_M 2,8 GB; Q5_K_S 3,1 GB; Q5_K_M 3,2 GB; Q6_K 3,6 GB; Q8_0 4,6 GB; f16 8,5 GB. A estas cifras hay que añadir el espacio para el contexto KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 4 GB o más de VRAM usando cuantizaciones Q4 o inferiores; la versión f16 requiere alrededor de 8,5 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría, ya que no hay datos de benchmarks ni de contexto. A modo orientativo, se compara con modelos de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Vigil-4B-GGUF | ~4,2B | no disponible | Apache 2.0 | Sí (múltiples cuantizaciones) |
| Qwen2.5-3B / Qwen3-4B | ~3-4B | no disponible en esta ficha | Apache 2.0 (según familia Qwen) | Sí |
| Llama 3.2 3B | ~3,2B | no disponible en esta ficha | Llama Community License | Sí |

La comparativa detallada de rendimiento no está disponible por ausencia de benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta, pero al ser un modelo de 4,2B orientado a razonamiento y SQL, debe validarse la salida en entornos de producción, especialmente en consultas que afecten a datos reales.
- Limitaciones de contexto o idioma: solo se declaran chino e inglés; no hay soporte documentado de español ni de otros idiomas. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso comercial.
- Caveats para producción: las cuantizaciones Q3_K_M y Q2_K tienen calidad reducida según las notas del cuantizador; se recomienda Q4_K_M o superior para producción. No hay cuantizaciones ponderadas/imatrix disponibles. El repositorio tiene 0 likes y 598 descargas, lo que indica una adopción limitada y poca validación comunitaria. La fecha de creación del repositorio es 2026-12-21, por lo que se trata de una publicación reciente.
- El modelo base pertenece a yearningLab; la versión GGUF es una cuantización de terceros (mradermacher) y no debe asumirse paridad exacta de comportamiento con el modelo original.

## Enlaces

- Repositorio Hugging Face (versión GGUF): https://huggingface.co/mradermacher/Vigil-4B-GGUF
- Modelo base: https://huggingface.co/yearningLab/Vigil-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Vigil-4B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
