# mradermacher/OpenBuddy-llama3-format-GGUF

## Resumen

OpenBuddy-llama3-format-GGUF es la version cuantizada en formato GGUF del modelo A2va/OpenBuddy-llama3-format, un ajuste fino conversacional derivado de la familia Llama 3. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, que ofrece el modelo en una amplia gama de tipos de cuantizacion que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB). El modelo base es un fine-tuning con SFT (supervised fine-tuning) sobre el dataset philschmid/guanaco-sharegpt-style, orientado a conversaciones multilingues.

El modelo cuenta con 8.030.261.312 parametros totales (aproximadamente 8 mil millones), lo que lo situa en la categoria de modelos de tamano medio que pueden ejecutarse en GPUs de consumo con cuantizaciones agresivas. Esta disenado para generacion de texto conversacional y soporta seis idiomas segun la model card: ingles, frances, chino, japones, italiano y finlandes.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo conversacional de 8B en hardware modesto mediante llama.cpp u otras herramientas compatibles con GGUF, con licencia Apache 2.0 que permite uso comercial. No obstante, la informacion publicada sobre el modelo base es limitada y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, fr, zh, ja, it, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base A2va/OpenBuddy-llama3-format es un ajuste fino de un modelo de la familia Llama 3 con 8 mil millones de parametros. La arquitectura es un transformer decoder-only estandar, coherente con la familia Llama 3, aunque la model card no detalla configuraciones especificas como numero de capas, dimensiones ocultas o mecanismos de atencion (GQA, RoPE, etc.).

El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el dataset philschmid/guanaco-sharegpt-style, un dataset conversacional en formato ShareGPT. Las etiquetas del repositorio incluyen `unsloth`, `trl` y `sft`, lo que sugiere el uso de la libreria Unsloth para el ajuste eficiente y TRL para el entrenamiento supervisado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La cuantizacion realizada por mradermacher emplea el formato GGUF con cuantizaciones estaticas (no imatrix en este repositorio; las versiones ponderadas/imatrix estan en un repositorio separado). El proceso de conversion es de tipo `hf` y la cuantizacion de tensores de salida esta activada (`output_tensor_quantised: 1`).

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (ingles, frances, chino, japones, italiano y finlandes).
- Razonamiento basico y respuesta a instrucciones derivado del ajuste SFT sobre datos ShareGPT.
- Generacion de codigo y respuestas tecnicas, aunque sin garantias especificas documentadas.
- Soporte de conversacion en formato chat (el nombre "llama3-format" sugiere el uso del formato de plantilla de Llama 3).
- Compatibilidad con text-generation-inference y transformers segun las etiquetas del repositorio.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional multilingue en local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, gestionando conversaciones en ingles, frances, chino, japones, italiano y finlandes sin depender de APIs externas.
- Prototipado rapido de chatbots: gracias a las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB), es posible iterar sobre prompts y flujos conversacionales en una RTX 3060 o superior con latencia aceptable.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que lo hace adecuado para procesar documentos sensibles en ingles o frances.
- Educacion y experimentacion: investigadores pueden estudiar el comportamiento de un modelo SFT de 8B en distintos idiomas y comparar el efecto de las cuantizaciones (Q2_K frente a Q8_0) sobre la calidad de las respuestas.
- Traduccion asistida y reescritura: el soporte de seis idiomas permite tareas de parafraseo y adaptacion de tono en conversaciones, aunque sin garantias de calidad profesional documentadas.
- Despliegue en dispositivos con VRAM limitada: la cuantizacion Q2_K (3,3 GB) permite ejecutar el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU con llama.cpp, habilitando casos de uso en hardware antiguo o embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~3,3 GB; IQ3_S ~3,8 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para despliegues concurrentes con f16 o Q8_0.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (con Q2_K o IQ3) hasta una RTX 4090 (con Q8_0 o f16). Para Q4_K_M se recomienda al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con soporte GGUF), y servidores compatibles con la API de OpenAI mediante llama.cpp server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenBuddy-llama3-format-GGUF (este) | 8,03B | no disponible | Apache 2.0 | GGUF | Fine-tuning SFT multilingue sobre Llama 3 |
| Meta-Llama-3-8B-Instruct | 8,03B | 8K (tipico en Llama 3) | Llama 3 Community License | safetensors, GGUF | Modelo oficial con RLHF, ampliamente benchmarkeado |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con contexto largo y licencia permisiva |
| Qwen2-7B-Instruct | 7,62B | 32K | Apache 2.0 | safetensors, GGUF | Fuerte en multilingue (incluye chino y japones) |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas como Llama 3 Instruct o Mistral Instruct es desconocido.
- La model card del modelo base es muy escasa: no se documentan datos de entrenamiento, numero de tokens, ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion inherente a los modelos de 8B sin alineacion documentada; no se recomienda su uso en produccion critica sin evaluacion previa.
- La longitud de contexto no esta especificada; asumir el contexto nativo de Llama 3 (8K) es una suposicion no confirmada.
- El soporte multilingue se limita a los seis idiomas declarados; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Las cuantizaciones agresivas (Q2_K, IQ3_XS) degradan la calidad de forma notable; para uso en produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Llama 3 conviene verificar las obligaciones de la licencia original de Meta en el modelo base.
- El repositorio tiene muy pocas descargas (188) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenBuddy-llama3-format-GGUF
- Modelo base: https://huggingface.co/A2va/OpenBuddy-llama3-format
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/OpenBuddy-llama3-format-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#OpenBuddy-llama3-format-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
