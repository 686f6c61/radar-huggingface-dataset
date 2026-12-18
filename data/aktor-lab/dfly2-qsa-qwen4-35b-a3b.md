# aktor-lab/DFly2-QSA-Qwen4-35B-A3B

## Resumen

DFly2-QSA para Qwen4-35B-A3B es un *drafter* de decodificacion especulativa de tipo bloque-paralelo, entrenado desde cero por Aktor Lab sobre un unico NVIDIA B200, disenado para acelerar la inferencia de `Qwen/Qwen4-35B-A3B`. No es un modelo generativo autonomo: es un modelo auxiliar de 381,72 millones de parametros que propone bloques de 8 tokens (7 propuestas por bloque) que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado en el modelo grande.

Su innovacion principal es la arquitectura "zero-history-KV": en lugar de mantener una cache KV propia del drafter (que degrada la aceptacion en contextos largos), lee directamente las caches dispersas QSA de las cinco capas superiores del modelo objetivo congelado (capas 23, 27, 31, 35 y 39, top-2.048 indices). Esto reduce la caida de aceptacion de contexto corto a 128K en un factor de 8,2 y sostiene 3,6211 tokens aceptados por bloque a 128K, un 41,2 % mas que DFlash2 B8 en SGLang.

Es relevante ahora porque la decodificacion especulativa es la palanca practica para reducir latencia en despliegues MoE de contexto largo (128K), y este checkpoint demuestra que un drafter de menos de 400 M de parametros puede mantener aceptacion estable sin memoria KV adicional. Se distribuye en BF16 como pesos maestros, con variantes cuantizadas FP8, FITQ 6 bpw y EXL3 6 bpw en la misma coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa bloque-paralelo (B = 8, 7 propuestas) con lectura de caches QSA dispersas del modelo objetivo; "zero-history-KV" |
| Parametros totales | 381.719.553 (381,72 M) |
| Parametros activos | no disponible (no es MoE el drafter; el modelo objetivo Qwen4-35B-A3B si es MoE) |
| Longitud de contexto | Hasta 128K (evaluado en 1K-4K, 4K-8K, 32K, 64K y 128K) |
| Tipos de cuantizacion | BF16 (maestro), FP8 E4M3, FITQ 6.00 bpw, EXL3 6.00 bpw; MXFP8 y FP8 KV en evaluacion |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16: `drafter_best.safetensors`, 763.446.802 bytes); FITQ (`drafter.fitq`); EXL3 (`model.safetensors`) |

## Arquitectura y entrenamiento

El drafter es un modelo bloque-paralelo de 381,72 M de parametros que genera 7 propuestas por bloque (B = 8) para verificacion especulativa contra el modelo objetivo congelado Qwen4-35B-A3B. En vez de construir su propia cache KV historica, consume las caches QSA dispersas de las cinco capas superiores del objetivo (23, 27, 31, 35, 39) con top-2.048 indices, lo que supone 0 bytes de cache KV persistente del drafter. Esta dependencia directa de las representaciones del objetivo es lo que evita el colapso de aceptacion tipico de los drafters bloque-paralelo independientes en contextos largos.

El entrenamiento se realizo desde cero en una unica GPU NVIDIA B200, hasta el paso 23.500, y el checkpoint publicado corresponde a los pesos maestros en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles en el informe tecnico accesible desde el repositorio. Las variantes cuantizadas reportan metricas de fidelidad frente al maestro: FP8 E4M3 con 2,64 % de error relativo L2 en 43 matrices y 30 normas/cabezas bit-exactas en BF16; FITQ 6 bpw con 1,75 % de error relativo L2 (coseno 0,99985) y KL = 0,0 en TensorFold en vivo con -420 MiB de VRAM; EXL3 6 bpw con 2,21 % de error relativo L2 y KL de borrador de 0,00086 (683/692 top-1) en un piloto held-out.

## Capacidades

