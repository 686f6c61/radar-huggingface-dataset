# augen6/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF

## Resumen

Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF es una versión cuantizada y "abliterated" (con el filtrado de seguridad reducido mediante la técnica de abliteration) del modelo DeepSeek-V4-Flash de DeepSeek. El modelo lo publica el usuario augen6 en Hugging Face, aunque la model card atribuye la cuantización a antirez y huihui.ai. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 284.334.567.511 parámetros totales, distribuido exclusivamente en formato GGUF y optimizado para los motores de inferencia DS4 (de antirez) y llama.cpp.

El interés de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran escala tipo MoE, una variante sin censura (uncensored) y cuantizaciones agresivas de 2 y 4 bits pensadas para ejecutarse en hardware de consumo y estaciones de trabajo con grandes cantidades de VRAM o memoria unificada. El repositorio ocupa 354,9 GB e incluye varios ficheros GGUF con distintos niveles de cuantización, además de un fichero auxiliar MTP para decodificación especulativa.

La licencia declarada es MIT, lo que en principio facilita el uso comercial, si bien la model card recomienda restringir el uso a entornos de investigación y pruebas controladas debido a la reducción del filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; modelo base DeepSeek-V4-Flash |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de servidor DS4; no confirmado como máximo oficial) |
| Tipos de cuantizacion | IQ2_XXS, Q2_K, Q4_K (expertos enrutados); Q8_0 en proyecciones de atención, expertos compartidos y salida; F16 en router, embeddings, indexer, compressor y HC; F32 en norms, sinks y bias |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash, un transformer con arquitectura Mixture-of-Experts. La información disponible no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento. Lo que sí se documenta es la estructura de cuantización: los expertos enrutados (`ffn_{gate,up,down}_exps`) se cuantizan en IQ2_XXS, Q2_K o Q4_K según el fichero, mientras que el resto de componentes mantiene mayor precisión (Q8_0 para proyecciones de atención y expertos compartidos, F16 para router y embeddings, F32 para norms y bias).

La innovación técnica destacable de esta distribución es la inclusión de un fichero MTP (Multi-Token Prediction) de 3,6 GiB que habilita decodificación especulativa opcional, lo que puede acelerar la generación. Además, la model card menciona dos parches de aceleración para el motor DS4: uno que sustituye TCP loopback por Unix Domain Sockets (UDS) para acelerar el reparto de capas entre varias GPU en la misma máquina, y otro de tensor-parallel que permite repartir la inferencia en un solo proceso con soporte para tarjetas gráficas de consumo. La abliteration se aplicó sobre el modelo base para reducir la tasa de rechazos.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base DeepSeek-V4-Flash.
- Razonamiento y generación de código; la model card indica que la versión Q2 es adecuada para escribir código pese a su tasa de rechazos.
- Decodificación especulativa opcional mediante el fichero MTP.
- Inferencia multi-GPU con reparto de capas (layer splitting) en DS4 y llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.
- Modo sin censura: el filtrado de seguridad está significativamente reducido por diseño.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran escala tras aplicar abliteration, comparando tasas de rechazo y calidad de respuesta frente al modelo base.
- Generación de código en local: la cuantización Q2 (80,8 GiB) permite ejecutar el modelo en una Mac de 128 GB y usarlo para autocompletado y generación de código sin depender de la nube.
- Despliegue en estaciones de trabajo con RTX 6000 Pro (96 GB): la model card reporta más de 35 tokens por segundo con la cuantización Q2 en ese hardware, lo que hace viable un asistente conversacional interactivo.
- Procesamiento de documentos largos: con una ventana de contexto de 131.072 tokens en el servidor DS4, el modelo puede resumir o analizar corpus extensos en una sola pasada.
- Experimentación con decodificación especulativa: el fichero MTP permite medir la ganancia de throughput de Multi-Token Prediction sobre un MoE cuantizado.
- Pruebas de inferencia multi-GPU en hardware de consumo: los parches UDS y tensor-parallel de DS4 permiten validar reparto de capas y paralelismo tensorial en configuraciones domésticas.
- Entornos controlados de red teaming: al tener el filtrado reducido, sirve para generar respuestas que un modelo censurado rechazaría, siempre dentro de un marco de pruebas autorizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el reportado en la model card: más de 35 tokens por segundo con la cuantización Q2 en un entorno Windows/WSL2/Ubuntu 24.04 con RTX 6000 Pro (96 GB) y CUDA 13.0, usando el motor DS4. No se han probado otros hardware ni el entorno Apple.

## Requisitos de hardware

- VRAM/RAM estimada según fichero: IQ2_XXS 74,7 GiB; Q2 (mixta IQ2_XXS + Q2_K) 80,8 GiB; Q2_K 92,8 GiB; Q4_K 153 GiB. El fichero MTP añade 3,6 GiB.
- GPU recomendadas: RTX 6000 Pro (96 GB) es la única probada oficialmente. La model card menciona DGX Spark y MacBook/Mac Studio con 96 GB de memoria unificada como hardware soportado por DS4.
- Consumer GPU: el modelo completo no cabe en una GPU de consumo individual; requiere reparto multi-GPU o memoria unificada de al menos 96 GB. La cuantización Q2 está pensada para Mac de 128 GB y Q4 para máquinas con 256 GB o más.
- Opciones de despliegue: DS4 (antirez/ds4) y llama.cpp mediante el fork Fringe210/llama.cpp-deepseek-v4-flash-cuda, ambos con soporte multi-GPU. El fichero MTP requiere un loader específico.
- Latencia y throughput: más de 35 tokens/s con Q2 en RTX 6000 Pro según la model card; sin datos para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF | 284,3 B (MoE) | 131.072 (uso documentado) | GGUF | MIT | Sin censura, cuantizado a 2/4 bits |
| deepseek-ai/DeepSeek-V4-Flash (base) | 284,3 B (MoE) | no disponible | safetensors | no disponible | Modelo original con filtrado de seguridad |
| antirez/deepseek-v4-gguf | 284,3 B (MoE) | no disponible | GGUF | no disponible | Cuantizaciones originales de las que deriva la plantilla |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría con información verificable en la documentación proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado. No es apto para audiencias públicas, menores ni aplicaciones que exijan alta seguridad.
- La versión Q2 presenta una cierta tasa de rechazos según la model card; las demás cuantizaciones siguen en fase de pruebas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas.
- Solo se ha probado en RTX 6000 Pro con CUDA 13.0; el resto de hardware y el entorno Apple no están verificados.
- El fichero MTP no es autónomo y requiere un loader específico.
- Aunque la licencia es MIT, la model card recomienda uso exclusivamente de investigación y pruebas controladas, y declina responsabilidad sobre las consecuencias del uso.
- Idiomas soportados y capacidades multilingües no documentados.
- El tamaño del repositorio (354,9 GB) exige planificación de almacenamiento y ancho de banda de descarga considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Cuantizaciones originales de antirez: https://huggingface.co/antirez/deepseek-v4-gguf/tree/main
- Motor DS4: https://github.com/antirez/ds4
- Fork de llama.cpp con soporte CUDA: https://github.com/Fringe210/llama.cpp-deepseek-v4-flash-cuda
- Parche UDS de DS4: https://github.com/huihui-support/ds4/tree/uds
- Parche tensor-parallel de DS4: https://github.com/huihui-support/ds4/tree/tp
- Cuenta de soporte en X: https://x.com/support_huihui
