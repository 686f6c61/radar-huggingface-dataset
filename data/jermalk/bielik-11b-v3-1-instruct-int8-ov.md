# jermalk/Bielik-11B-v3.1-Instruct-int8-ov

## Resumen

Bielik-11B-v3.1-Instruct-int8-ov es una conversión comunitaria no oficial del modelo Bielik-11B-v3.1-Instruct de SpeakLeash al formato OpenVINO IR, con compresión de pesos a INT8 mediante NNCF (Neural Network Compression Framework). El modelo original es un LLM de 11 mil millones de parámetros entrenado principalmente en polaco e inglés, desarrollado por SpeakLeash en colaboración con ACK Cyfronet AGH. Esta versión cuantizada mantiene la licencia Apache-2.0 del modelo base y está pensada para despliegue en hardware Intel (CPU y GPU Arc) mediante OpenVINO GenAI.

La conversión aplica compresión weight-only de 8 bits por canal sin datos de calibración, lo que reduce el peso en disco a 10,41 GB. Según las mediciones del autor, la calidad es estadísticamente indistinguible del original en bf16: la perplejidad en Wikipedia polaca pasa de 2,5343 a 2,5327, y en un conjunto de pruebas de gramática, modismo y registro en polaco se pierde solo 1 ítem de 196. No se han publicado resultados de benchmarks en la información disponible sobre el modelo original más allá de los que aporta esta conversión.

La relevancia de esta ficha radica en que documenta una ruta de despliegue concreta para hardware Intel, con evidencia empírica de que la cuantización INT8 no degrada la calidad de forma medible, y con una advertencia técnica crítica: la plantilla de chat del modelo original no es ejecutable por el motor de plantillas de OpenVINO GenAI, por lo que el prompt debe renderizarse externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama/Mistral, según config.json: 50 capas, hidden 4096, 32 cabezas / 8 cabezas KV) |
| Parametros totales | 11B (aproximado, según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 weight-only, per-channel, sin datos de calibración (NNCF); existe versión hermana INT4 AWQ group 64 |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); 10,41 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 11B parámetros con 50 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV (GQA), y vocabulario de 32 128 tokens. Esta conversión no modifica la arquitectura: únicamente transforma los pesos originales a OpenVINO IR y aplica compresión INT8 de 8 bits por canal mediante NNCF 2.18.0, sin calibración (NNCF no acepta dataset para INT8). El proceso de conversión tardó 1,6 minutos según el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, más allá de que está entrenado principalmente en polaco e inglés. La model card de esta conversión remite explícitamente a la model card del modelo base para esos detalles. La innovación técnica destacable de esta versión es la ruta de renderizado del prompt: la plantilla de chat del modelo original usa características Jinja (macro, `strftime_now`, `namespace`) que el motor minja de OpenVINO GenAI no puede ejecutar, por lo que es obligatorio renderizar el prompt con el tokenizer de Hugging Face y pasar `apply_chat_template=False`.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Razonamiento y respuesta a preguntas en formato chat multi-turno (requiere re-renderizar la lista completa de mensajes en cada turno).
- Modo de razonamiento con etiquetas think: el prompt de generación termina con un bloque think vacío que el modelo puede rellenar.
- Soporte de system prompt por defecto en polaco (el template inyecta un system prompt largo con fecha si no se proporciona uno).
- Evaluado en tareas de conocimiento (MMLU-pl), comprensión lectora (Belebele), razonamiento lingüístico (MultiBLiMP) y análisis de sentimiento (PolEmo2).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en servidores con CPU Intel sin GPU dedicada: el formato OpenVINO IR con INT8 permite ejecutar inferencia en CPU con un peso de 10,41 GB, adecuado para entornos donde no hay aceleradores NVIDIA.
- Inferencia en GPU Intel Arc: el autor reporta 42,9 tokens/s de decodificación en una Arc Pro B70 de 32 GB, lo que hace viable un asistente conversacional en hardware Intel de gama profesional.
- Atención al cliente en polaco: el modelo está entrenado principalmente en polaco y mantiene conversaciones multi-turno, aunque requiere renderizar el prompt externamente con el tokenizer original.
- Análisis de sentimiento y clasificación de texto en polaco: los benchmarks PolEmo2 (in/out) muestran un rendimiento mantenido tras la cuantización (74,93 % y 67,00 %), útil para pipelines de moderación o análisis de opiniones.
- Evaluación de calidad lingüística en polaco: el conjunto de pruebas de gramática, modismo y registro (95,9 % de acierto en INT8) lo hace adecuado para tareas de corrección o generación con registro controlado.
- Prototipado e investigación en hardware Intel: la licencia Apache-2.0 y el formato OpenVINO permiten experimentar con el modelo en entornos de investigación sin restricciones de uso comercial.
- Razonamiento con modo think: para tareas que se benefician de cadena de pensamiento, el template deja un bloque think vacío que el modelo puede completar, aunque no se han evaluado generaciones a escala con esta ruta.

