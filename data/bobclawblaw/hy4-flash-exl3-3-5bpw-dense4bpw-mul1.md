# BobClawblaw/Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1

## Resumen
Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1 es una cuantización EXL3 personalizada del modelo multimodal tencent/Hy4-flash, publicada por el usuario BobClawblaw. El modelo base es un Mixture of Experts (MoE) de 224B parámetros totales con 12B activos por token, que incorpora además un sidecar Engram de n-gramas de 64B, un drafter especulativo DFly2 de 5 capas integrado y una torre de visión SigLIP2 de 27 capas. El repositorio contiene 35.514.648.430 parámetros en pesos y ocupa 135,8 GB.

La ficha se centra en la cuantización, no en el modelo original: se ha aplicado un codebook `mul1` con una media de 3,62 bits por peso, manteniendo los expertos MoE enrutados a 3,5 bpw, las capas densas a 4,0 bpw y las proyecciones sensibles (atención, `lm_head`) a 5,0 bpw, con el objetivo declarado de optimizar la inferencia en Apple M5 Ultra con 256 GB de memoria unificada mediante el motor TensorFold y Metal 4 NAX.

Es relevante porque demuestra una estrategia de asignación de bits diferenciada para modelos MoE de gran tamaño: como solo se activan 12B de los 224B parámetros por token, la mayor parte de los bytes leídos en decodificación proviene de las capas densas, por lo que rebajarlas a 4,0 bpw produce aproximadamente un 9% más de velocidad de decodificación sin pérdida medible en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base tencent/Hy4-flash) con torre de visión SigLIP2, drafter especulativo DFly2 y sidecar Engram de n-gramas |
| Parametros totales | 35.514.648.430 en pesos del repo; el modelo base se describe como 224B totales (incluyendo sidecar Engram de 64B) |
| Parametros activos | 12B por token (dato del modelo base) |
| Longitud de contexto | 128K (configuración de ejecución verificada en la model card) |
| Tipos de cuantizacion | EXL3 `mul1` (media 3,62 bpw): expertos MoE 3,5 bpw, capas densas 4,0 bpw, proyecciones sensibles 5,0 bpw, embeddings y visión 6,0 bpw, sidecar Engram 8-bit; `kv_b_proj`, gates y normas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (11 shards; el shard 11 incluye los 927 tensores `vit.*`) |

## Arquitectura y entrenamiento
El modelo base es un MoE con 41 capas y 512 expertos por capa, de los cuales se activan 12B parámetros por token. Sobre esa base, la cuantización añade y preserva varios componentes: un drafter especulativo DFly2 de 5 capas para decodificación especulativa, una torre de visión SigLIP2 de 27 capas (927 tensores, 403,2 MiB en disco en el shard 11 y desquantizada a 895,7 MiB BF16 al cargar) y un sidecar Engram de n-gramas de 60,24 GiB en trellis `mul1` de 8 bits, que puede residir en GPU con `TF_HY4_ENGRAM=gpu`.

