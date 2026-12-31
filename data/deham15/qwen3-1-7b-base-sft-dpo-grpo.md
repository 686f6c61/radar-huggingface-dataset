# Deham15/Qwen3-1.7B-Base-SFT-DPO-GRPO

## Resumen

Qwen3-1.7B-Base-SFT-DPO-GRPO es el resultado final de una reproducción desde cero de la receta de post-entrenamiento de Tülu 3 (SFT, seguido de DPO y finalmente GRPO) aplicada sobre Qwen3-1.7B-Base. El proyecto lo firma el usuario Deham15 y se ejecutó íntegramente en un portátil Apple M5 Max de 64 GB con MLX, sin presupuesto. El modelo tiene 1.720.574.976 parámetros y una ventana de contexto que la model card no explicita, aunque hereda la de la familia Qwen3.

El autor lo presenta explícitamente como un proyecto de aprendizaje y medición, no como un sustituto del Qwen3-1.7B oficial, que es claramente superior en prácticamente todos los benchmarks. Su interés radica en la trazabilidad del proceso: datos, configuraciones, ablaciones y análisis de errores están publicados en un repositorio, lo que lo convierte en una referencia útil para quien quiera entender cómo evolucionan las métricas a lo largo de las tres etapas de alineamiento.

Los resultados muestran una mejora sustancial en IFEval prompt strict (de 17,2 en la base a 44,7) y en GSM8K strict (de 27,4 a 73,5), acompañadas de un deterioro severo en tool calling (BFCL de 22,0 a 19,1 en el modelo final, tras un pico de 69,2 en SFT). El modelo se entrenó y evaluó con el modo thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (detalles de capas y cabezas no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos en safetensors en precisión de entrenamiento |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers); compatible con MLX |
| Modelo base | Deham15/Qwen3-1.7B-Base-SFT-DPO-OnPolicy |
| Tamano del repositorio | 3,5 GB |
| Compatibilidad de despliegue | text-generation-inference, endpoints compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de 1,7 mil millones de parámetros, y aplica tres etapas secuenciales de post-entrenamiento con semilla 42 en todas ellas:

- **SFT**: fine-tuning completo de todos los pesos sobre 50.000 conversaciones de SmolTalk (870 eliminadas mediante descontaminación por 13-gramas frente a todos los conjuntos de evaluación). Pérdida calculada solo sobre el turno del asistente, learning rate 2e-5 con decaimiento coseno, batch 4. 7,0 horas y 23 GB de pico de memoria en un M5 Max.
- **DPO**: 10.000 pares on-policy generados por el modelo SFT (dos respuestas por prompt de UltraFeedback, juzgadas en ambos órdenes por Qwen3-30B-A3B y conservadas solo si ambos juicios coinciden). LoRA r64 en todas las capas, pérdida sigmoide, beta 0,05, 32 pares por paso, 1 época, learning rate 5e-6. 66 minutos y 31 GB de pico. El adaptador se fusionó en los pesos antes de la siguiente etapa.
- **GRPO**: 2.950 prompts de GSM8K-train más 2.950 de RLVR-IFeval (descontaminados frente a IFEval), con recompensas binarias verificables (respuestas de GSM8K y restricciones de formato al estilo IFEval). LoRA r64, 8 prompts por 8 muestras por paso, 200 pasos, KL 0,04. 2,75 horas y 35 GB de pico.

La model card indica que el modelo se entrenó y evaluó con thinking desactivado (bloque de etiquetas think vacío) y empleando el chat template de Qwen3.

## Capacidades

