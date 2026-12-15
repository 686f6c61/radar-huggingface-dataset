# GVRV/ag_news_lora

## Resumen

`GVRV/ag_news_lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario GVRV sobre el modelo base `distilbert/distilbert-base-uncased`. Su propósito es la clasificación de titulares de noticias en cuatro categorías, presumiblemente las del conjunto de datos AG News (World, Sports, Business, Sci/Tech, aunque la model card no detalla las etiquetas).

El adaptador entrena únicamente 741.124 parámetros de los 67.697.672 del modelo base, lo que supone una ratio de parámetros entrenables de aproximadamente el 1 %. Se utilizó un rango LoRA de 8. La precisión en test reportada es de 0,9026, inferior a la del modelo completamente ajustado del mismo autor (0,9441).

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se publicó con licencia Apache 2.0. Es un artefacto experimental de clasificación de texto, no un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base uncased) con adaptador LoRA |
| Parametros totales | 67.697.672 (modelo base) |
| Parametros activos | No aplica (no es MoE); 741.124 parámetros entrenables en el adaptador LoRA |
| Longitud de contexto | No disponible (la del modelo base DistilBERT es de 512 tokens, pero no se indica en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es uncased en inglés, pero no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre DistilBERT base uncased, un transformer encoder de 6 capas y 67,7 millones de parámetros. El adaptador entrena 741.124 parámetros, aproximadamente el 1 % del total, lo que reduce drásticamente el coste de ajuste fino frente a un fine-tuning completo.

La tarea es clasificación de titulares en 4 categorías, coherente con el conjunto AG News. El script de entrenamiento completo está disponible en el repositorio de GitHub del autor (`GVRV/ai-engineering`, ruta `experiments/classify/train_lora.py`). No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de regularización o ajuste de hiperparámetros más allá del rango LoRA de 8.

## Capacidades

- Clasificación de texto en 4 categorías (titulares de noticias, presumiblemente AG News).
- No es un modelo generativo: no produce texto libre, código ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; el modelo base es uncased en inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Clasificación de titulares en un pipeline de agregación de noticias: el adaptador asigna una de las 4 categorías a cada titular entrante, con una precisión de test de 0,9026, suficiente para etiquetado automático de bajo coste.
- Enrutamiento de contenidos en un CMS: categorizar automáticamente artículos o titulares para asignarlos a secciones (deportes, negocios, ciencia/tecnología, mundo) antes de la revisión editorial.
- Filtrado y moderación temática: descartar o priorizar titulares según categoría en un feed personalizado, usando el modelo como clasificador ligero en producción.
- Análisis de tendencias por categoría: procesar grandes volúmenes de titulares históricos para medir la distribución temática a lo largo del tiempo.
- Etiquetado de datasets para entrenamiento posterior: usar el adaptador como anotador débil para pre-etiquetar corpus no etiquetados antes de una revisión humana.
- Prototipado rápido de clasificadores: servir como línea base de bajo coste (solo 741.124 parámetros entrenables) para comparar con fine-tuning completo o modelos más grandes antes de invertir en infraestructura.
- Integración en servicios de bajo consumo: al ser un adaptador sobre DistilBERT, puede desplegarse en CPU o GPU de gama baja para clasificación en tiempo real con latencia baja.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en test (adaptador LoRA) | 0,9026 |
| Precisión en test (modelo fine-tuned completo del mismo autor) | 0,9441 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (67,7 M de parámetros en fp32 ≈ 270 MB, en fp16 ≈ 135 MB) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: no se especifican en la ficha; al ser un adaptador LoRA sobre DistilBERT, es compatible con la librería `transformers` y `peft`, y puede servirse con frameworks estándar de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GVRV/ag_news_lora | 67,7 M base + 741.124 adaptador | No disponible | 0,9026 (test) | Apache 2.0 | Hugging Face |
| GVRV/ag_news (fine-tuned completo) | 67,7 M | No disponible | 0,9441 (test) | No disponible | Hugging Face |
| distilbert-base-uncased | 67,7 M | 512 tokens (modelo base) | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión inferior al fine-tuning completo del mismo autor (0,9026 frente a 0,9441): el adaptador LoRA prioriza eficiencia de parámetros sobre rendimiento máximo.
- Modelo base en inglés (uncased): el rendimiento en otros idiomas no está garantizado ni declarado.
- No se especifican las etiquetas exactas de las 4 categorías en la model card; se asume AG News pero no está confirmado.
- Riesgo de alucinación no aplica como modelo generativo, pero sí de clasificación errónea en titulares ambiguos o fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base DistilBERT también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos del adaptador ni del conjunto de entrenamiento.
- El tamaño del repositorio es 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o son extremadamente pequeños; conviene verificar antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GVRV/ag_news_lora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Modelo fine-tuned completo del mismo autor: https://huggingface.co/GVRV/ag_news
- Script de entrenamiento: https://github.com/GVRV/ai-engineering/blob/main/experiments/classify/train_lora.py
