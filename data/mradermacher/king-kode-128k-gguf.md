# mradermacher/King-Kode-128k-GGUF

## Resumen

King-Kode-128k-GGUF es la versión cuantizada en formato GGUF del modelo King-Kode-128k, desarrollado originalmente por KingyJr y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 33.300 millones de parámetros (dato confirmado a partir de los pesos en safetensors del modelo base), orientado a tareas conversacionales y de generación de código, como sugiere el nombre "Kode". La versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precisión completa.

El modelo base declara un contexto de 128.000 tokens (deducible del sufijo "128k" del nombre), lo que lo sitúa en la categoría de modelos de contexto largo. La cuantización la firma mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF, que ofrece múltiples variantes estáticas (Q2_K a Q8_0) con tamaños que van desde 12,5 GB hasta 35,5 GB.

La relevancia de esta ficha radica en que permite a desarrolladores evaluar rápidamente si el modelo encaja en su infraestructura: las cuantizaciones Q4_K_M (20 GB) y Q5_K_M (23,6 GB) son las opciones intermedias recomendadas para equipos con 24 GB de VRAM, mientras que las variantes Q2_K y Q3 permiten desplegarlo en GPUs de 16 GB con pérdida de calidad. No obstante, la información pública disponible es escasa: no hay benchmarks, no se detalla la licencia y la model card del cuantizador es puramente procedimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido del uso de transformers y GGUF) |
| Parámetros totales | 33.339.937.792 (~33,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (inferido del nombre; no confirmado en la model card) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base KingyJr/King-Kode-128k en la documentación proporcionada. Por el uso de la librería `transformers` y la conversión a GGUF, se infiere una arquitectura transformer decoder-only estándar, pero no se confirma si emplea atención lineal, decodificación especulativa, mezcla de expertos u otras innovaciones. El número de parámetros (33,3 B) sugiere un modelo denso de tamaño medio-grande, aunque no se puede descartar una configuración MoE sin datos adicionales.

Tampoco hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del cuantizador no incluye estos datos, y la del modelo original no se ha proporcionado en la información disponible. El nombre "King-Kode" y la etiqueta "conversational" apuntan a un entrenamiento orientado a código y diálogo, pero es una inferencia, no un dato confirmado.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y se distribuye con plantilla de chat compatible con `transformers` y llama.cpp.
- Generación de código: el nombre "Kode" sugiere especialización en tareas de programación, aunque no se detalla en la documentación.
- Contexto largo: el sufijo "128k" indica una ventana de 128.000 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Multilingüismo: limitado al inglés según la etiqueta `language: en`; no se declaran otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: con la cuantización Q4_K_M (20 GB) el modelo cabe en una RTX 4090 o A6000 y puede ofrecer autocompletado y generación de código sin depender de APIs externas, útil para entornos con requisitos de privacidad.
- Análisis de repositorios y documentación extensa: la ventana de 128k tokens permite cargar archivos de código o documentación técnica completos y hacer preguntas sobre ellos en una sola pasada, sin fragmentar el contexto.
- Chat de soporte técnico multi-turno: el modelo puede mantener conversaciones largas con historial extenso gracias al contexto de 128k, adecuado para mesas de ayuda donde se arrastran conversaciones previas.
- Generación de documentación técnica: a partir de código fuente o especificaciones, el modelo puede redactar READMEs, comentarios y guías de API, aprovechando su orientación a código.
- Refactorización asistida: con contexto largo, puede recibir varios módulos de un proyecto y proponer cambios coherentes entre ellos, algo que modelos de 8k-32k no pueden hacer sin trocear.
- Prototipado rápido en estaciones de trabajo con GPU única: las cuantizaciones Q2_K (12,5 GB) y Q3_K_S (14,5 GB) permiten ejecutar el modelo en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para pruebas y demos, aunque con menor calidad.
- Investigación sobre cuantización: al ofrecer 11 variantes de cuantización, es útil para estudiar el impacto de la compresión en la calidad de un modelo de 33B, comparando perplejidad y salidas entre Q2_K y Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, más overhead de contexto):
  - Q2_K (12,5 GB): ~14-15 GB con contexto moderado.
  - Q3_K_S (14,5 GB): ~16-17 GB.
  - Q4_K_M (20,0 GB): ~22-23 GB.
  - Q5_K_M (23,6 GB): ~26-27 GB.
  - Q6_K (27,5 GB): ~30 GB.
  - Q8_0 (35,5 GB): ~38 GB.
- GPUs recomendadas:
  - RTX 4090 (24 GB): Q4_K_M y Q5_K_S caben; Q5_K_M al límite.
  - RTX 4080 / 4060 Ti 16 GB: Q2_K y Q3_K_S.
  - A6000 (48 GB) / A100 40 GB: Q6_K y Q8_0 sin problemas.
  - H100 80 GB: Q8_0 con contexto largo completo.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M y en GPUs de 16 GB con Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python). No es compatible directamente con vLLM o TGI en formato GGUF, aunque el modelo base en safetensors sí podría cargarse en vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; dependerán de la GPU y de la cuantización. Como referencia general para 33B en Q4_K_M sobre RTX 4090, se espera un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| King-Kode-128k (este) | 33,3 B | 128k (inferido) | no disponible | GGUF / safetensors | Hugging Face |
| Qwen2.5-Coder-32B | 32,5 B | 128k | Apache 2.0 | safetensors / GGUF | Hugging Face, muy extendido |
| DeepSeek-Coder-V2-Lite | 16 B (MoE, 2,4 B activos) | 128k | DeepSeek License | safetensors / GGUF | Hugging Face |
| CodeLlama-34B | 34 B | 16k | Llama 2 License | safetensors / GGUF | Hugging Face |

La comparativa se basa en categoría y tamaño, no en rendimiento medido, ya que no hay benchmarks de King-Kode-128k. Qwen2.5-Coder-32B es la alternativa más directa por tamaño y contexto, con licencia permisiva y amplia adopción; DeepSeek-Coder-V2-Lite ofrece menor coste de inferencia por su arquitectura MoE; CodeLlama-34B tiene contexto mucho menor y licencia más restrictiva.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es un riesgo importante para producción; habría que contactar con el autor del modelo base (KingyJr) antes de desplegarlo comercialmente.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad en código, matemáticas o razonamiento; las afirmaciones sobre capacidades son inferencias del nombre y las etiquetas.
- Riesgo de alucinación: como cualquier modelo generativo sin datos de alineación documentados, puede inventar APIs, funciones o hechos. No se confirma si se aplicó RLHF/DPO.
- Contexto de 128k inferido, no confirmado: el sufijo del nombre lo sugiere, pero la model card no lo declara explícitamente; verificar antes de confiar en ventanas largas.
- Modelo cuantizado: las variantes Q2_K y Q3_K introducen pérdida de calidad notable; para producción se recomienda Q4_K_M o superior.
- Autor del cuantizador distinto del autor del modelo: mradermacher solo convierte formatos; la responsabilidad sobre sesgos y calidad recae en KingyJr, cuya documentación no se ha podido verificar.
- Descargas bajas (250) y pocos likes (2): ecosistema reducido, poca validación comunitaria y escaso soporte si aparecen problemas.
- Repo de 226,6 GB: incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario para evitar consumo excesivo de disco y ancho de banda.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/King-Kode-128k-GGUF
- Modelo base: https://huggingface.co/KingyJr/King-Kode-128k
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/King-Kode-128k-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#King-Kode-128k-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
