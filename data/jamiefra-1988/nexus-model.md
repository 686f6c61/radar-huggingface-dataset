# jamiefra-1988/nexus-model

## Resumen

Nexus-model es una reubicación (mirror) del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Cloud, publicado por el usuario jamiefra-1988 en cuantización Q4_K_M en formato GGUF. Según su model card, el archivo no está modificado y se mantiene como copia de referencia para que las aplicaciones Nexus y Horen que ya lo distribuyen sigan funcionando aunque el repositorio original deje de estar disponible. La comprobación de integridad del archivo se realiza por tamaño (2 497 281 120 bytes) y hash SHA-256 (`3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597`).

La familia Qwen3-4B-Instruct-2507 es un transformer denso de 4B parámetros orientado a instrucciones, publicado por el equipo Qwen de Alibaba Cloud y distribuido bajo Apache 2.0. Este repositorio concreto incluye únicamente pesos cuantizados GGUF con imatrix, lo que reduce el peso en disco a 2,5 GB frente a los ~8 GB del modelo en bf16, a cambio de una ligera pérdida de precisión numérica.

Su relevancia es limitada a efectos de investigación: no es un nuevo modelo, sino una copia reempaquetada de un Qwen3-4B ya conocido. Resulta útil para descargar una versión fija y verificable del cuantizado Q4_K_M, o para entender cómo las apps empaquetan modelos locales y validan su integridad por hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Según Qwen3-4B-Instruct-2507: no disponible en la ficha del mirror (ver repositorio base) |
| Tipos de cuantizacion | Q4_K_M GGUF (imatrix) |
| Idiomas soportados | No disponible en los metadatos del Hub (los hereda del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Pipeline | No disponible |
| Tamano del repositorio | 2,5 GB |
| Tamano del archivo GGUF | 2.497.281.120 bytes |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3-4B-Instruct-2507: un transformer denso, no MoE, con 4,02 mil millones de parámetros. Este repositorio no documenta detalles de entrenamiento propios; los datos de composición del corpus, número de tokens vistos y técnicas de postentrenamiento (RLHF/DPO) son los del modelo base de Alibaba Cloud y no se repiten en la ficha local del mirror.

La única innovación técnica específica de este repositorio es el proceso de cuantización a Q4_K_M con matriz de importancia (imatrix), realizado por Unsloth y verificado por el autor por hash. El archivo GGUF es compatible con motores de inferencia como llama.cpp y servidores compatibles con el formato.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversacional en Hugging Face).
- Seguimiento de instrucciones heredadas de Qwen3-4B-Instruct-2507.
- Capacidades de razonamiento y código propias de la familia Qwen3-Instruct-2507 (no se detallan en la model card del mirror).
- Soporte de tool calling y function calling heredado del modelo base (según la documentación de Qwen3-4B-Instruct-2507; no verificado en la ficha del mirror).
- Ejecución local en equipos de consumo gracias a la cuantización Q4_K_M (~2,5 GB).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües heredadas del modelo base (no detalladas en el mirror).

## Casos de uso

- Validación de integridad en aplicaciones distribuidas: las apps Nexus y Horen comprueban tamaño y SHA-256 del archivo antes de cargarlo, por lo que este repositorio sirve como fuente determinista para reproducir el binario exacto que consumen.
- Ejecución local en portátil con 8 GB de RAM o GPUs de 6-8 GB VRAM: el GGUF Q4_K_M de 2,5 GB permite inferencia con llama.cpp o motores compatibles sin conexión a la nube.
- Chatbot de asistencia en escritorio: el modelo base está ajustado a instrucciones conversacionales, así que puede gestionar diálogos de soporte en una aplicación de escritorio con total privacidad.
- Generación de código asistida en IDE local: con 4B parámetros y tool calling heredado del modelo base, encaja en plugins ligeros que no quieren depender de APIs externas.
- Archivado y replicación ante la retirada del modelo original: mantiene una copia accesible si el repositorio de Unsloth o el de Qwen cambian de licencia o desaparecen, algo que la propia model card declara como objetivo.
- Pruebas de cuantización en pipelines de ML: útil para comparar la pérdida de calidad de Q4_K_M frente a bf16 con un archivo de referencia y hash fijo.
- Evaluaciones reproducibles: el hash y el tamaño publicados facilitan que otros equipos validen experimentos con exactamente los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 3-4 GB para pesos y KV cache en contextos moderados (inferencia sobre el archivo de 2,5 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090); en servidor, A10, L4, A100 o H100 con holgura.
- Cabe en GPU consumer: sí, en modelos con 6 GB VRAM o más; también en Mac con Apple Silicon vía Metal.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con GGUF (por ejemplo, vLLM con backend de GPTQ/Gguf solo si la versión lo soporta), y endpoints propios (etiqueta `endpoints_compatible` del Hub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jamiefra-1988/nexus-model | 4,02B (denso) | No disponible en la ficha | GGUF Q4_K_M | Apache 2.0 | Hub, mirror comunitario |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B (denso) | Según ficha upstream | bf16 y derivados | Apache 2.0 | Repositorio oficial de Alibaba |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4,02B (denso) | Según ficha upstream | Múltiples GGUF (Q2 a Q8) | Apache 2.0 | Hub, cuantizaciones mantenidas |
| Llama 3.2 3B Instruct | ~3,2B (denso) | 128K | Diversas | Llama 3.2 Community | Hub oficial de Meta |

El repositorio Nexus-model no aporta mejoras respecto a las cuantizaciones oficiales de Unsloth; su diferencia es la verificación por hash y su propósito de archivo estable.

## Limitaciones y advertencias

- No es un modelo entrenado ni modificado por el autor: los sesgos, riesgos de alucinación y limitaciones lingüísticas son los del Qwen3-4B-Instruct-2507 original.
- Al ser una cuantización Q4_K_M, existe degradación numérica frente al bf16, más perceptible en tareas de razonamiento y matemáticas de precisión.
- La model card no documenta idiomas soportados ni longitud de contexto del archivo; hay que consultar la ficha del modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones especiales, pero el autor del mirror no añade garantías sobre el archivo más allá del hash publicado.
- Repositorio con 0 descargas y 0 "likes": la fiabilidad depende únicamente de la verificación de tamaño y SHA-256 por parte del consumidor.
- No se especifica si el archivo pasó por pruebas de inferencia; conviene validar calidad frente a la versión de Unsloth antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamiefra-1988/nexus-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantización de referencia (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
