# lyber-ai/Ling-3.2-flash-UNCENSORED-NVFP4

## Resumen

Ling-3.2-flash-UNCENSORED-NVFP4 es una cuantizacion en NVFP4 (FP4 de 4 bits con escalado por bloques, formato de NVIDIA) del modelo Ling-3.2-flash-UNCENSORED-FP8, publicado por el usuario lyber-ai sobre la arquitectura original Ling/Bailing de inclusionAI. Se trata de un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con 298.768.069.168 parametros totales segun los pesos en safetensors, disenado para generacion de texto, razonamiento, codigo, tool calling y flujos agenticos, con una ventana de contexto declarada de hasta 1M tokens en las etiquetas del repositorio.

El modelo deriva de la familia Ling-3.2-flash y ha sido sometido a un proceso de "uncensoring" (eliminacion o relajacion de rechazos y alineamiento de seguridad) por parte de lyber-ai, y posteriormente cuantizado a FP8 y luego a NVFP4 mediante compressed-tensors. Esto lo hace relevante para investigadores que necesitan evaluar comportamientos sin filtros de seguridad y para despliegues de altas prestaciones en hardware Blackwell, donde NVFP4 reduce el peso del modelo a aproximadamente la mitad respecto a FP8.

La relevancia actual radica en tres factores: el contexto de 1M tokens, la naturaleza multimodal (image-text-to-text) y la cuantizacion NVFP4, que permite servir un MoE de ~299B parametros en infraestructura mucho mas modesta que su version en BF16. La licencia es MIT, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE v3 VL (transformer MoE multimodal, `bailing_moe_v3_vl`) |
| Parametros totales | 298.768.069.168 (~299B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun etiqueta `1m-context`) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits), cuantizacion previa en FP8; formato compressed-tensors |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe_v3_vl`, una variante Mixture-of-Experts multimodal de la familia Bailing/Ling desarrollada por inclusionAI. Al ser una cuantizacion, no se dispone de informacion sobre el entrenamiento original en la informacion proporcionada: no se conocen el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o RL con verificadores. La etiqueta `speculative-decoding` sugiere soporte para decodificacion especulativa, y `moe` confirma el caracter disperso de la arquitectura.

La innovacion tecnica principal de esta publicacion concreta es la cuantizacion NVFP4: un formato de 4 bits con escalas locales por bloque (tipicamente bloques de 16 elementos con escala FP8 y escala global FP32) pensado para tensor cores de quinta generacion (Blackwell). El pipeline de lyber-ai parte de un modelo FP8 (`Ling-3.2-flash-UNCENSORED-FP8`) y lo recomprime a FP4, manteniendo el codigo custom (`custom_code` en los tags) necesario para cargar la arquitectura. El proceso de "uncensoring" aplicado en la version FP8 no esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y modo "thinking" (etiquetas think) segun los tags `reasoning`.
- Generacion y comprension de codigo (`coding`).
- Tool calling y function calling (`tool-calling`).
- Flujos agenticos y razonamiento multi-paso (`agentic`).
- Vision-lenguaje: entrada de imagen y texto (`image-text-to-text`, `multimodal`, `vision-language`).
- Contexto largo de hasta 1M tokens para documentos extensos o repositorios completos.
- Decodificacion especulativa para acelerar la inferencia (`speculative-decoding`).
- Comportamiento sin filtros de seguridad (uncensored), orientado a investigacion.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo de tamano medio y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el codigo.
- Revision de documentacion tecnica extensa: procesar manuales, RFCs o contratos de cientos de paginas y extraer respuestas con referencias cruzadas dentro de una sola ventana.
- Agentes de automatizacion con tool calling: integrar el modelo en pipelines donde deba invocar APIs, ejecutar comandos o consultar bases de datos en varios pasos, aprovechando el soporte agentico y de function calling.
- Asistencia a la programacion en produccion: generacion y reparacion de codigo con contexto de multiples ficheros, combinable con decodificacion especulativa para reducir latencia en IDE o CI/CD.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, planos, capturas o graficos combinando entrada visual y texto (pipeline image-text-to-text).
- Investigacion de seguridad y alineamiento: al ser una variante uncensored, sirve para estudiar comportamientos del modelo base sin rechazos, comparar respuestas frente a la version alineada y realizar red-teaming controlado.
- Despliegue de altas prestaciones en Blackwell: servir un MoE de ~299B en NVFP4 sobre GPU B200/GB200 para reducir coste por token frente a FP8 o BF16.
- Traduccion y atencion al cliente bilingue ingles-chino con contexto largo de historial de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~299B parametros en NVFP4 (4 bits) el peso ronda los 150 GB, mas overhead de escalas, activaciones y cache KV; en la practica se recomienda un minimo de 180-200 GB de VRAM para inferencia comoda. La version FP8 de origen requiere aproximadamente el doble (~300 GB).
- GPU recomendadas: NVIDIA B200, GB200, H200 (141 GB, insuficiente en una sola unidad para NVFP4 completo salvo con offload), B100 y configuraciones multi-GPU con NVLink. El soporte nativo de NVFP4 esta limitado a arquitectura Blackwell.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin cuantizacion adicional agresiva y offload a RAM/SSD, lo que degradaria severamente el throughput.
- Opciones de despliegue: transformers con `compressed-tensors` y `custom_code` (requerido por la arquitectura `bailing_moe_v3_vl`); vLLM y TGI si incorporan soporte NVFP4 y la arquitectura Bailing MoE v3 VL; llama.cpp/Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa y el formato FP4 deberian mejorar el throughput frente a FP8, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-flash-UNCENSORED-NVFP4 (este) | ~299B (MoE) | 1M | Texto + vision | MIT | NVFP4 safetensors |
| Ling-3.2-flash-UNCENSORED-FP8 (base) | ~299B (MoE) | 1M | Texto + vision | MIT | FP8 safetensors |
| Modelo Ling-3.2-flash original (inclusionAI) | ~299B (MoE) | 1M | Texto + vision | no disponible | BF16 safetensors |

No se dispone de datos de rendimiento comparado (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": se han relajado los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o sesgado; no es apto para uso directo con usuarios finales sin capas de moderacion.
- Riesgo elevado de alucinacion, especialmente en tareas factuales y con contexto muy largo (1M tokens), donde la atencion puede degradarse.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado ni documentado.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a despliegues automatizados.
- La cuantizacion NVFP4 puede introducir perdida de calidad frente a FP8/BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Dependencia de hardware Blackwell para aprovechar NVFP4; en GPUs anteriores el formato no se acelera y puede requerir de-cuantizacion.
- Requiere `custom_code` y `compressed-tensors`; la compatibilidad con frameworks de inferencia esta limitada a los que soporten la arquitectura `bailing_moe_v3_vl`.
- El proceso de uncensoring y la procedencia exacta del modelo base no estan documentados en la informacion disponible, lo que dificulta la trazabilidad.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base original de inclusionAI antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-NVFP4
- Modelo base (FP8): https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-FP8
- inclusionAI (organizacion original): https://huggingface.co/inclusionAI
