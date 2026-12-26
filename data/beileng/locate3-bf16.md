# beileng/locate3-bf16

## Resumen

locate3-bf16 es un modelo de clasificación de tokens desarrollado por el usuario beileng, afinado a partir del codificador bidireccional jhu-clsp/mmBERT-base. Su tarea no es generar texto, sino segmentar y etiquetar por líneas la estructura de respuestas generadas por modelos de lenguaje en contextos de escritura de novelas y roleplay (por ejemplo, SillyTavern): separa el cuerpo narrativo real (`PROSE`) de bloques de estado, scripts de actualización de variables, tarjetas de código y contenido misceláneo.

El problema que resuelve es el de aislar el texto narrativo antes de pasarlo a un pipeline de reescritura, preservando intactos los bloques funcionales intercalados (tarjetas `<details>`, scripts, barras de estado) y rechazando correctamente respuestas que no contienen narrativa. Con unos 182 millones de parámetros y contexto nativo de 8.192 tokens, el modelo sustituye a una generación autoregresiva por una clasificación por línea con CRF, logrando una tasa de rechazo del 98,51 % sobre respuestas sin prosa y un F1 de 0,9913 en la clase `PROSE` en el conjunto de prueba.

Es relevante ahora porque demuestra que un modelo encoder pequeño puede superar en precisión y fiabilidad a un modelo generativo de mayor tamaño para esta tarea, con latencia de 15,5 ms por documento en RTX 4090 y ejecución viable en CPU pura sin VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional) + cabeza de clasificación por línea + CRF lineal |
| Parámetros totales | 182.008.745 (≈182,0 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; segmentación por ventana deslizante para entradas mayores |
| Tipos de cuantización | BF16 en el encoder; cabeza de pooling y matriz CRF en FP32; no se enumeran otras cuantizaciones |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (base jhu-clsp/mmBERT-base con licencia MIT) |
| Formato de pesos | safetensors (un único `model.safetensors`, ≈367,9 MB) |

## Arquitectura y entrenamiento

El modelo parte de `ModernBertModel` con dimensión oculta 768 y 22 capas de Transformer, de las cuales 1 de cada 3 usa atención global y las 15 restantes atención local deslizante con ventana 128. El vocabulario se redujo de forma no destructiva de ≈256k a 90.825 tokens mediante poda del árbol de derivación BPE, lo que deja la capa de embeddings en torno a 69,8 M de parámetros y las capas del codificador en ≈110,3 M. Sobre la representación del codificador se añade una cabeza por línea que concatena token inicial, token final y suma ponderada por atención (2304 → 768), seguida de una capa lineal de 5 clases y decodificación Viterbi mediante CRF lineal (≈1,9 M de parámetros).

El entrenamiento combina ajuste fino completo sobre `jhu-clsp/mmBERT-base` con una fase posterior de GRPO. El conjunto de datos consta de 19.914 ejemplos etiquetados en dos pasadas independientes por `Qwen4-35B-A3B` en modo de razonamiento, con arbitraje de discrepancias y división aislada por usuario (18.538 de entrenamiento, 1.000 de validación con 57.781 líneas no vacías y 376 de prueba ciega con 20.975 líneas no vacías). Las cinco clases son `OTHER` (0), `PROSE` (1), `STATUS` (2), `VAR_UPDATE` (3) y `CODE_CARD` (4), asignadas por línea no vacía, con las líneas vacías heredando la clase de la línea anterior contigua.

## Capacidades

- Segmentación de respuestas de modelos de lenguaje en cinco categorías estructurales por línea, con devolución de intervalos exactos de caracteres.
- Clasificación de texto narrativo (`PROSE`) frente a bloques funcionales como barras de estado (`STATUS`), actualizaciones de variables (`VAR_UPDATE`) y tarjetas/código (`CODE_CARD`).
- Detección de respuestas sin narrativa (resúmenes de fase, fichas de personaje, respuestas de rechazo) con un 98,51 % de rechazo correcto en el conjunto de prueba.
- Manejo de narraciones interrumpidas por tarjetas o bloques de código, devolviendo múltiples intervalos independientes de `PROSE`.
- Procesamiento en modo *encoder-only* sin generación autoregresiva, apto para pipelines deterministas.
- Ejecución en BF16 en GPU o CPU; sin soporte documentado de `tool calling`, agentes ni multimodalidad.
- Soporte para textos largos más allá de 8.192 tokens mediante segmentación y CRF global.

## Casos de uso

- Reescritura selectiva de novelas en SillyTavern: clasificar cada respuesta para enviar solo los intervalos `PROSE` al modelo de reescritura y conservar intactas las barras de estado y scripts.
- Procesos de edición literaria automatizados: filtrar el texto narrativo puro antes de aplicar correcciones de estilo o coherencia, evitando tocar el código de actualización de variables.
- Filtrado de respuestas no narrativas en producción: identificar y descartar resúmenes de fase o fichas de personaje antes de que lleguen al usuario final.
- Integración en pipelines de plugins front-end: al detectar `VAR_UPDATE` con intervalos exactos, se pueden ejecutar los scripts sin riesgo de parsing erróneo.
- Puente entre generación y maquetación: separar tarjetas y bloques de código para renderizarlos con plantillas propias sin contaminar el texto narrativo.
- Investigación en evaluación de modelos de rol: cuantificar automáticamente qué proporción de una respuesta corresponde a narrativa real frente a metadatos.
- Despliegue en dispositivos modestos: inferencia en CPU pura con 0 MB de VRAM y ≈409 ms por documento, viable en máquinas sin GPU para procesar lotes de pruebas.

## Benchmarks y rendimiento

Conjunto `test` (376 documentos, 20.975 líneas no vacías):

| Modelo | Con/sin prosa | Rechazo sin prosa | F1 `PROSE` (P/R) | Intervalos completos | Multisegmento completos | Macro-F1 5 clases | 5 clases por doc | Tiempo/doc (4090) |
|---|---|---|---|---|---|---|---|---|
| `locate2` (Qwen3.5-0.8B generativo) | 70,48 % | 17,91 % | 0,8330 (0,729/0,971) | 59,50 % | 0,00 % | no disponible | no disponible | 271,9 ms (batch 8) |
| `locate3-gte` (gte-multilingual-mlm-base) | 99,73 % | 100,00 % | 0,9928 (0,994/0,991) | 78,10 % | 48,78 % | 0,8521 | 60,37 % | 10,4 ms |
| `locate3-mmbert` (ajuste fino completo) | 98,67 % | 97,01 % | 0,9889 (0,988/0,990) | 78,93 % | 53,66 % | 0,8742 | 65,43 % | 15,5 ms |
| `locate3-bf16` (este modelo, +GRPO) | 99,20 % | 98,51 % | 0,9913 (0,994/0,989) | 77,69 % | 53,66 % | 0,8704 | 65,43 % | 15,5 ms |

Conjunto `val` (1.000 documentos, 57.781 líneas no vacías):

| Modelo | Con/sin prosa | Rechazo sin prosa | F1 `PROSE` (P/R) | Intervalos completos | Multisegmento completos | Macro-F1 5 clases | 5 clases por doc | Tiempo/doc (4090) |
|---|---|---|---|---|---|---|---|---|
| `locate3-gte` | 98,40 % | 98,75 % | 0,9904 (0,994/0,987) | 89,48 % | 78,95 % | 0,9350 | 71,10 % | 10,2 ms |
| `locate3-mmbert` | 98,70 % | 98,50 % | 0,9924 (0,994/0,991) | 90,82 % | 76,32 % | 0,9478 | 75,20 % | 15,5 ms |
| `locate3-bf16` | 98,70 % | 99,25 % | 0,9922 (0,998/0,986) | 90,48 % | 75,44 % | 0,9467 | 76,10 % | 15,5 ms |

F1 por clase en `val` para `locate3-bf16`: `PROSE` 0,9922 (precisión 0,9981), `VAR_UPDATE` 0,9735, `OTHER` 0,9587, `STATUS` 0,9489, `CODE_CARD` 0,8600.

## Requisitos de hardware

- VRAM estimada: 0,7 a 1,9 GB en GPU con BF16 (depende de la longitud de la entrada y del tamaño de lote).
- GPU recomendadas: NVIDIA RTX 4090 (referencia del autor, 15,5 ms por documento). Cualquier GPU con soporte BF16 y 2 GB o más de memoria es adecuada; no se requieren A100 ni H100.
- Cabe en GPUs de consumo: sí, en cualquier GPU moderna con BF16 (Ampere en adelante, incluidas RTX 20xx+ con soporte parcial y RTX 30xx/40xx). El peso en disco es de aproximadamente 367,9 MB.
- Despliegue: PyTorch + safetensors, ejecución vía el `infer.py` del autor. El peso es un encoder moderno de 22 capas cuyo bloqueo principal de diseño es una dependencia de PyTorch y del módulo `ModernBertModel`; en CPU pura se obtuvo 0 MB de VRAM y mediana de 409 ms por documento (media de 545 ms) usando 6 hilos Zen4/Zen5 con `AVX512_BF16`.
- Latencia y rendimiento: 10,4–15,5 ms por documento en RTX 4090 según el modelo comparativo; `locate2` con 0,8B generativos necesitaba 271,9 ms por documento en lote de 8.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rechazo sin prosa (test) | F1 `PROSE` (test) | Licencia |
|---|---|---|---|---|---|---|
| `locate3-bf16` (este) | mmBERT-base | ≈182 M | 8.192 | 98,51 % | 0,9913 | Apache-2.0 |
| `locate3-gte` | gte-multilingual-mlm-base | no disponible | no disponible | 100,00 % | 0,9928 | no disponible |
| `locate3-mmbert` (sin GRPO) | mmBERT-base | ≈182 M | 8.192 | 97,01 % | 0,9889 | Apache-2.0 |
| `locate2` | Qwen3.5-0.8B | ≈800 M | no disponible | 17,91 % | 0,8330 | no disponible |

## Limitaciones y advertencias

- El modelo está afinado únicamente para chino (`zh`); no se documenta rendimiento en otros idiomas.
- La clase `CODE_CARD` tiene el F1 más bajo (0,8600 en `val`), por lo que la identificación de tarjetas y bloques de código es notablemente más frágil que la de `PROSE` (0,9922).
- Los intervalos multisegmento solo se aciertan por completo en el 53,66 % de los documentos de `test` y el 75,44 % de `val`: cuando el texto tiene varias interrupciones de prosa, la recuperación conjunta de todos los intervalos no es fiable.
- El autor declara el modelo como uso de investigación y pide no usarlo para generación ilegal o contraria a normas; la licencia Apache-2.0 permite uso comercial, pero el uso final queda sujeto a los términos de `jhu-clsp/mmBERT-base` (MIT).
- El etiquetado del conjunto de entrenamiento se generó con un modelo (`Qwen4-35B-A3B` en modo de razonamiento) con doble pasada y arbitraje, por lo que los errores sistemáticos de anotación se heredan como sesgos.
- El rechazo de respuestas sin prosa es alto pero no perfecto (98,51 % en `test` frente al 100 % de `locate3-gte`).
- No se documenta soporte nativo de cuantización GGUF ni INT8; el despliegue se limita a PyTorch con safetensors en BF16/FP32.
- Para entradas mayores de 8.192 tokens, la segmentación por ventana deslizante introduce errores adicionales no cuantificados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/locate3-bf16
- Informe técnico: https://huggingface.co/beileng/locate3-bf16/blob/main/TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Ficha del autor: https://huggingface.co/beileng
