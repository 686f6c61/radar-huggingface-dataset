# mradermacher/WikiMind-4-5B-E2B-Coder-GGUF

## Resumen

WikiMind-4-5B-E2B-Coder-GGUF es la version cuantizada en formato GGUF del modelo WikiMind-4-5B-E2B-Coder, un modelo de lenguaje especializado en generacion de codigo desarrollado por el proyecto WikiMind. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF en Hugging Face. El modelo esta etiquetado como basado en la arquitectura Gemma 4 y ha sido entrenado mediante SFT (supervised fine-tuning) con fusion de adaptadores LoRA.

Con aproximadamente 4.650 millones de parametros, el modelo esta disenado para tareas de programacion y conversacion en ingles y frances. La disponibilidad de cuantizaciones desde Q2_K hasta f16 permite ejecutarlo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo profesionales. Su licencia Apache 2.0 facilita el uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para tareas de generacion de codigo, con soporte multilingue limitado (frances e ingles) y un ecosistema de cuantizaciones amplio que reduce la barrera de entrada para desarrolladores que quieren integrar un asistente de codigo en sus flujos de trabajo sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (etiqueta `gemma4` en la model card) |
| Parametros totales | 4.647.450.147 (aproximadamente 4,65 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4, segun las etiquetas de la model card (`gemma4`). Se trata de un transformer decoder-only de aproximadamente 4,65 mil millones de parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) con fusion de adaptadores LoRA (`lora-merged` en las etiquetas), lo que indica que se partio de un modelo base y se ajusto con datos supervisados de codigo y conversacion.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La presencia de archivos `mmproj` (multi-modal projection) en el repositorio sugiere que el modelo base podria tener capacidades multimodales, aunque la model card no lo detalla explicitamente.

## Capacidades

- Generacion de texto y codigo en ingles y frances.
- Conversacion multi-turno (etiqueta `conversational`).
- Fine-tuning especifico para tareas de programacion (`code` en las etiquetas).
- Capacidades multimodales potenciales, inferidas por la presencia de archivos `mmproj` en el repositorio de cuantizaciones, aunque no confirmadas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a frances e ingles.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en el IDE: el modelo puede integrarse mediante llama.cpp u Ollama para autocompletar y generar funciones en ingles y frances, aprovechando su especializacion en codigo y su tamano reducido (3,5 GB en Q4_K_M) para ejecutarse en GPUs de consumo.
- Generacion de documentacion tecnica bilingue: con soporte para frances e ingles, el modelo puede redactar docstrings, comentarios y documentacion de API en ambos idiomas, util para equipos con presencia en mercados francoparlantes.
- Chatbot de soporte tecnico para desarrolladores: la etiqueta `conversational` y el entrenamiento SFT permiten gestionar conversaciones multi-turno sobre problemas de programacion, con la ventaja de desplegarse en infraestructura propia sin costes por token.
- Revision de codigo automatizada en pipelines de CI/CD: el modelo puede analizar diffs y sugerir correcciones o mejoras en pull requests, ejecutandose en un servidor con GPU moderada gracias a las cuantizaciones Q4_K_S o Q4_K_M.
- Prototipado rapido de scripts en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo permite generar codigo sin enviar datos sensibles a APIs externas, adecuado para sectores regulados.
- Educacion y formacion en programacion: el modelo puede explicar conceptos de codigo y resolver ejercicios en frances e ingles, desplegable en aulas o plataformas de e-learning con hardware asequible.
- Traduccion de fragmentos de codigo y comentarios entre frances e ingles: util en proyectos con equipos mixtos, aunque limitado a esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (3,1 GB): aproximadamente 4 GB de VRAM.
  - Q3_K_M (3,3 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_S / Q4_K_M (3,5 GB): aproximadamente 5-6 GB de VRAM.
  - Q5_K_M (3,7 GB): aproximadamente 6 GB de VRAM.
  - Q6_K (3,9 GB): aproximadamente 6-7 GB de VRAM.
  - Q8_0 (5,1 GB): aproximadamente 7-8 GB de VRAM.
  - f16 (9,4 GB): aproximadamente 11-12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. El modelo cabe holgadamente en cualquier GPU consumer con 8 GB o mas en cuantizaciones Q4 o inferiores.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 Ti, RTX 4070 y superiores con cuantizaciones Q4_K_M o menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind-4-5B-E2B-Coder-GGUF | 4,65B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-Coder-7B | 7B | 128K (segun documentacion publica) | Apache 2.0 | Safetensors, GGUF | Hugging Face |
| CodeLlama-7B | 7B | 16K (segun documentacion publica) | Llama 2 Community | Safetensors, GGUF | Hugging Face |
| DeepSeek-Coder-6.7B | 6,7B | 16K (segun documentacion publica) | DeepSeek License | Safetensors, GGUF | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Idiomas limitados: solo frances e ingles; no hay soporte documentado para espanol ni otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinacion: como todo modelo de ~4,6B parametros entrenado con SFT, puede generar codigo incorrecto o APIs inexistentes; se recomienda validacion humana en produccion.
- Sesgos conocidos: no documentados en la model card; el entrenamiento con datos de codigo puede heredar sesgos de los repositorios utilizados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion con atribucion; no se identifican restricciones adicionales.
- Ausencia de benchmarks: no hay datos publicados de rendimiento que permitan comparar objetivamente con alternativas.
- Modelo derivado: la cuantizacion GGUF puede introducir perdida de calidad respecto al modelo base en safetensors, especialmente en cuantizaciones Q2_K y Q3.
- Capacidades multimodales inciertas: la presencia de archivos `mmproj` sugiere vision, pero no esta confirmado en la model card.
- Soporte de tool calling y agentes no documentado: no se debe asumir su disponibilidad sin pruebas previas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/WikiMind-4-5B-E2B-Coder-GGUF
- Modelo base en Hugging Face: https://huggingface.co/wikimind/WikiMind-4-5B-E2B-Coder
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#WikiMind-4-5B-E2B-Coder-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora de mradermacher: https://www.nethype.de/
