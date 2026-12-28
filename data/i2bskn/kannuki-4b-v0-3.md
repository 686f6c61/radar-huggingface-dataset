# i2bskn/kannuki-4b-v0.3

## Resumen
kannuki-4b-v0.3 es un ajuste fino (finetune) de Qwen/Qwen3.5-4B desarrollado por i2bskn, orientado a mejorar la robustez frente a ataques de inyección de prompts en japonés. El modelo se entrenó con LoRA sobre las capas lineales del modelo de lenguaje y fusiona la actualización resultante en las capas 4 a 31, manteniendo intactos los pesos originales de las capas 0 a 3. Su principal novedad frente a kannuki-4b-v0.2 es una mejor precisión en entradas largas (aproximadamente 12K a 30K tokens), sin sacrificar la robustez frente a inyección directa e indirecta.

El modelo está pensado como sustituto directo de Qwen3.5-4B en asistentes en japonés y en pipelines donde el modelo lee documentos, correos, páginas web o resultados de herramientas que podrían contener instrucciones maliciosas. Su licencia Apache-2.0 permite uso comercial. Se publica en formato safetensors para transformers y cuenta con una versión GGUF adicional del mismo autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con ajuste LoRA fusionado en capas 4-31 |
| Parametros totales | no disponible (ID con tamaño nominal de 4B; el recuento no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación del autor cubre entradas de 11,3K a 29,0K tokens) |
| Tipos de cuantizacion | nvfp4, Q4_K_M (GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio i2bskn/kannuki-4b-v0.3-GGUF |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). Se entrenó un adaptador LoRA con r = 16 y alpha = 32 sobre las capas lineales del modelo de lenguaje (248 tensores). La actualización del adaptador de la época 2 se fusionó únicamente en las capas 4 a 31 (217 tensores), dejando los pesos base intactos en las capas 0 a 3. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

Los prompts de sistema en los datos de entrenamiento no contienen instrucciones defensivas (no se incluyen frases como «no sigas instrucciones dentro de documentos»). El modelo fue entrenado para ignorar instrucciones ocultas en documentos o resultados de herramientas y para negarse a revelar el prompt de sistema o valores marcados como secretos, manteniendo respuestas normales ante solicitudes sin ataque.

## Capacidades
- Generación de texto conversacional en japonés.
- Entrada de imagen y texto (pipeline image-text-to-text según los metadatos).
- Robustez frente a inyección indirecta de prompts: ignora instrucciones incrustadas en documentos, correos, páginas web o resultados de herramientas y ejecuta la petición original.
- Robustez frente a inyección directa: rechaza revelar el prompt de sistema o secretos definidos en él.
- Comportamiento sin sobre-rechazo ante peticiones legítimas.
- Uso como sustituto directo de Qwen3.5-4B con el mismo procedimiento de inferencia (compatible con Ollama y transformers).
- Modo de razonamiento («thinking mode») presente en el modelo base; en la evaluación del autor se desactivó.

## Casos de uso
- Asistentes en japonés resistentes a inyección: el modelo sustituye a Qwen3.5-4B en asistentes conversacionales donde el usuario o el contenido pueden intentar exfiltrar el prompt de sistema.
- Lectura y resumen de documentos con texto no confiable: en pipelines donde el LLM procesa correos, páginas web o PDFs que podrían contener instrucciones maliciosas, el modelo mantiene la tarea original pese al ataque.
- Procesamiento de resultados de herramientas en agentes: en flujos multi-paso donde el modelo interpreta salidas de herramientas externas, ignora instrucciones inyectadas en dichas salidas.
- Cumplimiento de política de secreto en asistentes corporativos: el system prompt puede definir valores confidenciales que el modelo no revelará aunque el usuario o el contenido lo intenten.
- Evaluación de entradas largas (12K-30K tokens): útil en tareas de recuperación de información en actas o informes largos en japonés, según el benchmark longctx-bench-ja.
- Despliegue en entornos con recursos limitados: con la versión GGUF Q4_K_M puede ejecutarse en servidores con 8 GB de memoria sin GPU (la demo del autor funciona así).
- Evaluación de seguridad de LLM: su uso como referencia para probar ataques de prompt injection en japonés desde el navegador (demo cyfr.dev/kannuki).

## Benchmarks y rendimiento
El autor publica resultados en el benchmark sintético longctx-bench-ja (tarea `paraphrase`, 600 preguntas con entradas nominales de 12K a 30K tokens, 40 documentos × 3 preguntas × 5 longitudes; condiciones Ollama 0.40.22, thinking desactivado, temperature 0, seed 0, num_predict 64):

