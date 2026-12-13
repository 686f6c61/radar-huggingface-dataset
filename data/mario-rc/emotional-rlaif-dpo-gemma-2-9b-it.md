# mario-rc/emotional-rlaif-dpo-gemma-2-9b-it

## Resumen

`mario-rc/emotional-rlaif-dpo-gemma-2-9b-it` es un adaptador LoRA/PEFT entrenado sobre el modelo base `google/gemma-2-9b-it` mediante Optimización Directa de Preferencias (DPO) para alinear las respuestas del modelo en el plano emocional. Lo desarrolla el usuario independiente mario-rc en el marco de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a inteligencia emocional, y se distribuye como un adaptador que debe cargarse sobre el modelo base original.

El adaptador se ha entrenado con LLaMA-Factory usando la plantilla de prompt `gemma`, a partir del conjunto de datos `mario-rc/aif-emotional-generation`: la partición `dialogues` se emplea para el ajuste supervisado (SFT) y la partición `aif_annotations` con pares de preferencias para la alineación DPO. El resultado es un modelo de 9B de parámetros (heredados del base) especializado en generar diálogos con mayor sensibilidad emocional, pensado para investigación y experimentación, no para producción directa.

Su relevancia radica en que forma parte de una familia de adaptadores emocionales publicados sobre múltiples bases (Gemma 2, Gemma 4, GLM-4, Llama 3, Mistral, Phi-3), lo que permite comparar metodologías PPO frente a DPO sobre distintos tamaños y arquitecturas. El repositorio del adaptador ocupa solo 0,4 GB, ya que contiene únicamente los pesos LoRA y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2-9b-it) con adaptador LoRA/PEFT |
| Parametros totales | 9B (modelo base); el adaptador LoRA ocupa ~0,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-2-9b-it`, un transformer decoder-only de 9B parámetros. La innovación no reside en la arquitectura, sino en el procedimiento de alineación: se parte de un ajuste supervisado (SFT) sobre la partición `dialogues` del dataset `mario-rc/aif-emotional-generation` y posteriormente se aplica DPO sobre la partición `aif_annotations`, que contiene pares de preferencias generados mediante un pipeline RLAIF (feedback de IA en lugar de anotadores humanos). El entrenamiento se realizó con LLaMA-Factory y la plantilla de prompt `gemma`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, el rango del LoRA, la tasa de aprendizaje ni otros hiperparámetros. Tampoco se documenta si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal. El adaptador forma parte de una familia más amplia de experimentos que replican el mismo pipeline sobre bases de 1B a 9B y sobre distintas familias (Gemma, Llama, Mistral, GLM, Phi), lo que sugiere un interés comparativo más que un producto final.

## Capacidades

- Generación de texto conversacional con alineación emocional: el adaptador está entrenado para producir respuestas con mayor sensibilidad y adecuación emocional en diálogos.
- Razonamiento y generación de código heredados del modelo base Gemma 2 9B IT, aunque no se han validado específicamente tras la alineación.
- Soporte de tool calling y function calling: no documentado en la información proporcionada; depende de las capacidades del base, pero no hay confirmación para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento (thinking): no disponible; la plantilla usada es `gemma`, sin etiquetas think.
- Capacidad especial: alineación emocional mediante DPO sobre feedback RLAIF, orientada a diálogo empático.

## Casos de uso

- Investigación en alineación emocional: sirve como punto de comparación entre DPO y PPO sobre la misma base Gemma 2 9B, permitiendo estudiar qué método produce respuestas más empáticas sin degradar la coherencia.
- Evaluación de pipelines RLAIF: al usar preferencias generadas por IA, es útil para analizar la calidad y los sesgos de este tipo de feedback frente a anotación humana.
- Prototipado de asistentes conversacionales empáticos: en entornos de laboratorio, se puede cargar sobre el base para probar respuestas emocionalmente ajustadas en diálogos multi-turno en inglés.
- Generación de datos sintéticos emocionales: el adaptador puede emplearse para producir diálogos etiquetados emocionalmente que alimenten otros experimentos de fine-tuning.
- Estudio de degradación por alineación: permite medir si el DPO sobre preferencias emocionales afecta a capacidades previas del base (código, matemáticas, razonamiento) mediante evaluaciones controladas.
- Comparación entre tamaños de la familia: junto a los adaptadores de 2B, 3B, 7B y 8B del mismo autor, facilita analizar cómo escala la alineación emocional con el tamaño del modelo.
- Docencia y reproducción de experimentos: al estar entrenado con LLaMA-Factory y publicar el dataset, es un caso práctico para enseñar SFT + DPO con PEFT.

## Benchmarks y rendimiento

El model-index de la model card declara el nombre `dpo-gemma-2-9b-it` pero no incluye ningún resultado (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Gemma 2 9B. En fp16, aproximadamente 18-20 GB; en 8 bits, ~10-12 GB; en 4 bits (GGUF/AWQ/GPTQ), ~6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB), y en 8 bits en 16-24 GB.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft` sobre el base; para servir en producción se puede fusionar el LoRA en el base y usar vLLM, TGI o llama.cpp (tras conversión a GGUF). Ollama es viable si se genera un GGUF con el adaptador fusionado.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Metodo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| emotional-rlaif-dpo-gemma-2-9b-it (este) | Gemma 2 9B IT | 9B | DPO | no disponible | gemma | Hugging Face |
| emotional-rlaif-ppo-gemma-2-9b-it | Gemma 2 9B IT | 9B | PPO | no disponible | gemma | Hugging Face |
| emotional-rlaif-dpo-gemma-2-2b-it | Gemma 2 2B IT | 2B | DPO | no disponible | gemma | Hugging Face |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | Mistral 7B Instruct v0.3 | 7B | DPO | no disponible | Apache 2.0 (base) | Hugging Face |

La comparación directa más relevante es con la variante PPO del mismo tamaño, que permite aislar el efecto del método de alineación, y con la variante de 2B, que muestra el efecto del tamaño. No se dispone de métricas comparativas publicadas para establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; su uso en castellano u otros idiomas no está validado y probablemente degrade la calidad.
- Al ser un adaptador LoRA, no es un modelo autónomo: requiere cargar el base `google/gemma-2-9b-it` con PEFT y la plantilla `gemma`; un uso incorrecto de la plantilla puede producir respuestas degradadas.
- Riesgo de alucinación heredado del base, no mitigado por la alineación emocional; el DPO sobre preferencias emocionales no corrige errores factuales.
- Sesgos: el feedback RLAIF puede introducir sesgos del modelo anotador (juicios emocionales estereotipados, sesgo cultural anglófono) que se propagan al adaptador.
- No hay benchmarks publicados que cuantifiquen la mejora emocional ni posibles regresiones en razonamiento, código o matemáticas.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones (por ejemplo, prohibición de usos dañinos y obligaciones de atribución); revisar antes de desplegar.
- No apto para producción sin evaluación adicional: el autor lo declara explícitamente como material de investigación y experimentación.
- El repositorio tiene muy pocas descargas (43) y ningún "like", lo que indica escasa validación por parte de la comunidad.
- No se documentan hiperparámetros de entrenamiento ni el proceso de generación de preferencias, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-9b-it
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante PPO del mismo tamano: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
- Variante DPO de 2B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-2b-it
