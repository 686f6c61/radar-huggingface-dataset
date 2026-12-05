# 0xemkey/robotics-llama-46m-from-scratch

## Resumen

Robotics-Llama-46M es un checkpoint de lenguaje causal con arquitectura Llama de 46,15 millones de parámetros, entrenado desde inicialización aleatoria por el autor independiente 0xemkey. No es un modelo destinado a producción, sino un experimento controlado para medir el suelo de capacidad (capacity floor) en la generación de código de robótica: el autor quería comprobar empíricamente cuántos parámetros mínimos hacen falta para resolver tareas de código con múltiples restricciones.

El resultado es explícitamente un hallazgo negativo. Aunque la perplejidad de validación convergió limpiamente (val_loss = 1,3403, ppl = 3,82), el modelo obtuvo 0/24 (0,0%) en el benchmark ART v1 y solo un 25% de validez sintáctica, lo que demuestra que ~46M de parámetros desde cero son insuficientes para la generación de código robótico con múltiples restricciones. En HumanEval logró un 9,1% Pass@1 y un 17,7% Pass@10, cifras coherentes con un modelo de este tamaño.

La relevancia del artefacto es metodológica: sirve como línea base de referencia (baseline) para quienes investigan el escalado de modelos pequeños en dominios especializados, y como evidencia reproducible de que la convergencia de la pérdida no implica capacidad funcional. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, GQA) |
| Parametros totales | 46.150.144 (~46,15M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles arquitectónicos adicionales: 12 capas, d_model = 512, d_ff = 1536, 8 cabezas de consulta y 4 cabezas KV (GQA), vocabulario de 16.384 tokens con tokenizador BPE byte-level entrenado desde cero.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar en configuración reducida: 12 capas transformer decoder-only con atención de grupo de consultas (GQA, 8 Q heads / 4 KV heads), dimensión de modelo 512 y dimensión de feed-forward 1536. La longitud de secuencia durante el entrenamiento fue de 512 tokens, lo que limita el contexto efectivo. El tokenizador es un BPE byte-level nuevo de 16.384 tokens, entrenado específicamente para este experimento en lugar de reutilizar uno preexistente.

El entrenamiento se realizó en FP16 con AMP, optimizador AdamW (betas = 0,9/0,95, weight decay = 0,1), scheduler coseno con LR de 6e-4 a 6e-5, dropout de tokens de entrada del 5%, dropout de atención de 0,1, label smoothing de 0,05 y early stopping sobre la mejor pérdida de validación. No se menciona en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica del artefacto no está en la arquitectura sino en su propósito: aislar la variable de capacidad paramétrica con un entrenamiento 100% desde cero y un tokenizador propio.

## Capacidades

- Generación de texto causal básica en inglés técnico (código y descripciones), limitada por el tamaño del modelo.
- Generación de código Python de funciones simples: 9,1% Pass@1 en HumanEval y 8,5% en EvalPlus.
- Generación de código de robótica con múltiples restricciones: capacidad nula demostrada (0/24 en ART v1).
- Validez sintáctica parcial: solo el 25% de las muestras de ART v1 compilaron.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Línea base de investigación en escalado: usar el checkpoint como referencia inferior en experimentos que midan a partir de qué tamaño de modelo emerge la capacidad de generar código robótico con restricciones múltiples.
- Reproducción de resultados negativos: replicar el pipeline de evaluación (ART v1, HumanEval, EvalPlus) para verificar el suelo de capacidad reportado por el autor.
- Estudio de tokenizadores desde cero: analizar el impacto de un BPE byte-level de 16.384 tokens entrenado específicamente frente a tokenizadores reutilizados en modelos pequeños.
- Pruebas de infraestructura de despliegue: al ocupar 0,2 GB, sirve para validar pipelines de TGI o transformers con endpoints compatibles antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo didáctico de cómo una pérdida de validación baja (ppl = 3,82) no garantiza capacidad funcional en benchmarks.
- Investigación sobre calibración y perplejidad: comparar la relación entre perplejidad y rendimiento en tareas de código para modelos por debajo de 100M de parámetros.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| Validation Loss / Perplexity | 1,3403 / 3,82 |
| ART v1 Pass@1 | 0,0% (0/24) |
| ART v1 Syntax Validity | 25,0% (6/24) |
| HumanEval Greedy @1 / Pass@10 | 9,1% / 17,7% |
| EvalPlus (HumanEval+) Greedy @1 / Pass@10 | 8,5% / 16,5% |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (92 MB de pesos) y menos de 0,5 GB en cuantizaciones de 8 bits; el contexto de 512 tokens apenas añade memoria de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o incluso una GTX 1650 lo ejecutan sin problemas. Para entrenamiento o fine-tuning completo, una RTX 3090 o A100 sobran.
- Cabe holgadamente en cualquier GPU consumer, incluida una iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (TGI, etiqueta endpoints_compatible), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta conversión oficial.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera throughput muy alto y latencia de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Robotics-Llama-46M | 46,15M | 512 | 9,1% | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparación con SmolLM-135M y Qwen2.5-0.5B es orientativa por categoría (modelos pequeños open source), pero no se dispone de resultados de HumanEval de esos modelos en la información proporcionada, por lo que la comparación de rendimiento no puede cerrarse con datos.

## Limitaciones y advertencias

- Capacidad funcional nula en el dominio objetivo: 0/24 en ART v1, lo que invalida su uso para generación de código robótico real.
- Solo el 25% de las muestras de ART v1 son sintácticamente válidas; el 75% restante no compila.
- Contexto muy limitado: 512 tokens, insuficiente para la mayoría de tareas de código con contexto de repositorio o conversaciones multi-turno.
- Riesgo alto de alucinación y de código incorrecto incluso cuando compila, dado el bajo Pass@1 en HumanEval.
- Idiomas soportados no documentados; el entrenamiento parece orientado a inglés técnico.
- No se documentan sesgos conocidos, pero al ser un modelo desde cero sin datos de alineación declarados, no cabe asumir ningún filtrado de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por sus resultados.
- El artefacto es un resultado negativo de investigación: no debe presentarse como un modelo de robótica funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/robotics-llama-46m-from-scratch
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