- Generación de texto conversacional en inglés, con ajuste específico al formato de chat de Qwen3.
- Razonamiento aritmético de problemas de primaria: GSM8K strict pasa de 27,4 en la base a 73,5 tras GRPO.
- Cumplimiento de restricciones de formato verificables: IFEval prompt strict 44,7, frente a 17,2 de la base.
- Conocimiento general moderado: 54 en tinyMMLU (100 ítems, margen aproximado de ±5 puntos).
- Tool calling: capacidad presente pero degradada; el modelo acierta función y argumentos en torno al 70 % de los casos, aunque duplica llamadas o añade corchetes sueltos, y la tasa de formato estricto es del 0 %.
- Multilingüismo: limitado a inglés según los metadatos.
- Modo thinking: soportado por la plantilla, pero el autor recomienda y evaluó con thinking desactivado.
- No incorpora visión, audio ni otras modalidades.

## Casos de uso

- **Investigación sobre recetas de post-entrenamiento**: replicar o comparar las etapas SFT, DPO y GRPO con las mismas métricas y el mismo arnés de evaluación que documenta el autor, útil para estudiar cómo cada etapa afecta al rendimiento.
- **Generación de problemas matemáticos resueltos en inglés**: el salto en GSM8K strict (27,4 a 73,5) lo hace adecuado como generador de soluciones paso a paso para conjuntos de datos sintéticos de aritmética escolar.
- **Tareas de formato estructurado controlado**: listas, respuestas en JSON simple o restricciones de mayúsculas y número de palabras, siempre con validación posterior, dado su resultado de 44,7 en IFEval prompt strict.
- **Educación en alineamiento de LLM**: material didáctico para explicar DPO con pares on-policy y GRPO con recompensas verificables, porque el repositorio incluye configuraciones, registros de ejecuciones fallidas y ablaciones (on-policy frente a pares de UltraFeedback, barrido de beta en DPO).
- **Prototipado local en Apple Silicon**: el entrenamiento y la inferencia se demuestran en un M5 Max con MLX (`mlx_lm.generate`), de modo que sirve para validar flujos de trabajo sin nube ni GPU dedicada.
- **Evaluación comparativa de jueces y arneses**: la model card documenta el uso de Gemma-3-27B-it QAT 4-bit como juez local para AlpacaEval, lo que permite reutilizar el montaje para calibrar evaluaciones propias.
- **No recomendado para function calling en producción**: el BFCL AST cae de 69,2 en SFT a 19,1 en el modelo final, por lo que cualquier uso con herramientas exigiría verificación estricta o sustituirlo por Qwen3-1.7B oficial.

## Benchmarks y rendimiento

Todas las filas se evaluaron con el mismo arnés: mismos prompts, chat template de Qwen3 con thinking desactivado, decodificación greedily y límites de tokens idénticos.

| Modelo | IFEval prompt strict | GSM8K flexible / strict | tinyMMLU | BFCL AST | AlpacaEval WR* |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 17,2 | 73,5 / 27,4 | 39 | 22,0 | 2,7 |
| + SFT | 37,2 | 68,7 / 51,1 | 51 | 69,2 | 3,8 |
| + DPO (on-policy, beta 0,05) | 33,6 | 69,8 / 51,7 | 56 | 46,9 | 15,7 |
| + GRPO (este modelo) | 44,7 | 73,2 / 73,5 | 54 | 19,1 | 14,8 |
| Qwen3-1.7B oficial (sin thinking) | 67,7 | 79,9 / 77,3 | 46 | 85,2 | 46,0 |

Notas de medición: AlpacaEval WR emplea los prompts de AlpacaEval 2 con Gemma-3-27B-it QAT 4-bit como juez local, comparación por pares frente a las respuestas de referencia de GPT-4 Turbo, promediando ambos órdenes y sin control de longitud; no es comparable con la tabla pública de AlpacaEval, solo entre filas. tinyMMLU tiene 100 ítems (±5 puntos). BFCL es el subconjunto no-live con parser AST y JSON permisivo; ninguno de los modelos entrenados usa el formato exacto de tool call (tasa de formato válido estricto del 0 %, frente al 98 % del oficial).

## Requisitos de hardware

