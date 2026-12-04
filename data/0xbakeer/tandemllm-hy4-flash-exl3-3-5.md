# 0xBakeer/TandemLLM-Hy4-flash-EXL3-3.5

## Resumen

TandemLLM-Hy4-flash-EXL3-3.5 es una cuantización en formato EXL3 (librería exllamav3) del modelo Hy4-flash de Tencent, publicada por el usuario 0xBakeer bajo el paraguas del proyecto TandemLLM. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 42 capas, con 512 expertos enrutados por capa (16 activos por token) más un experto compartido, y una innovación denominada Engram: cuatro capas incorporan filas adicionales provenientes de tablas de búsqueda hash sobre los dos y tres últimos tokens. Según la model card, el modelo base declara 220B parámetros totales, de los cuales 63,5B residen en las tablas Engram, con 11,3B activos por token de texto. El pack cuantizado contiene 35.651.457.334 parámetros almacenados y ocupa 112,4 GB, con una media de 3,56 bits por peso sobre las capas cuantizadas.

La relevancia de esta ficha reside en que es un artefacto de cuantización agresiva pensado para servir un modelo de gran tamaño en hardware de gama relativamente modesta: un único NVIDIA DGX Spark (GB10). El autor reporta velocidades de prefill de 1.351 tok/s a 8k y decodificación especulativa de 48,8 tok/s en un solo chat, con hasta 144 tok/s agregados en 8 chats concurrentes. El pack incluye además un drafter DFly2 de 5 capas empaquetado junto al modelo, y requiere un parche sobre exllamav3 1.6.7 (incluido en el repositorio) o bien el motor TandemEngine del propio proyecto, ya que exllamav3 estándar no carga esta arquitectura.

La revisión de diciembre de 2026 recuantizó las 42 capas con un conjunto de calibración equilibrado en cuatro dominios (360 filas, 563.786 tokens: 22,2 % prosa, 25,0 % razonamiento, 26,4 % código, 20,8 % tool calling nativo, 5,6 % aleatorio), corrigiendo la degradación en código y tool calling que presentaba la versión inicial de noviembre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas (1 capa MLP densa + 41 capas MoE), 512 expertos enrutados por capa con 16 activos por token, 1 experto compartido, y 4 capas con tablas Engram (lookup hash sobre los 2 y 3 ultimos tokens) |
| Parametros totales | 220B declarados por Tencent para el modelo base; 35.651.457.334 parametros almacenados en este pack cuantizado |
| Parametros activos | 11,3B por token de texto (modelo base) |
| Longitud de contexto | 1.048.576 tokens en el modelo base; TandemEngine sirve hasta 262.144 tokens |
| Tipos de cuantizacion | EXL3 a 3,56 bits por peso de media: expertos enrutados e indexer a 3,5 bits; atencion, expertos compartidos, proyecciones latentes y densas, output head y vision tower a 5 bits; drafter DFly2 con atencion a 5 bits y MLPs a 3 bits; tablas Engram a 5 bits por valor; embeddings, normas y proyecciones Engram en BF16; router en fp16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, marcada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato EXL3, compatible con exllamav3 (con parche) y TandemEngine |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent es un transformer de 42 capas que combina una capa MLP densa con 41 capas de mezcla de expertos. Cada capa MoE contiene 512 expertos enrutados, de los cuales se activan 16 por token, más un experto compartido siempre activo. La innovación estructural más destacable es Engram: cuatro capas añaden filas provenientes de tablas de búsqueda hash calculadas sobre los dos y tres últimos tokens, con aproximadamente 165 millones de filas de 96 valores cada una, lo que constituye la mayor parte de los 220B parámetros declarados (63,5B). El modelo incluye un tower de visión, lo que indica capacidades multimodales, y un drafter DFly2 de 5 capas integrado para decodificación especulativa. La ventana de contexto nativa es de 1.048.576 tokens.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí está documentado es el proceso de cuantización. La conversión se realizó desde el checkpoint BF16 de Tencent (revisión `d88c9dfd`) con exllamav3 1.6.7 y un parche que añade soporte para esta arquitectura y para los ficheros de tablas Engram. La revisión de diciembre de 2026 recuantizó las 42 capas con calibración equilibrada en cuatro dominios y los parámetros `-mae 0.25 -mar 600000`, garantizando que cada experto mantenga una base de rango completo con Hessiana compartida mientras se especializa en sus tokens enrutados.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 262.144 tokens servidos por TandemEngine, 1.048.576 nativos).
- Razonamiento y modo "thinking" (el conjunto de calibración incluye un 25 % de filas de razonamiento, lo que sugiere soporte nativo de cadenas de pensamiento).
- Generación de código: el 26,4 % del conjunto de calibración es código, y la revisión de diciembre mejoró la perplejidad en este dominio un 2,98 %.
- Tool calling y function calling nativo: el 20,8 % de la calibración son filas de tool calling del propio Hy4-flash; el pack alcanza 92/100 en `tool-eval-bench 2.8.0`.
- Capacidades de visión: el pack incluye un vision tower cuantizado a 5 bits.
- Decodificación especulativa mediante el drafter DFly2 de 5 capas incluido en el modelo.
- Soporte de agentes y planificación multi-paso: la categoría "Autonomous Planning" de `tool-eval-bench` pasa del 67 % al 100 % en esta revisión.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a los 262.144 tokens servidos por TandemEngine, lo que permite mantener historiales extensos de cliente sin truncar.
- Generación de código en producción: con un 26,4 % de calibración en código y perplejidad de 9,494 en el dominio, es adecuado para autocompletado, revisión y generación de parches dentro de pipelines de CI/CD, siempre que se despliegue con TandemEngine o exllamav3 parcheado.
- Agentes con tool calling: los 92/100 en `tool-eval-bench 2.8.0` con 11 de 15 categorías al 100 % lo hacen apto para orquestación de herramientas en asistentes autónomos.
- Procesamiento de documentos largos: la ventana de 256k tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con prefill de 1.233 tok/s a 256k en un DGX Spark.
- Razonamiento con cadena de pensamiento: el modo thinking calibrado con un 25 % de filas específicas sirve para tareas de análisis, matemáticas y planificación que requieran pasos intermedios explícitos.
- Inferencia en hardware de borde o de gama única: al ocupar 112,4 GB y caber en un único DGX Spark (GB10), permite desplegar un modelo de 220B declarados en una sola máquina sin clúster multi-GPU.
- Servicio multi-usuario: con 122,5 a 144,0 tok/s agregados en 8 chats concurrentes y 1.117 a 1.150 tok/s de prefill agregado a 256k, es viable para equipos pequeños o entornos de investigación compartidos.
- Análisis multimodal de imágenes: el vision tower cuantizado a 5 bits permite tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes.

