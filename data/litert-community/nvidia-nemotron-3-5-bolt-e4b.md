# litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es la conversión al formato LiteRT-LM (`.litertlm`) del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 de NVIDIA, realizada por la comunidad litert-community mediante `export_hf` de litert-torch 0.10.0. El modelo base es un SLM (small language model) que NVIDIA describe como un post-entrenamiento adicional de Gemma-4-E4B-it, orientado a mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de la entrada para asistentes locales de voz y dispositivo, personas interactivas e interfaces embebidas o de borde.

La arquitectura es la de Gemma 4 E4B: 42 capas de decodificador (35 con ventana deslizante de 512 tokens y 7 con atención completa), tamaño oculto de 2560, 8 cabezas de consulta y 2 cabezas de clave-valor, vocabulario de 262.144 tokens y una segunda tabla de embeddings que aporta a cada capa 256 valores por token. El checkpoint original también incluye codificadores de imagen y audio de Gemma 4, pero esta conversión los omite y se limita a texto de entrada y texto de salida.

Su relevancia radica en que ofrece dos artefactos listos para ejecutar en un Galaxy S26: uno int4 para CPU y GPU (4,40 GB) y otro compilado por adelantado para la NPU Snapdragon SM8850 (5,04 GB), con un KV cache de 2.048 tokens y resultados de precisión medidos frente a la referencia BF16 en GSM8K.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B): 42 capas, 35 con ventana deslizante de 512 tokens y 7 de atención completa; hidden size 2560; 8 cabezas de consulta y 2 de clave-valor; atención en las últimas 18 capas sobre claves y valores de capas anteriores |
| Parametros totales | No disponible en la información proporcionada (denominación E4B; tamaño de artefacto int4 de 4,40 GB y NPU de 5,04 GB) |
| Parametros activos | No disponible (la model card no indica configuración MoE) |
| Longitud de contexto | KV cache de 2.048 tokens en ambos ficheros LiteRT-LM; la longitud máxima de contexto del modelo base no está indicada |
| Tipos de cuantizacion | int4 por bloques de 32 en capas fully connected con escalas de bloque con mínimo 2^-14; embeddings int4 por canal; NPU: int8 por canal en fully connected (excepto MLP gate/up y `lm_head`, que son int4 por canal), activaciones int16 estáticas |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (etiqueta `license: other` en el repo); NVIDIA declara el modelo base apto para uso comercial y no comercial |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo corresponde a la arquitectura Gemma 4 E4B: 42 capas de decodificador, de las cuales 35 usan atención con ventana deslizante de 512 tokens y 7 emplean atención completa. El tamaño oculto es de 2560, con 8 cabezas de consulta y 2 cabezas de clave-valor (GQA). Incorpora un vocabulario de 262.144 tokens y una segunda tabla de embeddings que asigna a cada capa 256 valores por token; las últimas 18 capas leen las claves y valores de capas anteriores. El checkpoint original incluye codificadores de imagen y audio de Gemma 4, que no forman parte de estos ficheros.

NVIDIA indica que Bolt-E4B deriva de Gemma-4-E4B-it mediante un post-entrenamiento adicional, orientado a mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de la entrada. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. En la conversión LiteRT-LM, el fichero int4 incorpora firmas de prefill de 128, 512 y 1.024 tokens, composiciones de GPU para las escrituras del KV cache y para los productos de la matriz de atención, y tablas de embeddings int4 por canal en secciones propias; el fichero de NPU está compilado por adelantado para Snapdragon SM8850.

## Capacidades

- Generación de texto en inglés, con razonamiento opcional: el modo de pensamiento está desactivado por defecto y se activa con `--thinking true` (y se acota con `--thinking-budget`).
- Razonamiento en modo think: la plantilla de NVIDIA inicia el turno del sistema con la etiqueta think, y la respuesta de pensamiento se devuelve por un canal separado de la respuesta final.
- Uso de herramientas y function calling multi-turno, que NVIDIA señala como foco del post-entrenamiento.
- Seguimiento de instrucciones y anclaje de la entrada (input grounding), orientados a asistentes locales.
- Ejecución en dispositivo y en el borde: CPU, GPU (Galaxy S26) y NPU Snapdragon SM8850, con KV cache de 2.048 tokens compartido entre prompt, pensamiento y respuesta.
- Sin capacidades de visión ni audio en estos ficheros, aunque el checkpoint base sí incluía codificadores de imagen y audio.

## Casos de uso

- Asistentes de voz y dispositivo en teléfono: el fichero int4 alcanza 868 tokens/s de prefill y 15,2 tokens/s de decodificación en la GPU del Galaxy S26, velocidades sostenidas con el reloj de GPU rebajado, suficientes para respuestas en tiempo casi real en local sin conexión.
- Extracción de información en el dispositivo: la model card muestra la extracción de fechas de una frase ("The meeting moved from May 3 to May 17" → "May 3, May 17") en 2,4 s incluyendo la creación del motor, con pico de memoria de 4,3 GB en un Mac M4 Max.
- Agentes locales con llamadas a herramientas: el post-entrenamiento de NVIDIA mejora el uso de herramientas multi-turno, lo que permite encadenar consultas y resultados dentro de una sesión con el KV cache de 2.048 tokens.
- Automatización embebida de interfaces: el modelo está orientado por NVIDIA a interfaces embebidas y de borde, donde el fichero NPU de 5,04 GB decodifica a unos 12 tokens/s en el Snapdragon SM8850.
- Razonamiento aritmético y de sentido común de alcance corto: la precisión en GSM8K sin modo thinking fue de 93/100 en la referencia BF16 y 92/100 con el fichero int4 en GPU M4 Max.
- Generación controlada de pensamiento en tareas de varios pasos: con `--thinking-budget` se puede limitar el número de tokens de razonamiento antes de emitir la respuesta, útil para balancear latencia y precisión en dispositivos con restricciones térmicas.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen de la NPU o GPU local.

