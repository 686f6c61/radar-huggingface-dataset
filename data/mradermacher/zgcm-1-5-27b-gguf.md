# mradermacher/ZGCM-1.5-27B-GGUF

## Resumen

ZGCM-1.5-27B es un modelo de lenguaje multimodal de 26.900 millones de parámetros (26.895.998.464 exactamente según los pesos en safetensors) desarrollado por zgcagi. Esta ficha cubre la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base se distribuye bajo licencia Apache 2.0 y está etiquetado como multimodal, con capacidades declaradas de razonamiento, generación de código, uso de agentes, tool calling y contexto largo.

La relevancia de esta publicación radica en que mradermacher ofrece un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0, además de IQ4_XS y los suplementos mmproj para la parte multimodal), lo que reduce la barrera de entrada para probar un modelo de 27B en GPUs consumer. Además, existe una variante con cuantización ponderada por imatrix en un repositorio separado, orientada a preservar mejor la calidad en los cuantizados de menor tamaño.

No obstante, la información pública disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantización y no documenta arquitectura detallada, datos de entrenamiento, benchmarks ni límites de contexto del modelo original. Los datos que faltan se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como multimodal; detalles del transformer no documentados) |
| Parámetros totales | 26.895.998.464 (≈26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) y chino (zh) según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base zgcagi/ZGCM-1.5-27B. Las etiquetas de la model card indican que se trata de un modelo multimodal con capacidades de razonamiento, código, agente, tool-use, post-entrenamiento y contexto largo, pero no se especifica si emplea un transformer denso, una arquitectura híbrida ni el mecanismo de atención. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El único dato concreto sobre el entrenamiento es la referencia al dataset zgcagi/ZGCM-1.5-Data, empleado presumiblemente en la fase de post-entrenamiento o ajuste. La presencia de los ficheros mmproj (Q8_0 y f16) confirma que el modelo incorpora un proyector multimodal para procesar entradas de imagen, aunque no se especifica qué codificador visual utiliza ni cómo se alinea con el modelo de lenguaje.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento (etiqueta "reasoning" en la model card; no se detalla si usa modo de pensamiento explícito).
- Generación y comprensión de código (etiqueta "code").
- Capacidades multimodales: procesamiento de imágenes mediante el proyector mmproj incluido en el repositorio.
- Soporte de tool calling / function calling (etiqueta "tool-use").
- Uso como agente y razonamiento multi-paso (etiqueta "agent").
- Manejo de contexto largo (etiqueta "long-context", sin cifra publicada).
- Multilingüe limitado a inglés y chino según la model card del modelo base.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, ejecutándose con cuantización Q4_K_M (16,9 GB) en una GPU consumer de gama alta.
- Agente con tool calling: al soportar function calling, puede conectarse a APIs externas (búsqueda, bases de datos, ejecución de código) en flujos de razonamiento multi-paso para automatizar tareas de soporte técnico.
- Análisis de documentos con imágenes: gracias al proyector multimodal, puede procesar capturas, diagramas o formularios escaneados junto a texto para extraer información estructurada.
- Atención al cliente bilingüe inglés-chino: adecuado para entornos que requieran conversaciones multi-turno en ambos idiomas, con la ventaja de poder desplegarse on-premise por su licencia Apache 2.0.
- Procesamiento de contexto largo: para resumir o consultar sobre documentos extensos (informes, expedientes) en local, siempre que se verifique empíricamente la ventana de contexto real del modelo.
- Prototipado e investigación: la disponibilidad de cuantizaciones desde Q2_K (11,2 GB) permite experimentar con un modelo de 27B en equipos modestos antes de escalar a infraestructura mayor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en hardware propio, los datos no salen de la infraestructura del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de rendimiento con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,2 GB.
  - Q3_K_M: ~13,6 GB.
  - IQ4_XS: ~15,6 GB.
  - Q4_K_S / Q4_K_M: ~15,7 / ~16,9 GB.
  - Q5_K_M: ~19,5 GB.
  - Q6_K: ~22,2 GB.
  - Q8_0: ~28,7 GB.
  - Suplemento multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16), adicional.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar hasta Q6_K con margen limitado para contexto; Q4_K_M es la opción recomendada por el autor para velocidad. Para Q8_0 se requiere una GPU de 32 GB o superior (A100 40 GB, H100, RTX A6000). Para Q2_K–Q4 puede bastar una RTX 3090/4080 de 16–24 GB, o incluso GPUs de 12 GB con Q2_K y contexto reducido.
- Cabe en GPU consumer: sí, en RTX 3090, 4080, 4090 y equivalentes, eligiendo la cuantización según la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio está etiquetado como "endpoints_compatible".
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría, por lo que no es posible establecer una comparación rigurosa de parámetros, contexto o benchmarks frente a alternativas.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta arquitectura, contexto máximo, datos de entrenamiento ni benchmarks del modelo base; cualquier evaluación de calidad debe realizarse empíricamente.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está verificado y podría ser deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos publicados sobre mitigaciones o tasas de error.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_S) degradan la calidad de forma notable; el autor recomienda Q4_K_M o superiores para uso práctico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de un autor (zgcagi) con documentación escasa; conviene verificar la procedencia y los términos del modelo original antes de desplegarlo en producción.
- El repositorio tiene 0 likes y un volumen de descargas moderado (1.821), lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZGCM-1.5-27B-GGUF
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ZGCM-1.5-27B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ZGCM-1.5-27B-GGUF
- Dataset: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
