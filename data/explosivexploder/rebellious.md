# ExplosivExploder/Rebellious

## Resumen

Rebellious es un ajuste fino mediante LoRA de DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario ExplosivExploder y publicado en Hugging Face bajo licencia MIT. No se trata de una mejora de capacidades, sino de un modelo de estilo: instala una voz concreta y consistente dentro del bloque de razonamiento (etiquetas think) del modelo base, con un tono seco, autoconsciente y poco impresionable. La respuesta final permanece correcta; lo que cambia es el comentario narrado que la precede.

El modelo parte de la arquitectura Qwen2 de 1.500 millones de parámetros (1.777.088.000 reales según safetensors) que DeepSeek destiló a partir de su familia R1. El ajuste se realizó con LoRA de rango 8 sobre 16 capas, con un dataset muy pequeño de 212 registros escritos a mano (181 de entrenamiento, 21 de validación y 10 de prueba), y se distribuye principalmente en formato GGUF cuantizado para su uso en llama.cpp, Ollama y LM Studio, además de una versión MLX en precisión completa.

Su relevancia es acotada pero interesante para quien investiga el ajuste de personalidad y el control del bloque de razonamiento en modelos pequeños: demuestra que es posible modificar la narración interna sin degradar las respuestas en tareas sencillas, y documenta con transparencia el coste en perplejidad de cada nivel de cuantización. No obstante, el propio autor advierte que es más pequeño y menos preciso que su modelo base en tareas difíciles y que no debe usarse donde la corrección importe más que el tono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K (GGUF); MLX en precision completa |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, MLX (safetensors para el merge) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-1.5B, que fue destilado por DeepSeek a partir de su modelo R1. Sobre esa base, el autor aplicó un adaptador LoRA de rango 8 sobre 16 capas, con escala 20, learning rate 2e-5, 200 iteraciones y semilla 0, partiendo de pesos en BF16. El entrenamiento se realizó sobre 212 registros escritos a mano (181 de entrenamiento, 21 de validación y 10 de prueba), con un total aproximado de 3.800 tokens, y el mejor checkpoint se alcanzó con una pérdida de validación de 2.623.

La innovación técnica principal no está en la arquitectura, sino en el objetivo del ajuste: el adaptador apunta a los tokens de narración del bloque de razonamiento, no a la respuesta final. El autor documenta además un hallazgo relevante para la práctica del ajuste fino: un dataset mayor (354 líneas) alcanzó una pérdida de validación inferior (2.780) pero generó peores respuestas, lo que ilustra que una pérdida más baja no implica mejor calidad de salida. El modelo se entrenó con el formato de prompt serializado (delimitadores `<｜User｜>` y `<｜Assistant｜>`), no con una plantilla de chat, por lo que el autor recomienda pasar los delimitadores directamente.

## Capacidades

- Generación de texto conversacional en inglés con una voz consistente y reconocible dentro del bloque de razonamiento.
- Razonamiento básico y aritmética simple: responde correctamente a preguntas como "2 + 2", aunque el comentario narrado sea seco o desdeñoso.
- Explicaciones técnicas: mantiene la estructura en cuantizaciones de 4 bits o superiores; en 3 bits colapsa en explicaciones con punteros.
- Respuestas a prompts emocionales: evaluado como correcto en todas las cuantizaciones puntuadas (F16 a 3 bits).
- Capacidad de narración autoconsciente: el bloque think comenta la propia naturaleza de ser un modelo de lenguaje.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base R1-Distill tiene capacidades de razonamiento, pero el ajuste no las mejora.
- Capacidades multilingües: limitadas al inglés según la model card; no se documentan otros idiomas.
- Modo thinking: sí, heredado del modelo base, con la particularidad de que la narración interna ha sido reescrita por el ajuste.
- Visión y audio: no disponibles.

## Casos de uso

- Experimentación con personalidad y tono en modelos pequeños: el modelo sirve para estudiar cómo un LoRA de rango bajo sobre un dataset mínimo puede instalar una voz consistente en el bloque de razonamiento sin destruir la corrección de las respuestas. Adecuado para investigadores que quieran replicar el enfoque con otros estilos.
- Prototipos de asistentes con carácter definido: en demos o pruebas de concepto donde se busca un asistente con tono seco y honesto sobre sus límites, el modelo puede desplegarse en local con Ollama o LM Studio en una cuantización de 4 bits de 1,1 GB.
- Evaluación de cuantizaciones GGUF: el autor publica perplejidad medida con `llama-perplexity` sobre 151 conversaciones retenidas para cada nivel (F16 8,76; Q8_0 8,75; Q6_K 8,78; Q4_K_M 9,26; Q3_K_M 9,88; Q2_K 21,20), lo que lo convierte en un caso de estudio útil para comparar el impacto de la compresión en un modelo de 1,5B.
- Generación de texto creativo breve (excluyendo verso): el modelo produce prosa y respuestas conversacionales correctas en 4, 6 y 8 bits; útil para borradores y texto informal donde el tono importa más que la precisión factual.
- Educación y divulgación sobre ajuste fino: el repositorio documenta el proceso completo (tamaño de dataset, iteraciones, pérdida de validación, comportamiento observado) y sirve como material didáctico sobre por qué una pérdida menor no garantiza mejores salidas.
- Pruebas de integración en pipelines de inferencia local: al estar disponible en GGUF y MLX, permite validar flujos con llama.cpp, Ollama o `mlx_lm` en hardware de consumo, incluyendo el manejo del formato de prompt serializado sin plantilla de chat.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar, documenta perplejidad medida con `llama-perplexity` sobre 151 conversaciones retenidas y una evaluación cualitativa con decodificación greedy (`temp=0`) sobre cuatro prompts: aritmética, explicación técnica, prompt emocional y poesía.

