# ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado originalmente por Xiaomi (XiaomiMiMo) y destilado a partir de la familia Qwen3.5-9B de Alibaba. Esta publicacion concreta, mantenida por el usuario ggufvault, ofrece pesos cuantizados con el metodo iMatrix de llama.cpp en perfiles IQ4_NL e IQ4_XS, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo es multimodal (image-text-to-text), con arquitectura Qwen3_5ForConditionalGeneration, 9.410 millones de parametros (8.953.803.264 segun metadatos del Hub) y soporte para vision, audio y video a traves de tokens especiales en la plantilla de chat. Incorpora capacidades agenticas, tool calling y un modo de razonamiento listo para plantillas tipo thinking, lo que lo hace relevante para flujos de trabajo con agentes y automatizacion de codigo en entornos locales.

La relevancia actual radica en que permite ejecutar un modelo multimodal de ~9B con cuantizacion agresiva (IQ4) en hardware de consumo, manteniendo licencia MIT y compatibilidad con el ecosistema llama.cpp, lo que reduce la barrera de entrada para prototipado de agentes multimodales sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.410 millones (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Linaje | Qwen/Qwen3.5-9B |
| Tamano del repo | 12.3 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con --jinja |
| Pipeline | image-text-to-text |
| Defaults de generacion | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (y, segun la plantilla de chat, tambien audio y video mediante tokens especiales como `<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>` y `<|video_pad|>`). El modelo base fue destilado por Xiaomi a partir de Qwen3.5-9B y afinado con supervision (supervised-fine-tuning) para tareas agenticas, codigo y tool use.

La cuantizacion iMatrix de esta publicacion se genero con llama.cpp y un corpus de calibracion hibrido denominado bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplico una mezcla estratificada multidominio (chat multi-turno, function/tool calling, razonamiento matematico CoT y codigo) con 40 chunks de 512 tokens (~20.480 tokens de calibracion) y proteccion de tensores sota_protect. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (plantilla "Thinking-Ready").
- Generacion y comprension de codigo (etiqueta code, dataset de calibracion con instrucciones Python).
- Matematicas y razonamiento paso a paso (dataset gsm8k en calibracion).
- Capacidades multimodales: vision (image-text-to-text), con soporte de audio y video declarado en la plantilla de chat mediante tokens especiales.
- Tool calling / function calling con formato `<tool_call>` y `<tools>`.
- Capacidades agenticas y multi-step reasoning (etiquetas agentic y tool-use).
- Compatibilidad con endpoints (endpoints_compatible) y despliegue via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de cuantizacion iMatrix con mmproj para la parte visual.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede invocar herramientas (consultas a CRM, estado de pedidos) mediante tool calling, integrándose en backends locales con Ollama o llama.cpp.
- Generacion de codigo en produccion: su afinado en codigo y su soporte de function calling permiten integrarlo en pipelines de CI/CD para sugerencias, revisiones o generacion de tests, ejecutandose en local sin enviar codigo a terceros.
- Agentes autonomos de escritorio: con modo thinking y tool calling, puede orquestar acciones multi-paso en aplicaciones locales (LM Studio, Jan) para tareas de automatizacion personal.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios escaneados combinando vision y razonamiento textual.
- Asistente de investigacion con contexto multimodal: soporta imagenes y, segun la plantilla, audio y video, util para resumir contenido multimedia en entornos sin conexion.
- Prototipado de agentes con razonamiento explicito: el modo thinking facilita depurar cadenas de razonamiento en tareas de matematicas (gsm8k) y planificacion.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso a ~5-6 GB, permitiendo ejecucion en GPUs consumer para demos y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_NL/IQ4_XS (pesos de ~9.4B a 4 bits), mas overhead de contexto y del proyector multimodal (mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para mayor velocidad; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (IQ4) y 12 GB para mayor margen de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; versiones K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-i1-GGUF (este) | 9.41B | no disponible | Si (vision, audio/video en plantilla) | MIT | GGUF en HF |
| Qwen3.5-9B (linaje) | ~9B | no disponible | no disponible | no disponible | HF |
| MiMo-V2.6-Distill-Qwen-9B (base) | 9.41B | no disponible | Si | MIT | HF |
| Versiones K-quants del mismo modelo | 9.41B | no disponible | Si | MIT | GGUF en HF (repo separado) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de ~9B destilados; no hay evaluaciones publicadas en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y del linaje Qwen3.5-9B.
- Caveats para produccion: las cuantizaciones IQ4 introducen perdida de precision frente a pesos completos; el soporte de audio/video depende de la plantilla de chat y del runtime (llama.cpp con mmproj), no de una garantia del modelo. La calibracion iMatrix uso ~20.480 tokens, un corpus reducido que puede no representar todos los dominios.
- Los datos de benchmarks y contexto no estan publicados, por lo que no se recomienda asumir rendimiento sin validacion propia.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo K-quants: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