- Decodificacion especulativa bloque-paralelo: propone 7 tokens por bloque (B = 8) para verificacion paralela por el modelo objetivo Qwen4-35B-A3B.
- Aceptacion estable en contexto largo: 3,6211 tokens aceptados por bloque a 128K con MXFP8/FP8 KV, frente a 2,5645 de DFlash2 B8.
- Zero-history-KV: 0 bytes de cache KV persistente del drafter, lo que evita el coste de memoria asociado a drafters con historial.
- Lectura de caches QSA dispersas del objetivo en las capas 23, 27, 31, 35 y 39 (top-2.048 indices).
- Compatibilidad con cuantizacion en carga (por ejemplo NVFP4 en Basalt) y con formatos cuantizados preempaquetados (FP8, FITQ, EXL3).
- Soporte de idiomas heredado del objetivo: ingles y chino.
- No es un modelo de proposito general: no realiza generacion autonoma, tool calling, razonamiento ni vision por si mismo; esas capacidades residen en el modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Servido de Qwen4-35B-A3B con baja latencia en contexto largo: integrar el drafter en SGLang o un motor compatible con decodificacion especulativa para reducir el tiempo por token en prompts de 32K-128K, donde DFlash2 pierde mas de 1 token aceptado por bloque.
- Analisis de documentos extensos y RAG de ventana amplia: con 3,62 tokens aceptados por bloque a 128K, el modelo objetivo puede procesar contratos, informes o bases de codigo largas con menor coste de decodificacion.
- Despliegue en GPU Blackwell (B200): el checkpoint esta entrenado y evaluado en B200, por lo que encaja en infraestructura de inferencia de gama alta con FP8 o MXFP8.
- Reduccion de VRAM en servidores con presupuesto ajustado: usar la variante FITQ 6 bpw (286,68 MB, -62,5 % frente a BF16) o EXL3 6 bpw (286,90 MB) para liberar cientos de MiB de VRAM manteniendo aceptacion cercana al maestro.
- Investigacion en decodificacion especulativa: el repositorio incluye `TECHNICAL_REPORT.md`, `quant_config.json` y manifiesto `SHA256SUMS.txt`, utiles para reproducir evaluaciones de aceptacion por rango de contexto y comparar tecnicas de cuantizacion del drafter.
- Evaluacion comparativa de drafters: usar el benchmark `eval_200` reportado (global, corto, largo y tramos 1K-4K, 4K-8K, 32K, 64K, 128K) como referencia para medir otras arquitecturas de drafter sobre el mismo objetivo.
- Pipelines de generacion de codigo o texto en ingles y chino: al heredar los idiomas del objetivo, el drafter acelera cargas bilingues sin cambios en el modelo base.

## Benchmarks y rendimiento

Resultados de aceptacion en `eval_200` con 1x NVIDIA B200 (tokens aceptados por bloque; mayor es mejor):

| Drafter / Precision | Overall | Short | Long | 1K-4K | 4K-8K | 32K | 64K | 128K |
|---|---|---|---|---|---|---|---|---|
| DFly2-QSA (MXFP8 / FP8 KV) | 3,8367 | 3,9000 | 3,7740 | 4,1047 | 3,6910 | 3,8537 | 3,8382 | 3,6211 |
| DFly2-QSA (MXFP8 / BF16 KV) | 3,8400 | 3,9076 | 3,7731 | 4,1074 | 3,7037 | 3,8859 | 3,8511 | 3,5703 |
| DFly2-QSA (BF16 / FP8 KV) | 3,8065 | 3,8662 | 3,7473 | 4,0523 | 3,6763 | 3,8329 | 3,8364 | 3,5618 |
| DFly2-QSA (BF16 / BF16 KV) | 3,8284 | 3,8963 | 3,7613 | 4,1126 | 3,6755 | 3,8543 | 3,8241 | 3,5957 |
| DFlash2 B8 (SGLang en vivo, n=200) | 3,1618 | 3,6782 | 2,6453 | 3,7133 | 3,6431 | 2,6505 | 2,7161 | 2,5645 |

