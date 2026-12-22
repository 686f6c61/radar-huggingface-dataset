# abacusai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, publicada por Abacus.AI para su uso con llama.cpp, Ollama y LM Studio. El modelo original lo desarrolla el equipo Qwen y es un mixture-of-experts (MoE) de 35.000 millones de parámetros totales de los que solo 3.000 millones están activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B pese a la capacidad de uno de 35B.

La particularidad más destacable es que añade una tabla de embeddings n-gram de 20.000 millones de parámetros (aproximadamente dos quintos del tamaño de cada fichero), que llama.cpp mantiene en disco y lee solo las filas necesarias por token; por eso el Q4_K_M de 36,0 GB se ejecuta en 21,8 GiB de VRAM con contexto de 32K. Además, el modelo es multimodal (lee imágenes) y tiene una ventana de contexto nativa de 1 millón de tokens.

Abacus.AI publica siete tamaños de cuantización desde IQ3_M hasta Q8_0, junto con el proyector de visión y la cabeza de multi-token prediction (MTP) como dos ficheros draft pequeños que aceleran la decodificación hasta 1,6 veces en llama.cpp. El repositorio acumula 33.290 descargas y está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tabla de embeddings n-gram y cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 35B (modelo base); 55.518.065.792 parametros en los pesos completos segun metadatos del Hub |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q8_0 y otros hasta siete tamanos (IQ3_M a Q8_0); incluye imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros que representa cerca de dos quintos del tamaño de cada fichero GGUF; llama.cpp la deja en disco y lee únicamente las filas que necesita cada token, de modo que la memoria GPU requerida es muy inferior al tamaño del fichero. El modelo es multimodal (pipeline image-text-to-text) y soporta una ventana de contexto nativa de 1 millón de tokens.

Las cuantizaciones se construyeron con llama.cpp b12969 (commit 74e7f44, la release que añadió soporte para Qwen4) a partir de los pesos BF16 de Qwen, usando una importance matrix generada con el texto de calibración `calibration_datav3` de bartowski (`imatrix.gguf`, incluido en el repo). El repositorio incluye además el proyector de visión y la cabeza de multi-token prediction (MTP) como dos ficheros draft pequeños que permiten decodificación especulativa con hasta 1,6 veces más velocidad en llama.cpp. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) y sin thinking.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión incluido.
- Soporte de tool calling / function calling (verificado en las pruebas del autor con una petición de tool call).
- Decodificación especulativa mediante la cabeza MTP incluida, con hasta 1,6x de aceleración en llama.cpp.
- Contexto nativo de 1M tokens para conversaciones y documentos largos.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información proporcionada).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp, Ollama y LM Studio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente sin truncar.
- Análisis de documentos largos: con 1M tokens de contexto nativo, se pueden procesar informes, contratos o bases de código extensas en una sola pasada.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código.
- Asistentes multimodales: al leer imágenes, sirve para tareas de extracción de información de capturas, diagramas o documentos escaneados.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (16,5 GiB de VRAM) y Q4_K_M (21,8 GiB a 32K de contexto) permiten ejecutar el modelo en GPUs de 20-24 GB con llama.cpp, Ollama o LM Studio.
- Agentes con razonamiento multi-paso: la combinación de tool calling, modo thinking y contexto largo lo hace adecuado para agentes que encadenan varias llamadas a herramientas.
- Inferencia acelerada en servidor: la cabeza MTP permite decodificación especulativa con hasta 1,6x de velocidad en llama.cpp, útil para reducir latencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye métricas de calidad de cuantización (KLD frente a BF16) para cada fichero:

| Cuantizacion | Tamano fichero | VRAM GPU | Mean KLD | 99% KLD | Same top token |
|---|---|---|---|---|---|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1616 | 1,582 | 83,9% |
| Q3_K_M | 29,0 GB | 17,7 GiB | 0,1572 | 1,524 | 84,7% |
| IQ4_XS | 31,0 GB | no disponible | no disponible | no disponible | no disponible |
| Q4_K_M | 36,0 GB | 21,8 GiB (a 32K) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 16,5 GiB con IQ3_M, 17,7 GiB con Q3_K_M y 21,8 GiB con Q4_K_M a 32K de contexto. La tabla de n-gram se queda en disco, por lo que la VRAM necesaria es muy inferior al tamaño del fichero.
- GPU recomendadas: GPUs de 20 GB o más para IQ3_M y Q3_K_M; GPUs de 24 GB (RTX 4090, RTX 3090) para Q4_K_M a 32K de contexto; A100/H100 para contextos mayores o Q8_0.
- Cabe en consumer GPU: sí, en GPUs de 20-24 GB con las cuantizaciones IQ3_M, Q3_K_M y Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server, build b12969 o superior), Ollama y LM Studio. El repo es compatible con endpoints.
- Latencia y throughput: no disponible de forma absoluta; el autor indica que la cabeza MTP acelera la decodificación hasta 1,6 veces en llama.cpp.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia, el propio autor compara las cuantizaciones entre sí: IQ3_M y Q3_K_M tienen un drift (KLD) equivalente dentro del error de medida, por lo que se recomienda IQ3_M por ser 1,3 GB más pequeño.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; como cualquier modelo generativo, debe validarse en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución.
- Caveats para producción: las cuantizaciones de 3 bits (IQ3_M, Q3_K_M) presentan un drift medible frente a BF16 (Mean KLD ~0,16, 99% KLD ~1,5, ~84% de mismo token top); para tareas sensibles a la precisión conviene usar Q4_K_M o superior. El repo ocupa 279,6 GB por incluir los siete tamaños, el proyector de visión, la cabeza MTP y la imatrix.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
