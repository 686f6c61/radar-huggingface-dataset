# harish2006cmyk/adaption_faultmind_industrial_diagnos

## Resumen

`adaption_faultmind_industrial_diagnos` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, publicado por el usuario harish2006cmyk. El entrenamiento se realizó con AutoScientist de Adaption Labs sobre el dataset `faultmind_industrial_diagnosis_v1`, compuesto por 19.587 filas en formato de instrucciones. El adaptador pesa 0,3 GB en el repositorio y se distribuye en safetensors con pesos LoRA en FP32.

El modelo hereda la arquitectura transformer de Gemma 3 en su variante de 4.000 millones de parámetros, orientada a generación de texto en inglés. Su propósito declarado es el diagnóstico industrial de fallos, aunque la distribución del dataset de entrenamiento es mayoritariamente científica (46%) y tecnológica (14%), con solo un 2% de contenido médico y sin una categoría explícita de diagnóstico industrial. Es relevante como ejemplo de adaptación de bajo coste mediante LoRA sobre un modelo abierto, pero su utilidad práctica está limitada por la ausencia de benchmarks publicados y de una evaluación específica del dominio objetivo.

El adaptador se publica con licencia "other", heredando las restricciones del modelo base Gemma 3, y no incluye pipeline declarado ni datos de descargas o likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, variante text-only de 4B) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA tiene rango 32 sobre los módulos k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (corresponde al contexto del modelo base Gemma 3-4B) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por Gemma 3 |
| Idiomas soportados | Inglés (en) |
| Licencia | other (heredada de Gemma 3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos entrenables LoRA como pesos maestros en FP32 y guardando el adaptador directamente en FP32 sin cuantización. Los hiperparámetros registrados son: rango LoRA 32, alpha 64, dropout 0, tasa de aprendizaje 1e-5, 3 épocas, batch size máximo, scheduler cosine con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y 5 evaluaciones. Se entrenó con `train_on_inputs=false` sobre datos en formato de instrucciones.

El dataset de entrenamiento contiene 19.587 filas con la siguiente distribución por dominio: ciencia (46%), tecnología (14%), análisis de datos y visualización (10%), how-to (8%), código (6%), matemáticas (4%), educación académica (4%), medicina (2%), gobernanza (2%), negocios corporativos (2%) y redacción-edición-comunicación (2%). No se especifica la composición exacta del dataset `faultmind_industrial_diagnosis_v1` ni si hubo fases de RLHF o DPO; el método declarado es únicamente SFT.

## Capacidades

- Generación de texto en inglés con el formato de instrucciones `### Instruction:` / `### Response:` empleado durante el entrenamiento.
- Razonamiento y respuesta a preguntas dentro de los dominios presentes en el dataset (ciencia, tecnología, análisis de datos, código, matemáticas).
- Capacidad de seguir instrucciones en un formato de prompt concreto, no en formato chat (el modelo base no tiene plantilla de chat según la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documenta modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Diagnóstico de fallos industriales en inglés: el adaptador se entrenó con el dataset `faultmind_industrial_diagnosis_v1`, por lo que puede emplearse para generar hipótesis de causa raíz a partir de descripciones textuales de síntomas, siempre que las entradas respeten el formato `### Instruction:` / `### Response:`.
- Asistencia técnica en mantenimiento: integrado en una herramienta interna que reciba descripciones de averías y devuelva posibles causas y comprobaciones, con validación humana posterior dada la ausencia de benchmarks de dominio.
- Generación de documentación técnica: el 14% del dataset es tecnológico y el 8% how-to, lo que permite redactar procedimientos y guías en inglés para equipos de ingeniería.
- Análisis de datos descriptivo: el 10% del dataset cubre análisis y visualización, por lo que puede apoyar la interpretación textual de resultados y la redacción de informes.
- Soporte educativo y científico: con un 46% de contenido científico y un 4% académico, puede usarse como asistente de explicaciones técnicas en inglés para formación interna.
- Generación y revisión de código auxiliar: el 6% de código permite tareas básicas de autocompletado o explicación de fragmentos, aunque no se documenta tool calling para integración en pipelines.
- Prototipado de asistentes especializados: al ser un adaptador LoRA de 0,3 GB, es adecuado para experimentar con ajuste fino barato sobre Gemma 3-4B antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

La model card solo publica una métrica de win rate frente al modelo base en un conjunto de test general:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 65% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3-4B en BF16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade un consumo mínimo (0,3 GB en disco en FP32) y puede fusionarse con `merge_and_unload()` para no añadir sobrecarga en inferencia.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para inferencia en BF16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 u 8 bits (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers con PEFT (según el ejemplo de la model card), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_faultmind_industrial_diagnos (LoRA sobre Gemma 3-4B) | 4B base + LoRA r=32 | no disponible | Win rate 65% vs. base en test general | other | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | no disponible | Modelo base de referencia | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| Adaptadores LoRA comunitarios sobre Gemma 3-4B | 4B base + LoRA variable | no disponible | No disponible | Variable | Hugging Face, disponibilidad variable |

No se dispone de datos de benchmarks comparativos con otros adaptadores de dominio industrial en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados más allá del win rate general del 65% frente al modelo base; no existe evaluación específica en diagnóstico industrial pese al nombre del adaptador.
- La distribución del dataset de entrenamiento no incluye una categoría explícita de diagnóstico industrial, lo que genera dudas sobre la especialización real del adaptador.
- Riesgo de alucinación en diagnósticos técnicos: al ser un modelo de 4B ajustado con SFT sin verificación factual, puede generar causas raíz plausibles pero incorrectas.
- El modelo solo soporta inglés; no se garantiza calidad en castellano ni en otros idiomas.
- El formato de prompt debe respetar `### Instruction:` / `### Response:`; el modelo base no tiene plantilla de chat, por lo que un uso con formatos conversacionales puede degradar la calidad.
- Licencia "other" heredada de Gemma 3: es necesario revisar los términos de Gemma para uso comercial y redistribución.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harish2006cmyk/adaption_faultmind_industrial_diagnos
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs: https://adaptionlabs.ai
- Librería PEFT: https://huggingface.co/docs/peft
