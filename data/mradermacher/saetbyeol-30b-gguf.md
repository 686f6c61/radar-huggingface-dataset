# mradermacher/Saetbyeol-30B-GGUF

## Resumen

Saetbyeol-30B es un modelo de lenguaje de 30.000 millones de parámetros (29.954.167.356 exactamente) publicado por el usuario gilje bajo licencia Apache 2.0. La model card lo etiqueta con las tags `saetbyeol` y `gemma4`, lo que sugiere que se trata de un ajuste fino o derivado de la familia Gemma, si bien no se detalla en la información disponible la arquitectura exacta ni el proceso de entrenamiento. El modelo está orientado a generación de texto conversacional en coreano e inglés.

La ficha que nos ocupa corresponde concretamente a la versión cuantizada en formato GGUF publicada por mradermacher, un conocido distribuidor de cuantizaciones estáticas para llama.cpp y ecosistemas compatibles. Esta versión facilita el despliegue en hardware de consumo y en entornos de inferencia local, al ofrecer desde cuantizaciones de 2 bits (Q2_K, 11,7 GB) hasta 8 bits (Q8_0, 31,9 GB), pasando por las recomendadas Q4_K_M y Q4_K_S.

El modelo acumula 2.314 descargas y el repositorio ocupa 206,9 GB, lo que refleja la inclusión de todas las variantes de cuantización. Es relevante para desarrolladores que necesiten un modelo de ~30B con soporte nativo de coreano e inglés y licencia permisiva, aunque la ausencia de benchmarks publicados y de documentación detallada sobre el entrenamiento limita la evaluación rigurosa de su calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `gemma4`, probablemente transformer derivado de Gemma) |
| Parámetros totales | 29.954.167.356 (~30B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original presumiblemente en safetensors |
| Tamaño del repositorio | 206,9 GB (todas las cuantizaciones) |
| Modelo base | gilje/Saetbyeol-30B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base gilje/Saetbyeol-30B. La tag `gemma4` en la model card sugiere una relación con la familia Gemma de Google, pero no se confirma si se trata de un fine-tune, un merge o un modelo entrenado desde cero. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución de esta ficha concreta es la cuantización estática realizada por mradermacher mediante su pipeline (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tanto cuantizaciones estándar K-quants como IQ4_XS, y el autor remite a una variante con cuantización ponderada/imatrix en el repositorio `mradermacher/Saetbyeol-30B-i1-GGUF`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta multi-turno (etiquetado como `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en coreano: el modelo está entrenado y etiquetado para coreano e inglés, por lo que puede desplegarse como chatbot de atención al cliente para mercados coreanohablantes, gestionando diálogos multi-turno con la cuantización Q4_K_M (18,3 GB) en una GPU de 24 GB.
- Generación de contenido en inglés y coreano: redacción de artículos, correos y documentación bilingüe, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones de atribución adicionales.
- Inferencia local en estaciones de trabajo: con Q4_K_S (17,4 GB) cabe en una RTX 4090 de 24 GB, permitiendo prototipado y desarrollo sin depender de APIs externas.
- Fine-tuning posterior sobre dominio específico: al ser Apache 2.0 y estar disponible el modelo base en formato completo, se puede ajustar para sectores como legal, sanitario o financiero en coreano.
- Traducción asistida coreano-inglés: aunque no se documenta explícitamente como tarea de traducción, el soporte bilingüe permite usarlo como base para pipelines de traducción con revisión humana.
- Despliegue en servidores con CPU y llama.cpp: las cuantizaciones Q2_K (11,7 GB) y Q3_K_S (13,5 GB) permiten ejecución en máquinas sin GPU dedicada, útil para entornos de bajo coste o pruebas.
- Investigación sobre modelos coreanos: como base para estudiar el comportamiento de modelos de ~30B en coreano, dado que hay pocos modelos abiertos de este tamaño con soporte nativo de ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~12 GB
  - Q3_K_S: ~14 GB
  - Q3_K_M: ~15 GB
  - Q3_K_L: ~16,5 GB
  - IQ4_XS: ~17 GB
  - Q4_K_S: ~17,5 GB
  - Q4_K_M: ~18,5 GB
  - Q5_K_S: ~21 GB
  - Q5_K_M: ~21,5 GB
  - Q6_K: ~25 GB
  - Q8_0: ~32 GB
- GPU recomendadas:
  - Q4_K_M y Q4_K_S: RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen para contexto.
  - Q5 y Q6: A100 40 GB, RTX A6000 (48 GB) o dos GPU de 24 GB.
  - Q8_0: A100 40 GB o H100.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones Q4_K_S y Q4_K_M caben en una RTX 4090/3090 de 24 GB; las Q2_K y Q3 caben en GPUs de 12-16 GB (RTX 4070 Ti, 4080).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (vLLM con soporte GGUF, si bien el soporte de K-quants en vLLM es limitado). También es compatible con endpoints de inferencia según la tag `endpoints_compatible`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa. Se indica a continuación una comparación estructural con alternativas de tamaño similar, marcando como "no disponible" los campos sin datos verificables.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Saetbyeol-30B (esta ficha) | ~30B | no disponible | ko, en | Apache 2.0 | Sí (mradermacher) |
| Gemma 2 27B (referencia de familia) | 27B | 8K | multilingüe | Gemma license | Sí (comunidad) |
| Qwen2.5 32B | 32B | 128K | multilingüe (incl. coreano) | Apache 2.0 | Sí (comunidad) |
| Yi 34B | 34B | 4K-200K según variante | en, zh | Apache 2.0 | Sí (comunidad) |

Nota: los datos de los modelos de comparación corresponden a conocimiento general de la familia y no a benchmarks medidos contra Saetbyeol-30B; no se han publicado comparaciones directas en la información disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no es posible evaluar su calidad frente a alternativas de forma objetiva.
- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado principalmente en coreano e inglés, es probable un rendimiento deficiente en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin datos de alineación (RLHF/DPO) documentados, no se puede estimar su mitigación.
- La longitud de contexto no está especificada, lo que impide planificar casos de uso con contextos largos.
- El modelo base no incluye documentación sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de contaminación o sesgos de dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que el modelo base cumpla efectivamente con dicha licencia (la tag `gemma4` podría implicar obligaciones adicionales si deriva de Gemma, cuya licencia es distinta).
- El repositorio incluye 11 cuantizaciones que suman 206,9 GB; conviene descargar solo la variante necesaria para evitar consumo innecesario de almacenamiento.
- No se garantiza soporte de tool calling ni de agentes; no debe asumirse en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Saetbyeol-30B-GGUF
- Modelo base: https://huggingface.co/gilje/Saetbyeol-30B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Saetbyeol-30B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Saetbyeol-30B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
