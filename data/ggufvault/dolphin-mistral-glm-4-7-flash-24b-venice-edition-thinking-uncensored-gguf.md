# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (GGUF) es una cuantización estática en formato GGUF del modelo del mismo nombre publicado por DavidAU, a su vez derivado de la línea Dolphin-Mistral-24B-Venice-Edition de dphn e integrando una destilación de GLM 4.7 Flash. La versión aquí descrita la distribuye el usuario ggufvault en formato `Q6_K` y está pensada para ejecución local con llama.cpp, Ollama y LM Studio.

El modelo resuelve el problema de desplegar un LLM de 23,57B parámetros en hardware de gama alta consumer sin GPU de centro de datos, manteniendo el ajuste fino orientado a razonamiento con modo de pensamiento (etiquetas think), escritura creativa sin censura y conversación multi-turno. La cuantización Q6_K ocupa 19,67 GB, lo que lo hace viable en GPUs con 24 GB de VRAM o en configuraciones de doble GPU.

Es relevante ahora por la combinación de tres factores: el linaje Dolphin (fine-tune libre y sin filtros de seguridad), la destilación de un modelo de razonamiento tipo GLM Flash y el empaquetado GGUF con plantilla Mistral lista para usar. La licencia es Apache 2.0 y el modelo base está disponible para cuantizaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 23,57B (23.572.403.200 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (repositorio principal); IQ4_NL, IQ4_XS, IQ3_M, etc. en el repo `-i1-GGUF` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica K-Quant via llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar `MistralForCausalLM`, sin capa MoE, con 23.572 millones de parámetros y ventana de contexto de 32.768 tokens. No se detalla en la información disponible el número de capas, cabezas, dimensión oculta ni el uso de GQA/Sliding Window Attention más allá de lo que implica la clase `MistralForCausalLM`.

El entrenamiento proviene de una cadena de fine-tunes: el modelo base `DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored` se apoya en `dphn/Dolphin-Mistral-24B-Venice-Edition` y añade una destilación de GLM 4.7 Flash; el dataset declarado es `TeichAI/glm-4.7-2000x`. No se han publicado detalles del número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información disponible. La cuantización GGUF usa la metodología de calibración `bartowski_v6` (mix de chat, tool calling, GSM8K y código Python), y la generación usa por defecto `temperature=0.15` según el `generation_config.json` del modelo base.

## Capacidades

- Generación de texto libre y conversación multi-turno.
- Razonamiento con modo de pensamiento: el modelo emite etiquetas think que exponen la cadena de razonamiento.
- Escritura creativa y ficción sin censura: el fine-tune Dolphin está explícitamente orientado a instrucciones sin filtros de seguridad.
- Destilación de GLM 4.7 Flash: el entrenamiento incluye datos del modelo GLM 4.7 Flash orientados a razonamiento profundo.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se ha documentado en la información disponible el soporte explícito de tool calling/function calling, agentes o visión.

## Casos de uso

- Escritura de ficción y narrativa larga: el modelo está afinado específicamente para escritura creativa sin censura y puede mantener coherencia en relatos multi-capitulo gracias a sus 32.768 tokens de contexto y al razonamiento con etiquetas think para planificar tramas.
- Asistente conversacional local en inglés o chino: la ventana de 32K permite mantener dialogos extensos en un portatil equipado con una GPU de 24 GB gracias al GGUF Q6_K.
- Generación de código y scripts con razonamiento previo: el dataset de calibración incluye instrucciones de código Python y el modo de pensamiento permite planificar antes de responder, aunque no haya evidencia de tool calling nativo.
- Analisis de documentos largos: articulos, contratos o transcripciones que caben en 32K tokens se pueden resumir o consultar completamente en local sin enviar datos a la nube.
- Prototipado rapido de aplicaciones LLM via Ollama o LM Studio: el modelo empaquetado en GGUF se carga en una linea y sirve como backend local para pruebas de concepto de chatbots o pipelines de generación.
- Datos sinteticos y aumentacion de datasets en ingles o chino: al no tener filtros de seguridad puede generar contenido diverso para investigacion academica sobre seguridad de LLMs, red-teaming y estudios de sesgo.
- Redaccion creativa en entornos sin conexion: al ejecutarse con llama.cpp no requiere red ni API externa, adecuado para periodismo, guiones o documentacion en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 15 y 20 GB segun cuantizacion. Q6_K (repositorio principal) son 19,67 GB de pesos; Q4_K_M quedaria alrededor de 14-15 GB de pesos; Q8_0 rondaria los 25 GB.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5090 (32 GB) o cualquier GPU con 24 GB o mas de VRAM. A100, H100 y L40S funcionan con holgura y permiten contextos largos.
- Configuraciones multi-GPU: dos GPU consumer de 16 GB pueden alojar la version Q4_K_M o Q5_K_M con offload parcial; no se recomienda Q6_K por debajo de 24 GB totales.
- CPU/RAM: minimo 32 GB de RAM del sistema para carga y contexto; 64 GB cumple sobradamente con contextos largos.
- Opciones de despliegue: llama.cpp (referencia oficial), Ollama, LM Studio, Jan, Open WebUI, endpoints compatibles (KoboldCpp, text-generation-webui). No se ha documentado despliegue via vLLM ni TGI porque esas herramientas esperan safetensors, no GGUF.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (GGUF q6_k) | 23,57B | 32K | Apache 2.0 | Fine-tune sin censura con destilacion GLM 4.7 Flash; solo en/zh |
| Dolphin-Mistral-24B-Venice-Edition (dphn) | 24B | 32K (segun su model card) | Apache 2.0 | Lineage directo del modelo; sin destilacion GLM |
| Mistral Small 24B base | 24B | 32K | Apache 2.0 | Modelo oficial sin ajustes Dolphin ni destilacion |
| Gemma 2 27B (GGUF) | 27,2B | 8K | Gemma Terms | Alternativa comunitaria; requirio aceptacion de terminos |

No se dispone de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta explicitamente entrenado sin filtros de seguridad ("uncensored"): puede producir contenido ofensivo, ilegal o dañino sin avisar, lo que obliga a implementar capas de moderacion si se expone a usuarios finales.
- Idiomas soportados unicamente ingles y chino; no garantiza calidad en castellano ni en otras lenguas.
- Ventana de contexto de 32.768 tokens: insuficiente para documentos muy extensos. Cualquier uso por encima de esa cifra puede provocar degradacion o perdida de coherencia.
- Alto riesgo de alucinacion, especialmente en contextos creativos y con `temperature=0.15` (valor bajo orientado a determinismo, no a exactitud factual). Se recomienda validacion externa en tareas facticas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el linaje Dolphin y la ausencia de filtros hace recomendable auditar legal y eticamente el uso en produccion.
- El formato GGUF Q6_K no permite reentrenar el modelo; su uso se limita a inferencia.
- La plantilla de chat Mistral embebida omite instrucciones de seguridad por defecto; si el sistema no proporciona un mensaje de sistema propio, el modelo responderá sin restricciones.
- No hay evidencia documentada de tool calling o function calling: los usos agenticos deben validarse manualmente.
- La cuantizacion Q6_K es estatica; si se necesita mayor velocidad o menor huella, considerar las versiones cuantizadas i1 (IQ*) publicadas aparte.

## Enlaces

- Repositorio Hugging Face (GGUF principal): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Repositorio con cuantizaciones iMatrix (IQ*): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Linaje Dolphin-Mistral-24B-Venice-Edition: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- llama.cpp: https://github.com/ggml-org/llama.cpp
