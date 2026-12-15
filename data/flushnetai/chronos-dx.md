# FlushnetAI/Chronos-DX

## Resumen

Chronos DX es una familia de modelos de lenguaje de gran tamano desarrollada por Flushnet AI, orientada a despliegues de IA generativa privados, personalizables y de produccion. La model card describe dos modos de despliegue complementarios: inferencia local/privada en entornos controlados por el cliente (navegador, estaciones de trabajo, servidores locales, edge) y despliegue en nube con alta escalabilidad para APIs gestionadas y servicios con alta concurrencia.

La familia cubre clases de tamano de 8B, 12B, 20B, 32B, 40B, 70B y 80B, aunque solo la variante densa de 32B (32.085B parametros totales, ~32B activos) dispone de pesos descargables publicados en un repositorio GGUF independiente. El resto de clases se ofrecen como entrenamiento o construccion a medida bajo peticion. La model card no especifica arquitectura interna, longitud de contexto, datos de entrenamiento ni licencia.

El modelo esta etiquetado para generacion de texto e instruction-following, con soporte declarado de ingles e italiano. Su relevancia actual radica en la propuesta de un mismo linaje de modelos utilizable tanto en inferencia local privada como en despliegues cloud escalables, con servicios de personalizacion y fine-tuning (LoRA/QLoRA, SFT) orientados a empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 32.085B en la variante Dense 32B GGUF; el resto de clases (8B, 12B, 20B, 40B, 70B, 80B) solo como entrenamiento a medida |
| Parametros activos | ~32B en la variante Dense 32B (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF y artefactos cuantizados soportados (tipos concretos no disponibles) |
| Idiomas soportados | ingles (en), italiano (it) |
| Licencia | no disponible |
| Formato de pesos | GGUF (variante Dense 32B); otros formatos no disponibles |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, atencion, normalizacion, etc.). La unica referencia estructural es que la variante de 32B es un modelo denso con 32.085B parametros totales y aproximadamente 32B activos, lo que descarta una arquitectura MoE en esa variante. No se indica nada sobre las clases 8B, 12B, 20B, 40B, 70B u 80B mas alla de su disponibilidad como construccion a medida.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, filtrado), ni sobre el proceso de alineacion (RLHF, DPO, SFT). La model card menciona servicios de entrenamiento y personalizacion bajo peticion: fine-tuning supervisado, LoRA/QLoRA, especializacion de dominio, generacion de datasets sinteticos, evaluacion, merge de modelos y cuantizacion a GGUF. No se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto general e instruction-following.
- Asistencia en codigo y tareas de ingenieria de software.
- Tareas de infraestructura y automatizacion cloud.
- Especializacion empresarial y de dominio (mediante personalizacion).
- Salidas estructuradas (structured outputs).
- Cargas de trabajo multilingues, limitadas a ingles e italiano segun las etiquetas.
- Inferencia local/privada y despliegue cloud escalable.
- Adaptacion especifica por cliente, reentrenamiento y actualizaciones.
- Fine-tuning con LoRA/QLoRA y SFT.
- Evaluacion de modelos y pruebas de regresion.
- Artefactos GGUF y cuantizados para despliegue local.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de codigo en entorno privado: la variante local puede ejecutarse en estaciones de trabajo o servidores del cliente para autocompletado y explicacion de codigo sin enviar codigo propietario a la nube.
- Automatizacion de infraestructura y cloud: el modelo puede integrarse en flujos de aprovisionamiento y diagnostico de infraestructura, con despliegue cloud autoscalado para picos de demanda.
- Soporte tecnico empresarial: la personalizacion por dominio permite ajustar el modelo a documentacion y procedimientos internos, con despliegue local para datos sensibles.
- Extraccion de informacion estructurada: el soporte declarado de structured outputs permite generar JSON u otros formatos para pipelines de ingesta y procesamiento documental.
- Asistentes de conocimiento con RAG: la model card menciona integracion con bases de conocimiento (RAG) como servicio de personalizacion, aplicable a busqueda interna sobre documentacion corporativa.
- Atencion al cliente multilingue en ingles e italiano: adecuado para mercados que requieran esos dos idiomas, con despliegue hibrido local/cloud segun sensibilidad de la conversacion.
- Despliegue en navegador: la demo web local comprimida permite ejecutar el modelo en el navegador para casos de privacidad estricta y baja dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para la variante densa de 32B, una cuantizacion de 4 bits requiere aproximadamente 18-20 GB de VRAM, y en FP16 alrededor de 64 GB, como estimacion orientativa basada en el tamano de parametros; no procede de la model card.
- GPU recomendadas: no disponibles oficialmente. Por tamano, la variante 32B en cuantizacion baja encajaria en GPUs consumer de gama alta (RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para precision completa.
- GPU consumer: la variante 32B cuantizada a 4 bits podria caber en una RTX 4090; la demo de navegador esta disenada para entornos de cliente con recursos limitados.
- Opciones de despliegue: GGUF para inferencia local (llama.cpp, Ollama segun el listado de Ollama enlazado); despliegue cloud mediante APIs gestionadas y servicios autoscalados; la model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, licencia, benchmarks) que permitan una comparativa rigurosa con alternativas de la misma categoria. La model card no incluye comparaciones con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Chronos DX (Dense 32B) | 32.085B | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publica licencia, lo que impide determinar si el uso comercial esta permitido; es un bloqueo critico para produccion.
- No se especifica la longitud de contexto, dato imprescindible para planificar cargas de trabajo con documentos largos.
- Los idiomas soportados declarados son solo ingles e italiano; el rendimiento en castellano no esta garantizado.
- No hay benchmarks publicados, por lo que no existe evidencia objetiva de calidad frente a alternativas.
- No se detallan datos de entrenamiento, lo que impide evaluar sesgos, contaminacion de benchmarks o riesgos de alucinacion.
- La mayoria de clases de tamano (8B, 12B, 20B, 40B, 70B, 80B) no tienen pesos publicados y solo se ofrecen bajo peticion comercial.
- El repositorio principal no contiene pesos descargables; estos se distribuyen en un repositorio GGUF separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso verificable.
- Riesgo de alucinacion: no cuantificado; aplican las advertencias habituales de modelos de lenguaje sin evaluacion publicada.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/FlushnetAI/Chronos-DX
- Hugging Face (Dense 32B GGUF): https://huggingface.co/FlushnetAI/Chronos-DX-Dense-32B-GGUF
- Demo web local segura: https://www.flushnet.net/chronos-secure/secure-webchat/
- Pagina del proyecto Chronos DX: https://www.flushnet.net/ai/chronos-dx/
- Contacto para proyectos: https://www.flushnet.net/ai/chronos-dx/#contact
- Solicitud de entrenamiento o personalizacion: https://www.flushnet.net/chronos-dx-model-request/
- Listado en Ollama: https://ollama.com/marcheseluciano/Chronos-DX
