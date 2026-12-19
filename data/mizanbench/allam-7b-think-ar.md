# MizanBench/ALLaM-7B-Think-AR

## Resumen

ALLaM-7B-Think-AR es un modelo de razonamiento de 7.000 millones de parámetros especializado en árabe, desarrollado por MizanBench como un ajuste posterior (post-training) de `humain-ai/ALLaM-7B-Instruct-preview` (el modelo soberano de Humain, Arabia Saudí). El modelo introduce un modo de razonamiento con etiquetas think nativo en árabe, entrenado mediante SFT de arranque en frío y GRPO (Group Relative Policy Optimization) online con recompensas verificables (RLVR).

Su relevancia radica en que demuestra que el razonamiento en el propio idioma (en lugar de pivotar a inglés) mejora tareas cultural y lingüísticamente específicas del árabe, como derecho laboral saudí, herencia (mirath), zakat, ortografía árabe y el sistema abjad oriental. Según la model card, alcanza un 55,62 % en MizanBench-Test (frente al 23,12 % del modelo base) y un 95 % en restricciones IFEval en árabe, con una reducción del 38,7 % en tokens por problema resuelto. La arquitectura de base es un transformer decoder-only de 7B con contexto de 32.768 tokens (dato heredado del modelo base ALLaM-7B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de ALLaM-7B-Instruct-preview) |
| Parametros totales | 7B (aproximadamente 7.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base ALLaM-7B declara 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, tokenizer `PreTrainedTokenizerFast`) |

## Arquitectura y entrenamiento

El modelo parte de `humain-ai/ALLaM-7B-Instruct-preview` y se somete a un post-entrenamiento en dos fases: primero un SFT de arranque en frío con etiquetas think nativas en árabe (controlado 1-a-1 frente a una variante pivotada a inglés) y después GRPO online con surrogate recortado (clipped-surrogate). La función de recompensa combina tres términos: un verificador determinista exacto sobre la respuesta visible (peso 1,00), una recompensa de pureza de script árabe en el bloque de razonamiento (peso 0,15, exigiendo una ratio de árabe ≥ 0,90) y una recompensa de formato (peso 0,05).

Los datos de entrenamiento citados son `MizanBench/ArabRLVR-Test` e `IFM/Arabic-gsm8k_verified`. El tokenizer se exporta como `PreTrainedTokenizerFast` compatible con OALL, con `model_input_names: ["input_ids", "attention_mask"]`, sin `sp_model_kwargs` y con paridad bit a bit respecto al SentencePiece del modelo base. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las dos fuentes citadas.

## Capacidades

- Generación de texto y razonamiento en árabe con modo think nativo (etiquetas think en árabe, con pureza de script ≥ 90 % en el bloque de razonamiento).
- Razonamiento matemático y aritmético en árabe (evaluado en Arabic-GSM8K y ArMATH).
- Resolución de problemas de dominio cultural saudí: derecho laboral (artículo 84 del sistema laboral), mirath (herencia) y zakat.
- Ortografía árabe y sistema abjad oriental (evaluado con 50 % de acierto, +40 pp sobre el pivote en inglés).
- Cumplimiento de restricciones de formato en árabe (IFEval en árabe: 95 %).
- Comprensión y generación en inglés (modelo bilingüe ar/en).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asesoría laboral automatizada en Arabia Saudí: el modelo puede calcular indemnizaciones por fin de servicio (por ejemplo, según el artículo 84 del sistema laboral) razonando en árabe con las etiquetas think, lo que evita errores de transliteración y mejora la precisión en normativa local (75 % en el subconjunto Saudi Labor/Mirath/Zakat).
- Cálculo de herencia (mirath) y zakat: aplicación práctica para herramientas de finanzas islámicas que requieren razonamiento paso a paso en árabe sobre reglas jurídicas y porcentajes.
- Tutoría educativa en árabe: resolución de problemas de matemáticas de nivel escolar (Arabic-GSM8K, ArMATH) con explicaciones intermedias en árabe, útil en plataformas de aprendizaje para estudiantes arabófonos.
- Generación de contenido con restricciones de formato: redacción de respuestas que deben cumplir instrucciones estrictas (longitud, estructura, palabras clave) en árabe, gracias al 95 % en IFEval en árabe.
- Procesamiento de documentos y ortografía árabe: corrección y normalización de texto árabe, incluyendo el sistema abjad oriental, en pipelines de digitalización de documentos históricos o administrativos.
- Atención al cliente bilingüe ar/en: conversaciones multi-turno con plantilla de chat, con un coste de 262,9 tokens por problema resuelto y solo un 0,2 % de truncamiento, lo que reduce el coste de inferencia frente al modelo base.
- Evaluación comparativa de modelos árabes: uso como referencia en el leaderboard de MizanBench para medir razonamiento nativo en árabe frente a enfoques pivotados a inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (bf16, decodificación greedy `do_sample=False`):

