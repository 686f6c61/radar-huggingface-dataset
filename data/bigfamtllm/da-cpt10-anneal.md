# BigFamTLLM/da-cpt10-anneal

## Resumen

NORKI-da (identificador interno `da-cpt10-anneal`) es un modelo de lenguaje base de 2,12 mil millones de parámetros especializado en noruego bokmål y nynorsk. Lo desarrolla el equipo BigFamTLLM en el marco del proyecto de la asignatura IN5640 de la Universidad de Oslo (otoño de 2026). Su particularidad es la ruta de entrenamiento: parte de un modelo originalmente danés que nunca había visto noruego, al que se le sustituye el tokenizador por uno noruego (BPE de 32.000 tokens) y se le somete a un preentrenamiento continuado con 26.480 millones de tokens en noruego, seguido de una fase de annealing.

El modelo emplea la arquitectura Qwen3 con 36 capas, tamaño oculto de 2.176, 34 cabezas de atención (17 cabezas KV) y embeddings atados, con una longitud de contexto de 4.096 tokens y precisión bfloat16. Forma parte de una familia de tres modelos NORKI que comparten arquitectura, tokenizador, datos y proceso de annealing, diferenciándose únicamente en el punto de partida: entrenamiento desde cero (NORKI-no), adaptación desde un modelo multilingüe con un 80 % de inglés (NORKI-ml) y adaptación desde danés (este modelo).

Es relevante porque demuestra empíricamente que la adaptación de un modelo de una lengua germánica cercana (danés) al noruego es competitiva frente al entrenamiento desde cero con el mismo presupuesto de tokens, con la ventaja de reutilizar 26.000 millones de tokens ya procesados en danés. Es un modelo exclusivamente preentrenado, sin ajuste por instrucciones ni alineamiento por preferencias, pensado como base para completar texto, evaluación por verosimilitud y ajuste fino posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (36 capas, hidden size 2.176, 34 cabezas de atención, 17 cabezas KV, embeddings atados) |
| Parametros totales | 2.115.305.088 (2,12B; 2,05B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bfloat16, safetensors) |
| Idiomas soportados | noruego (bokmål y nynorsk); etiquetas de idioma: da, no, nb, nn |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Tokenizador | BPE noruego, 32.000 tokens |
| Precision de entrenamiento | bfloat16 |
| Tokens noruegos vistos | 26,48B |
| Tokens previos (danes) | 26,0B antes de la adaptación |
| Tamano del repositorio | 4,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3: un transformer decoder-only de 36 capas con tamaño oculto de 2.176, 34 cabezas de atención con 17 cabezas KV (GQA) y embeddings atados entre entrada y salida. La ruta de entrenamiento consta de tres fases diferenciadas. Primero, el modelo original danés acumuló 26.000 millones de tokens en danés. Después se reemplazó su tokenizador por uno noruego de tipo BPE con 32.000 tokens y se realizó un preentrenamiento continuado con el presupuesto completo de noruego: 26.480 millones de tokens. Finalmente, se aplicó una fase corta de annealing, igual que en los otros dos modelos de la familia, para estabilizar la distribución final.

No hubo ajuste supervisado por instrucciones, ni RLHF, ni DPO, ni GRPO, ni ninguna forma de alineamiento por preferencias. Tampoco se aplicó ajuste de seguridad. Los datos de entrenamiento proceden de texto web en noruego, aunque la model card no detalla la composición exacta del corpus. La innovación metodológica del proyecto es la comparación controlada de tres rutas de adaptación (desde cero, desde multilingüe y desde danés) con idéntico tokenizador, datos y annealing, lo que permite aislar el efecto del punto de partida.

## Capacidades

- Generación y continuación de texto en noruego bokmål y nynorsk.
- Evaluación de verosimilitud de texto noruego (scoring), útil para filtrar o clasificar documentos.
- Aprendizaje en contexto y few-shot prompting: la model card indica que se evaluó con 0 y 1 disparos y que rinde mejor con ejemplos previos que con instrucciones.
- Comprensión lectora extractiva: mejor F1 en 1-shot (0,284) que los otros dos modelos de la familia.
- Corrección ortográfica implícita: mejor precisión en la tarea NCB (0,858 en 0-shot, 0,879 en 1-shot).
- Completado de expresiones idiomáticas (NorIdiom): 0,254 em en bokmål y 0,488 em en nynorsk en 0-shot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo base sin instrucciones.
- Multilingüismo limitado: solo noruego (y etiquetas que incluyen danés por su origen); no se documenta competencia en otras lenguas.

## Casos de uso

- Punto de partida para ajuste fino por instrucciones: al ser un modelo base de 2,1B con 26,5B de tokens noruegos, sirve como inicialización para SFT y DPO propios, tal y como los autores señalan como siguiente paso natural.
- Completado de texto en aplicaciones editoriales: el modelo continúa documentos noruegos de forma coherente; se usaría con `max_new_tokens` fijado y revisión humana, por ejemplo para autocompletar borradores de noticias o informes.
- Scoring y filtrado de corpus noruegos: calcular la log-verosimilitud de frases permite descartar texto de baja calidad o mal traducido en pipelines de limpieza de datos.
- Evaluación de modelos y benchmarks: sirve como referencia base (baseline) en NorEval para comparar futuras adaptaciones al noruego con la misma arquitectura y tokenizador.
- Corrección ortográfica y normalización: su buen resultado en NCB (0,879 en 1-shot) lo hace útil como componente de verificación de ortografía en bokmål y nynorsk dentro de herramientas de edición.
- Investigación sobre transferencia entre lenguas: permite estudiar cuánto conocimiento se transfiere del danés al noruego y qué se pierde al cambiar el tokenizador, con los otros dos modelos NORKI como control.
- Clasificación por perplejidad en 1-shot: tareas de elección múltiple puntuadas por log-likelihood, por ejemplo para etiquetar preguntas de comprensión lectora en conjuntos como NorQuAD.

