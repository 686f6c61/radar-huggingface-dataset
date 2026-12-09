# Nanbeige/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la distribucion en formato GGUF del modelo Nanbeige4.3-3B, desarrollado por Nanbeige, un laboratorio centrado en modelos de lenguaje de codigo abierto. Esta version esta pensada para despliegue local con llama.cpp, Ollama y LM Studio, e incluye cuatro niveles de cuantizacion (BF16, Q8_0, Q6_K y Q4_K_M) optimizados mediante tecnicas de cuantizacion consciente (QAD y RL-QAT) que preservan la calidad incluso con cache KV cuantizada.

El modelo base cuenta con 3.000 millones de parametros no de embedding (4.170 millones totales segun los pesos en safetensors) y una ventana de contexto de hasta 524.288 tokens (512K), una cifra muy superior a la habitual en modelos de su tamano. Incorpora modo thinking con etiquetas think, soporte de tool calling en formato XML o JSON y un modo de razonamiento multi-turno controlable mediante las opciones `enable_thinking` y `preserve_thinking`.

Su relevancia actual radica en que ofrece capacidades de agente y contexto largo en un modelo de 3B que cabe en GPUs de consumo, con licencia Apache 2.0 y pesos ya cuantizados listos para ejecutar en hardware modesto. La publicacion incluye tambien variantes BF16, FP8, INT8, INT4 y DFlash2 en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (soporte nativo en llama.cpp como arquitectura "nanbeige") |
| Parametros totales | 4.169.800.704 (3B no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); tambien FP8, INT8 e INT4 en el modelo base |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 3.000 millones de parametros no de embedding, con una ventana de contexto de hasta 512K tokens. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta version GGUF es el proceso de cuantizacion: los checkpoints Q6_K y Q4_K_M se generan con precision mixta sensible a la sensibilidad y con QAD (quantization-aware distillation) mas RL-QAT online bajo cache KV cuantizada (q8_0/q5_1 para Q6_K y q5_1/q5_1 para Q4_K_M), mientras que Q8_0 se verifica con cache KV q8_0/q8_0. La cache KV FP16 es la opcion por defecto y la cuantizacion de cache puede activarse para contextos largos o entornos con memoria limitada. El modelo base dispone de variantes adicionales en BF16, FP8, INT8, INT4 y DFlash2, lo que sugiere soporte de decodificacion especulativa en esta ultima.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking controlable mediante `enable_thinking`.
- Razonamiento multi-turno persistente mediante `preserve_thinking`, pensado para tool use, tareas de oficina y agentes de codigo.
- Tool calling / function calling con formato XML (recomendado) o JSON mediante los parametros `tools` y `tool_call_format`.
- Capacidades de agente y razonamiento multi-paso con contexto de hasta 512K tokens.
- Soporte multilingue limitado a ingles y chino.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con endpoints y despliegue via llama.cpp, Ollama y LM Studio.

## Casos de uso

- Agentes de codigo en local: con `preserve_thinking=True` y tool calling en XML, el modelo puede mantener trazas de razonamiento entre turnos y encadenar llamadas a herramientas en un IDE o CLI sin conexion a la nube.
- Asistente de atencion al cliente: la ventana de 512K tokens permite gestionar historiales de conversacion muy largos y documentacion de producto en una sola sesion, con el nivel Q4_K_M en equipos de 8 GB.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o expedientes de cientos de miles de tokens usando el nivel Q6_K con cache KV cuantizada q8_0/q5_1.
- Automatizacion de tareas de oficina: el modo multi-turno con `preserve_thinking` esta disenado explicitamente para tareas de oficina, donde el modelo puede mantener contexto de acciones previas.
- Despliegue en portatiles y equipos de consumo: el nivel Q4_K_M (2,60 GiB) permite ejecutar el modelo en GPUs de 8 GB o incluso en CPU, habilitando asistentes privados sin infraestructura cloud.
- Prototipado rapido de agentes: mediante `ollama run nanbeige/Nanbeige4.3-3B:q6_k` se puede validar un flujo de tool calling y razonamiento multi-paso en minutos, antes de escalar a modelos mayores.
- Generacion de codigo asistida en CI/CD: el soporte de tool calling JSON/XML y contexto largo permite integrar el modelo en pipelines de revision o generacion de parches con llama.cpp como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- BF16 (7,77 GiB): requiere al menos 16 GB de RAM/VRAM; util como referencia o para recuantizar.
- Q8_0 (4,13 GiB): requiere al menos 16 GB de RAM/VRAM; maxima precision en local.
- Q6_K (3,47 GiB): recomendado para dispositivos de 8 a 16 GB; equilibrio entre calidad y velocidad.
- Q4_K_M (2,60 GiB): para dispositivos de 8 GB o ventanas de contexto mas largas.
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en RTX 3060/4060 de 8 GB y superiores, asi como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas usando Q4_K_M o Q6_K.
- Opciones de despliegue: Ollama, llama.cpp (version >= v0.4.0 con soporte de arquitectura "nanbeige"), LM Studio; tambien disponible en ModelScope.
- Cache KV: FP16 por defecto; puede activarse cache cuantizada (q8_0/q5_1) para contextos largos o memoria limitada mediante `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF | 4,17B totales (3B no embedding) | 512K | Apache 2.0 | GGUF, BF16, FP8, INT8, INT4, DFlash2 | Modo thinking, tool calling XML/JSON, QAT |
| Qwen2.5-3B | 3,09B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Sin contexto de 512K; sin modo thinking nativo |
| Llama 3.2 3B | 3,21B | 128K | Llama 3.2 Community | safetensors, GGUF | Licencia restrictiva para algunos usos |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF | Enfocado a razonamiento; sin tool calling XML nativo |

Los datos de los modelos comparables corresponden a especificaciones publicas habituales; los benchmarks comparativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo en ingles y chino, el rendimiento en castellano puede degradarse notablemente.
- Riesgo de alucinacion: inherente a los modelos de 3B; el modo thinking puede generar trazas de razonamiento erroneas que conviene validar.
- Limitaciones de contexto: aunque soporta 512K tokens, el rendimiento efectivo en contextos muy largos no esta verificado con benchmarks publicos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de entrenamiento (no detallados).
- En produccion: el nivel Q4_K_M puede perder calidad frente a Q6_K; para agentes con tool calling se recomienda Q6_K o superior y `preserve_thinking=True`.
- La version GGUF requiere llama.cpp >= v0.4.0 con soporte de arquitectura "nanbeige"; versiones anteriores no cargaran el modelo.
- El modelo solo declara soporte de ingles y chino; no hay garantia de calidad en otros idiomas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Ollama: https://ollama.com/nanbeige/Nanbeige4.3-3B
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
