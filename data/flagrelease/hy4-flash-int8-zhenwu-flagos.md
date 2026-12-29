# FlagRelease/Hy4-flash-INT8-zhenwu-FlagOS

## Resumen
Hy4-flash-INT8-zhenwu-FlagOS es una distribucion del modelo multimodal Hy4 Flash de Tencent Hunyuan, adaptada por la comunidad Zhongzhi FlagOS y publicada por FlagRelease en formato INT8 (pesos de 8 bits) para el stack FlagOS. El modelo original esta disenado para cargas de trabajo de oficina como busqueda profunda, procesamiento de documentos, generacion de presentaciones y Computer Use, y acepta entradas de texto e imagen con salida de texto.

Cuenta con aproximadamente 220.000 millones de parametros totales, de los cuales unos 64.000 millones corresponden a parametros Engram, y activa alrededor de 12.000 millones por token. Su arquitectura combina atencion hibrida, Latent MoE y Engram, con una longitud de contexto maxima de 1 millon de tokens y una huella de KV Cache equivalente a una sexta parte de la de Hy4.

La relevancia de esta publicacion concreta es la adaptacion Day 0 a nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsingMicro e Iluvatar CoreX) mediante FlagOS 2.2, junto con una imagen contenedora FlagOS-Zhenwu que permite despliegue en minutos y una cuantizacion INT8 que reduce el espacio de almacenamiento del repositorio a 288,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida, Latent MoE y Engram |
| Parametros totales | 220.251.201.958 (aproximadamente 220.000 millones) |
| Parametros activos | Aproximadamente 12.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens (maximo nativo) |
| Tipos de cuantizacion | INT8 (pesos de 8 bits, formato compressed-tensors) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura hibrida que combina mecanismos de atencion hibrida con bloques Latent MoE y parametros Engram. Los parametros Engram (unos 64.000 millones de los 220.000 millones totales) son un componente diferencial de la familia Hy4; el modelo activa aproximadamente 12.000 millones de parametros por token, lo que permite inferencia eficiente pese al tamano total. La huella de KV Cache se reduce a una sexta parte respecto a Hy4 gracias a la atencion hibrida, aspecto critico para operar con ventanas de 1 millon de tokens.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF o DPO. La publicacion FlagOS anade, sobre el modelo base, adaptacion multiplataforma a traves del stack FlagOS 2.2: segun la model card, la build FlagOS sobre NVIDIA H100 alcanza hasta un 35,9 % mas de throughput de salida y hasta un 29,1 % menos de latencia hasta el primer token (TTFT) frente al stack nativo de NVIDIA. El modelo soporta entradas multimodales de texto e imagen con salida de texto.

## Capacidades
- Generacion de texto en chino e ingles.
- Comprension de imagenes (entrada multimodal imagen + texto) con salida textual.
- Razonamiento matematico y de conocimiento cientifico, evidenciado por los resultados en Math_500 y GPQA_Diamond.
- Procesamiento de documentos y extraccion de informacion de imagenes y texto.
- Generacion de presentaciones (PPT) y tareas de productividad de oficina.
- Busqueda profunda (deep search) y Computer Use para escenarios de oficina.
- Contexto extendido de hasta 1 millon de tokens para tareas de documento largo.
- Despliegue mediante servidor compatible con la API OpenAI (`/v1/chat/completions`) sobre vLLM.
- No se menciona soporte explicito de tool calling, function calling ni de modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso
- Procesamiento de documentos extensos: con una ventana de 1 millon de tokens, el modelo puede analizar contratos, informes o expedientes completos en una sola pasada sin fragmentacion, lo que reduce la perdida de contexto entre secciones.
- Generacion de presentaciones automaticas: el modelo puede convertir informes o notas en esquemas de diapositivas y contenido textual, dado que la model card lo orienta explicitamente a PPT generation.
- Computer Use y automatizacion de oficina: adecuado para agentes que interpretan capturas de pantalla o interfaces y ejecutan tareas repetitivas de escritorio, gracias a su entrada de imagen.
- Busqueda profunda (deep search): puede sintetizar informacion de multiples fuentes dentro de un flujo de investigacion, aprovechando el contexto largo y el razonamiento matematico/cientifico.
- Atencion al cliente multilingue (zh/en): gestion de conversaciones multi-turno con historial extenso, aprovechando el contexto de 1M tokens para mantener el hilo de casos complejos.
- Despliegue en infraestructura heterogenea: la adaptacion FlagOS a nueve fabricantes de chips permite ejecutar el modelo en parques de computo con NVIDIA, Ascend u otros aceleradores usando una imagen contenedora comun, util para entornos con recursos mixtos.
- Integracion en asistentes personales: la guia de AnythingLLM incluida en la model card facilita conectar el modelo a una interfaz de chat de escritorio para consultas generales con soporte de imagen.