## Benchmarks y rendimiento

Resultados de NorEval 1.1 con LM Evaluation Harness, media sobre todas las variantes de prompt (tabla 9 del informe del proyecto). Negrita: mejor de los tres modelos NORKI.

| Grupo de tarea | Metrica | Shots | NORKI-no | NORKI-ml | NORKI-da |
|---|---|---|---|---|---|
| Ortografía (NCB) | acc | 0 | 0,844 | 0,843 | **0,858** |
| Comprensión lectora (NorQuAD) | F1 | 0 | **0,241** | 0,240 | 0,224 |
| Conocimiento del mundo, bokmål | acc | 0 | 0,298 | **0,304** | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 0 | 0,311 | **0,323** | 0,319 |
| Modismos, bokmål (NorIdiom) | em | 0 | 0,232 | **0,271** | 0,254 |
| Modismos, nynorsk (NorIdiom) | em | 0 | 0,452 | **0,537** | 0,488 |
| Ortografía (NCB) | acc | 1 | 0,875 | 0,861 | **0,879** |
| Comprensión lectora (NorQuAD) | F1 | 1 | 0,236 | 0,268 | **0,284** |
| Conocimiento del mundo, bokmål | acc | 1 | 0,300 | 0,301 | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 1 | 0,323 | **0,326** | 0,323 |
| Modismos, bokmål (NorIdiom) | em | 1 | 0,276 | **0,305** | 0,286 |
| Modismos, nynorsk (NorIdiom) | em | 1 | 0,539 | **0,598** | 0,551 |
| Suite de robustez, limpia | acc_norm | - | 0,376 | **0,407** | 0,399 |

En robustez, el modelo obtiene 0,399 sobre preguntas limpias y pierde 0,044 de media bajo perturbación (erratas, omisión de æ/ø/å, nynorsk, sueco, danés, inglés, frase irrelevante y pista engañosa). Casi toda la pérdida proviene de la pista engañosa (-0,310); las erratas y las palabras de lenguas vecinas apenas afectan. Sobre las 12 celdas de NorEval, los dos modelos adaptados nunca son significativamente peores que el entrenado desde cero, y el multilingüe es significativamente mejor en 5.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 4,3 GB solo para pesos (2,12B × 2 bytes), más overhead de activaciones y caché KV; con contexto completo de 4.096 tokens y lote pequeño, el consumo práctico ronda 6-8 GB.
- En cuantización de 8 bits: aproximadamente 2,2 GB de pesos; en 4 bits, aproximadamente 1,2 GB. La model card no publica versiones GGUF ni cuantizadas, por lo que habría que generarlas.
- GPU recomendadas: cabe con holgura en una RTX 4090 (24 GB) y en una RTX 3090; también en GPUs de 8-12 GB con cuantización. Para despliegue en producción con lotes grandes, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más en bfloat16 y lote 1, y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (referencia), text-generation-inference (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ruta | NorEval (referencia) | Licencia |
|---|---|---|---|---|---|
| NORKI-da (este) | 2,12B | 4.096 | Danés → noruego | NCB 1-shot 0,879; NorQuAD 1-shot F1 0,284 | no disponible |
| NORKI-no | 2,12B | 4.096 | Desde cero | NCB 1-shot 0,875; NorQuAD 1-shot F1 0,236 | no disponible |
| NORKI-ml | 2,12B | 4.096 | Multilingüe (80 % inglés) → noruego | NCB 1-shot 0,861; NorQuAD 1-shot F1 0,268 | no disponible |

Los tres comparten arquitectura, tokenizador, datos y annealing, por lo que son intercambiables en cualquier script. NORKI-da destaca en ortografía y comprensión lectora en 1-shot; NORKI-ml es el mejor en modismos y robustez limpia; NORKI-no es el mejor en comprensión lectora 0-shot. No se dispone de comparación con modelos noruegos externos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un chatbot: continúa texto en lugar de seguir instrucciones; usado como asistente conversacional rinde mal.
- No tiene plantilla de chat y a menudo no se detiene por sí solo; es obligatorio fijar `max_new_tokens`.
- Sin ajuste de seguridad: entrenado con texto web, puede generar contenido falso, sesgado u ofensivo.
- Conocimiento del mundo muy débil: en las tareas de NorEval queda solo unos puntos por encima del azar (0,304 en bokmål, 0,319 en nynorsk), por lo que cualquier dato factual debe tratarse como no verificado.
- Alta vulnerabilidad a pistas engañosas: pierde 0,310 puntos con una sugerencia errónea en la pregunta, mucho más que con erratas o cambios de lengua.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a noruego; no se documenta rendimiento en otras lenguas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Tamaño modesto (2,1B parámetros, 26,5B tokens noruegos) frente a los modelos abiertos actuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BigFamTLLM/da-cpt10-anneal
- Modelo base: https://huggingface.co/BigFamTLLM/da-cpt10
- NORKI-no: https://huggingface.co/BigFamTLLM/NORKI-no
- NORKI-ml: https://huggingface.co/BigFamTLLM/NORKI-ml
- Informe del proyecto BigFamTLLM (IN5640, Universidad de Oslo): no disponible como enlace directo en la información proporcionada
- NorEval: no disponible como enlace directo en la información proporcionada
- LM Evaluation Harness: no disponible como enlace directo en la información proporcionada
