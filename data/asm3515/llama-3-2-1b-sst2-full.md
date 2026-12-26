# asm3515/Llama-3.2-1B-sst2-full

## Resumen

Llama-3.2-1B-sst2-full es un ajuste fino completo del modelo base meta-llama/Llama-3.2-1B, desarrollado por asm3515 (Ajinkya Shekhar More, Purdue University) para clasificación binaria de sentimiento en frases de críticas de cine. El modelo recibe texto en inglés y devuelve una etiqueta: `LABEL_0` (negativo) o `LABEL_1` (positivo), siguiendo el formato del conjunto de datos SST-2 de Stanford. Con 1.235.818.496 parámetros de pesos completos (aproximadamente 1,24 mil millones), se trata de un transformer decoder-only reutilizado como clasificador de secuencia.

El modelo destaca por su contexto de investigación: procede de una tesis y un artículo sobre robustez adversarial en métodos de ajuste fino eficiente en parámetros (PEFT). El autor lo publica como referencia para medir si el ajuste fino completo es más vulnerable a ataques adversariales que LoRA. Según la model card, en 54 comparaciones directas entre ambos enfoques, el ajuste fino completo ganó en 27, LoRA en 26 y hubo un empate, lo que sugiere que la vulnerabilidad adversarial no es un compromiso exclusivo de LoRA. Es relevante ahora como caso reproducible en estudios de robustez, no como modelo de producción.

El modelo tiene un uso muy acotado: clasificación de sentimiento en inglés sobre texto tipo reseña. No es un modelo conversacional ni multilingüe, y su licencia Llama 3.2 Community License impone restricciones al uso comercial. Los resultados declarados son 88,88 % de accuracy y 0,8887 de Macro F1 en la partición de validación de SST-2 (872 ejemplos), medidos en diciembre de 2026 con truncado a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) reutilizado como clasificador de secuencia con cabeza de clasificación |
| Parametros totales | 1.235.818.496 (pesos completos, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la evaluación se realizó truncando el texto a 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License (llama3.2) |
| Formato de pesos | safetensors (tamaño del repo: 5,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only de la familia Llama 3.2 con 1,24 mil millones de parámetros, y se ha sometido a un ajuste fino completo (full fine-tuning) para la tarea de clasificación de sentimiento binaria. La salida se mapea a dos clases: `LABEL_0` (negativo) y `LABEL_1` (positivo). El conjunto de entrenamiento es SST-2 de Stanford (stanfordnlp/sst2), compuesto por frases de críticas de cine en inglés.

Los hiperparámetros individuales de este entrenamiento no se guardaron con el modelo. La tesis del autor recoge como configuración compartida 3 épocas, tasa de aprendizaje 3e-5, tamaño de lote 32, optimizador AdamW y weight decay 0,01, aunque las ejecuciones individuales pueden variar. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación técnica del trabajo no está en la arquitectura, sino en el protocolo experimental: comparar la robustez adversarial del ajuste fino completo frente a LoRA bajo ataques como TextBugger y BAE.

## Capacidades

- Clasificación binaria de sentimiento en inglés: devuelve `LABEL_0` (negativo) o `LABEL_1` (positivo) para frases de reseñas de cine.
- Inferencia mediante `pipeline("text-classification")` de transformers, con compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- Entrada truncada a 512 tokens en la evaluación reportada; no se documenta ventana de contexto más amplia para esta tarea.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No tiene modo de pensamiento, visión ni audio.
- Capacidad especial: es un artefacto de investigación para medir robustez adversarial (ataques TextBugger y BAE).

## Casos de uso

- Investigación en robustez adversarial: el modelo sirve como línea base de ajuste fino completo frente a variantes LoRA para reproducir los experimentos de ataque con TextBugger y BAE descritos en la tesis y el artículo del autor.
- Evaluación de sentimiento en corpus de críticas de cine ya etiquetados o de dominio similar, donde la distribución de entrada se parezca a SST-2 y no haya actores maliciosos manipulando el texto.
- Clasificación de reseñas en inglés en un entorno controlado y sin adversarialidad, usando el pipeline de transformers para lotes de frases cortas.
- Docencia y reproducción académica: ejemplo práctico de ajuste fino completo de un Llama 3.2 1B para una tarea de clasificación con métricas reproducibles (accuracy y Macro F1 sobre SST-2 validation).
- Comparación de métodos PEFT: punto de referencia para medir si una implementación LoRA propia iguala o supera los 88,88 % de accuracy y 0,8887 de Macro F1 del ajuste fino completo.
- Análisis de sensibilidad a paráfrasis: el propio autor advierte que pequeñas reformulaciones alteran la respuesta; puede usarse para estudiar la fragilidad de clasificadores de sentimiento en inglés.
- Demo de inferencia ligera con text-embeddings-inference o endpoints compatibles, siempre que el caso de uso no exija robustez frente a manipulación deliberada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Dataset | Split | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|---|
| SST-2 | validation | 872 | 0,8888 (88,9 %) | 0,8887 |

Evaluación realizada en diciembre de 2026 sobre el conjunto completo, con texto truncado a 512 tokens.

Tasas de éxito de ataques adversariales (del trabajo de tesis; menor es mejor):

| Ataque | Tasa de éxito |
|---|---|
| TextBugger | 70,8 % |
| BAE | 69,9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo de pesos (1,24 mil millones de parámetros), más overhead de activaciones y del framework; el repo ocupa 5,0 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para esta tarea, pero válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) en fp16; con cuantización a 8 bits o 4 bits el requisito baja, aunque no se documentan tipos de cuantización soportados.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints compatibles según los tags del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-sst2-full (este) | 1,24 B | No disponible (evaluado a 512 tokens) | 88,88 % accuracy / 0,8887 Macro F1 (validation, declarado) | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B (base) | 1,24 B | No disponible en la información proporcionada | No disponible | Llama 3.2 Community License | Hugging Face |
| Variantes LoRA del mismo experimento | No disponible | No disponible | No disponible de forma individual | Llama 3.2 Community License | No disponible |
| Clasificadores SST-2 tipo RoBERTa-base | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: los ataques TextBugger y BAE cambian la respuesta correcta en el 70,8 % y el 69,9 % de los casos respectivamente. No debe usarse donde un actor pueda manipular la entrada sin protecciones adicionales.
- Dominio y idioma restringidos: entrenado solo con frases de críticas de cine en inglés; el rendimiento esperado en otros dominios o idiomas es inferior.
- No se ha auditado por sesgos: el autor indica explícitamente que el modelo se construyó para investigación y no ha sido comprobado frente a sesgos.
- Riesgo de alucinación: no aplica en el sentido generativo estricto, pero la salida binaria puede ser incorrecta con alta confianza; no hay calibración documentada.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial está sujeto a los términos de dicha licencia, no es una licencia permisiva tipo MIT o Apache.
- Contexto: la evaluación se hizo truncando a 512 tokens; entradas más largas pueden perder información y no hay documentación de la ventana efectiva del modelo para esta tarea.
- Artefacto de investigación: solo 6 descargas y 0 likes en el Hub en la fecha de consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-sst2-full
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Artículo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Contacto del autor: https://www.theasmtheory.com · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
