# goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-4bit-Affine-MLX

## Resumen

Qwen3.8-27B-Heretic-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits en formato MLX del modelo 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, una variante "abliterated" (sin censura) de la familia Qwen3.8 de 27.000 millones de parametros. La publica el usuario goodmai como artefacto listo para ejecutarse en Apple Silicon mediante Basalt, un runtime en Swift 6.4 sobre MLX, con soporte de API compatible con OpenAI, Anthropic y MCP.

El modelo es solo texto (sin torre de vision) y emplea una cuantizacion PV-MACaQ 4-bit Affine con group_size=64 y transformada de Hadamard H64 sobre las 496 proyecciones lineales del backbone, mas cuantizacion 4-bit affine en embed_tokens y lm_head. El autor reporta una huella de 15,15 GB en 4 shards y una mejora de fidelidad frente a un 4-bit RTN ingenuo de +1,0 dB de SQNR medio (de 20,59 a 21,59 dB, equivalente a -19,7 % de MSE).

Su relevancia es practica: permite ejecutar un modelo de ~27B en equipos Apple Silicon con 24 GB o mas de memoria unificada, con decodificacion especulativa opcional y sin dependencias de CUDA. No obstante, se trata de un artefacto derivado de un modelo base modificado para eliminar mecanismos de rechazo, con licencia no declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, tag qwen3_5_text), solo texto |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PV-MACaQ 4-bit Affine (group_size=64, hadamard_block=64, alpha=0.5) en backbone; 4-bit affine (group_size=64) en embed_tokens y lm_head |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 4 shards, 15,15 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Qwen3.5/Qwen3.8 en configuracion solo texto, de aproximadamente 27B parametros. Sobre el modelo base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored (que a su vez es una version "abliterated" sin censura) se aplica una cuantizacion post-entrenamiento PV-MACaQ en 4 bits con transformada de Hadamard de bloque 64 y factor alpha=0.5. La cuantizacion cubre las 496 proyecciones lineales del backbone, mientras que la capa de embeddings y la cabeza de salida usan cuantizacion affine 4-bit con group_size=64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la propia cuantizacion PV-MACaQ: el autor reporta una mejora de fidelidad frente a 4-bit RTN ingenuo de 20,59 dB a 21,59 dB de SQNR medio (-19,7 % de MSE). El paquete esta construido para Basalt, un runtime MLX en Swift que soporta decodificacion especulativa (`--speculative-lookup`) y exposicion de endpoints OpenAI, Anthropic y MCP.

## Capacidades

- Generacion de texto conversacional en modo solo texto.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.8, no verificadas en la model card).
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI y Anthropic que expone Basalt.
- Soporte de agentes y razonamiento multi-paso mediante el servidor MCP integrado (`basalt serve --mcp`).
- Capacidades multilingues: no disponibles (no declaradas en el repositorio).
- Sin vision: el artefacto excluye explicitamente la torre de vision.
- Modo "abliterated": el modelo base ha sido modificado para reducir rechazos, lo que afecta al comportamiento en solicitudes sensibles.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 15,15 GB de memoria unificada y se sirve con Basalt, permitiendo un asistente conversacional privado sin conexion a la nube en equipos de 24 GB o mas.
- Desarrollo de agentes locales: el servidor MCP y la API compatible con OpenAI/Anthropic permiten integrar el modelo en flujos de agentes que llaman a herramientas sin salir del equipo.
- Generacion de codigo en editor local: con tool calling y endpoints estandar, puede conectarse a clientes tipo IDE que esperan una API OpenAI-compatible.
- Prototipado de pipelines RAG: la API local permite sustituir un endpoint remoto por este modelo para pruebas de recuperacion aumentada sin coste de tokens.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como caso de estudio reproducible de PV-MACaQ frente a 4-bit RTN, con metricas de SQNR y MSE publicadas por el autor.
- Despliegue con decodificacion especulativa: `basalt serve --speculative-lookup` reduce latencia en generacion autoregresiva, util en aplicaciones interactivas de baja latencia.
- Investigacion sobre alineamiento y rechazo: al ser una variante "abliterated", es util para estudiar el comportamiento de modelos sin mecanismos de rechazo, con las advertencias eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio vs 4-bit RTN | 21,59 dB (frente a 20,59 dB) |
| Reduccion de MSE vs 4-bit RTN | -19,7 % |
| Huella de pesos | 15,15 GB (4 shards) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,15 GB de pesos en 4-bit; se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon, segun indica el autor.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas de memoria unificada. No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (M2/M3/M4 Pro, Max y Ultra con 24 GB o mas).
- Opciones de despliegue: Basalt (Swift 6.4 / MLX), con endpoints OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona soporte de decodificacion especulativa (`--speculative-lookup`) para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-4bit-Affine-MLX | 27B (no verificado) | no disponible | MLX safetensors 4-bit | no disponible | Hugging Face, 74 descargas |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | 27B (no verificado) | no disponible | BF16 | no disponible | Hugging Face (modelo base) |
| Qwen3.8-27B (modelo original de la familia) | 27B | no disponible | safetensors | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es "abliterated": se han eliminado mecanismos de rechazo, lo que aumenta el riesgo de generar contenido sensible o inapropiado sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Licencia no declarada en el repositorio. El autor advierte de que cada repositorio de modelo lleva su propia licencia de pesos, por lo que el uso comercial requiere verificar la licencia del modelo base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored.
- Solo texto: no soporta vision ni audio.
- Idiomas no declarados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Formato exclusivo MLX: no ejecutable en GPU NVIDIA/AMD sin conversion previa.
- La cuantizacion 4-bit introduce perdida de fidelidad respecto al BF16 original, aunque el autor reporta mejora frente a RTN.
- El recuento de parametros (27B) proviene del nombre del modelo y no esta verificado; el tamano del repo (30,3 GB) incluye artefactos adicionales aparte de los pesos de 15,15 GB.
- No se indica longitud de contexto; aplicaciones que requieran ventanas largas deben validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored
- Basalt (GitHub): https://github.com/goodmai/basalt
- Basalt v0.23.0 (release): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