## Benchmarks y rendimiento

Perplejidad en held-out (5 conjuntos disjuntos de 16 filas de 2.048 tokens, 32.752 posiciones puntuadas por dominio; menor es mejor):

| Dominio | 3.56 anterior (`-mae 0.01`) | 3.56 actualizado (`-mae 0.25`) | Cambio |
|---|---|---|---|
| Prosa (`conv2048`, referencia BF16 7,42) | 7,452 | 7,399 | -0,71 % |
| Chat (`chat2048`, referencia BF16 8,12) | 8,317 | 8,267 | -0,60 % |
| Código | 9,786 | 9,494 | -2,98 % |
| Razonamiento | 2,327 | 2,326 | -0,03 % |
| Tool calling | 317,078 | 312,064 | -1,58 % |

`tool-eval-bench 2.8.0` (69 escenarios, greedy, `seed=42`): 92/100 (127/138, 62 superados) tanto en ruta directa como en ruta conductor, frente a 90/100 (121/134, 58 superados) del pack anterior. 11 de 15 categorías al 100 %; "Toolset Scale" pasa de 88 % a 100 % y "Autonomous Planning" de 67 % a 100 %.

Rendimiento en un NVIDIA DGX Spark (GB10) con TandemEngine v0.18.2, `--max-len 262.144`, salidas 100 % idénticas y diff de 0 bits frente a v0.18.1:

