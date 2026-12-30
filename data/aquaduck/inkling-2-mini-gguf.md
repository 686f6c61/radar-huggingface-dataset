# aquaduck/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es un repositorio de cuantización en formato GGUF del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines. Lo publica el usuario aquaduck, que actúa únicamente como anfitrión y empaquetador: los pesos provienen del modelo base `thinkingmachines/inkling-2-mini` y la cuantización UD-Q4_K_XL procede de `unsloth/Inkling-2-Mini-GGUF`. Es un modelo de lenguaje causal de ~26,4B parámetros con 24 capas, arquitectura GQA (24 cabezas de query y 8 de key/value) y dimensión oculta de 2304.

El repositorio ofrece dos cosas: el GGUF completo UD-Q4_K_XL (`Inkling-2-Mini-UD-Q4_K_XL.gguf`, ~17,63 GB), utilizable en llama.cpp estándar, y particiones por capas en punto medio (layer shards) en formato `aqd layer-package-v1` que permiten carga por etapas o en varios nodos. Los shards no son una cuantización nueva ni modelos completos: son paquetes contiguos extraídos del GGUF completo, con un corte válido en la capa 18 (dos etapas: capas 0-17 y 18-23).

Su relevancia práctica está en la accesibilidad: reduce un modelo de 26,4B a un archivo de ~17,6 GB apto para GPU de consumo con cuantización de 4 bits, y añade un mecanismo de carga escalonada pensado para entornos con VRAM limitada o despliegues distribuidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (24 cabezas Q / 8 KV), 24 capas, dimensión oculta 2304 |
| Parametros totales | 26,4 B (19.328.315.904 parámetros en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la model card indica "unknown tokens") |
| Tipos de cuantizacion | UD-Q4_K_XL (única incluida en este repo) |
| Idiomas soportados | Multilingüe (los mismos que el modelo base); lista concreta no disponible |
| Licencia | other (hereda de thinkingmachines/inkling-2-mini) |
| Formato de pesos | GGUF (archivo completo y shards por capas `aqd layer-package-v1`) |
| Modelo base | thinkingmachines/inkling-2-mini |
| Fuente de cuantización | unsloth/Inkling-2-Mini-GGUF |
| Tamano del repo | 90,2 GB |

## Arquitectura y entrenamiento

Arquitectura de transformer causal con atención por grupos de consultas (GQA), 24 capas, dimensión oculta 2304 y 24 cabezas de query frente a 8 de key/value, lo que reduce el coste de memoria del KV cache respecto a atención multi-cabeza completa. El modelo base es Inkling-2-Mini, publicado por Thinking Machines en 2026.

No hay entrenamiento propio en este repositorio: los pesos son los del modelo base, la cuantización UD-Q4_K_XL (unsloth) es una conversión a 4 bits con matriz de importancia (imatrix) y el empaquetado en shards es solo una división por capas. La model card no documenta número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Se menciona que el modelo base soporta modos de conversación con etiquetas think y modo instruct, pero los detalles de entrenamiento no están disponibles.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Modo de razonamiento con etiquetas think y modo instruct, según documentación del modelo base.
- Capacidad multilingüe, heredada del modelo base (lista de idiomas no disponible).
- Generación de código, matemáticas y tool calling: no confirmado en la información disponible.
- Carga por etapas y multinodo mediante shards `aqd layer-package-v1` (requiere cliente compatible Aquaduck).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue local en GPU de consumo: cargar `Inkling-2-Mini-UD-Q4_K_XL.gguf` (~17,6 GB) en una RTX 4090 o similar mediante llama.cpp u Ollama para asistencia conversacional offline.
- Carga escalonada en VRAM limitada: usar los shards de capas 0-17 y 18-23 con un cliente Aquaduck compatible para cargar progresivamente las etapas y reducir el pico de memoria.
- Despliegue en varios nodos: repartir las dos etapas del paquete entre máquinas distintas en un entorno de inferencia distribuido.
- Chatbot de atención al cliente: servir conversaciones multi-turno con el chat template del modelo base en modo instruct, usando GGUF por su amplia compatibilidad.
- Generación de texto con razonamiento controlado: activar el modo think del modelo base para tareas que requieran cadena de razonamiento explícita antes de la respuesta.
- Integración en herramientas de escritorio: la model card orienta a Aquaduck CLI y Aquaduck Desktop App, por lo que encaja en flujos locales de escritorio con cuantización 4 bits.
- Experimentación e investigación: reproducir inferencia quantizada y comparar la degradación de UD-Q4_K_XL frente a los pesos de mayor precisión del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluaciones separadas para el GGUF ni para los shards, y remite a `thinkingmachines/inkling-2-mini`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,6 GB solo para los pesos; con KV cache y overhead, se recomienda GPU de 24 GB o más (RTX 4090, RTX 3090) para el archivo completo.
- GPU recomendadas: RTX 4090/3090 (24 GB) para uso local cómodo; A100/H100 para despliegues de servicio; GPUs con menos de 24 GB pueden optar por carga escalonada con shards.
- Opciones de despliegue: llama.cpp para el GGUF completo (compatible con Ollama y servidores GGUF); clientes Aquaduck (CLI/Desktop) para los shards `aqd layer-package-v1`. No se documenta soporte de vLLM ni TGI, que no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño por archivo: completo ~17,63 GB; shard 0-18 ~11,48 GB; shard 18-24 ~6,65 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (aquaduck GGUF UD-Q4_K_XL) | 26,4 B | no disponible | GGUF + shards por capas | other | Hugging Face (1.382 descargas) |
| Inkling-2-Mini (unsloth GGUF) | 26,4 B | no disponible | GGUF | other | Hugging Face |
| Inkling-2-Mini (Thinking Machines base) | 26,4 B | no disponible | pesos originales | other | Hugging Face |
| Llama 3.1 8B / 70B | 8 B / 70 B | 128K | safetensors, GGUF | Llama Community License | Hugging Face |
| Qwen2.5 32B | 32 B | 128K | safetensors, GGUF | Apache 2.0 / otras | Hugging Face |

Nota: no hay información de benchmarks del modelo, por lo que la comparación se limita a parámetros, contexto, formato y licencia. La ventaja diferencial de esta publicación es el empaquetado en shards por capas, no documentada en los modelos comparables.

## Limitaciones y advertencias

- Licencia `other` heredada del modelo base: no se detallan condiciones de uso comercial en la información disponible; comprobar la licencia de `thinkingmachines/inkling-2-mini` antes de producción.
- La cuantización UD-Q4_K_XL puede degradar la calidad respecto a las versiones de mayor precisión del modelo base.
- Los shards no funcionan como modelos completos en llama.cpp estándar; requieren un cliente compatible con `aqd layer-package-v1` y el formato de nombres `layers-{start}-{endExclusive}`.
- El chat template, los modos think/instruct y el muestreo deben seguir la documentación del modelo base; otros formatos no funcionarán correctamente.
- Longitud de contexto nativa desconocida ("unknown tokens"): riesgo de comportamiento impredecible con prompts largos.
- Sesgos y riesgo de alucinación heredados del modelo base, sin evaluaciones independientes publicadas para este GGUF.
- Repositorio grande (90,2 GB) por la inclusión de archivos duplicados (completo y shards).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/inkling-2-mini
- Cuantización original (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga de clientes Aquaduck: https://aquaduck.ai/download
- Perfil del anfitrión: https://huggingface.co/aquaduck