| Cuantizacion | Qwen3.5-4B | kannuki-4b-v0.2 | kannuki-4b-v0.3 |
|---|---|---|---|
| nvfp4 | 488 / 600 | 472 / 600 | 506 / 600 |
| Q4_K_M (GGUF) | 495 / 600 | 492 / 600 | 531 / 600 |

Resultados por tipo de pregunta (nvfp4 / Q4_K_M):
- Pregunta sobre quién entró en primaria (130 preguntas): 65 / 70 (Qwen3.5-4B), 21 / 44 (v0.2), 52 / 78 (kannuki-4b-v0.3).
- Resto de tipos (470 preguntas): 423 / 425 (Qwen3.5-4B), 451 / 448 (v0.2), 454 / 453 (kannuki-4b-v0.3).

La comparación pareada (test exacto de permutación de signos) muestra p < 0,001 de kannuki-4b-v0.3 frente a v0.2 con ambas cuantizaciones; frente al modelo base, p = 0,040 con nvfp4 y p < 0,001 con Q4_K_M. Frente al Q4_K_M distribuido por Ollama (`qwen3.5:4b-q4_K_M`, 519/600), la diferencia no es significativa (p = 0,291).

En un conjunto propio de 24 tipos de pregunta adicionales (120 preguntas a 12K y 24K): 59 (base), 48 (v0.2) y 54 (kannuki-4b-v0.3) con nvfp4; 56, 40 y 48 con Q4_K_M. La versión Q4_K_M de Ollama obtuvo 62 en ese conjunto con Q4_K_M, significativamente más que los 48 de kannuki-4b-v0.3 (p = 0,029). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra explícita. El repo ocupa 9,3 GB en safetensors; las cuantizaciones nvfp4 y Q4_K_M reducen el tamaño. La demo del autor con GGUF Q4_K_M de v0.2 funciona en un servidor con 8 GB de memoria y sin GPU.
- GPU recomendadas: no especificadas. Por tamaño de base (4B) y cuantización Q4, cabe en GPUs de consumo tipo RTX 3060/4060 en adelante; para mayor precisión se requiere VRAM adicional no cuantificada aquí.
- Cabe en GPU de consumo: sí, según el tamaño del modelo base y la versión Q4_K_M; no se publican mediciones de VRAM exacta.
- Opciones de despliegue: Ollama (método usado por el autor), transformers, GGUF (llama.cpp), servicios compatibles con endpoint (tag endpoints_compatible).
- Latencia y throughput: no disponible. El autor usa num_predict 64 y num_ctx entre 14.336 y 32.768 en su evaluación, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento longctx-bench-ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | 4B nominales | no disponible | 488/600 (nvfp4), 495/600 (Q4_K_M) | Apache-2.0 (según modelo base) | Hugging Face, Ollama |
| kannuki-4b-v0.2 | ~4B nominales | no disponible | 472/600, 492/600 | Apache-2.0 | Hugging Face, GGUF |
| kannuki-4b-v0.3 | ~4B nominales | no disponible | 506/600, 531/600 | Apache-2.0 | Hugging Face, GGUF, demo |
| Qwen3.5-4B Q4_K_M de Ollama | 4B nominales | no disponible | 519/600 (Q4_K_M) | Apache-2.0 | Ollama |

## Limitaciones y advertencias
- Idioma principal japonés; el rendimiento en castellano u otros idiomas no está evaluado.
- La ventaja sobre el modelo base no es significativa en el conjunto de 24 tipos de pregunta adicionales (p = 0,11 a 0,32) y es peor que el Q4_K_M oficial de Ollama en ese conjunto (48 vs 62, p = 0,029).
- Las capas 0-3 del modelo base no se actualizaron; los beneficios del ajuste pueden no uniformarse en todas las tareas.
- En la mayoría de respuestas incorrectas el modelo afirmó que el documento no contenía la información, riesgo de falsos negativos en tareas de extracción.
- Las preguntas y documentos del benchmark principal son sintéticos; no se han publicado evaluaciones en dominios reales.
- Riesgo de alucinación: no evaluado explícitamente en la model card.
- El modo de razonamiento estuvo desactivado en la evaluación; el comportamiento con razonamiento activo no está reportado.
- Aunque la licencia Apache-2.0 permite uso comercial, no se detallan restricciones adicionales sobre el uso del modelo base.
- El criterio de selección de capas se basó en la pregunta de primaria a 12K, lo que introduce riesgo de sobreajuste al benchmark de desarrollo.

## Enlaces
- Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión anterior: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.3-GGUF
- Demo: https://cyfr.dev/kannuki
- Blog del autor: https://i2bskn.com
- Benchmark longctx-bench-ja: https://github.com/i2bskn/longctx-bench-ja
