# mradermacher/phillama-3.8b-v0.1-GGUF

## Resumen

phillama-3.8b-v0.1-GGUF es la distribucion en formato GGUF del modelo phillama-3.8b-v0.1, un modelo de lenguaje conversacional de 3.821 millones de parametros (aproximadamente 3,8 mil millones) desarrollado por raincandy-u y cuantizado por mradermacher. El modelo base deriva de la familia Llama 3 y ha sido ajustado sobre el dataset Dextromethorphan-10k, un conjunto de datos conversacionales en ingles. Esta version GGUF esta pensada para inferencia local eficiente mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 3,8B en hardware de consumo, con cuantizaciones que van desde 1,5 GB (Q2_K) hasta 7,7 GB (f16). Al estar bajo licencia MIT, permite uso comercial sin las restricciones adicionales que impone la licencia Llama original, lo que lo hace atractivo para integraciones en productos.

No obstante, la informacion publicada es muy limitada: no se detallan la longitud de contexto, la composicion exacta del dataset de ajuste ni resultados de benchmarks. La model card se limita a listar las cuantizaciones disponibles y a remitir a la documentacion estandar de GGUF. Esta ficha refleja esa escasez de datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3, segun el nombre del modelo; no confirmado en la model card) |
| Parametros totales | 3.821.079.552 (3,8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 33,8 GB (incluye todas las cuantizaciones) |
| Modelo base | raincandy-u/phillama-3.8b-v0.1 |
| Dataset de ajuste | raincandy-u/Dextromethorphan-10k |
| Cuantizador | mradermacher (quants estaticos; versiones imatrix en repo separado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el nombre "phillama-3.8b" y la convencion de la familia Llama 3, es razonable inferir una arquitectura transformer decoder-only con atencion causal, pero este dato no esta confirmado en la informacion proporcionada. El modelo fue ajustado sobre el dataset Dextromethorphan-10k, del cual no se publican detalles sobre numero de tokens, composicion ni proceso de alineacion (RLHF/DPO). No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La aportacion de esta ficha concreta es la cuantizacion. mradermacher ha generado cuantizaciones estaticas (sin imatrix) en toda la escala K-quant, desde Q2_K hasta Q8_0 y f16. Las versiones con imatrix (pesos ponderados) estan disponibles en un repositorio separado (phillama-3.8b-v0.1-i1-GGUF), que suele ofrecer mejor calidad por bit que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Ajuste especifico sobre un dataset conversacional (Dextromethorphan-10k), orientado a dialogos multi-turno.
- Inferencia local mediante llama.cpp y ecosistema GGUF (Ollama, LM Studio, text-generation-webui, entre otros).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles declarado; no se confirman otros idiomas.
- No se documenta soporte de etiquetas think ni modos de pensamiento extendido.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles ejecutandose en una GPU de consumo con cuantizacion Q4_K_M (2,4 GB), adecuado para prototipos de chatbots sin dependencia de la nube.
- Prototipado rapido en estaciones de trabajo: gracias a su tamano reducido y a la licencia MIT, se puede integrar en herramientas internas de generacion de texto sin coste de licencia ni requisitos de infraestructura elevados.
- Experimentacion academica con cuantizaciones: el amplio rango de quants (de Q2_K a f16) permite estudiar el impacto de la cuantizacion en la calidad de salida sobre un mismo modelo base.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q2_K (1,5 GB) permite ejecutar el modelo en CPU o en GPUs con poca VRAM, util para demos y pruebas de concepto.
- Filtrado y clasificacion de texto en ingles: como modelo conversacional pequeno, puede emplearse para tareas de reescritura, resumen o clasificacion simple en pipelines ligeros.
- Base para fine-tuning posterior: al estar disponible el modelo base en safetensors y la licencia MIT, se puede partir de el para ajustes especificos en dominios concretos en ingles.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir la degradacion de calidad entre Q4_K_M, Q5_K_M y Q8_0 antes de desplegar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,5 GB
  - Q3_K_M: ~2,0 GB
  - Q4_K_M: ~2,4 GB
  - Q5_K_M: ~2,8 GB
  - Q6_K: ~3,2 GB
  - Q8_0: ~4,2 GB
  - f16: ~7,7 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M, como GTX 1650, RTX 3050 o superiores. Para Q8_0 se recomienda 6 GB o mas (RTX 3060, RTX 4060). Para f16, 10 GB o mas (RTX 3080, RTX 4080).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con cuantizaciones Q4 o inferiores. Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa no confirmada, un modelo de 3,8B en Q4_K_M suele generar decenas de tokens por segundo en GPUs de consumo modernas, pero no se aportan mediciones para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| phillama-3.8b-v0.1-GGUF | 3,8B | no disponible | MIT | GGUF | Ajuste conversacional sobre Dextromethorphan-10k; cuantizaciones de 1,5 a 7,7 GB |
| Llama 3.2 3B (Meta) | 3,2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Modelo oficial de Meta; contexto largo documentado; licencia con restricciones |
| Qwen2.5 3B (Alibaba) | 3,1B | 32K (segun documentacion de Alibaba) | Apache 2.0 | safetensors, GGUF | Multilingue (incluye espanol); buen rendimiento en codigo y matematicas |
| Phi-3-mini (Microsoft) | 3,8B | 4K/128K (segun variante) | MIT | safetensors, GGUF | Entrenado con datos sinteticos curados; buenos resultados en razonamiento |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de benchmarks del modelo phillama para contrastar rendimiento real. La principal ventaja de phillama es la licencia MIT y la disponibilidad de cuantizaciones; su principal desventaja es la ausencia de documentacion tecnica y de evaluaciones publicadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Model card extremadamente escasa: no se documentan contexto, datos de entrenamiento, proceso de alineacion ni limitaciones conocidas.
- Entrenado y ajustado solo en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de 3,8B sin evaluacion publicada; no apto para produccion sin validacion previa.
- Posibles sesgos derivados del dataset Dextromethorphan-10k, cuya composicion y procedencia no se detallan.
- El nombre "phillama" sugiere una derivacion de Llama 3, pero no se confirma la arquitectura ni la procedencia exacta de los pesos; conviene verificar antes de uso comercial.
- La licencia MIT del repositorio GGUF cubre la cuantizacion, pero el modelo base podria tener condiciones adicionales no documentadas; revisar el repositorio original antes de desplegar.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/phillama-3.8b-v0.1-GGUF
- Modelo base: https://huggingface.co/raincandy-u/phillama-3.8b-v0.1
- Dataset de ajuste: https://huggingface.co/datasets/raincandy-u/Dextromethorphan-10k
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/phillama-3.8b-v0.1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#phillama-3.8b-v0.1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