Caida de aceptacion de contexto corto a largo: -0,1260 tokens/bloque en DFly2-QSA frente a -1,0329 en DFlash2 B8 (mejora de 8,2x). Ventaja a 128K: +1,0566 tokens/bloque (+41,2 %). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo es un drafter y no un generador autonomo.

## Requisitos de hardware

- VRAM del drafter: 763,45 MB en BF16; 382,34 MB en FP8 E4M3 (-49,9 %); 286,68 MB en FITQ 6 bpw (-62,5 %); 286,90 MB en EXL3 6 bpw (-62,4 %).
- VRAM total: debe sumarse a la del modelo objetivo Qwen4-35B-A3B (no disponible en la informacion proporcionada); el drafter anade 0 bytes de cache KV historica.
- GPU recomendadas: NVIDIA B200 (entrenamiento y evaluacion reportados); no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el checkpoint esta orientado a servidores con Blackwell y no hay datos de ejecucion en GPU consumer.
- Opciones de despliegue: SGLang (referencia de las comparativas con DFlash2); cuantizacion en carga tipo NVFP4 en Basalt; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; el unico dato es la aceptacion de 3,6211 tokens por bloque a 128K y 3,8367 global con MXFP8/FP8 KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion a 128K (tokens/bloque) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFly2-QSA (este) | 381,72 M | 128K | 3,6211 (MXFP8/FP8 KV) | Apache 2.0 | HF: BF16, FP8, FITQ 6 bpw, EXL3 6 bpw |
| DFlash2 B8 | no disponible | 128K (evaluado) | 2,5645 | no disponible | SGLang en vivo |
| MTP-3 | no disponible | no disponible | no disponible (dato truncado en la model card) | no disponible | no disponible |

DFly2-QSA supera a DFlash2 B8 en todos los tramos de contexto reportados: +0,2218 en corto, +1,1292 en largo y +1,0566 a 128K. La comparativa con MTP-3 aparece truncada en la informacion disponible y no permite extraer cifras.

## Limitaciones y advertencias

- Dependencia del modelo objetivo: el drafter lee las caches QSA dispersas de Qwen4-35B-A3B en capas concretas (23, 27, 31, 35, 39); no funciona con otros modelos ni con versiones modificadas del objetivo.
- No es un modelo autonomo: no genera respuestas por si mismo, no soporta tool calling, agentes ni vision; cualquier evaluacion de calidad debe hacerse sobre el modelo objetivo.
- Idiomas limitados a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Datos de entrenamiento no disponibles: no se especifican tokens, composicion del dataset ni si hubo RLHF/DPO, lo que limita la reproducibilidad.
- Evaluacion restringida a un unico hardware (1x NVIDIA B200) y a un unico benchmark (`eval_200`); no hay mediciones en A100, H100 ni GPU consumer.
- Riesgo de alucinacion: no aplica de forma directa al drafter, pero la verificacion por el objetivo puede aceptar propuestas erroneas; la tasa de aceptacion no equivale a correccion factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso conjunto con Qwen4-35B-A3B queda sujeto tambien a la licencia del modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 2026-12-17) sin validacion comunitaria extensa.
- El informe tecnico y los datos de MTP-3 estan parcialmente truncados en la model card; conviene consultar `TECHNICAL_REPORT.md` antes de llevar el drafter a produccion.

## Enlaces

- Hugging Face (BF16 maestro): https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B
- Coleccion DFly2-QSA Qwen4-35B-A3B Drafters: https://huggingface.co/collections/aktor-lab/dfly2-qsa-qwen4-35b-a3b-drafters-6b23de91c3449e0c6c54e891
- Variante FP8 E4M3: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FP8
- Variante FITQ 6 bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw
- Variante EXL3 6 bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-EXL3-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B/blob/main/TECHNICAL_REPORT.md
- Manifiesto SHA-256: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B/blob/main/SHA256SUMS.txt
- Web de Aktor Lab: https://aktorlab.com
- X de Aktor Lab: https://x.com/AktorLab
- X de lasse_ai: https://x.com/lasse_ai
- X de niklaslenz_ai: https://x.com/niklaslenz_ai
