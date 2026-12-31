# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicado por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1.728 millones de parametros (1,73B) con arquitectura Lfm3ForCausalLM, disenado para despliegue local en entornos de recursos limitados (edge). La cuantizacion mediante llama.cpp permite ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base destaca por su ventana de contexto de 262.144 tokens (256K), muy superior a la de modelos de tamano similar, y por un template de chat ChatML compatible con modo de razonamiento y con llamadas a herramientas (tool calling). Soporta ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.

Es relevante ahora porque ofrece una alternativa compacta y ejecutable en hardware consumer para tareas conversacionales con contextos extremadamente largos, con cuantizaciones estaticas K-Quant disponibles en varios niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M). La licencia es "other", por lo que conviene revisar los terminos exactos del modelo base antes de usarlo comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer causal, segun metadatos; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (repo de 1,8 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en metadatos es Lfm3ForCausalLM, un modelo causal de generacion de texto con 1,73B de parametros. La model card no detalla la composicion interna del bloque (atencion, capas, dimensiones) ni si emplea mecanismos hibridos o de atencion lineal propios de la familia Liquid. El modelo base proviene de LiquidAI/LFM3-1.7B, cuya linea ascendente es LiquidAI/LFM3-1.7B-Base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del contexto de 256K y el template ChatML con soporte de razonamiento y tool calling. Las cuantizaciones se generaron mediante conversion K-Quant estatica con llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Ventana de contexto de hasta 262.144 tokens, apta para documentos extensos.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parametros estructurados.
- Modo de razonamiento configurable (thinking-ready) segun el template Jinja2 (parametro `enable_thinking`).
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Compatible con flujos de agentes y razonamiento multi-paso a traves de las herramientas.
- El template incluye marcadores para contenido de imagen y video (`<|vision_start|>`, `<|image|>`, `<|video|>`), aunque la disponibilidad efectiva de vision en este checkpoint GGUF no esta confirmada en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historiales muy largos gracias a sus 256K tokens de contexto, manteniendo el hilo de la conversacion sin truncar.
- Analisis de documentos extensos en local: resumen y respuesta sobre contratos, informes o codigos legales que superan la ventana de modelos de 8K-32K, ejecutandose en un portatil o estacion de trabajo consumer.
- Asistentes de codigo con tool calling: integracion en editores o pipelines para invocar funciones (busqueda, ejecucion de tests, consulta a APIs) mediante el formato de llamadas a herramientas del template.
- Despliegue edge/offline: ejecucion en Ollama o LM Studio sin conexion a internet, util para entornos con requisitos de privacidad o en dispositivos con GPU modesta.
- Procesamiento multilingue: traduccion y atencion en ingles, arabe, chino, frances, aleman, italiano, japones y coreano dentro de una misma aplicacion, sin cambiar de modelo.
- Agentes de razonamiento multi-paso: el modo thinking junto con tool calling permite construir asistentes que planifican y ejecutan subtareas sobre contexto largo.
- Prototipado rapido de aplicaciones de chat: el formato ChatML estandar y la compatibilidad con Open WebUI y Jan facilitan pruebas sin infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1,73B de parametros, la cuantizacion Q8_0 ocupa aproximadamente 1,8 GB de pesos; Q4_K_M alrededor de 1,0-1,1 GB (estimacion segun el tamano del repo de 1,8 GB y el patron habitual de K-Quant).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M/Q5_K_M; 6 GB o mas para Q8_0 con contexto moderado. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validos (estos ultimos sobredimensionados para el tamano del modelo).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente con 4-8 GB de VRAM, y tambien en modo CPU puro.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Nótese que una ventana de 262K tokens incrementa considerablemente el uso de memoria KV cache en inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo base LiquidAI/LFM3-1.7B comparte parametros y contexto; no se dispone de datos de calidad comparada frente a otros modelos de 1-2B.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1,73B | 256K | other | no disponible |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | other | no disponible |
| Alternativas 1-2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo pequeno, cabe esperar sesgos derivados de los datos de entrenamiento no especificados.
- Riesgo de alucinacion: inherente a modelos de 1,7B; la model card no aporta evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: el contexto maximo es de 262.144 tokens, pero no se garantiza el rendimiento efectivo en toda la ventana; el soporte multilingue se declara para ocho idiomas, sin evaluaciones publicadas de calidad por idioma.
- Restricciones de licencia: la licencia es "other"; deben revisarse los terminos del modelo base LiquidAI/LFM3-1.7B antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones K-Quant introducen perdida de precision respecto al modelo original; el modo thinking y la plantilla ChatML requieren respetar los tokens especiales (`<|im_start|>`, `<|im_end|>`); la cache KV para contextos de 256K puede exceder la VRAM disponible en GPUs consumer.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Linea ascendente: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
