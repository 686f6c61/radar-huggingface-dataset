# drrockso72/rockso1.85b_checkpoints

## Resumen
Rockso 1.85B (checkpoint U8, pasos 189.000–196.000 de la fase B R3) es un modelo de lenguaje de arquitectura PrefixLM desarrollado por el usuario drrockso72. Se trata de un "checkpoint soup": media aritmética en FP32 de ocho checkpoints de la iteración 2 de la familia Rockso V2, cada uno con un peso del 12,5 %, tomados a intervalos de 1.000 pasos. El resultado es un único modelo de 1.846.878.764 parámetros únicos destinado a inferencia y evaluación, no reanudable para entrenamiento.

El modelo combina una arquitectura nativa PrefixLM (atención bidireccional sobre el prefijo de prompt y causal sobre la respuesta) con innovaciones como RoPE parcial, value embeddings, XSA, attention gates y bloques MUDD en las capas 16 y 31. Con 32 capas, anchura 2.048, 32 cabezas de consulta y 8 de clave/valor, vocabulario de 65.536 tokens y una ventana de contexto de solo 2.048 tokens, Rockso está claramente orientado a tareas de razonamiento, matemáticas y código de formato corto o medio.

Su relevancia radica en que publica resultados de evaluación nativos exhaustivos (GSM8K 82,64 %, MATH 57,12 %, HumanEval 64,63 %, MMLU 55,34 %, entre otros) con verificación por checksums, junto con código fuente y tokenizador propios. No obstante, no es compatible de forma directa con stack estándar (Transformers, vLLM, llama.cpp): requiere el loader nativo aportado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PrefixLM nativa (32 capas, anchura 2.048, 32 cabezas query / 8 KV, SwiGLU de anchura 6.832, RoPE parcial, value embeddings, XSA, attention gates, MUDD en capas 0-indexadas 16 y 31) |
| Parametros totales | 1.846.878.764 parámetros únicos (pesos de embedding/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los pesos se almacenan en FP32 durante el averaging y en el dtype original de cada tensor; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (565 entradas de estado), más `config.json`, `provenance.json`, `results.json`, `SHA256SUMS`, `load_checkpoint_cpu.py` y archivo de código fuente |
| Vocabulario | 65.536 tokens |
| Contrato de prompt | Prefijo bidireccional terminado en `<\|im_end\|>` (ID 3); parada en `<\|box_end\|>` (ID 7), no en EOS genérico (ID 1) |
| Marcadores directo / razonado | Directo: IDs `[2, 4]`; razonado (`synth,cot`): IDs `[2, 9, 5]` |

## Arquitectura y entrenamiento
Rockso es un transformer de tipo PrefixLM: el prompt completo se codifica como prefijo bidireccional y la generación posterior atiende de forma causal a los tokens previos de la respuesta y a todo el prefijo. Sobre la base transformer estándar el autor añade RoPE parcial, value embeddings, XSA, attention gates y bloques MUDD (la documentación no detalla su definición). El checkpoint U8 es una media en FP32 de ocho checkpoints tomados entre los pasos 189.000 y 196.000, cada uno con un 12,5 % de peso; el recuento de tokens asociado al padre más reciente es de 64.225.280.000 tokens.

Los datasets declarados en la model card son `sapientinc/hrm-text-rsi-sampled-20260923` y `reasoning-core/procedural-pile`, y se citan dos preprints (arXiv 2605.20613 y 2608.05148) sin información de detalle adicional disponible. No se documenta el uso de RLHF, DPO ni etapas de alineación. El autor indica explícitamente que el export omite estado de optimizador y RNG, por lo que el checkpoint no permite reanudar entrenamiento. Tampoco se reclama compatibilidad directa con `PretrainedConfig` de Transformers.

## Capacidades
- Generación de texto con contrato de prompt específico (modo directo y modo `synth,cot` con razonamiento intermedio).
- Razonamiento matemático: resultados propios en GSM8K (82,64 % estricto) y MATH de siete materias (57,12 % estricto).
- Generación de código: HumanEval Pass@1 64,63 % y MBPP Pass@1 49,70 % con prompts `synth,cot`.
- Comprensión lectora y QA extractivo: DROP (F1 82,73 %), SQuAD (F1 93,29 %), CoQA (F1 78,16 %).
- Selección múltiple mediante scoring por letra (MMLU, ARC, BoolQ, HellaSwag, PIQA, SciQ, SIQA, WinoGrande).
- Uso de herramientas en entorno de desarrollo single-turn (BFCL local: 78,13 %, incluyendo 8/16 abstenciones correctas).
- Capacidades multilingües: no disponibles; no se documentan idiomas soportados.
- Modo de razonamiento explícito mediante la variante de prompt `synth,cot`.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso
- Razonamiento matemático de formato corto: el modelo responde problemas de aritmética y álgebra con modo `synth,cot` y cap de 1.280 tokens, adecuado para asistentes de tutoría o validación de derivaciones en problemas de nivel escolar y preuniversitario (GSM8K 82,64 %).
- Generación y revisión de fragmentos de código: integrable en utilidades de línea de comandos o notebooks para autocompletado y resolución de funciones de hasta unos cientos de líneas, aprovechando HumanEval 64,63 % y MBPP 49,70 %.
- Extracción de respuestas sobre documentos: tareas de QA extractivo con SQuAD/CoQA si el documento más la pregunta caben en 2.048 tokens; útil para resúmenes de contratos breves, tickets o fichas técnicas.
- Evaluación de modelos y prototipado de investigación: al publicar pesos, checksums y resultados JSON, sirve para reproducir estudios comparativos de arquitecturas PrefixLM frente a transformers causales.
- Clasificación de texto por scoring de opciones: el protocolo de letra (generate / rank-best / rank-space) permite montar clasificadores de intención o moderación sobre etiquetas discretas sin cabeza adicional.
- Demostraciones educativas de arquitecturas no estándar: el código fuente y el loader nativo permiten estudiar XSA, attention gates, MUDD y RoPE parcial en un modelo abierto verificable.
- Uso como componente de tool calling en asistentes locales de un solo turno: BFCL local 78,13 % sugiere viabilidad para seleccionar llamadas a funciones sencillas, aunque sin garantías de multi-turno.

## Benchmarks y rendimiento

| Tarea | Evaluados | Resultado nativo |
|---|---:|---|
| GSM8K (test completo) | 1.319 | Estricto 1.090/1.319 (82,64 %); laxo 82,87 %; 18 inválidos estrictos |
| MATH (siete materias) | 5.000 | Estricto 2.856/5.000 (57,12 %) |
| HumanEval | 164 | Pass@1 106/164 (64,63 %) |
| MBPP | 499 | Pass@1 248/499 (49,70 %) |
| DROP (3-shot, validación) | 9.479 | EM 79,28 %; F1 82,73 % |
| SQuAD (5-shot, validación completa) | 10.570 | EM 86,77 %; F1 93,29 % |
| CoQA (0-shot, validación completa) | 7.983 | EM 70,74 %; F1 78,16 % |
| BFCL (criba local) | 96 | 75/96 (78,13 %); 67/80 llamadas requeridas, 8/16 abstenciones correctas |

| Opción múltiple (direct) | Evaluados | Shots | Generate | Rank-best | Rank-space |
|---|---:|---:|---:|---:|---:|
| MMLU | 14.042 | 0 | 55,34 % | 55,57 % | 55,33 % |
| ARC-Challenge (test completo) | 1.172 | 5 | 80,80 % | 80,80 % | 79,18 % |
| ARC-Easy (test completo) | 2.376 | 5 | 89,23 % | 89,23 % | 88,93 % |
| BoolQ (validación completa) | 3.270 | 0 | 86,64 % | 86,64 % | 85,17 % |
| HellaSwag (validación completa) | 10.042 | 0 | 62,32 % | 62,32 % | 61,73 % |
| PIQA (validación completa) | 1.838 | 0 | 71,55 % | 71,55 % | 70,84 % |
| SciQ (validación completa) | 1.000 | 5 | 97,60 % | 97,60 % | 97,70 % |
| SIQA (validación completa) | 1.954 | 5 | 72,62 % | 72,62 % | 72,42 % |
| WinoGrande (validación completa) | 1.267 | 5 | 66,30 % | 66,30 % | 64,56 % |

Desglose de HellaSwag: 6.258/10.042 correctos; ActivityNet 48,78 % y wikiHow 68,77 %. En DROP, 57 de 9.536 prompts superaron los 2.048 tokens con tres ejemplos y fueron descartados. MATH usa `synth,cot` zero-shot con tope de 1.280 tokens y scorer de respuesta en caja con respaldo SymPy normalizado; código con tope de 512 tokens y sin EvalPlus. BFCL es una criba local de desarrollo de un solo turno, no un resultado oficial de leaderboard.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentación; con 1,85 mil millones de parámetros en FP16 serían necesarios aproximadamente 3,7 GB solo para pesos, más KV cache (32 capas, 8 cabezas KV, contexto 2.048), pero el autor no publica cifras medidas.
- GPU recomendadas: no disponibles; el método de carga documentado valida el checkpoint en CPU, por lo que la inferencia puede intentarse en cualquier GPU con memoria suficiente para la arquitectura nativa.
- Encaje en GPU de consumo: no confirmado; no hay instrucciones de despliegue en GPU ni benchmarks de latencia.
- Opciones de despliegue: no se reivindica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con la librería Transformers. Solo existe `load_checkpoint_cpu.py`, un loader nativo estricto que carga y verifica pesos, tokenizador e IDs de prompt en CPU y **no genera texto**.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad stack | Rendimiento de referencia |
|---|---:|---:|---|---|---|
| Rockso 1.85B U8 | 1.846.878.764 | 2.048 | no disponible | solo loader nativo del autor | GSM8K 82,64 %; MATH 57,12 %; HumanEval 64,63 %; MMLU 55,34 % |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría; no se han facilitado métricas de terceros para contrastar.

## Limitaciones y advertencias
- Licencia no documentada: no puede asumirse uso comercial ni redistribución sin consultar explícitamente al autor.
- Sin soporte de stack estándar: no existe integración con Transformers, vLLM, llama.cpp u Ollama; el autor afirma que no reclama dicha compatibilidad. Desplegar en producción exigiría portar la arquitectura y el tokenizador.
- El loader publicado (`load_checkpoint_cpu.py`) solo valida en CPU y no genera texto; la inferencia requiere código adicional no incluido en la ficha.
- Contexto muy corto (2.048 tokens): inadecuado para documentos largos o conversaciones multi-turno extensas; en la propia evaluación de DROP se descartaron 57 prompts por desbordar la ventana.
- Sensibilidad al contrato de prompt: es obligatorio usar los marcadores específicos (IDs 2, 4, 9 y 5), codificar todo el prompt como prefijo bidireccional y detener la generación en `<|box_end|>` (ID 7), no en EOS (ID 1). El autor advierte explícitamente de no sustituir por formato genérico estilo Qwen.
- No es reanudable para entrenamiento: el export omite estado de optimizador y RNG.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de calibración; el modelo es de 1,85B y su MMLU del 55,34 % sugiere conocimiento factual limitado.
- Sesgos: no se documenta análisis de sesgos ni composición demográfica de los datasets.
- Idiomas: no disponibles; no se garantiza calidad fuera del idioma o idiomas de entrenamiento.
- Autenticidad de resultados: los propios benchmarks son autoinformados, aunque hay verificación por checksums de que los pesos evaluados coinciden byte a byte con los publicados; el autor advierte que dependen de prompt, subconjunto y protocolo de scoring.
- BFCL y otros resultados de código no equivalen a evaluadores oficiales (no se usó EvalPlus o leaderboards oficiales).
- Peso del repositorio: 62,8 GB, gran parte probablemente dedicada a checkpoints previos, lo que encarece el ancho de banda de descarga si no se seleccionan archivos específicos.

## Enlaces
- Hugging Face: https://huggingface.co/drrockso72/rockso1.85b_checkpoints
- Paper arXiv 2605.20613: https://arxiv.org/abs/2605.20613
- Paper arXiv 2608.05148: https://arxiv.org/abs/2608.05148
- Dataset sapientinc/hrm-text-rsi-sampled-20260923: https://huggingface.co/datasets/sapientinc/hrm-text-rsi-sampled-20260923
- Dataset reasoning-core/procedural-pile: https://huggingface.co/datasets/reasoning-core/procedural-pile
