# kaiye21/qwen38-27b-sft-ours-178-no-subagent-fulltrain-10ep-iter50

## Resumen

`kaiye21/qwen38-27b-sft-ours-178-no-subagent-fulltrain-10ep-iter50` es un checkpoint intermedio de ajuste fino supervisado (SFT) de parametros completos sobre el backbone de texto Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. El modelo se entrenó con 178 trayectorias seleccionadas sin subagentes, empaquetadas en 41 paquetes por época, durante 10 épocas planificadas, y este repositorio corresponde al paso de optimizador 50 de 110, es decir, a mitad de la quinta época.

Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción: no hay validación, no se han publicado benchmarks y la model card documenta principalmente los hiperparámetros del entrenamiento. Su interés radica en que conserva la arquitectura y el contexto largo del backbone base (262.144 tokens) y exporta los tensores MTP (multi-token prediction) originales sin modificar, lo que permite estudiar el efecto del SFT sobre un modelo de razonamiento de gran contexto.

El tamaño del repositorio (54,7 GB) y el nombre del checkpoint apuntan a un modelo denso de aproximadamente 27.000 millones de parámetros en BF16, aunque el autor no publica el recuento verificado de parámetros ni la ficha de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`), con cabezales MTP heredados del modelo base |
| Parametros totales | No disponible (el nombre del checkpoint indica 27B; no verificado por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (empaquetado offline durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.8-27B y se somete a un SFT de parámetros completos en BF16 con paralelismo de 8 GPUs (TP 2, CP 4, PP 1, DP 1). El conjunto de datos son 178 trayectorias seleccionadas sin subagentes, empaquetadas offline en 41 paquetes por época, con una ventana de 262.144 tokens. El optimizador es AdamW con weight decay 0,01, recorte de gradiente de 3,0, batch global de 4 y micro-batch de 1.

El schedule de aprendizaje usa un pico de 5e-6, mínimo de 5e-7, decaimiento coseno y 15 pasos de calentamiento. En el paso 50 la pérdida de entrenamiento registrada es 0,614781 y la tasa de aprendizaje es 3,65381e-06. La validación está desactivada. La exportación incluye los 15 tensores MTP del modelo base sin cambios, una innovación de decodificación especulativa que acelera la generación autoregresiva al predecir varios tokens por paso.

## Capacidades

- Generación de texto conversacional en formato de chat, según el tag `conversational`.
- Razonamiento de contexto largo: la ventana de entrenamiento de 262.144 tokens permite manejar documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa mediante los cabezales MTP conservados del modelo base.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`) a través de la librería `transformers`.
- Capacidades de código, matemáticas, tool calling o agentes: no documentadas en la información disponible; el nombre del checkpoint sugiere un entrenamiento orientado a trayectorias sin subagentes, pero el autor no describe las habilidades resultantes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de investigación sobre SFT de contexto largo: el checkpoint permite comparar el paso 50 frente al modelo base y frente a checkpoints posteriores para medir cómo evoluciona la pérdida y el comportamiento conversacional con 262.144 tokens de contexto.
- Análisis de trayectorias sin subagentes: al haberse entrenado con 178 trayectorias de ese tipo, es adecuado para estudiar si el modelo aprende a resolver tareas de forma lineal sin delegar en subagentes.
- Experimentos de decodificación especulativa: los 15 tensores MTP intactos permiten medir el impacto de los cabezales de predicción multi-token sobre el throughput en tareas de generación larga.
- Prototipado de asistentes conversacionales de contexto extenso: la ventana de 262.144 tokens sirve para probar resúmenes de documentación técnica o análisis de repositorios completos en entornos de laboratorio.
- Reproducción de recetas de entrenamiento: los hiperparámetros documentados (AdamW, coseno, 5e-6, TP 2/CP 4) permiten replicar el pipeline en clústeres de 8 GPUs.
- Fine-tuning posterior: al estar en Apache 2.0 y en safetensors, puede usarse como punto de partida para SFT adicional o destilación en dominios específicos.
- Benchmarking interno de modelos Qwen: útil como referencia intermedia para calibrar curvas de aprendizaje antes de invertir en el entrenamiento completo de 110 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de entrenamiento en el paso 50 (0,614781); no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 54 GB solo para pesos (coherente con un repositorio de 54,7 GB), más KV cache; para 262.144 tokens de contexto la caché es muy grande y exige GPUs de 80 GB o parallelism.
- Cuantización a 8 bits: aproximadamente 27 GB de pesos, viable en una A100 40 GB o H100 80 GB con contexto moderado.
- Cuantización a 4 bits: aproximadamente 14 GB de pesos, podría caber en una RTX 4090 de 24 GB con contexto corto, aunque no se han publicado pesos cuantizados.
- GPUs recomendadas: H100 80 GB, A100 80 GB o clústeres multi-GPU con tensor parallelism para contexto completo; el entrenamiento se realizó con 8 GPUs en TP 2 y CP 4.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles; los cabezales MTP podrían mejorar el throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-...-iter50 | ~27B (no verificado) | 262.144 | Apache 2.0 | Checkpoint intermedio de SFT, sin benchmarks |
| Qwen3.8-27B base | ~27B | 262.144 | Apache 2.0 | Modelo base de referencia, sin datos en esta ficha |
| Alternativas de ~27B (p. ej. familia Qwen 27B) | ~27B | No disponible | Apache 2.0 | No disponible en la información proporcionada |

No hay datos suficientes para una comparativa cuantitativa con alternativas concretas; la única comparación posible es con el propio backbone Qwen3.8-27B, del que este checkpoint deriva y del que solo se diferencia por el SFT de 50 pasos.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 50 de 110): no es el modelo final del entrenamiento y su calidad puede ser inferior a la del checkpoint completo.
- Validación desactivada: no hay métricas de generalización ni de evaluación; el riesgo de sobreajuste a las 178 trayectorias es alto.
- Riesgo de alucinación no cuantificado: al no haber benchmarks, no se puede estimar su fiabilidad en tareas factuales o de código.
- Idiomas no documentados: se desconoce el soporte multilingüe real tras el SFT.
- Sesgos: no hay información sobre la composición de las 178 trayectorias ni sobre sesgos resultantes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del backbone Qwen3.8-27B original.
- Requisitos de contexto: usar los 262.144 tokens completos exige hardware de gama alta; en GPUs de consumo habrá que reducir contexto o cuantizar, con posible degradación.
- Nombre del repositorio y tags (`qwen3_5_text`, `mtp`) no coinciden exactamente con la nomenclatura del modelo base; la arquitectura exacta debe confirmarse en `config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-no-subagent-fulltrain-10ep-iter50
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
