# AEUPH/jinxai-smolswarm-9b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una distribucion cuantizada de SmolSwarm-9B, un modelo de 9 mil millones de parametros de la familia Qwen3.5 (tag `qwen3_5`) desarrollado por el usuario AEUPH sobre el checkpoint base `HuggingFaceSwarms/SmolSwarm-9B`. El modelo aplica un esquema propietario denominado NC5-UE-Pro que combina el 2 % de los pesos lineales mas relevantes en FP16 sin recorte ("unclamped edges") con el resto en 4 bits empaquetados, lo que reduce el repo de 17,53 GB a 7,79 GB (factor 2,25x) manteniendo una similitud coseno media de 0,995309 frente al modelo original.

La propuesta tecnica se centra en preservar los "super-pesos atipicos" (outliers) que normalmente degradan la cuantizacion de bajo bit, dejando intactos los canales de mayor magnitud en precision completa mientras el resto del bulk se comprime. El autor reporta 4,647 bits por peso (bpw) efectivos en capas lineales y una retencion del 100 % de esos super-pesos sin recorte.

Es relevante ahora porque propone una alternativa de bajo coste (7,79 GB en disco) para desplegar un modelo de 9B con contexto y capacidades de agente (tags `mcp`) en GPUs de consumo, y porque publica metricas de perplejidad comparativas frente a FP16 junto con un loader de desempaquetado propio (`nc5_ue_pro_loader.py`). La fecha de creacion es 2026-12-26 y el repo cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5`, base SmolSwarm-9B); sin detalle adicional en la model card |
| Parametros totales | 9B (segun nombre del modelo base) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NC5-UE-Pro: 2 % de pesos lineales en FP16 sin recorte + bulk en 4 bits empaquetados; media de 4,647 bpw en capas lineales (4,64 bpw global medido) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.nc5ue_pro.safetensors`), requiere el loader `nc5_ue_pro_loader.py` |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B se etiqueta como `qwen3_5`, lo que apunta a la familia Qwen 3.5 de Alibaba para el componente transformer. AEUPH no documenta en la model card detalles del entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO), por lo que esa informacion no esta disponible en la fuente. Tampoco consta que NC5-UE-Pro introduzca reentrenamiento: se trata de una transformacion post-entrenamiento de los pesos.

La innovacion tecnica documentada es el esquema NC5-UE-Pro (Unclamped Edges): selecciona el 2 % de los pesos lineales como "super-edges" y los conserva en FP16 sin recortar, mientras el bulk restante se empaqueta en 4 bits. El autor reporta una retencion de outliers del 100 % y una similitud coseno media de 0,995309 frente al modelo original. El repo incluye un loader Python (`nc5_ue_pro_loader.py`) para desempaquetar los pesos al cargarlos, y se identifica un hash SHA-256 del checkpoint (`e3cd5ce9...da7ba96`). La seleccion de edges en la medicion de perplejidad se hizo por `|w| * activation_L2`, pero la release final empaqueta solo por `|w|`, lo que el autor advierte puede introducir pequenas diferencias frente a la medicion publicada.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Capacidades de agente y MCP (tags `mcp`; el autor enlaza un gateway MCP 2.0 en vivo y un Space de "Agent Studio").
- Razonamiento multi-paso en el contexto de agentes (inferido de la etiqueta `mcp` y del Agent Studio enlazado; el autor no detalla dominios concretos).
- Capacidad multilingue: no disponible (el campo de idiomas de HF no esta relleno).
- Vision, audio y modo "thinking": no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la model card; el tag `mcp` sugiere soporte para el protocolo de servidor de herramientas MCP, pero no se detalla en el README.

## Casos de uso