| Métrica | Valor |
|---|---|
| Prefill 8k frío | 1.351 tok/s (+50 % vs v0.18.1) |
| Prefill 8k caliente | 1.350 tok/s (+43 %) |
| Prefill 32k | 1.354 tok/s (~+42 %) |
| Prefill 128k | 1.300 tok/s (~5,9x; de ~10 min a 1,7 min) |
| Prefill 256k | 1.233 tok/s (~6,0x; de ~21 min a 3,5 min) |
| Prefill agregado, 2-8 chats a 256k | 1.117-1.150 tok/s (~2,0-2,1x) |
| Decode 1 chat a 4k (especulativo) | 48,8 tok/s (+28 %; 3,37 tokens aceptados por ronda) |
| Verificación directa 6 tokens | 61,9 ms (antes 80,8 ms, +31 %) |
| Verificación directa 8 tokens | 66,1 ms (antes 92,8 ms, +40 %) |
| Decode 2 chats a 8k | 65,2 tok/s |
| Decode 4 chats a 8k | 97,8 tok/s |
| Decode 8 chats (1k a 256k) | 122,5-144,0 tok/s (123,8 tok/s a 256k, ~1,9x vs v0.18.1; 92,6 % del ancho de banda sostenido de memoria del GB10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 112,4 GB de pesos para este pack (3,56 bits); el pack 3.0 alternativo ocupa 103,1 GB de descarga y 8,65 GiB menos en memoria.
- GPU recomendadas: el autor valida el despliegue en un único NVIDIA DGX Spark (GB10). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB) por el tamaño de los pesos; requiere hardware con al menos ~113 GB de memoria unificada o agregada.
- Opciones de despliegue: TandemEngine (motor propio del proyecto, versión v0.18.2 validada) o exllamav3 1.6.7 con el parche incluido en `convert/` (el parche añade conversión y scoring, pero no generador). exllamav3 estándar no carga estos packs.
- Latencia y throughput: prefill de 1.233-1.354 tok/s según longitud de contexto y decode de 48,8 tok/s en un chat hasta 144,0 tok/s en 8 chats concurrentes, medidos en un DGX Spark.
- El drafter DFly2 se sirve como pack separado (`0xBakeer/TandemLLM-Hy4-flash-DFly2-B6-EXL3-3.5`) junto con la cabeza de draft K3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-Hy4-flash-EXL3-3.5 (este) | 220B declarados, 35,65B almacenados, 11,3B activos | 1.048.576 nativo, 262.144 servido | EXL3 3,56 bpw, 112,4 GB | tencent-hy-license | Hugging Face, requiere TandemEngine o exllamav3 parcheado |
| TandemLLM-Hy4-flash-EXL3-3.0 | 220B declarados, almacenados no disponible, 11,3B activos | 1.048.576 nativo | EXL3 3,08 bpw, 103,1 GB | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (BF16) | 220B declarados, 11,3B activos | 1.048.576 | BF16 | tencent-hy-license | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia `tencent-hy-license` es una licencia propia de Tencent marcada como "other"; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- El pack no carga en exllamav3 estándar: requiere el parche de `convert/` o TandemEngine, lo que limita la portabilidad y añade dependencia de un motor mantenido por un solo proyecto.
- El parche de exllamav3 no incluye generador, solo conversión y scoring; la inferencia real pasa por TandemEngine.
- La perplejidad en tool calling (312,064 frente a referencia BF16 no publicada) es muy superior a la de otros dominios, lo que sugiere alta sensibilidad en ese ámbito pese a la mejora del 1,58 %.
- La cuantización a 3,56 bits introduce degradación frente al BF16: en prosa la perplejidad pasa de 7,42 a 7,399 y en chat de 8,12 a 8,267, con desviaciones que pueden amplificarse en tareas fuera de la distribución de calibración.
- La revisión anterior (noviembre de 2026) degradaba código y tool calling por una calibración sesgada a chat; conviene verificar la revisión descargada (`quality/ppl5_new_356v2.json` corresponde a la actualizada).
- No se documentan los idiomas soportados, los sesgos del modelo base ni las tasas de alucinación.
- El contexto servido por TandemEngine (262.144 tokens) es cuatro veces menor que el nativo del modelo (1.048.576), lo que limita los casos de uso que dependan de ventanas extremas.
- Las métricas de velocidad están medidas exclusivamente en un DGX Spark (GB10); el rendimiento en otras GPUs no está validado.
- El modelo base tiene 220B parámetros declarados pero solo 35,65B almacenados en este pack; la diferencia corresponde a parámetros compartidos, embeddings y tablas Engram, no a una reducción real del modelo.

## Enlaces

- Hugging Face del pack: https://huggingface.co/0xBakeer/TandemLLM-Hy4-flash-EXL3-3.5
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pack alternativo 3.0: https://huggingface.co/0xBakeer/TandemLLM-Hy4-flash-EXL3-3.0
- Drafter DFly2: https://huggingface.co/0xBakeer/TandemLLM-Hy4-flash-DFly2-B6-EXL3-3.5
- Motor TandemEngine: https://github.com/TandemLLM/TandemEngine
- Release TandemEngine v0.18.2: https://github.com/TandemLLM/TandemEngine/releases/tag/v0.18.2