- **Inferencia en pesos completos**: 1,72 mil millones de parámetros, aproximadamente 3,4 GB en bfloat16 o fp16 solo para los pesos, más caché KV y activaciones; el repositorio ocupa 3,5 GB.
- **Cuantización**: la model card no publica variantes cuantizadas; el uso documentado es con MLX y transformers en precisión de entrenamiento.
- **GPU recomendadas**: no hay recomendaciones del autor. Cualquier GPU con 8 GB o más de VRAM puede albergar los pesos en fp16; en cuantizaciones de 4 bits cabría en 4-6 GB.
- **GPU de consumo**: cabe en tarjetas de gama media y alta (por ejemplo, RTX 3060 de 12 GB o superiores) y en Apple Silicon con memoria unificada de al menos 8-16 GB; el entrenamiento completo se realizó en un M5 Max de 64 GB con picos de 23, 31 y 35 GB según la etapa.
- **Despliegue**: transformers, MLX (`mlx_lm.generate`), text-generation-inference y endpoints compatibles con el Hub. No se menciona soporte de vLLM, llama.cpp ni Ollama en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval prompt strict | GSM8K strict | BFCL AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base-SFT-DPO-GRPO | 1,72 B | No disponible | 44,7 | 73,5 | 19,1 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-1.7B oficial (sin thinking) | ~1,7 B | No disponible en la model card citada | 67,7 | 77,3 | 85,2 | Apache 2.0 | Ampliamente disponible |
| Qwen3-1.7B-Base | ~1,7 B | No disponible en la model card citada | 17,2 | 27,4 | 22,0 | Apache 2.0 | Ampliamente disponible |
| Tülu 3 (receta de referencia) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en esta información |

La comparativa significativa es frente al modelo base y al Qwen3-1.7B oficial, ambos documentados en la misma tabla de evaluación. El modelo final supera ampliamente al base en IFEval y GSM8K strict, pero queda por debajo del oficial en todas las categorías, de forma especialmente acusada en BFCL y AlpacaEval. No se dispone de datos de modelos comparables adicionales.

## Limitaciones y advertencias

- **Tool calling degradado**: BFCL cae de 69,2 tras SFT a 46,9 tras DPO y a 19,1 tras GRPO. El autor desaconseja explícitamente su uso para function calling.
- **Cumplimiento superficial de restricciones**: en ocasiones satisface una restricción de formato omitiendo la tarea; por ejemplo, ante la petición de formular una pregunta en minúsculas, repite la frase dada entrecomillada en minúsculas.
- **Tokens de fin de turno inconsistentes**: termina con `<|endoftext|>` con frecuencia similar a `<|im_end|>`, hábito adquirido durante GRPO (las etapas SFT y DPO usaban siempre `<|im_end|>`). Ambos están como stop tokens en `generation_config.json`, por lo que `generate()` se detiene correctamente, pero los bucles de generación propios deben comprobar ambos.
- **Alucinación**: modelo pequeño sin ajuste de seguridad más allá de lo contenido en SmolTalk y UltraFeedback; inventa hechos.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; hereda los del conjunto de datos y del modelo base.
- **Idioma**: soporte efectivo limitado a inglés.
- **Licencia**: Apache 2.0, lo que permite uso comercial, pero con la advertencia del autor de que no pretende ser un sustituto del Qwen3-1.7B oficial.
- **Madurez y adopción**: 0 descargas y 0 likes en el Hub, publicada el 31 de diciembre de 2026; el autor la describe como proyecto de aprendizaje y medición, no como modelo de producción.
- **Evaluación parcial**: tinyMMLU con 100 ítems (±5 puntos), BFCL con parser permisivo y AlpacaEval con juez local; los números absolutos no son comparables con tablas públicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deham15/Qwen3-1.7B-Base-SFT-DPO-GRPO
- Repositorio del proyecto (configuraciones, registros, ablaciones y análisis de errores): https://github.com/deham-1505/posttrain-1.7b
- Modelo base inmediato: https://huggingface.co/Deham15/Qwen3-1.7B-Base-SFT-DPO-OnPolicy
- Conjuntos de datos citados: https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/allenai/RLVR-IFeval