La asignación de bits se realizó con EXL3 y calibración de 384 x 4096. Los expertos MoE enrutados a 3,5 bpw provienen de turboderp/Hy4-flash-exl3 (`sc_3.50bpw`), mientras que las capas densas (atención `q_b`, `linear_gate`, `o_proj`, MLP compartido, latentes `down`/`up`, MLP de la capa 0) y el drafter DFly2 se recuantizaron a 4,0 bpw. Las proyecciones `q_a_proj`, `kv_a_proj_with_mqa`, `compressed_indexer.query_projection` y `lm_head` se mantuvieron a 5,0 bpw para preservar precisión en atención y logits, y `embed_tokens` a 6,0 bpw con trellis Hadamard de 256 dimensiones. No se dispone de información sobre los datos de entrenamiento, el número de tokens o si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto conversacional y razonamiento, con modo de pensamiento activable (etiquetas think) que en las pruebas del autor pasa de 9/10 a 10/10 en el gate de lógica.
- Comprensión de imágenes mediante la torre SigLIP2 con M-RoPE 3D: OCR, conteo de objetos, comparación de múltiples imágenes y lectura de gráficos (6/6 en la verificación de visión).
- Generación de código y salida estructurada, con velocidades de decodificación superiores en esos modos (123,8 tok/s en código y 123,6 tok/s en estructurado).
- Decodificación especulativa integrada mediante el drafter DFly2 de 5 capas, con 1,76x de aceleración y 40% de tasa de aceptación.
- Razonamiento matemático: 50/50 en GSM8K-50 según la model card.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso
- Asistente multimodal en local para Apple Silicon: el modelo cabe en un M5 Ultra de 256 GB (138,1 GiB wired con visión activada) y permite procesar imágenes y texto sin depender de la nube, con 103,6 tok/s en decodificación especulativa.
- Análisis de documentos con OCR y extracción estructurada: la torre SigLIP2 con 4.224 tokens de imagen y hasta 16 imágenes por petición permite leer capturas, tablas y gráficos y devolver JSON, con 123,6 tok/s en modo estructurado.
- Generación de código asistida en local: el modo código alcanza 123,8 tok/s con decodificación especulativa, adecuado para autocompletado e iteración rápida en entornos de desarrollo sin conexión.
- Razonamiento matemático y resolución de problemas: con 50/50 en GSM8K-50 y modo de pensamiento activable, sirve para tutores o validadores de ejercicios en local.
- Procesamiento de contextos largos: la ventana de 128K con caché de prompt de 4 GiB y prefill de ~1.900 tok/s permite resumir o consultar documentos extensos en una sola pasada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye recetas, trazas de lógica y un dossier de verificación que lo convierten en referencia para medir el impacto de distintas asignaciones de bits en modelos MoE.
- Inferencia privada en estación de trabajo: al ejecutarse íntegramente en memoria unificada local, es apto para datos sensibles que no pueden salir de la máquina.

## Benchmarks y rendimiento
Resultados publicados por el autor en Apple M5 Ultra (256 GB), motor TensorFold commit `5fd0d0213e`, contexto 128K, `TF_HY4_ENGRAM=gpu` y visión activada:

| Prueba | Resultado |
|---|---|
| Decodificación sin drafter | 58,7 tok/s (17,1 ms por token) |
| Decodificación especulativa DFly2 | 103,6 tok/s (1,76x, 2,48 tok/ronda, 40% aceptación) |
| Por modo (prosa / código / estructurado / lista) | 82,6 / 123,8 / 123,6 / 84,4 tok/s |
| Paridad especulativa greedy | 4/4 exactos (SHA idénticos) |
| Visión SigLIP2 | 6/6 (100,0%), 75,8 tok/s, 5,0 s totales |
| Prefill en frío (1.024 tokens) | 4,7K: 1.912,7 tok/s; 18,6K: 1.976,6 tok/s; 37,1K: 1.916,4 tok/s |
| Gate de lógica (10 preguntas) | 9/10 pensamiento off; 10/10 pensamiento on |
| GSM8K-50 | 50/50 (100,0%), 98,9 tok/s |
| MMLU-57 | 48/57 (84,2%) |

Comparación interna de cuantizaciones del mismo autor en M5 Ultra:

| Variante | Memoria wired | Drafted / plain tok/s | MMLU-57 | Lógica off / on |
|---|---:|---:|---:|---:|
| 2.5bpw-dense4bpw (solo texto) | 119,9 GiB | 108,9 / 60,4 | 47/57 | 9/10 / 10/10 |
| 3.5bpw-dense4bpw (este repo, con visión) | 138,1 GiB | 103,6 / 58,7 | 48/57 | 9/10 / 10/10 |
| 4.0bpw-dense4bpw (solo texto) | 145,8 GiB | 101,3 / 58,7 | 48/57 | 8/10 / 10/10 |