## Benchmarks y rendimiento

| Metrica | Hy4-flash-Nvidia-Origin | Hy4-flash-Zhenwu-FlagOS |
|---|---:|---:|
| Mmbench_en | 92,2 | 93,2 |
| MmStar | 71,67 | 71,5 |
| Math_500 | no disponible | 95,2 |
| GPQA_Diamond | no disponible | 87,88 |

El baseline NVIDIA procede de FlagEval. Adicionalmente, la model card indica que en el benchmark interno WorkIndex de Tencent Hunyuan, Hy4 Flash obtiene 42,1 frente a 39,7 de Hy4 Preview, con menor coste por tarea. En la build FlagOS sobre NVIDIA H100 se reporta hasta un 35,9 % de mejora en throughput de salida y hasta un 29,1 % de reduccion en TTFT frente al stack nativo.

## Requisitos de hardware
- VRAM estimada: el repositorio en INT8 ocupa 288,6 GB, por lo que la inferencia requiere al menos esa capacidad agregada de memoria de acelerador; con contexto maximo de 1M tokens la KV Cache anade requisitos adicionales (no cuantificados en la informacion disponible).
- Configuracion de referencia de la model card: PPU-ZW810E de 96 GB x 8 con tensor-parallel de 8 (TP8).
- GPU recomendadas: NVIDIA H100 (se reportan mejoras de rendimiento sobre este acelerador con FlagOS); el modelo esta adaptado tambien a Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsingMicro, Iluvatar CoreX y T-Head.
- GPU de consumo: no cabe en GPUs de consumo individuales dado el tamano de 288,6 GB en INT8 y la necesidad de tensor-parallel multi-dispositivo.
- Opciones de despliegue: vLLM (servidor compatible con API OpenAI, configuracion de ejemplo con `--tensor-parallel-size 8`, `--dtype bfloat16`, `--max-model-len 65536`, `--max-num-seqs 64`), imagen Docker FlagOS-Zhenwu publicada en harbor.baai.ac.cn, y descarga via ModelScope. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: solo se reportan mejoras relativas sobre NVIDIA H100 con FlagOS (hasta +35,9 % de throughput y hasta -29,1 % de TTFT); no se publican valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4-flash-INT8-zhenwu-FlagOS | ~220B totales / ~12B activos | 1M tokens | Apache 2.0 | Version INT8 adaptada a FlagOS, multimodal texto+imagen |
| Hy4-flash-Nvidia-Origin | ~220B totales / ~12B activos | 1M tokens | Apache 2.0 (segun modelo base) | Build de referencia para stack NVIDIA nativo |
| Hy4 Preview | no disponible | no disponible | no disponible | Puntuacion WorkIndex 39,7 frente a 42,1 de Hy4 Flash |
| Hy4 (familia) | no disponible | no disponible | no disponible | KV Cache 6x mayor que Hy4 Flash |

No se dispone en la informacion proporcionada de datos de parametros, contexto o licencia de Hy4 Preview ni de la comparativa con modelos de otros fabricantes.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse en chino e ingles, puede mostrar sesgos culturales o linguisticos en esos idiomas.
- Riesgo de alucinacion: no se cuantifica en la model card; en tareas de busqueda profunda y generacion de documentos conviene verificar las salidas.
- Limitaciones de idioma: solo se declaran soporte de chino e ingles; no se garantiza calidad en otras lenguas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion y aviso de licencia; no se indican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el paquete es una version cuantizada INT8 (compressed-tensors) generada para FlagOS; puede existir degradacion de precision frente al modelo base en tareas sensibles, aunque los benchmarks publicados muestran resultados cercanos o superiores al baseline NVIDIA.
- Despliegue: la configuracion de ejemplo limita `--max-model-len` a 65536 pese al contexto nativo de 1M tokens; para aprovechar el millon de tokens sera necesario ajustar la configuracion y contar con memoria suficiente para KV Cache.
- Repositorio poco adoptado: 40 descargas y 0 likes en el momento de la consulta; es una referencia comunitaria (FlagRelease/Zhongzhi FlagOS), no la publicacion oficial de Tencent Hunyuan.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-zhenwu-FlagOS
- FlagEval (baseline de evaluacion NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3935
- AnythingLLM: https://anythingllm.com/
- Imagen Docker FlagOS-Zhenwu: harbor.baai.ac.cn/flagrelease-public/hy4-flash-pp001-gems0.0-tree0.6.2-cxnone-plugin0.0.0-vllm0.24.0-cp312-pt210-hggc130-x64-2.1.1-rbd225:202611182115
- Descarga via ModelScope: `modelscope download --model FlagRelease/Hy4-flash-INT8-zhenwu-FlagOS`
