# isom5160/isom5160-web-attack-distilbert

## Resumen

El modelo `isom5160-web-attack-distilbert` es un clasificador de texto binario obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el dataset `YangYang-Research/web-attack-detection`. Lo desarrolla el usuario isom5160 en el contexto de la asignatura ISOM5160 (Homework 3, otoño de 2026) y su propósito es distinguir entre payloads de ataque web (etiqueta 1) y peticiones benignas (etiqueta 0). Se trata, por tanto, de un prototipo docente y no de un control de seguridad listo para producción.

Arquitectura DistilBERT, un transformer encoder destilado de BERT-base con 6 capas y 66.955.010 parámetros totales, lo que lo sitúa en la franja de modelos ligeros aptos para inferencia en CPU. El contexto máximo de entrenamiento fue de 256 tokens. El repositorio ocupa 0,8 GB y los pesos se distribuyen en formato safetensors con licencia MIT.

Su relevancia es limitada pero ilustrativa: muestra cómo un modelo pequeño y barato puede alcanzar un 98,8 % de accuracy en validación sobre una tarea de detección de ataques en texto, aunque con un conjunto de validación de solo 1000 filas y sin evaluación frente a tráfico adversario ni fuera de distribución, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esa base se añade una cabeza de clasificación binaria (`text-classification`) y se realiza un fine-tuning supervisado. No se emplean técnicas de alineación como RLHF o DPO; es un ajuste supervisado clásico con cross-entropy sobre dos clases.

Los datos de entrenamiento provienen del dataset `YangYang-Research/web-attack-detection`, del que se tomó un subconjunto reducido: barajado con semilla 42, las primeras 4000 filas para entrenamiento y las siguientes 1000 para validación. Se entrenaron 3 épocas con learning rate 2e-05, batch size 16, weight decay 0,01, warmup ratio 0,1 y longitud máxima de 256 tokens. La mejor accuracy de validación reportada es del 98,8 % en la época 3, con una pérdida de validación de 0,037. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación binaria de texto: distingue payloads de ataque web (etiqueta 1) de peticiones benignas (etiqueta 0).
- Procesamiento de texto tipo petición HTTP o línea de log, según la descripción de uso previsto del autor.
- Inferencia ligera: 66,9 millones de parámetros permiten ejecución en CPU con latencia baja.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no declaradas; el modelo base es uncased en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado previo en un WAF experimental: usar el clasificador como primera capa de triaje sobre parámetros de URL o cuerpos de petición para marcar candidatos sospechosos antes de un análisis más profundo, aprovechando su bajo coste computacional.
- Etiquetado de datasets de seguridad: clasificar automáticamente grandes volúmenes de logs o peticiones históricas para construir corpus etiquetados de ataque/benigno en proyectos de investigación.
- Docencia y prácticas de NLP aplicado: ejemplo reproducible de fine-tuning de DistilBERT para una tarea de clasificación binaria, con métricas por época documentadas.
- Prototipado rápido de detección de payloads: validar una hipótesis de detección sobre texto de peticiones antes de invertir en un modelo mayor o en reglas específicas.
- Análisis de tráfico en entornos de laboratorio: clasificar peticiones capturadas en un entorno controlado para estudiar patrones de ataque sin desplegar infraestructura pesada.
- Baseline en competiciones o ejercicios de seguridad: servir como referencia de rendimiento mínima frente a la que comparar modelos más complejos.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación del propio entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Epoca | Train loss | Val loss | Val accuracy | Train accuracy |
|---|---|---|---|---|
| 1 | 0,235 | 0,066 | 0,977 | 0,992 |
| 2 | 0,066 | 0,039 | 0,987 | 0,996 |
| 3 | 0,038 | 0,037 | 0,988 | 0,996 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros, aproximadamente 268 MB de pesos más activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las del mercado actual, e incluso en dispositivos de borde.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI con PyTorch, ONNX Runtime; no se documentan artefactos para vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera latencia de milisegundos por lote en CPU y throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isom5160-web-attack-distilbert | 66,9 M | 256 tokens | Clasificación binaria ataque/benigno | MIT | Hugging Face |
| distilbert-base-uncased | 66,4 M | 512 tokens | Modelo base general (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general (MLM) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de otros clasificadores de ataques web en la información proporcionada.

## Limitaciones y advertencias

- Prototipo docente: el propio autor indica que no es un control de seguridad de producción.
- No evaluado frente a tráfico adversario ni fuera de distribución; el 98,8 % de accuracy corresponde a un conjunto de validación de solo 1000 filas del mismo dataset.
- Riesgo de sobreajuste al dataset de origen y de falsos negativos ante ataques novedosos u ofuscados.
- Sesgos conocidos: no documentados, pero el modelo base uncased en inglés puede degradar su rendimiento con texto en otros idiomas o con codificaciones no vistas.
- Limitación de contexto de 256 tokens: peticiones o logs más largos se truncan.
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no ofrece ninguna.
- Alucinación: al ser un clasificador, no genera texto, pero puede producir clasificaciones erróneas con alta confianza; no debe usarse como única barrera de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isom5160/isom5160-web-attack-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
