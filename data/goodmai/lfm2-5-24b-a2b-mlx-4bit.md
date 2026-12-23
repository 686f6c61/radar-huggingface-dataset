# goodmai/LFM2.5-24B-A2B-MLX-4bit

## Resumen

`goodmai/LFM2.5-24B-A2B-MLX-4bit` es una cuantizacion en formato MLX de 4 bits del modelo `LiquidAI/LFM2.5-24B-A2B`, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Liquid AI y orientado a agentes en dispositivo ("on-device agents"). La conversion la ha realizado el usuario `goodmai` con `mlx-lm` 0.32.0, pensada para ejecucion en Apple Silicon.

El modelo base combina una arquitectura MoE con el enfoque "liquid" de Liquid AI, con 24B parametros totales y 2B parametros activos por token, lo que permite un coste de inferencia bajo pese al tamano total. Es un modelo de razonamiento con modo de pensamiento explicito (etiquetas think) y soporte de function calling, lo que lo hace relevante para pipelines de agentes, automatizacion y despliegue local en Mac.

Esta ficha describe la variante cuantizada en MLX, pero muchos datos tecnicos (contexto, composicion del dataset, benchmarks) no estan disponibles en la informacion proporcionada y se remiten al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (lfm2_moe, enfoque "liquid") |
| Parametros totales | 24B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 2B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64, modo affine); embeddings a 6 bits; gates MoE en float32 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (MLX), 4-bit |
| Libreria | mlx (mlx-lm >= 0.32.0) |
| Tamano del repo | 13.6 GB |
| Modelo base | LiquidAI/LFM2.5-24B-A2B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts (`lfm2_moe`) con el enfoque propietario "liquid" de Liquid AI. Con 24B parametros totales y 2B activos por token, el modelo activa solo una fraccion de sus expertos en cada paso, lo que reduce el coste computacional respecto a un modelo denso de tamano equivalente. La cuantizacion MLX mantiene los gates de enrutamiento MoE sin cuantizar en float32, lo que preserva la precision del enrutamiento; los embeddings (atados a la cabeza de salida) se mantienen a 6 bits y el resto de pesos a 4 bits con group size 64 en modo affine.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es de razonamiento, con cadenas de pensamiento explicitas en los turnos del asistente (etiquetas think) antes de la respuesta final. La model card cita el informe tecnico LFM2 (arXiv:2511.23404) y un articulo de blog de Liquid AI sobre el modelo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML-like (`<|im_start|>`, `<|im_end|>`).
- Razonamiento explicito mediante cadena de pensamiento (etiquetas think) antes de la respuesta final.
- Soporte de function calling / tool use: las herramientas se pasan a `tokenizer.apply_chat_template(..., tools=...)`.
- Capacidades de agente y razonamiento multi-paso, orientadas a "on-device agents".
- Multilingue: 10 idiomas (ingles, arabe, chino, frances, aleman, japones, coreano, espanol, portugues e italiano).
- Disenado para despliegue local en Apple Silicon mediante MLX.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes locales en macOS: el modelo puede ejecutarse en Apple Silicon via MLX y servir como backend de agentes que llaman a herramientas (function calling) sin salir del equipo, gracias a su licencia y su diseno para "on-device agents".
- Asistentes conversacionales multilingues: cubre 10 idiomas, lo que permite atender usuarios en espanol, ingles, arabe, chino, frances, aleman, japones, coreano, portugues e italiano con un unico modelo.
- Automatizacion con razonamiento: el modo de pensamiento explicito (etiquetas think) permite tareas que requieren descomposicion de problemas antes de responder, como planificacion o analisis paso a paso.
- Integracion en pipelines de agentes con herramientas: el soporte de tool calling via chat template permite conectar el modelo a APIs y funciones externas en flujos automatizados.
- Prototipado rapido en Mac: con 13.6 GB de repo y cuantizacion 4-bit, es viable cargarlo en un Mac con suficiente memoria unificada para pruebas locales sin GPU dedicada.
- Servidor local compatible con OpenAI/Anthropic/MCP: mediante Basalt (`basalt serve --model ... --rest`) el modelo expone endpoints locales, util para desarrollo de aplicaciones que consumen APIs de LLM.
- Generacion de codigo y matematicas: no hay datos especificos de benchmarks en la informacion disponible, pero el modelo de razonamiento es apto para tareas de codigo y calculo en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 13.6 GB en pesos 4-bit; se requiere memoria unificada suficiente para cargar los pesos mas overhead de inferencia (no se da cifra oficial).
- GPU recomendadas: Apple Silicon (el formato MLX esta pensado para chips Apple M-series); no se mencionan GPU NVIDIA.
- Cabe en consumer GPU: no aplica directamente; esta orientado a Apple Silicon con memoria unificada, no a GPU dedicadas.
- Opciones de despliegue: `mlx-lm` >= 0.32.0 (imprescindible: versiones anteriores cargan el modelo pero enrutan mal los expertos); Basalt v0.11.0/v0.23.0 para servidor local con endpoints OpenAI, Anthropic y MCP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goodmai/LFM2.5-24B-A2B-MLX-4bit | 24B totales / 2B activos (sin verificar) | no disponible | LFM Open License v1.0 | Hugging Face (MLX 4-bit) |
| LiquidAI/LFM2.5-24B-A2B | 24B totales / 2B activos (sin verificar) | no disponible | LFM Open License v1.0 | Hugging Face (base) |
| LiquidAI/LFM2.5-24B-A2B-MLX-4bit | 24B totales / 2B activos (sin verificar) | no disponible | LFM Open License v1.0 | Hugging Face (upstream MLX 4-bit) |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- El recuento de parametros (24B totales / 2B activos) proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere `mlx-lm` >= 0.32.0; versiones anteriores cargan el modelo pero enrutan incorrectamente los expertos, lo que produce salidas erroneas.
- Licencia LFM Open License v1.0 (license: other): es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de evaluacion de fiabilidad.
- Longitud de contexto no disponible, lo que limita la planificacion de casos de uso con ventanas largas.
- El formato MLX esta restringido a Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversion.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo base; no hay datos de evaluacion de esa perdida.
- No se mencionan capacidades de vision ni audio.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/goodmai/LFM2.5-24B-A2B-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Variante MLX upstream: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-MLX-4bit
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Documentacion de chat template: https://docs.liquid.ai/lfm/key-concepts/chat-template
- Documentacion de tool use: https://docs.liquid.ai/lfm/key-concepts/tool-use
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Blog del modelo: www.liquid.ai/blog/lfm2-5-24b-a2b
- Informe tecnico LFM2: arXiv:2511.23404
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/
- Agent Index: https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
