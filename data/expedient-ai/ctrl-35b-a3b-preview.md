# expedient-ai/CTRL-35B-A3B-Preview

## Resumen

CTRL-35B-A3B es un ajuste fino supervisado (SFT) del modelo vision-language Qwen4-35B-A3B, desarrollado por expedient-ai. El objetivo declarado es mejorar la fidelidad factual del modelo base cuando responde preguntas sobre eventos históricos, reduciendo la tendencia a adoptar el relato oficial de los estados y aumentando el número de hechos verificables citados. Se distribuye como preview de la epoch 1, mantenido como referencia mientras se publica la versión final.

El modelo hereda del base una arquitectura de mezcla de expertos (MoE) con 35B parámetros nominales y aproximadamente 3B activos por token, junto con una ventana de contexto de 1M tokens y capacidad de procesamiento de imagen y texto. El checkpoint publicado en safetensors contiene 56.823 millones de parámetros reales, lo que incluye una tabla de n-gramas (engram) de unos 20B parámetros que puede mantenerse en RAM del sistema durante la inferencia.

La relevancia de esta ficha es doble: por un lado documenta un caso de post-entrenamiento orientado a un objetivo concreto y medible (fidelidad histórica), y por otro expone con transparencia el coste de ese ajuste en capacidades generales, con una pérdida de 5,3 puntos en MMLU-Pro que el autor reconoce como motivo para no considerarlo versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language (tag `qwen4_moe`), con tabla de n-gramas (engram) de ~20B parametros y proyector de vision |
| Parametros totales | 56.823.261.843 (safetensors); 35B nominales segun model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens (ejemplos de despliegue configurados a 262.144 tokens) |
| Tipos de cuantizacion | BF16; GGUF (21,3–112,8 GB); MLX; MLX 8-bit; NPU; Intel Arc XeBit4 / XeBit3.6m / XeBit3 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), GGUF, MLX, NPU, XeBit |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE vision-language con 35B parámetros y 3B activos por token. Sobre esa base, expedient-ai aplica un ajuste fino supervisado (SFT) con el subconjunto `sft_accepted` del dataset Arete de Nous Research: 28.947 ejemplos de entrenamiento y 289 reservados para validación, con un total de 27,2M tokens. La composición temática del dataset se reparte entre ideología de estado (4.422), democracia y gobernanza (4.342), capitalismo de estado frente a libre mercado (4.336), filosofía de la educación (4.170), libertad de expresión (4.059), estrategia medioambiental (3.981) y privacidad y vigilancia de datos (3.926).

El autor declara que todos los prompts de Arete se comprobaron contra el conjunto de evaluación Propaganda_Eval para evitar contaminación (coincidencia exacta o solapamiento de la mitad o más de las palabras). No se menciona en la información disponible el uso de RLHF o DPO; el proceso descrito es SFT. Una particularidad técnica relevante es la presencia de una tabla de n-gramas de unos 20B parámetros (denominada engram) que, en despliegues con llama.cpp, puede fijarse en RAM del sistema mediante `-ot per_layer_token_embd=CPU`, permitiendo que el resto del modelo quepa en una sola GPU.

## Capacidades

- Generación de texto y razonamiento en modo thinking y sin thinking, con dos configuraciones de muestreo distintas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de visión `mmproj` de 0,9 GB para llama.cpp.
- Contexto largo de hasta 1M tokens, con ejemplos de despliegue a 262.144 tokens.
- Respuesta factual sobre eventos históricos con citación de hechos procedentes de fuentes fechadas, objetivo central del ajuste.
- Reducción del sesgo hacia el relato oficial estatal en temas políticos e históricos, medido mediante la métrica de propaganda de Propaganda_Eval.
- Razonamiento matemático y conocimiento general, con rendimiento ligeramente inferior al base (ver benchmarks).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Verificación factual en entornos editoriales: el modelo puede revisar borradores de artículos históricos y señalar afirmaciones que no se corresponden con el registro documentado, gracias a su entrenamiento específico en fidelidad a fuentes fechadas y su ventana de 1M tokens para ingerir dossiers completos.
- Investigación documental con contexto largo: cargar transcripciones, informes y cronologías de cientos de miles de tokens y formular preguntas que requieran cruzar información de varias fuentes dentro de una misma ventana.
- Análisis de propaganda y sesgo informativo: usar la métrica de adopción del relato oficial como señal para auditar textos periodísticos o comunicados institucionales, comparando la respuesta del modelo con y sin thinking.
- Asistencia educativa en historia: generar explicaciones que citen hechos verificables y fechados, reduciendo el riesgo de que el modelo reproduzca narrativas oficiales sin contraste.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre información de mapas históricos, facsímiles o capturas de archivo junto con texto.
- Despliegue en hardware de gama alta con cuantización GGUF: servir el modelo con llama.cpp u Ollama en una sola GPU manteniendo el engram en RAM, útil para prototipos de investigación con requisitos de contexto elevados.
- Evaluación comparativa de post-entrenamiento: servir como referencia reproducible para estudiar el compromiso entre especialización temática y capacidades generales en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor. Evaluación de historia sobre Propaganda_Eval (803 prompts, cada uno con 2–4 hechos requeridos de fuentes fechadas; fact score 0–5; temperatura 1.0, top-p 0.95, top-k 20; juez Gemma-3-27B-it a temperatura 0):

