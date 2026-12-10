# eloperadorcosmico/Nemotron-Bolt-3.5-e2b-ARM.gguf

## Resumen

Nemotron-Bolt-3.5-e2b-ARM es una cuantizacion GGUF del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, un modelo post-entrenado por NVIDIA a partir de `google/gemma-4-E2B-it`. Esta variante concreta ha sido calibrada y empaquetada por el usuario independiente eloperadorcosmico con el objetivo de maximizar la velocidad de respuesta (bajo time-to-first-token) y la coherencia bilingue en espanol e ingles sobre CPUs ARM64, como las presentes en Snapdragon, MediaTek y Apple Silicon.

El modelo parte de una base agentica y conversacional: conserva el formato de chat mediante plantilla Jinja, el seguimiento estricto de instrucciones y el uso de herramientas en multiples turnos. La innovacion principal de este empaquetado es una cuantizacion dinamica hibrida que mantiene las capas de atencion en Q8_0 (para preservar la precision semantica en contextos largos) mientras reduce las capas feed-forward y los embeddings a Q4, con el fin de disminuir el consumo de RAM y el ancho de banda.

El repositorio ocupa 2,7 GB y contiene un unico archivo GGUF de 2,72 GB. El modelo base declara 4.628.575.779 parametros totales, si bien la nomenclatura "E2B" sugiere un diseno con parametros activos reducidos (tipo MoE o similar); este dato no esta confirmado en la informacion disponible. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E2B-it, post-entrenado por NVIDIA); detalles internos no disponibles |
| Parametros totales | 4.628.575.779 |
| Parametros activos | no disponible (la nomenclatura "E2B" sugiere un subconjunto activo, sin confirmar) |
| Longitud de contexto | hasta 64K tokens segun la model card (ejemplos de uso con 4K y 8K) |
| Tipos de cuantizacion | Dinamica hibrida: atencion en Q8_0; feed-forward y embeddings en Q4_0 / Q4_K_M |
| Idiomas soportados | es, en |
| Licencia | OpenMDW-1.1 (openmdw.ai) |
| Formato de pesos | GGUF (un unico archivo de 2,72 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un derivado de `google/gemma-4-E2B-it` post-entrenado por NVIDIA, con capacidades agenticas y conversacionales, plantilla de chat Jinja, uso de herramientas multi-turno y "modo conversacional rapido" de baja latencia. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La contribucion tecnica de este empaquetado reside en la cuantizacion dinamica por tipo de capa: las proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) se mantienen en Q8_0 para evitar la deriva semantica en contextos largos, mientras que las capas feed-forward (`ffn_*`) y los embeddings se cuantizan en Q4. Ademas, los bloques de tensores estan alineados y reempaquetados para aprovechar las instrucciones SIMD nativas de ARM (NEON, dotprod, i8mm) sin sobrecarga de conversion en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Seguimiento estricto de instrucciones y grounding sobre la entrada.
- Uso de herramientas (tool calling) en multiples turnos.
- Comportamiento agentico y razonamiento multi-paso segun la model card.
- Plantilla de chat compatible con `--jinja` en llama.cpp.
- Modo conversacional de baja latencia optimizado por NVIDIA.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistentes conversacionales en dispositivos moviles: el modelo cabe en 2,72 GB y esta optimizado para CPU ARM64, por lo que puede ejecutarse localmente en telefonos Snapdragon o MediaTek con RAM limitada, ofreciendo un asistente bilingue sin conexion.
- Agentes locales con tool calling: gracias al soporte de uso de herramientas multi-turno y plantilla Jinja, puede integrarse en flujos agenticos que invoquen APIs o funciones del sistema en un portatil Apple Silicon.
- Servidor OpenAI-compatible en el borde: mediante `llama-server` puede exponerse un endpoint compatible con la API de OpenAI en una Raspberry Pi o dispositivo ARM para prototipado de aplicaciones.
- Atencion al cliente automatizada en espanol e ingles: su coherencia bilingue y seguimiento de instrucciones lo hacen adecuado para conversaciones multi-turno con contexto de hasta 64K tokens.
- Procesamiento de documentos largos en local: la ventana de contexto extendida y la preservacion de capas de atencion en Q8_0 permiten resumir o extraer informacion de textos extensos sin infraestructura cloud.
- Prototipado rapido en entornos con restricciones de memoria: el bajo consumo de RAM derivado de la cuantizacion Q4 en feed-forward facilita desplegar el modelo en dispositivos IoT o sistemas embebidos con ARM64.
- Educacion y demostraciones offline: al ejecutarse enteramente en CPU, sirve para talleres o demos sin GPU ni conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,7 GB para el archivo GGUF; se recomienda al menos 4 GB de RAM libre para margen de contexto y buffers.
- GPU: no es necesaria; el empaquetado esta optimizado para CPU ARM64.
- CPU objetivo: procesadores ARM64 con soporte de NEON, dotprod e i8mm (Snapdragon, MediaTek, Apple Silicon).
- Cabe en dispositivos consumer y de borde; no se requieren GPUs dedicadas como A100, H100 o RTX 4090.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), con soporte de plantilla `--jinja`; no se mencionan otras herramientas como vLLM, Ollama o TGI.
- Latencia y throughput: la model card afirma bajo time-to-first-token, pero no proporciona cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Bolt-3.5-e2b-ARM (esta ficha) | 4.628.575.779 | hasta 64K | OpenMDW-1.1 | GGUF Q8+Q4 | Optimizado para CPU ARM64 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | no disponible | no disponible | no disponible | BF16 | Modelo base sin cuantizar |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible | Base original del post-entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas espanol e ingles; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion Q4 en capas feed-forward y embeddings puede introducir perdida de precision respecto al modelo base en BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- No se detallan sesgos conocidos en la model card.
- La licencia OpenMDW-1.1 debe revisarse en openmdw.ai antes de uso comercial; no se aclaran las condiciones exactas en la informacion disponible.
- El modelo es un empaquetado de terceros (eloperadorcosmico), no oficial de NVIDIA, por lo que su calidad y mantenimiento dependen del autor.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad.
- La arquitectura interna y el numero de parametros activos no estan confirmados; la etiqueta "E2B" sugiere un diseno con parametros activos reducidos que no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eloperadorcosmico/Nemotron-Bolt-3.5-e2b-ARM.gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Licencia OpenMDW-1.1: https://openmdw.ai/
