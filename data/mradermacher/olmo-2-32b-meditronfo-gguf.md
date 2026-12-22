# mradermacher/OLMo-2-32B-MeditronFO-GGUF

## Resumen

OLMo-2-32B-MeditronFO-GGUF es la version cuantizada en formato GGUF del modelo EPFLiGHT/OLMo-2-32B-MeditronFO, un modelo de lenguaje especializado en dominio medico y clinico derivado de la familia OLMo 2 de 32.000 millones de parametros. Lo publica el usuario mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base lo desarrolla EPFLiGHT (EPFL) y se entrena sobre el dataset EPFLiGHT/fully-open-meditron, orientado a tareas de salud y medicina.

El modelo resuelve la necesidad de disponer de un LLM de dominio medico con licencia permisiva (Apache 2.0) y pesos completamente abiertos, entrenado con datos tambien abiertos, lo que facilita la reproducibilidad y la auditoria en entornos clinicos y de investigacion. La relevancia actual radica en que la mayoria de los modelos medicos de referencia (Med-PaLM, Meditron original, etc.) tienen pesos cerrados o licencias restrictivas; este modelo ofrece una alternativa abierta de 32B parametros.

Esta ficha describe la version GGUF, que incluye cuantizaciones estaticas desde Q2_K (12,1 GB) hasta Q8_0 (34,4 GB), permitiendo desplegar el modelo en hardware de consumo con cuantizaciones bajas y en GPUs de datacenter con cuantizaciones altas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia OLMo 2, no disponible el detalle exacto en la informacion proporcionada) |
| Parametros totales | 32.234.279.936 (32,2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en mradermacher/OLMo-2-32B-MeditronFO-i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es OLMo-2-32B-MeditronFO, un transformer de 32.234.279.936 parametros derivado de la familia OLMo 2. La informacion disponible no detalla la arquitectura interna concreta (numero de capas, dimensiones, atencion, etc.), pero OLMo 2 es una familia de transformers densos con pesos y datos de entrenamiento completamente abiertos. El sufijo "FO" (fully-open) indica que tanto los pesos como el dataset de entrenamiento (EPFLiGHT/fully-open-meditron) son abiertos.

El entrenamiento se realiza sobre el dataset EPFLiGHT/fully-open-meditron, orientado a contenido medico y clinico. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el formato transformers del modelo base, con cuantizaciones estaticas y una version adicional con imatrix (weighted quants) para mayor calidad.

## Capacidades

- Generacion de texto en ingles con enfasis en dominio medico y clinico.
- Razonamiento clinico y respuesta a preguntas de salud (segun el dataset de entrenamiento).
- Conversacional: el modelo esta etiquetado como "conversational" y compatible con endpoints.
- Capacidad de seguir instrucciones (fine-tuning sobre dataset medico, aunque no se detalla el metodo).
- No se documenta soporte explicito de tool calling, function calling, agentes o multi-step reasoning en la informacion disponible.
- No se documenta soporte multimodal (vision, audio) ni modo de pensamiento (thinking).
- Multilingue: solo ingles segun los metadatos (language: en).

## Casos de uso

- Asistencia en documentacion clinica: el modelo puede redactar resumenes de historiales o notas clinicas en ingles gracias a su especializacion en dominio medico, aunque requiere validacion humana.
- Respuesta a preguntas medicas para profesionales: util como apoyo en consultas sobre terminologia, protocolos o literatura medica en ingles, con la ventaja de ser un modelo abierto y auditable.
- Investigacion en NLP clinico: al ser completamente abierto (pesos y dataset), permite reproducir y auditar experimentos en tareas de salud sin restricciones de licencia.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente con llama.cpp en cuantizaciones Q4_K_M (19,6 GB), se puede usar en infraestructura propia sin enviar datos clinicos a terceros.
- Generacion de contenido educativo sanitario: redaccion de material divulgativo en ingles sobre enfermedades, tratamientos o prevencion, con revision posterior.
- Evaluacion comparativa de modelos medicos: sirve como referencia abierta de 32B parametros para comparar con modelos cerrados en benchmarks de dominio clinico.
- Integracion en pipelines de investigacion: al estar disponible en GGUF y transformers, se puede integrar en entornos de experimentacion con vLLM o llama.cpp para estudios de escalado o fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: 12,1 GB de pesos, ~14-16 GB de VRAM con overhead de contexto.
  - Q4_K_M: 19,6 GB de pesos, ~22-24 GB de VRAM.
  - Q8_0: 34,4 GB de pesos, ~38-40 GB de VRAM.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o A6000 (48 GB); para Q8_0, A100 40GB/80GB o H100.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M en GPUs de 24 GB (RTX 3090/4090); Q3_K_S (14,2 GB) cabe en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OLMo-2-32B-MeditronFO-GGUF (este) | 32,2B | no disponible | Apache 2.0 | GGUF + base transformers | Dominio medico, fully open |
| Meditron-70B | 70B | no disponible | Llama 2 (restrictiva) | Pesos abiertos con licencia | Mayor tamano, licencia no permisiva |
| BioMistral-7B | 7B | no disponible | Apache 2.0 | Pesos abiertos | Mucho menor tamano, dominio biomedico |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 (restrictiva) | Pesos abiertos | Generalista, no especializado en medicina |

La comparativa se basa en conocimiento general de la categoria; no se dispone de datos de benchmarks del modelo en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos medicos en ingles, puede reflejar sesgos de las fuentes clinicas utilizadas.
- Riesgo de alucinacion: alto en dominio medico, como en cualquier LLM; no debe usarse como sustituto de juicio clinico profesional.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar conversaciones largas con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse para cumplir con sus terminos (el dataset EPFLiGHT/fully-open-meditron se declara abierto).
- Caveats para produccion: no hay benchmarks publicados que validen su rendimiento clinico; las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; el modelo no documenta soporte de tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.
- Advertencia regulatoria: el uso en entornos clinicos reales puede estar sujeto a normativas sanitarias (por ejemplo, MDR en la UE) que exigen validacion especifica.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/OLMo-2-32B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/OLMo-2-32B-MeditronFO
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/OLMo-2-32B-MeditronFO-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#OLMo-2-32B-MeditronFO-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