- Despliegue local de un modelo 9B en GPU de consumo: con 7,79 GB en disco y cuantizacion de 4,64 bpw, el modelo cabe en tarjetas de 16 GB (RTX 4080/4090, A4000) y en algunas de 12 GB con cierta holgura, permitiendo correr inferencia local sin infraestructura de centro de datos; adecuado porque la reduccion 2,25x reduce la huella de VRAM sin perder los outliers.
- Orquestacion de agentes via MCP: el tag `mcp` y el gateway MCP 2.0 enlazado apuntan a uso como cerebro de un agente que invoca herramientas a traves del protocolo MCP; el modelo serviria de capa de razonamiento para flujos multi-paso.
- Asistente conversacional de back-end: el pipeline `conversational` y la cuantizacion lo hacen viable para servir conversaciones multi-turno desde un servidor con una sola GPU, con un coste computacional menor que FP16.
- Prototipado rapido de aplicaciones de chat en entornos de I+D: al cargarse con safetensors + loader custom, permite evaluar la calidad de un SmolSwarm-9B cuantizado frente a FP16 usando la misma tokenizacion y plantilla de chat, para decidir si merece la pena desplegar el modelo en produccion.
- Despliegue en nodos con memoria limitada (por ejemplo A16/16 GB, la GPU usada por el autor en sus mediciones): util para pruebas de validacion de calidad y para entornos donde primar el coste sobre la precision maxima.
- Experimentacion con cuantizacion selectiva: el paquete `nc5_ue_pro_loader.py` permite a investigadores reproducir el esquema de retencion de outliers y comparar contra otras tecnicas (GPTQ, AWQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad sobre un corpus de 6 textos fijos (2.837 bytes UTF-8, 426 tokens, plantilla de chat no aplicada, protocolo zero-shot RTN, `lm_head` sin cuantizar, medido en NVIDIA A16).

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 30,65 | 1,323 | 100,0 % | 100,0 % | 0,000 |
| NC5_UE_Pro 2pctEdge_4bBulk_4.64b | 4,64 | 32,05 | 1,340 | 83,3 % | 100,0 % | 0,095 |

Nota del autor: en la medicion los edges se seleccionaron por `|w| * activation_L2`, mientras que la release final los empaqueta por `|w|` unicamente, por lo que los pesos desplegados pueden diferir ligeramente de la medicion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,8 GB solo de pesos; con KV cache y overhead de PyTorch se recomienda 12 GB o mas para contexto corto, y 16 GB para contexto medio.
- GPU recomendadas: NVIDIA A16 (usada por el autor para las mediciones), RTX 4080/4090, A4000, L4, A10G; tambien cabe en tarjetas de 12 GB (RTX 3060 12 GB) con margen reducido.
- Cabe en GPU de consumo: si (RTX 3060 12 GB, RTX 4070/4080/4090, RX 7900 XT/XTX), con el caveat de que requiere el loader custom para desempaquetar `model.nc5ue_pro.safetensors`.
- Opciones de despliegue: PyTorch + `nc5_ue_pro_loader.py` (documentado); vLLM, llama.cpp, Ollama, TGI: no confirmado, porque el formato NC5-UE-Pro no es GGUF ni un formato estandar de cuantizacion que esas herramientas reconozcan. Habria que convertirlo a un formato soportado.
- Latencia y throughput: no disponible. Los unicos datos de la model card corresponden a una ejecucion de 426 tokens en A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-smolswarm-9b-nc5-ue-pro | 9B | No disponible | safetensors NC5-UE-Pro, 4,64 bpw | Apache 2.0 | HF (0 descargas, 0 likes) |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | No disponible | safetensors FP16/BF16 | no disponible en la fuente | Modelo base en HF |
| Otras cuantizaciones 4-bit del mismo base (GPTQ/AWQ/GGUF Q4) | 9B | No disponible | 4-4,5 bpw | Apache 2.0 (heredada) | Generico; no confirmado para este base |

No se dispone de datos de benchmarks comparativos con los alternativos en la informacion proporcionada; la unica comparacion disponible es F16 frente a NC5-UE-Pro sobre la perplejidad del corpus de 6 textos del autor.

## Limitaciones y advertencias

- El benchmark de perplejidad es muy pequeno (2.837 bytes, 426 tokens, sin plantilla de chat) y no cubre tareas de razonamiento, codigo ni agentes; no es representativo de uso en produccion.
- La regla de seleccion de edges difiere entre la medicion de PPL (`|w| * activation_L2`) y la release (`|w|`), segun advierte el autor, por lo que las metricas publicadas no son necesariamente las del checkpoint desplegado.
- La perdida de precision es medible: Top-1 vs FP16 cae al 83,3 %, KL de 0,095 y la PPL sube de 30,65 a 32,05. Puede notarse en tareas sensibles a la precision.
- Requiere el loader custom `nc5_ue_pro_loader.py`; no es un safetensors estandar ni se anuncia soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion directa en pipelines de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado hace minutos, sin validacion de la comunidad; el autor es un usuario individual (AEUPH) y no un lab conocido.
- Idiomas soportados no disponibles; no se puede asumir soporte multilingue de calidad sin evaluacion propia.
- Licencia Apache 2.0 heredada del modelo base; no consta ningun impedimento explicito para uso comercial, pero tampoco se documentan terminos adicionales del modelo base `SmolSwarm-9B`.
- Riesgo de alucinacion: inherente a modelos de 9B de la familia Qwen; el autor no publica evaluaciones de fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-smolswarm-9b-nc5-ue-pro
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Agent Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks en GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0 en vivo: https://mcp.dubwarz.live/MCP