## Benchmarks y rendimiento

| Configuración | GSM8K, thinking off |
|---|---|
| Referencia BF16 (transformers 5.14.1, CPU) | 93 / 100 |
| Fichero int4, GPU Mac M4 Max (activaciones fp16) | 92 / 100 |
| Fichero int4, GPU Galaxy S26, primeros 52 enunciados | 48 / 52 (referencia: 49 / 52) |
| Fichero NPU, NPU Galaxy S26, primeros 99 enunciados | 92 / 99 (referencia: 92 / 99) |

Las pruebas usaron los primeros enunciados del split de test de GSM8K, decodificación greedy, cada pregunta en su propia conversación y un prompt que termina con "write the final answer on its own line in the exact form: #### <number>", con un máximo de 2.048 tokens nuevos menos el prompt. Ninguno de los ficheros difiere de la referencia más allá del azar: McNemar exacto con p = 1,0 en Mac GPU (6 aciertos solo en la referencia y 5 solo en int4), Galaxy S26 GPU (3 y 2) y NPU (3 y 3). Además, ocho preguntas cortas (una suma, un producto, una capital, un opuesto, los días de la semana, una traducción, una comparación de dos decimales y una rima) fueron respondidas correctamente por la referencia BF16, por int4 en CPU y GPU del Mac y GPU del Galaxy S26, y por el fichero NPU en la NPU del Galaxy S26.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int4 ocupa 4,40 GB (4.404.805.632 bytes) y el fichero NPU 5,04 GB (5.038.493.603 bytes); el repo completo ocupa 18,3 GB.
- Memoria en ejecución: 4,3 GB de pico en Mac M4 Max con el fichero int4.
- GPU recomendadas: GPU del Galaxy S26 (smartphone) con el fichero int4; NPU Snapdragon SM8850 con el fichero compilado; GPU Apple M4 Max validada. No hay datos de A100, H100 o RTX 4090 en la información disponible.
- Consumer GPU: sí, el fichero int4 de 4,40 GB está pensado para GPU de móvil y se ha probado en GPU de Mac M4 Max.
- Despliegue: LiteRT-LM 0.18.0 (`pip install litert-lm==0.18.0`) con `litert-lm run ./NVIDIA-Nemotron-3.5-Bolt-E4B_int4.litertlm --backend gpu --cache no --prompt "..."`; para NPU, ejecutor NPU de LiteRT-LM con las librerías QNN de Qualcomm, build de main (commit `3dbb23e1`, 2026-10-02) y QAIRT 2.47.0 con `--use_hw_cache_update_for_npu=true`.
- Latencia y throughput: Galaxy S26 GPU, prefill de 1.024 tokens a 868 tokens/s y decodificación a 15,2 tokens/s (medidas sostenidas); NPU Snapdragon SM8850 a unos 12 tokens/s con los cuatro flags marcados en `ExperimentalFlags` y 3-6 tokens/s sin ellos; Mac M4 Max, extracción de fechas en 2,4 s incluyendo creación del motor.
- Restricción térmica: en el Galaxy S26 GPU el reloj bajó durante las pruebas y llegó a ralentizarse hasta aproximadamente un minuto por pregunta, lo que obligó a detener la evaluación en 52 enunciados.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; la referencia inmediata es el propio modelo base BF16 de NVIDIA.

| Modelo | Formato | Tamaño | Contexto | GSM8K (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B (int4) | litertlm | 4,40 GB | 2.048 tokens de KV cache | 92/100 (M4 Max GPU) | openmdw-1.1 | Hugging Face |
| litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B (NPU SM8850) | litertlm | 5,04 GB | 2.048 tokens de KV cache | 92/99 (Galaxy S26 NPU) | openmdw-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | BF16 (transformers) | No disponible | No disponible | 93/100 (CPU) | openmdw-1.1 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Gemma 4 E4B hereda los sesgos del modelo base, no cuantificados en estos ficheros.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación para esta conversión; las pruebas se limitan a GSM8K y ocho preguntas cortas.
- Idioma: solo inglés (en), según los metadatos del repo.
- Contexto: el KV cache de 2.048 tokens limita practicalmente la ventana, y prompt, pensamiento y respuesta comparten ese presupuesto; las firmas de prefill son de 128, 512 y 1.024 tokens.
- Licencia: openmdw-1.1, etiquetada como `other`; NVIDIA declara el modelo base apto para uso comercial y no comercial, pero conviene verificar las condiciones de la licencia OpenMDW 1.1 antes de producción.
- Restricciones de capacidades: estos ficheros omiten los codificadores de imagen y audio del checkpoint base, por lo que no soportan entrada multimodal.
- NPU: el fichero SM8850 requiere un build de main de LiteRT-LM y QNN de QAIRT 2.47.0, no incluidos en una release hasta v0.18.1, lo que complica el despliegue reproducible.
- Herramientas: la model card remite a la sección de problemas conocidos del runtime para saber cómo pasar los resultados de las herramientas, pero esa sección no está incluida en la información disponible; debe consultarse antes de producción con function calling.
- Térmica: en el smartphone la GPU redujo su reloj y la evaluación se detuvo al agotarse el tiempo; el throughput sostenido en dispositivos puede degradarse con sesiones largas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
