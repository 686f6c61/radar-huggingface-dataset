# mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo hletrd/Qwen3-4B-Instruct-2507-Uncensored, una variante "abliterated" y sin censura de Qwen3-4B-Instruct-2507. El modelo base pertenece a la familia Qwen3 de Alibaba y se enmarca en la version Instruct de julio de 2025 (2507), con 4.022.468.096 parametros en pesos completos.

El trabajo de mradermacher consistente unicamente en convertir y cuantizar el modelo base a formato GGUF para su uso con llama.cpp y herramientas compatibles, ofreciendo 12 variantes de cuantizacion desde Q2_K (1,8 GB) hasta f16 (8,2 GB). El interes practico reside en que permite ejecutar un modelo de 4.000 millones de parametros en GPU de consumo y en CPU, con una ventana de contexto reducida de VRAM y licencia Apache 2.0.

Su relevancia actual es doble: por un lado, ofrece una alternativa de despliegue local ligero; por otro, la naturaleza "uncensored/abliterated" implica la eliminacion o reduccion de los mecanismos de rechazo del modelo original, lo que exige precauciones adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atencion no disponibles en la informacion) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original esta en formato Transformers |

## Arquitectura y entrenamiento

El modelo original es Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros perteneciente a la familia Qwen3. Sobre el se ha aplicado un proceso de "abliteration" que elimina o atenua las direcciones internas asociadas al rechazo de peticiones, dando lugar a la variante Uncensored de hletrd. El repositorio de mradermacher contiene exclusivamente las cuantizaciones GGUF de ese modelo, generadas con un proceso de cuantizacion estandar de llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Tampoco se documenta el procedimiento exacto de abliteration aplicado por el autor original del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada al formato instruct.
- Razonamiento y respuesta a instrucciones generales, heredados de Qwen3-4B-Instruct-2507.
- Respuestas sin los filtros de rechazo habituales del modelo original (variante uncensored/abliterated).
- Compatibilidad con endpoints y con motores de inferencia que consumen GGUF (llama.cpp, Ollama y similares).
- Uso con vLLM etiquetado en los metadatos, aunque las cuantizaciones GGUF se emplean tipicamente con llama.cpp.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.
- Multilingue: los metadatos solo declaran ingles.

## Casos de uso

- Despliegue local en portatil o estacion de trabajo sin GPU dedicada: las cuantizaciones Q4_K_S o Q4_K_M (2,5-2,6 GB) caben en RAM y permiten inferencia en CPU con llama.cpp.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo responde a instrucciones genericas con un coste de recursos muy bajo en comparacion con modelos de 30 B o 70 B.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar como se degrada el comportamiento de rechazo tras eliminar direcciones internas, comparandola con Qwen3-4B-Instruct-2507 original.
- Evaluacion de cuantizaciones: los 12 niveles disponibles (de Q2_K a f16) permiten medir el impacto de la cuantizacion en perplexidad y calidad en un mismo modelo de referencia.
- Pipelines de generacion de texto en entornos aislados (air-gapped): al ser GGUF y Apache 2.0, puede desplegarse en servidores internos sin dependencias externas.
- Filtrado y clasificacion de contenido sensible: al no aplicar rechazos, puede utilizarse para tareas de moderacion o etiquetado en las que el modelo estandar se negaria a responder.
- Experimentos de fine-tuning ligero o LoRA sobre un modelo de 4 B cuantizado en Q8_0 o f16, como base economica para dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de perplexidad para estas cuantizaciones concretas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~1,8 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2,0-2,3 GB
  - IQ4_XS: ~2,4 GB
  - Q4_K_S / Q4_K_M: ~2,5-2,6 GB
  - Q5_K_S / Q5_K_M: ~2,9-3,0 GB
  - Q6_K: ~3,4 GB
  - Q8_0: ~4,4 GB
  - f16: ~8,2 GB
- GPU de consumo: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070 o superiores) puede ejecutar comodamente Q4_K_M o Q5_K_M; f16 requiere al menos 10-12 GB de VRAM si se quiere margen para el KV cache.
- GPU de centro de datos: A100, H100 y L40S son sobredimensionadas para este modelo; su uso solo se justifica por concurrencia alta o batching.
- Modelos de 4 B en Q4_K: cabe en practicamente cualquier GPU consumer moderna y en CPUs de gama media con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama (via Modelfile), LM Studio, koboldcpp y otros motores compatibles con GGUF. La etiqueta vllm aparece en los metadatos, pero las cuantizaciones GGUF no se suelen servir con vLLM de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, en una RTX 4090 con Q4_K_M deberia ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,02 B | No disponible | 12 (Q2_K a f16) | Apache 2.0 | Este modelo; GGUF estatico de una variante abliterated |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored | 4,02 B | No disponible | Pesos Transformers (no GGUF) | Apache 2.0 | Modelo base sin cuantizar |
| Qwen3-4B-Instruct-2507 (original de Alibaba) | 4,02 B | No disponible en esta ficha | Pesos Transformers, GGUF comunitarios | Apache 2.0 | Version oficial con filtros de seguridad intactos |
| mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF | 4,02 B | No disponible | Cuantizaciones imatrix (i1) | Apache 2.0 | Variante con cuantizacion ponderada del mismo modelo |

La diferencia clave frente al modelo original de Qwen es la eliminacion de los mecanismos de rechazo; frente al modelo base de hletrd, este repositorio anade el formato GGUF y las cuantizaciones listas para llama.cpp.

## Limitaciones y advertencias

- La variante es "abliterated/uncensored": puede generar contenido que el modelo original rechazaria, incluyendo material sensible, ofensivo o potencialmente danino. No es adecuada para aplicaciones orientadas al publico sin moderacion adicional.
- Sesgos conocidos: hereda los sesgos del modelo Qwen3-4B-Instruct-2507 original; la abliteration puede amplificarlos o reducir los mecanismos de correccion.
- Riesgo de alucinacion: como todo modelo de 4 B, especialmente en tareas de razonamiento complejo o conocimiento factual fino. No hay evaluaciones publicadas que cuantifiquen este riesgo.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas superiores a las del Qwen3-4B-Instruct-2507 oficial sin verificar.
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador toda la responsabilidad sobre el contenido generado.
- Las cuantizaciones Q2_K y Q3_K_S tienen perdida de calidad notable; el propio autor marca Q3_K_M como "lower quality". Para produccion se recomienda Q4_K_M o superior.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en pipelines que dependan de function calling.
- El repositorio pesa 36,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base (hletrd/Qwen3-4B-Instruct-2507-Uncensored): https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
