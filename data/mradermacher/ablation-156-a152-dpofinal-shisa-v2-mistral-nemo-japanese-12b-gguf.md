# mradermacher/ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b-GGUF

## Resumen

`mradermacher/ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b-GGUF` es una version cuantizada en formato GGUF del modelo `shisa-ai/ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b`, un modelo de lenguaje conversacional de aproximadamente 12.250 millones de parametros derivado de la familia Mistral Nemo. La cuantizacion ha sido realizada por el usuario mradermacher, que publica conversiones GGUF de modelos existentes para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base procede de shisa-ai, un proyecto centrado en modelos de lenguaje para japones, y su nombre indica una ablacion experimental (ablation-156-a152) sobre una variante Shisa v2 basada en Mistral Nemo. El repositorio GGUF ofrece 11 niveles de cuantizacion estatica, desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), lo que permite desplegar el modelo en GPUs de consumo y en CPU.

Su relevancia practica radica en que permite ejecutar localmente un modelo de 12B con soporte conversacional en espanol de forma sencilla, aunque la informacion publicada sobre el modelo base es muy limitada: no se detallan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Nemo; detalles no disponibles) |
| Parametros totales | 12.247.782.400 (~12,25B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun metadatos del Hub); el nombre del modelo base sugiere japones, pero no esta confirmado en la ficha |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a la familia Mistral Nemo, un transformer decoder-only de aproximadamente 12B de parametros. El nombre del repositorio indica que se trata de una ablacion (`ablation-156-a152`) sobre una variante `shisa-v2-mistral-nemo-japanese-12b`, lo que sugiere un proceso de ajuste fino supervisado y posiblemente DPO (`dpofinal`), pero no se dispone de informacion detallada sobre el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni la metodologia exacta de alineacion.

La cuantizacion GGUF ha sido generada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, segun los comentarios de la model card. No se han publicado cuantizaciones ponderadas o con imatrix en el momento de la ficha; el autor indica que podrian solicitarse mediante una discusion comunitaria. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 12B basado en Mistral Nemo, aunque no estan documentadas explicitamente.
- Soporte multilingue: los metadatos declaran `en`; el nombre del modelo base menciona japones, pero no hay confirmacion en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando las cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB), ofreciendo respuestas conversacionales sin depender de APIs externas.
- Prototipado de chatbots en entornos sin conexion: gracias al formato GGUF y a la compatibilidad con llama.cpp, Ollama y LM Studio, es adecuado para desplegar un chatbot en entornos aislados o con requisitos de privacidad.
- Evaluacion de ablaciones de ajuste fino: al tratarse de una ablacion experimental, resulta util para investigadores que quieran comparar el efecto de distintas configuraciones de entrenamiento sobre el modelo base.
- Generacion de texto en aplicaciones de escritorio: la cuantizacion Q4_K_S (7,2 GB) permite integrar el modelo en aplicaciones de escritorio con 8 GB de VRAM.
- Experimentacion con cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite estudiar el compromiso entre calidad y tamano en un modelo de 12B.
- Fine-tuning posterior sobre el modelo cuantizado o sobre el base: el modelo base en formato transformers puede servir de punto de partida para ajustes especificos, aunque la licencia no esta confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 GB (Q2_K) y 13,5 GB (Q8_0), segun la cuantizacion elegida; Q4_K_M requiere aproximadamente 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 para el modelo base sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; con 6 GB para Q3_K_M; con 16 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF) | ~12,25B | no disponible | no disponible | GGUF | Cuantizacion de una ablacion de Shisa v2 sobre Mistral Nemo |
| Mistral Nemo base | ~12B | 128k (segun documentacion publica de Mistral) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF | Modelo original del que deriva la familia |
| Shisa v2 Mistral Nemo Japanese 12B | ~12B | no disponible | no disponible | safetensors, GGUF | Modelo base del que procede esta ablacion |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento ni de licencia del modelo concreto.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar si el uso comercial esta permitido.
- Al ser una ablacion experimental, el rendimiento puede ser inferior al de la version final del modelo Shisa v2.
- Los metadatos declaran solo ingles (`en`), aunque el nombre del modelo base sugiere japones; el soporte real de idiomas no esta verificado.
- No hay benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- El riesgo de alucinacion es el habitual en modelos de 12B sin datos de alineacion documentados.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- No se dispone de informacion sobre tool calling, agentes ni capacidades multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b-GGUF
- Modelo base: https://huggingface.co/shisa-ai/ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b
- Pagina de resumen del autor: https://hf.tst.eu/model#ablation-156-a152.dpofinal-shisa-v2-mistral-nemo-japanese-12b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
