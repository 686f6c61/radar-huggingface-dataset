# mradermacher/MiniCPM-V-4.7-1B-Agentic-FwS-GGUF

## Resumen

MiniCPM-V-4.7-1B-Agentic-FwS-GGUF es la version cuantizada en formato GGUF del modelo ITLL/MiniCPM-V-4.7-1B-Agentic-FwS, un ajuste fino de la familia MiniCPM-V orientado a uso agentico, tool calling y razonamiento. El modelo base fue entrenado por el usuario ITLL sobre MiniCPM-V-4.7 (1B parametros), empleando tecnicas de SFT con LoRA fusionado, finetuning with sampling (FwS), DPO, RPO y reinforcement learning (FlashReinforce), sobre datasets derivados de NVIDIA Nemotron Agentic. La cuantizacion la realiza mradermacher, un conocido proveedor de quants GGUF para llama.cpp.

El modelo resuelve el problema de disponer de un asistente multimodal pequeno (1B) capaz de invocar herramientas, mantener conversaciones multi-turno y ejecutar razonamiento agentico en entornos con recursos limitados, como GPUs de consumo o despliegues en el borde. Es relevante porque combina un tamano reducido con capacidades tipicas de modelos mucho mayores (function calling, agentes, modo thinking), y su distribucion en GGUF facilita la ejecucion local con llama.cpp, Ollama o LM Studio.

La ficha describe tanto el modelo base como los ficheros cuantizados publicados en el repositorio de Hugging Face, con 12 variantes de cuantizacion desde Q2_K hasta f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia MiniCPM-V); detalles internos no disponibles |
| Parametros totales | 1B (segun nombre del modelo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base ITLL/MiniCPM-V-4.7-1B-Agentic-FwS parte de la arquitectura MiniCPM-V, un transformer multimodal de 1B parametros. El ajuste fino combina varias etapas segun las etiquetas de la model card: SFT con LoRA fusionado (merged-lora), finetuning with sampling (asft/FwS), DPO, RPO y reinforcement learning con FlashReinforce. Los datasets empleados son nvidia/Nemotron-SFT-Agentic-v4, ewin-reg/nemotron-sft-agentic-v4-fws-minicpmv47 y ewin-reg/Nemotron-Agentic-ToolCalling-FwS-MiniCPM-V-4.7-clean, todos orientados a agentes y tool calling.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion GGUF la realiza mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no disponibles las weighted/imatrix en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool calling y function calling (etiquetas tool-calling, function-calling, tool-use).
- Razonamiento agentico y multi-step reasoning (etiquetas agentic, agent, reasoning).
- Modo thinking (etiquetas thinking; la model card menciona etiquetas think).
- Capacidades multimodales (etiqueta multimodal, familia MiniCPM-V).
- Capacidades de reinforcement learning aplicadas al ajuste (FlashReinforce, DPO, RPO).
- Soporte de inferencia via transformers y via GGUF (llama.cpp, Ollama, LM Studio, etc.).
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistentes agenticos locales: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas en un portatil o mini-PC con GPU integrada, gracias a su tamano de 1B y cuantizaciones de 0,6-1,2 GB.
- Automatizacion de tareas con function calling: integrado en pipelines que requieren invocar APIs (calendario, correo, busqueda) mediante tool calling entrenado especificamente con datasets Nemotron Agentic.
- Chatbots de atencion al cliente en el borde: despliegue en dispositivos con recursos limitados donde no es viable un modelo de 7B o superior, manteniendo conversaciones multi-turno.
- Prototipado rapido de agentes: servir como modelo de referencia para validar arquitecturas de agentes (ReAct, tool-use) antes de escalar a modelos mayores.
- Razonamiento multimodal ligero: procesamiento de imagenes y texto en aplicaciones de escritorio o moviles (la familia MiniCPM-V soporta vision, aunque la model card no detalla las capacidades multimodales del ajuste).
- Evaluacion de tecnicas de RL: util como banco de pruebas para comparar DPO, RPO y FlashReinforce en un modelo pequeno con licencia Apache 2.0.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, puede ejecutarse en infraestructura sin conexion a internet con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 2,1 GB (f16) solo para los pesos; anadir overhead de contexto y KV cache (no disponible el detalle exacto).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en muchas integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, transformers (modelo base en safetensors), vLLM (para el base, no para GGUF), TGI (para el base).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-Agentic-FwS-GGUF (este) | 1B | No disponible | Apache 2.0 | GGUF | Ajuste agentico con tool calling |
| MiniCPM-V-4.7-1B (base) | 1B | No disponible | Apache 2.0 | safetensors | Modelo base sin ajuste agentico |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar |
| Llama-3.2-1B-Instruct | 1,2B | 128K (segun documentacion publica) | Llama 3.2 Community | safetensors, GGUF | Alternativa generalista con contexto largo |

Nota: los datos de Qwen2.5 y Llama-3.2 provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y con datos sinteticos de Nemotron, puede presentar sesgos propios de esos datasets.
- Riesgo de alucinacion: presente, como en todo modelo de 1B; el modo thinking y el tool calling pueden mitigarlo parcialmente pero no eliminarlo.
- Limitaciones de contexto o idioma: solo ingles declarado; no se especifica la longitud de contexto, lo que supone un riesgo para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Nemotron) por si imponen condiciones adicionales.
- Caveats para produccion: cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior. Las cuantizaciones weighted/imatrix no estan disponibles. El modelo es un ajuste de terceros (ITLL) sobre MiniCPM-V, no una version oficial del equipo MiniCPM.
- El pipeline declarado es "reinforcement-learning", lo que puede requerir configuracion especifica en transformers.
- El recuento de parametros no esta verificado por la plataforma; el tamano "1B" proviene del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM-V-4.7-1B-Agentic-FwS-GGUF
- Modelo base: https://huggingface.co/ITLL/MiniCPM-V-4.7-1B-Agentic-FwS
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM-V-4.7-1B-Agentic-FwS-GGUF
- Dataset NVIDIA Nemotron SFT Agentic v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset ewin-reg nemotron-sft-agentic-v4-fws-minicpmv47: https://huggingface.co/datasets/ewin-reg/nemotron-sft-agentic-v4-fws-minicpmv47
- Dataset ewin-reg Nemotron-Agentic-ToolCalling-FwS-MiniCPM-V-4.7-clean: https://huggingface.co/datasets/ewin-reg/Nemotron-Agentic-ToolCalling-FwS-MiniCPM-V-4.7-clean
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