## Benchmarks y rendimiento

Los datos disponibles comparan la versión INT8 con el original bf16, no con otros modelos. Se presentan a continuación.

| Benchmark (n) | bf16 | INT8 (esta versión) | p vs bf16 |
|---|---|---|---|
| global_mmlu_full_pl (14 042) | 61,09 | 61,23 | 0,30 |
| belebele_pol_Latn (900) | 84,89 | 84,44 | 0,34 |
| multiblimp_pol (3 272) | 98,81 | 98,53 | 0,023 (nominal) |
| include_base_44_polish (548) | 65,69 | 66,06 | 0,77 |
| polemo2_in (722) | 75,07 | 74,93 | 1,0 |
| polemo2_out (494) | 67,21 | 67,00 | 1,0 |
| global_piqa cloze pol (103) | 36,89 | 37,86 | 1,0 |

Perplejidad en 98 208 tokens de Wikipedia polaca: bf16 2,5343; INT8 2,5327. Conjunto de pruebas en polaco (196 ítems emparejados): bf16 189 (96,4 %); INT8 188 (95,9 %). Ningún benchmark es significativo tras corrección de Bonferroni sobre 7 pruebas (umbral p < 0,0071). Los benchmarks son tareas de log-likelihood sin plantilla de chat, no generación con template.

Rendimiento de decodificación en una Intel Arc Pro B70 (32 GB), greedy, 256 tokens nuevos, prompt pre-renderizado de ~1 090 tokens: INT8 42,9 tokens/s; INT4 AWQ group 64 67,4 tokens/s (1,6 veces más rápido). La velocidad de prefill no se midió de forma válida por el caché de prefijo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT8 ocupan 10,41 GB en disco; con activaciones en f16 se recomienda al menos 12-16 GB de memoria en GPU.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) es la probada por el autor; cualquier GPU Intel Arc con al menos 16 GB debería ser suficiente. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; una GPU Intel Arc de gama alta con 16 GB o más podría ser suficiente, pero no hay mediciones publicadas en ese hardware.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`) en dispositivo "GPU" o "CPU"; requiere OpenVINO >= 2025.4 (versiones anteriores tenían un bug de precisión en la familia Mistral). No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es OpenVINO IR.
- Latencia y throughput: 42,9 tokens/s de decodificación en Arc Pro B70 con INT8; la versión INT4 alcanza 67,4 tokens/s. Prefill no medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Bielik-11B-v3.1-Instruct-int8-ov (esta versión) | 11B | no disponible | Apache-2.0 | OpenVINO IR | 42,9 tok/s en Arc Pro B70; MMLU-pl 61,23 |
| Bielik-11B-v3.1-Instruct-int4-ov (versión hermana) | 11B | no disponible | Apache-2.0 | OpenVINO IR | 67,4 tok/s; 5,64 GB en disco; coste de calidad pequeño pero medible |
| Bielik-11B-v3.1-Instruct (original bf16) | 11B | no disponible | Apache-2.0 | safetensors (presumiblemente) | MMLU-pl 61,09; perplejidad 2,5343 |

No se dispone de comparación con modelos de otros fabricantes (Llama, Mistral, Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial, no afiliada ni respaldada por SpeakLeash ni ACK Cyfronet AGH.
- La plantilla de chat no se aplica automáticamente: llamar a `pipe.generate(...)` con `apply_chat_template=True` falla. Es obligatorio renderizar el prompt con el tokenizer de Hugging Face y pasar `apply_chat_template=False`.
- En conversaciones multi-turno hay que re-renderizar la lista completa de mensajes en cada turno.
- Sin system prompt, el template inyecta un system prompt largo en polaco con la fecha, lo que puede sesgar respuestas si no se controla.
- La cuantización INT8 no introduce calibración, por lo que no hay garantía formal de que la degradación sea nula en todas las tareas; los benchmarks son de log-likelihood, no de generación con plantilla de chat.
- No se han evaluado recuperación en contexto largo ni calidad de generación con la plantilla de chat a escala.
- Los benchmarks MMLU-pl son una traducción y MultiBLiMP está cerca del techo, lo que limita su poder discriminativo.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta conversión; se remite a la model card original.
- Licencia Apache-2.0 permite uso comercial, pero al ser una conversión no oficial, la responsabilidad sobre el comportamiento del modelo recae en el usuario.
- Compatibilidad limitada: solo OpenVINO GenAI, no vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/jermalk/Bielik-11B-v3.1-Instruct-int8-ov
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
- Versión hermana INT4: https://huggingface.co/jermalk/Bielik-11B-v3.1-Instruct-int4-ov
- OpenVINO GenAI (documentación): no disponible en la información proporcionada
- NNCF (Neural Network Compression Framework): no disponible en la información proporcionada
- Paper o blog de Bielik: no disponible en la información proporcionada
