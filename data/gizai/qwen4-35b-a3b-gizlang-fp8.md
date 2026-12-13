# gizai/Qwen4-35B-A3B-Gizlang-FP8

## Resumen

Qwen4-35B-A3B-Gizlang-FP8 es un paquete cuantizado en FP8 (formato `F8_E4M3`) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario gizai para su despliegue local con el runtime Gizlang. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.316.528.768 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. El paquete incluye los pesos del modelo principal, una torre de vision nativa en BF16, una tabla de n-gramas PLE cuantizada y cabezas auxiliares para decodificacion especulativa.

La relevancia de este paquete reside en que elimina la necesidad de conversion local: los pesos vienen ya en FP8 listos para servir en GPUs de 48-96 GB, como RTX PRO 6000 Blackwell, H100, H200 o L40S. Ademas, integra de serie un borrador DFlash 2 y una cabeza MTP nativa para decodificacion especulativa, lo que puede acelerar la generacion de tokens sin sacrificar calidad. El modelo es multimodal (image-text-to-text), soporta tool calling y ofrece APIs compatibles con OpenAI y Anthropic, ademas de un endpoint MCP.

El modelo esta publicado bajo licencia Apache-2.0 para los pesos, con idiomas declarados en ingles, chino, coreano, japones y multilingue. Su orientacion es claramente practica: servir un modelo de 35B con vision y herramientas en infraestructura propia, con un stack de inferencia ligero y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal con torre de vision |
| Parametros totales | 35.316.528.768 (35,3B) |
| Parametros activos | ~3B por token (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`F8_E4M3`) en lineales y LM head; PLE n-gram table en `Q4_0`; torre de vision en BF16; MTP head en FP8 |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos) |
| Formato de pesos | safetensors (`model.safetensors`, `ngrams.safetensors`, `visual.safetensors`, `drafter/`, `mtp/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35,3B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El paquete incluye ademas una torre de vision nativa en BF16 (`visual.safetensors`, 893 MB), lo que confirma su naturaleza multimodal image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion tecnica mas destacable del paquete es la integracion de dos mecanismos de decodificacion especulativa: un borrador DFlash 2 por bloques (`drafter/`, 396 MB) y una cabeza MTP nativa en FP8 (`mtp/`, 872 MB). El runtime Gizlang permite seleccionar el modo de borrador con `--draft block` (por defecto), `--draft mtp` o desactivarlo con `--drafts 0`. Ademas, el paquete incluye una tabla de n-gramas PLE en `Q4_0` (`ngrams.safetensors`, 11,52 GB), lo que sugiere el uso de una capa de embeddings de n-gramas o mecanismo similar para mejorar la prediccion. La model card no especifica la arquitectura interna del transformer mas alla de la naturaleza MoE.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) con torre de vision nativa.
- Razonamiento y generacion de codigo, segun la denominacion del modelo base Qwen4.
- Soporte de tool calling y function calling, con APIs compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`) y Anthropic (`/v1/messages`).
- Soporte de agentes y razonamiento multi-paso mediante el endpoint MCP (`/mcp`).
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Decodificacion especulativa configurable (DFlash 2 o MTP) para acelerar la generacion.
- Consola web local offline (`/monitor`) para monitorizacion.

## Casos de uso

- Atencion al cliente automatizada multimodal: el modelo puede gestionar conversaciones multi-turno con texto e imagenes (por ejemplo, capturas de pantalla o fotos de productos) gracias a su torre de vision y a su naturaleza conversacional.
- Generacion de codigo en produccion: con soporte de tool calling y APIs compatibles con OpenAI y Anthropic, puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten invocar herramientas externas.
- Agentes autonomos multi-paso: el endpoint MCP y el soporte de function calling permiten construir agentes que planifican, ejecutan herramientas y razonan sobre resultados en varios pasos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de facturas, formularios o diagramas y responder preguntas sobre ellos en local.
- Despliegue soberano en infraestructura propia: al servirse con Gizlang sin telemetria ni sockets externos una vez cacheado, es adecuado para entornos con requisitos de privacidad y sin acceso a la nube.
- Aceleracion de inferencia en produccion: el uso de decodificacion especulativa (DFlash 2 o MTP) permite reducir la latencia en cargas de generacion larga sobre GPUs de 48-96 GB.
- Asistencia multilingue para mercados asiaticos: con soporte declarado de chino, coreano y japones, puede emplearse en soporte y localizacion para esas regiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete esta pensado para GPUs de 48-96 GB. La descarga total es de ~49,79 GB, con `model.safetensors` de 36,10 GB, `ngrams.safetensors` de 11,52 GB, `visual.safetensors` de 893 MB, `drafter/` de 396 MB y `mtp/` de 872 MB.
- GPUs recomendadas: RTX PRO 6000 Blackwell, H100, H200, L40S o configuraciones multi-GPU.
- No cabe en GPUs de consumo de 8-32 GB; para ese rango el autor remite al paquete `gizai/Qwen4-35B-A3B-Gizlang-NV4` (33,65 GB).
- Opciones de despliegue: runtime Gizlang (`giz serve`, version 0.2.4+ con MMA FP8 MoE por lotes en Tensor Cores). La model card no menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no proporciona cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-FP8 | 35,3B | ~3B | no disponible | Apache-2.0 | safetensors FP8, Gizlang |
| Qwen4-35B-A3B (base) | 35,3B | ~3B | no disponible | Apache-2.0 | safetensors, ecosistema Qwen |
| Qwen4-35B-A3B-Gizlang-NV4 | 35,3B | ~3B | no disponible | Apache-2.0 | safetensors NV4, Gizlang (8-32 GB) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparacion de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, evaluaciones de alucinacion ni resultados de benchmarks en la informacion disponible.
- La longitud de contexto no esta especificada, lo que impide planificar cargas con ventanas largas sin verificacion previa.
- Los idiomas declarados son en, zh, ko, ja y multilingue; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache-2.0 cubre los pesos, pero el binario `@giz/llm` del runtime es de codigo cerrado y se distribuye bajo la GizInfer Free License, lo que puede afectar a la portabilidad y a la auditoria del stack de inferencia.
- El despliegue esta ligado al runtime Gizlang; no se documenta compatibilidad con otros motores de inferencia, lo que limita las opciones de integracion.
- El modelo es una cuantizacion FP8: puede haber una perdida de calidad respecto al modelo base en BF16, aunque la model card no cuantifica esa degradacion.
- El paquete tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de su funcionamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete para GPUs de 8-32 GB: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Instalacion de Gizlang: https://gizstack.com/install
- Licencia GizInfer Free: https://gizstack.com/license#gizinfer
