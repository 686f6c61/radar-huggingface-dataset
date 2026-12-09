# mradermacher/Lythri-Gala-7B-GGUF

## Resumen

Lythri-Gala-7B-GGUF es la distribución en formato GGUF del modelo Lythri-Gala-7B, un modelo de lenguaje de 7.463.013.674 parámetros (aproximadamente 7,46 mil millones) desarrollado originalmente por Lythri y cuantizado por mradermacher para su uso en inferencia local y en dispositivos. El modelo está orientado a tareas de apoyo emocional, compañía conversacional, escritura creativa y conversación general, según las etiquetas de la model card.

La relevancia de esta ficha reside en que se trata de una cuantización comunitaria (no oficial) que permite ejecutar un modelo de 7B en hardware de consumo mediante el ecosistema GGUF/llama.cpp. El repositorio ofrece un abanico amplio de cuantizaciones, desde Q2_K (4,5 GB) hasta f16 (15,0 GB), lo que facilita el despliegue en GPUs con poca VRAM o incluso en CPU.

No se dispone de información detallada sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks en la información proporcionada. La licencia declarada es Apache 2.0, lo que permite uso comercial con atribución, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 7B, sin detalle en la informacion) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Lythri-Gala-7B en la documentación proporcionada. Por el número de parámetros (7,46 mil millones) y la librería declarada (transformers), se trata presumiblemente de un transformer decoder-only de escala 7B, pero no se confirma en la información disponible. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado.

La model card de esta cuantización se limita a describir el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros GGUF generados. No se documentan innovaciones técnicas de arquitectura ni de decodificación. Para detalles de entrenamiento y arquitectura habría que consultar el repositorio del modelo base Lythri/Lythri-Gala-7B.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Apoyo emocional y compañía conversacional (etiquetas emotional-support y companion).
- Escritura creativa (etiqueta creative-writing).
- Conversación general y respuesta a instrucciones (etiqueta conversational).
- Ejecución en dispositivo (on-device) gracias a las cuantizaciones GGUF de bajo peso.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Asistente de apoyo emocional en local: el modelo puede mantener conversaciones de acompañamiento en inglés ejecutándose en un portátil con GPU de consumo, gracias a las cuantizaciones Q4_K_M (5,4 GB) que caben en 8 GB de VRAM.
- Chatbot de compañía en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama para ofrecer respuestas conversacionales sin depender de la nube, con la cuantización Q5_K_M (5,8 GB) como equilibrio entre calidad y tamaño.
- Generación de textos creativos: útil para borradores de relatos, diálogos o ejercicios de escritura en inglés, usando Q6_K (6,3 GB) para mayor fidelidad.
- Prototipado de interfaces conversacionales: permite a desarrolladores probar flujos de diálogo multi-turno en local antes de escalar a modelos mayores o a APIs.
- Investigación en interacción humano-máquina: sirve como base para estudiar respuestas empáticas y estilos conversacionales en entornos controlados.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse on-device, los datos del usuario no salen del equipo, lo que encaja en escenarios sensibles de salud emocional o diarios personales.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantización en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~4,7–5,1 GB
  - IQ4_XS: ~5,2 GB
  - Q4_K_S / Q4_K_M: ~5,3–5,4 GB
  - Q5_K_S / Q5_K_M: ~5,7–5,8 GB
  - Q6_K: ~6,3 GB
  - Q8_0: ~8,1 GB
  - f16: ~15,0 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100/H100 no son necesarias para un 7B.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_M o Q5_K_M; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que se recomienda el modelo base en safetensors para esos entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas. Se indica "no disponible" para evitar inferencias sin respaldo.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-GGUF | 7,46 B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria de mradermacher |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Modelo orientado a conversación y apoyo emocional: no debe usarse como sustituto de atención psicológica o médica profesional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que impide planificar conversaciones largas con garantías.
- Cuantización comunitaria no oficial: la calidad puede diferir del modelo base en safetensors, especialmente en Q2_K y Q3_K_M (marcada como "lower quality" por el autor).
- Licencia Apache 2.0 declarada en esta cuantización, pero conviene verificar la licencia del modelo base Lythri/Lythri-Gala-7B antes de uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en inglés es probable que presente sesgos culturales y lingüísticos propios de ese corpus.
- El repositorio tiene 0 likes y 1557 descargas, lo que sugiere poca validación comunitaria; úsese con cautela en producción.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/Lythri-Gala-7B-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Lythri-Gala-7B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Lythri-Gala-7B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