| Modelo | MizanBench-Test (160) | Arabic-GSM8K (200) | ArMATH OOD (200) | OALL/Arabic_EXAMS OOD (537) | Macro Avg | Think AR % | Tokens/Solved | Truncamiento |
|---|---|---|---|---|---|---|---|---|
| Base ALLaM-7B-Instruct-preview | 23,12 % (37/160) | 55,50 % | 82,50 % | 54,56 % | 53,92 % | Direct AR | 428,9 | 7,9 % |
| Controlled EN-Pivot think SFT | 55,62 % (89/160) | 58,50 % | 81,50 % | 54,75 % | 62,59 % | 0,2 % | 299,0 | 0,7 % |
| Native-AR think SFT | 49,38 % (79/160) | 56,50 % | 78,50 % | 54,19 % | 59,64 % | 100,0 % | 322,1 | 1,8 % |
| ALLaM-7B-Think-AR (SFT+GRPO) | 55,62 % (89/160) | 56,00 % | 78,50 % | 54,75 % | 61,22 % | 100,0 % | 262,9 | 0,2 % |

Resultados adicionales citados:

| Subconjunto | Resultado | Comparación |
|---|---|---|
| Saudi Labor / Mirath / Zakat (n=20) | 75,0 % (15/20) | +70,0 pp vs. base (p=0,0005); +30,0 pp vs. Native-AR SFT (p=0,0312) |
| Eastern Abjad & Arabic Orthography (n=20) | 50,0 % (10/20) | +40,0 pp vs. pivote en inglés (p=0,0215) |
| Arabic IFEval Constraints (n=20) | 95,0 % (19/20) | Supera baselines API frontera de 428B (70 %) |
| MizanBench-Test (n=160) | +32,50 pp vs. base | +57 / -5, McNemar p=3,07e-12 |
| OALL/Arabic_EXAMS OOD (n=537) | 54,75 % | +0,19 pp vs. base (p=1,0000), sin olvido OOD |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 14-16 GB para pesos (7B × 2 bytes) más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones estándar para un modelo denso de 7B; no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con comodidad; GPUs consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) viables con cuantización de 8 o 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 8-16 GB con cuantización.
- Opciones de despliegue: transformers (método documentado en la model card), vLLM, TGI, llama.cpp/Ollama (si se dispone de conversión GGUF, no publicada por el autor).
- Latencia y throughput: no disponibles. La model card reporta 262,9 tokens por problema resuelto (frente a 428,9 del base) y un 0,2 % de truncamiento, lo que indica una reducción de coste de generación, pero no cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-Think-AR | 7B | No disponible (base: 32.768) | Apache 2.0 | 55,62 % MizanBench-Test; 95 % IFEval árabe | Hugging Face (MizanBench) |
| ALLaM-7B-Instruct-preview (base) | 7B | 32.768 | Apache 2.0 | 23,12 % MizanBench-Test; 53,92 % macro avg | Hugging Face (humain-ai) |
| Controlled EN-Pivot think SFT | 7B | No disponible | No disponible | 62,59 % macro avg; 0,2 % think AR | No disponible |
| Native-AR think SFT | 7B | No disponible | No disponible | 59,64 % macro avg; 100 % think AR | No disponible |

No se dispone en la información proporcionada de comparativas con otros modelos árabes de 7B-9B (por ejemplo, variantes de Jais o Silma); la model card solo afirma que es el modelo abierto 7B-9B número 1 en el subconjunto Saudi Labor/Mirath/Zakat (75 %).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado con datos y benchmarks centrados en Arabia Saudí, puede presentar sesgo hacia normativa y contextos saudíes.
- Riesgo de alucinación: no se reporta tasa de alucinación; el modelo es de 7B y el modo think no elimina el riesgo en preguntas abiertas.
- Limitaciones de contexto e idioma: solo árabe e inglés; el contexto máximo no se especifica en la model card (heredado del base, 32.768 tokens). El rendimiento en ArMATH OOD (78,5 %) es inferior al del base (82,5 %), lo que indica cierta degradación fuera de distribución.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y conservación del aviso de licencia; el modelo base también es Apache 2.0.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria; los benchmarks son internos (MizanBench) y con tamaños de muestra pequeños en varios subconjuntos (n=20), lo que limita la generalización estadística; el truncamiento del 0,2 % y el formato think cerrado en el 99,8 % de casos implican que conviene validar el parseo de etiquetas think en producción; no se documenta soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MizanBench/ALLaM-7B-Think-AR
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Leaderboard: https://huggingface.co/spaces/MizanBench/Leaderboard
- Repositorio del benchmark: https://github.com/abdulrahimiqbal/mizanbench
- Dataset de evaluación: https://huggingface.co/datasets/MizanBench/ArabRLVR-Test
- Dataset de matemáticas: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