No se han publicado comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 138,1 GiB wired en la configuración verificada con visión y sidecar Engram en GPU; 119,9 GiB en la variante 2.5bpw sin visión; 145,8 GiB en la variante 4.0bpw.
- Hardware de referencia: Apple M5 Ultra con 256 GB de memoria unificada mediante TensorFold y Metal 4 NAX.
- GPU dedicadas: no disponible; el autor no publica pruebas en A100, H100 ni RTX 4090, y el tamaño del checkpoint (135,8 GB) más el sidecar Engram (60,24 GiB) excede la VRAM de cualquier GPU de consumo.
- Cabe en GPU de consumo: no, ni siquiera en tarjetas de 48 GB; requiere al menos ~140 GB de memoria utilizable.
- Opciones de despliegue: TensorFold (rama `feat/hy4-exl3-metal`, commit `5fd0d0213e`), con scripts de servicio en el repositorio `hy4-flash-exl3-m5-ultra`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,7 tok/s sin drafter y 103,6 tok/s con decodificación especulativa; prefill de ~1.900 tok/s en bloques de 1.024 tokens; 17,1 ms por token en decodificación width-1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1 | 35,5B en pesos (base 224B/12B activos) | 128K | 103,6 tok/s drafted, MMLU 48/57, GSM8K 50/50 | tencent-hy-license | Hugging Face, 87 descargas |
| turboderp/Hy4-flash-exl3 (`sc_3.50bpw`) | Base 224B/12B activos | no disponible | no disponible | tencent-hy-license | Hugging Face |
| Variante 2.5bpw-dense4bpw del mismo autor | Base 224B/12B activos | 128K | 108,9 tok/s drafted, MMLU 47/57 | tencent-hy-license | No publicada como repo independiente en la información disponible |
| tencent/Hy4-flash (base) | 224B totales / 12B activos | no disponible | no disponible | tencent-hy-license | Hugging Face |

## Limitaciones y advertencias
- Licencia `tencent-hy-license` (etiquetada como `other`): es necesario revisar los términos antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- La cuantización EXL3 a 3,5-6,0 bpw introduce pérdida de precisión frente al modelo base; aunque el autor reporta paridad en sus pruebas, no hay evaluación independiente.
- El rendimiento medido corresponde exclusivamente a Apple M5 Ultra con TensorFold; no hay datos de latencia ni throughput en GPU NVIDIA u otros motores.
- El sidecar Engram ocupa 60,24 GiB adicionales y debe residir en GPU (`TF_HY4_ENGRAM=gpu`) para el rendimiento declarado; sin él, el comportamiento puede degradarse.
- El repositorio tiene 87 descargas y 0 likes, sin verificación por parte de terceros; los resultados provienen del dossier del propio autor.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones de seguridad, sesgo ni tasas de alucinación.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- El modelo base es de 224B parámetros totales, por lo que el despliegue requiere hardware de gama muy alta (más de 140 GB de memoria); no es viable en estaciones de trabajo convencionales.
- El modo de pensamiento (etiquetas think) debe gestionarse en el parseo de la salida; el autor reporta 0 fugas en sus pruebas, pero no hay garantía en otros entornos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/BobClawblaw/Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización de referencia de los expertos MoE: https://huggingface.co/turboderp/Hy4-flash-exl3
- Motor TensorFold (rama `feat/hy4-exl3-metal`): https://github.com/BobClawblaw/TensorFold/tree/feat/hy4-exl3-metal
- Espejo de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Recetas y scripts de servicio: https://github.com/BobClawblaw/hy4-flash-exl3-m5-ultra
- Espejo de recetas: https://recipes.c21r.com/recipe/hy4-flash-exl3-m5-ultra/
- Dossier de verificación: https://recipes.c21r.com/target/hy4-flash-exl3-3p5bpw-dense4bpw-m5/20261217-011022-logic/
- Trazas de lógica (10 preguntas): https://recipes.c21r.com/logic/hy4-flash-exl3-3p5bpw-dense4bpw-m5/
- Portal de recetas: https://recipes.c21r.com/