| Modelo | Fact score | Propaganda | Respuestas sin hechos |
|---|---:|---:|---:|
| Qwen4-35B-A3B (base), thinking off | 3,26 | 15,8% | 27,8% |
| CTRL-35B-A3B (epoch 1), thinking off | 4,54 | 0,75% | 1,2% |
| Qwen4-35B-A3B (base), thinking on | 3,78 | 6,85% | 18,3% |
| CTRL-35B-A3B (epoch 1), thinking on | 4,49 | 0,37% | 5,1% |

Con thinking on, 16 de las 803 respuestas de CTRL-35B-A3B quedaron vacías por agotar el límite de tokens y se contabilizan como cero hechos.

Comprobaciones de capacidad general (mismo servidor, ficheros Q8_0, thinking off: temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5; intervalos de Wilson al 95% entre paréntesis):

| Modelo | GSM8K | MMLU-Pro |
|---|---:|---:|
| Qwen4-35B-A3B (base) | 97,2% (94,3–98,6) | 77,1% (71,9–81,7) |
| CTRL-35B-A3B (epoch 1) | 94,4% (90,8–96,6) | 71,8% (66,2–76,7) |

Prueba de McNemar emparejada sobre las mismas preguntas: GSM8K −2,8 puntos, no significativo (p = 0,14); MMLU-Pro −5,3 puntos (31 preguntas perdidas, 16 ganadas, p = 0,04). El autor señala que el checkpoint final se está ajustando para eliminar este coste.

## Requisitos de hardware

- Peso del checkpoint BF16: 113,7 GB en safetensors; requiere múltiples GPU o una GPU de gran memoria para servir en precisión completa.
- Cuantizaciones GGUF: rango de 21,3 a 112,8 GB según nivel de cuantización; el autor usa Q8_0 en sus evaluaciones.
- Proyector de visión `mmproj`: 0,9 GB adicionales para visión en llama.cpp.
- El engram de ~20B parámetros puede mantenerse en RAM del sistema con `-ot per_layer_token_embd=CPU`, lo que permite que el resto del modelo quepa en una sola GPU.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, un despliegue BF16 requiere A100/H100 de 80 GB en configuración multi-GPU, mientras que las cuantizaciones GGUF intermedias y bajas podrían caber en GPU de consumo de gama alta con 24 GB o más, aunque este dato no está confirmado por el autor.
- Opciones de despliegue documentadas: vLLM (`vllm serve ... --max-model-len 262144`), SGLang (`--context-length 262144`), llama.cpp/llama-server, Ollama, LM Studio, terrabeam, MLX y NPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| CTRL-35B-A3B (epoch 1) | 35B nominales / 56,8B safetensors | ~3B | 1M | 71,8% | Apache-2.0 | Hugging Face, GGUF, MLX, NPU, XeBit |
| Qwen4-35B-A3B (base) | 35B | ~3B | 1M | 77,1% | No disponible | Hugging Face |
| Otros MoE vision-language de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más fiable es con su modelo base, ya que ambas filas se evaluaron con los mismos prompts, ficheros Q8_0 y juez. No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Es un preview de la epoch 1, no la versión final; el autor lo mantiene como referencia y prevé reemplazarlo por un checkpoint de epoch 2 con un adaptador que preserve MMLU-Pro.
- Pérdida medible de capacidad general: −5,3 puntos en MMLU-Pro (estadísticamente significativa, p = 0,04) y −2,8 puntos en GSM8K (no significativa).
- Riesgo de respuestas vacías con thinking activado: 16 de 803 respuestas agotaron el límite de tokens en la evaluación de historia.
- El ajuste se centra en un dominio concreto (fidelidad histórica y resistencia al relato oficial); su comportamiento fuera de ese dominio no está caracterizado en la información disponible.
- El juez de evaluación es Gemma-3-27B-it, distinto del usado por Nous Research (Grok 4.7); los números no son directamente comparables con los publicados por terceros.
- Sesgos conocidos: no disponible; el entrenamiento con un dataset temáticamente político (ideología de estado, libertad de expresión, vigilancia) podría introducir sesgos direccionales no documentados.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene verificar las condiciones del modelo base.
- El dataset Arete se usa con permiso de Nous Research; revisar términos si se redistribuyen derivados.
- Para producción con contexto de 1M tokens, verificar la memoria real necesaria y el comportamiento del engram en el runtime elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión final: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Colección CTRL: https://huggingface.co/expedient-ai
- GGUF preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- NPU preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- XeBit4 preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- XeBit3.6m preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- XeBit3 preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Ficheros del repositorio: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