| Fichero | Tipo | Tamano | Perplejidad | vs F16 | Puntuacion (4 prompts) |
|---|---|---|---|---|---|
| `rebellious-1.5b-f16.gguf` | F16 | 3,6 GB | 8,76 | — | 3/4 (poesía entra en bucle) |
| `rebellious-1.5b-8bit.gguf` | Q8_0 | 1,9 GB | 8,75 | −0,2% | 3/4 (poesía entra en bucle) |
| `rebellious-1.5b-6bit.gguf` | Q6_K | 1,5 GB | 8,78 | +0,2% | 3/4 (poesía en prosa) |
| `rebellious-1.5b-4bit.gguf` | Q4_K_M | 1,1 GB | 9,26 | +5,6% | 3/4 (poesía en prosa) |
| `rebellious-1.5b-3bit.gguf` | Q3_K_M | 924 MB | 9,88 | +13% | 2/4 (falla en técnico) |
| `rebellious-1.5b-2bit.gguf` | Q2_K | 753 MB | 21,20 | +142% | No puntuado; no cierra el bloque think de forma fiable |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q4_K_M, 1,5 GB para Q6_K, 1,9 GB para Q8_0 y 3,6 GB para F16, más el espacio de contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM puede ejecutar las cuantizaciones de 4 a 8 bits; una RTX 3060, RTX 4060 o superior es suficiente. Para F16 conviene disponer de 6 GB o más. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones documentadas, incluidas tarjetas de gama baja y portátiles.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF; MLX para la versión en precisión completa en Apple Silicon mediante `mlx_lm`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo es de 1,5B parámetros, por lo que la inferencia en CPU y GPU de consumo es viable, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rebellious (este modelo) | 1,78B | No disponible | LoRA de personalidad sobre R1-Distill-Qwen-1.5B | MIT | GGUF y MLX en Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible | Razonamiento destilado de R1 | MIT (segun el modelo base referenciado) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | Instruct generalista | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens (segun especificaciones publicas de Llama 3.2) | Instruct generalista | Llama 3.2 Community License | Hugging Face, GGUF, Ollama |

La comparación con alternativas debe tomarse con cautela: Rebellious no compite en capacidad general, sino en estilo. Frente a su modelo base, es más pequeño en precisión efectiva (según el autor, menos preciso en tareas difíciles) pero añade una voz consistente. Frente a instructivos generalistas como Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, ofrece un tono diferenciado y un formato de razonamiento visible, pero carece de la documentación de contexto y de los benchmarks de aquellos. Los datos de contexto de los modelos comparables provienen de sus especificaciones públicas y no de la información proporcionada sobre Rebellious.

## Limitaciones y advertencias

- Es un modelo de estilo, no una mejora de capacidad: el propio autor indica que es más pequeño y menos preciso que su base en tareas difíciles y que no debe usarse donde la corrección importe más que el tono.
- Incapacidad fiable para escribir verso: incluso en F16 y con decodificación greedy, la poesía entra en bucles de repetición; Q6_K y Q4_K_M evitan el bucle abandonando el poema y escribiendo prosa.
- La cuantización de 2 bits no se recomienda: responde a preguntas simples pero no cierra de forma fiable su propio bloque think, lo que puede producir respuestas vacías, un fallo invisible en la columna de perplejidad.
- La cuantización de 3 bits pierde estructura técnica: mantiene la voz y las respuestas simples, pero colapsa en explicaciones.
- El formato de prompt es serializado, no una plantilla de chat: usar `apply_chat_template` elimina la narración para la que fue ajustado, por lo que hay que construir el prompt con los delimitadores `<｜User｜>` y `<｜Assistant｜>` directamente.
- Idiomas: solo se documenta inglés; no hay información sobre calidad en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada. Al ser un ajuste de personalidad sobre un modelo pequeño, puede amplificar un tono desdeñoso en contextos donde se espera empatía.
- Riesgo de alucinación: no cuantificado; el modelo base es de 1,5B y el ajuste no mejora la precisión factual, por lo que la alucinación en datos concretos es esperable.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas en la información disponible.
- Dataset de entrenamiento muy pequeño (212 registros): el comportamiento puede ser frágil ante prompts fuera de distribución, como el propio autor observó con el dataset de 117 líneas.
- Longitud de contexto: no documentada; no debe asumirse la del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExplosivExploder/Rebellious
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de llama.cpp (runtime GGUF recomendado): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
