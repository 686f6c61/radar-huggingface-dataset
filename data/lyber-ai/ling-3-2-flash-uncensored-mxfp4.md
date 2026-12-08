# lyber-ai/Ling-3.2-flash-UNCENSORED-MXFP4

## Resumen

Ling-3.2-flash-UNCENSORED-MXFP4 es una cuantizacion en MXFP4 (4 bits de coma flotante con microescalado, formato OCP) del modelo multimodal Ling-3.2-flash, publicada por el usuario lyber-ai a partir de su propia version FP8. El modelo original procede de inclusionAI (familia Ling / arquitectura Bailing-MoE-V3-VL) y esta disenado para generacion de texto e imagen-texto con razonamiento, codigo, tool calling y flujos agenticos sobre una ventana de contexto de hasta 1M tokens.

Se trata de un transformer de mezcla de expertos (MoE) con vision integrada y un total de 298.768.069.168 parametros segun los pesos safetensors del repositorio. La variante "UNCENSORED" indica que se ha eliminado o reducido el alineamiento de seguridad respecto al modelo base, lo que cambia radicalmente el perfil de riesgo para uso en produccion.

La relevancia actual de esta ficha es doble: por un lado, la cuantizacion MXFP4 permite reducir el peso del modelo a unos 327 GB en repositorio (frente a los ~600 GB que ocuparia en BF16), acercando un MoE de casi 300B a hardware de gama alta con varias GPU; por otro, el caracter "uncensored" y la licencia MIT lo convierten en una opcion atractiva para investigacion, pero con advertencias serias de seguridad y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing-MoE-V3-VL (transformer MoE multimodal con vision) |
| Parametros totales | 298.768.069.168 (~298,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tags del repositorio) |
| Tipos de cuantizacion | MXFP4 (4 bits, compressed-tensors); existe version FP8 del mismo autor |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, MXFP4); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Bailing-MoE-V3-VL, una variante de mezcla de expertos con capacidad de vision (pipeline image-text-to-text). El identificador `bailing_moe_v3_vl` en los tags y en la configuracion de transformers confirma que se trata de un modelo multimodal con codificador visual y torre de lenguaje MoE. El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO en la informacion proporcionada. Los tags mencionan "speculative-decoding", lo que sugiere que el modelo o su ecosistema soportan decodificacion especulativa para acelerar la inferencia. La cuantizacion MXFP4 se ha aplicado sobre la version FP8 del mismo autor (lyber-ai/Ling-3.2-flash-UNCENSORED-FP8), que a su vez deriva del Ling-3.2-flash original de inclusionAI. El ajuste "UNCENSORED" implica un proceso de fine-tuning o ablacion de rechazos que no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) segun los tags "reasoning" del repositorio.
- Generacion de codigo y matematicas, orientada a tareas de programacion y resolucion de problemas.
- Vision-language: entrada de imagen y texto (pipeline image-text-to-text), con comprension de imagenes y documentos.
- Tool calling / function calling para integracion con APIs y herramientas externas.
- Flujos agenticos multi-paso ("agentic" en los tags).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones largas.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa para acelerar la generacion.
- Modo "uncensored": menor probabilidad de rechazo ante peticiones sensibles (con las implicaciones de seguridad que ello conlleva).

## Casos de uso

- Analisis de documentos extensos: gracias a su ventana de 1M tokens, puede procesar contratos, informes o bases de codigo completas en una sola pasada sin chunking, lo que simplifica pipelines de extraccion y resumen.
- Atencion al cliente automatizada multi-turno: el contexto largo y el soporte de tool calling permiten mantener historiales extensos y consultar sistemas internos (pedidos, CRM) durante la conversacion.
- Generacion de codigo en produccion: su capacidad de codigo y function calling facilita integrarlo en asistentes de IDE o pipelines de CI/CD para revision, generacion de tests y refactorizacion.
- Agentes autonomos: los tags "agentic" y "tool-calling" lo hacen adecuado para orquestar tareas multi-paso con llamadas a herramientas, navegacion o ejecucion de codigo.
- Procesamiento de documentos con vision: extraccion de informacion de facturas, formularios o capturas mediante el pipeline image-text-to-text.
- Investigacion sobre alineamiento y seguridad: al ser una variante "uncensored" con licencia MIT, sirve para estudiar comportamientos sin filtros, red-teaming y evaluacion de sesgos en modelos abiertos.
- Razonamiento sobre bases de conocimiento largas: combinacion de contexto de 1M tokens con modo de razonamiento para tareas de analisis legal, cientifico o financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en MXFP4, el peso del modelo ronda los 150-160 GB (298,8B parametros a ~4 bits mas overhead de escalas), por lo que se necesitan al menos 2 GPU de 80 GB (A100/H100) o 3-4 GPU de 48 GB para caber con margen para KV cache.
- GPU recomendadas: H100 80GB, A100 80GB, H200, o configuraciones multi-GPU con NVLink; en consumer, varias RTX 4090 (24 GB) o RTX 5090 no son suficientes por si solas y requeririan offload a CPU/RAM.
- Cabe en consumer GPU: no de forma nativa; solo con cuantizaciones adicionales (p. ej. GGUF de 2-3 bits) y offload, con penalizacion severa de latencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` y compressed-tensors; vLLM y TGI para serving (verificar soporte de MXFP4 y de la arquitectura bailing_moe_v3_vl); llama.cpp/Ollama solo si existe conversion GGUF, no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles; al ser MoE con parametros activos no especificados, el throughput dependera del numero de expertos activados por token, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-flash-UNCENSORED-MXFP4 (este) | ~298,8B | 1M | MIT | MoE multimodal, cuantizado MXFP4, sin alineamiento de seguridad |
| Ling-3.2-flash-UNCENSORED-FP8 (base del autor) | ~298,8B | 1M | MIT | Misma familia en FP8, mayor VRAM (~300 GB) |
| Ling-3.2-flash original (inclusionAI) | ~298,8B | 1M | no disponible | Version alineada, con filtros de seguridad |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "uncensored": se ha reducido o eliminado el alineamiento de seguridad, por lo que puede generar contenido danino, ilegal o sesgado; no recomendado para exposicion directa a usuarios finales sin capas de moderacion.
- Riesgo elevado de alucinacion en tareas facticas, especialmente con contexto muy largo donde la atencion se diluye.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias; la responsabilidad legal del contenido generado recae en el desplegador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en produccion.
- Cuantizacion MXFP4: puede degradar ligeramente la calidad frente a FP8/BF16, especialmente en razonamiento numerico y tareas de codigo complejas; no hay evaluacion publicada del impacto.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad.
- El soporte de la arquitectura en motores de serving (vLLM, TGI) no esta confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-MXFP4
- Modelo base (FP8): https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-FP8
- Modelo original de inclusionAI (Ling): no disponible en la informacion proporcionada
- Paper de Bailing-MoE-V3-VL: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
