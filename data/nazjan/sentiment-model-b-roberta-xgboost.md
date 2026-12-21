# nazjan/sentiment-model-b-roberta-xgboost

## Resumen

Modelo de analisis de sentimiento binario que combina un extractor de caracteristicas basado en `roberta-base` con un clasificador XGBoost entrenado sobre una muestra estratificada de 50.000 resenas de Amazon Fine Food Reviews. Es una reproduccion del trabajo de Mollah et al. (IEEE, 2024) sobre adaptacion de embeddings contextuales para identificar sentimiento en resenas de consumidores de comercio electronico con problemas de desequilibrio de clases. El autor es nazjan y se publica en Hugging Face con licencia MIT.

La arquitectura no es un transformer entrenado de extremo a extremo, sino un pipeline en dos fases: primero se obtienen embeddings de `roberta-base` mediante mean pooling con una longitud maxima de 128 tokens, y despues un clasificador XGBoost (fichero `xgb.json`) realiza la prediccion de sentimiento. Este enfoque hibrido reduce el coste de entrenamiento frente al ajuste fino completo del transformer y permite aprovechar la robustez de los modelos de arboles en datos tabulares derivados de embeddings.

Su relevancia es metodologica: muestra una alternativa ligera y reproducible para tareas de clasificacion de texto cuando el ajuste fino completo no es viable, aunque la ficha del modelo carece de datos sobre rendimiento, idiomas o despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: `roberta-base` como extractor de embeddings (mean pooling, max_length 128) + clasificador XGBoost (`xgb.json`) |
| Parametros totales | No disponible (depende de `roberta-base`, ~125 M, y del arbol XGBoost, cuyo tamano no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrada al extractor de embeddings) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datos de entrenamiento son resenas en ingles de Amazon Fine Food Reviews) |
| Licencia | MIT |
| Formato de pesos | `xgb.json` (clasificador XGBoost en JSON); los pesos de `roberta-base` se referencian externamente y no se distribuyen en el repositorio |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. En la primera, cada resena se tokeniza y se pasa por `roberta-base` para obtener un vector de representacion mediante mean pooling, truncando la entrada a 128 tokens. En la segunda, esos vectores alimentan un clasificador XGBoost serializado como `xgb.json` que produce la etiqueta de sentimiento binaria.

El entrenamiento se realizo sobre una muestra estratificada de 50.000 resenas de Amazon Fine Food Reviews, con etiquetas binarias de sentimiento. El trabajo original que se reproduce (Mollah et al., IEEE 2024) aborda explicitamente el desequilibrio de clases, aunque la model card no detalla que tecnica concreta se aplico (ponderacion, remuestreo, etc.). No se especifica el numero de tokens totales de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste adicional del encoder.

## Capacidades

- Clasificacion de sentimiento binario sobre resenas de texto en ingles.
- Extraccion de embeddings contextuales con `roberta-base` (mean pooling, max_length 128).
- Clasificacion tabular sobre embeddings mediante XGBoost.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Analisis de resenas de producto en comercio electronico: el pipeline clasifica resenas de usuarios en positivas o negativas usando embeddings de `roberta-base` y el clasificador XGBoost, adecuado para volumenes moderados donde no se quiere desplegar un modelo generativo.
- Monitorizacion de reputacion de marca: procesar lotes de opiniones de clientes para agregar polaridad por producto o periodo, aprovechando el coste reducido del clasificador XGBoost frente a un LLM.
- Filtrado previo en pipelines de atencion al cliente: etiquetar rapidamente tickets o comentarios como positivos o negativos antes de enrutarlos a agentes humanos o a un modelo mayor.
- Investigacion academica y reproduccion de resultados: el modelo sirve como referencia reproducible del metodo de Mollah et al. (2024) para experimentos sobre desequilibrio de clases en clasificacion de sentimiento.
- Generacion de caracteristicas para modelos downstream: los embeddings de `roberta-base` y la prediccion del XGBoost pueden usarse como variables adicionales en sistemas de recomendacion o scoring de satisfaccion.
- Prototipado rapido en entornos con recursos limitados: al separar el encoder del clasificador, se puede reentrenar el XGBoost con nuevos datos etiquetados sin reentrenar el transformer, lo que acelera iteraciones en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el componente dominante es `roberta-base` (~125 M de parametros), que en precision fp32 ocupa aproximadamente 0,5 GB de pesos, mas el clasificador XGBoost, cuyo tamano no se indica.
- GPU recomendadas: no disponible. Por el tamano del encoder, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente en teoria, pero no hay datos confirmados en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de `roberta-base`, aunque no se documenta.
- Opciones de despliegue: no disponible. El formato `xgb.json` sugiere carga con la libreria XGBoost; el encoder se cargaria por separado con `transformers`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nazjan/sentiment-model-b-roberta-xgboost | No disponible (~125 M del encoder + XGBoost) | 128 tokens | RoBERTa embeddings + XGBoost | MIT | Hugging Face |
| `roberta-base` ajustado para sentimiento (fine-tuning estandar) | ~125 M | 512 tokens | Transformer ajustado de extremo a extremo | MIT (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | DistilBERT ajustado para sentimiento binario | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, por lo que no se puede verificar su rendimiento frente a alternativas.
- El entrenamiento se realizo sobre resenas de Amazon Fine Food Reviews en ingles; el comportamiento en otros dominios o idiomas no esta documentado.
- La longitud de contexto esta limitada a 128 tokens, lo que trunca resenas largas y puede perder informacion relevante.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de distribucion.
- Sesgos conocidos: no documentados; al entrenarse sobre resenas de un unico dominio, puede heredar sesgos del dataset original.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos de `roberta-base` no se distribuyen en el repositorio y deben obtenerse por separado, sujetos a su propia licencia.
- El repositorio no incluye los pesos del encoder ni un pipeline de inferencia documentado; es necesario reconstruir el flujo (tokenizacion, mean pooling, carga de `xgb.json`) manualmente.
- No se documenta el tratamiento del desequilibrio de clases aplicado en el entrenamiento, lo que dificulta evaluar su comportamiento en clases minoritarias.

## Enlaces

- Hugging Face: https://huggingface.co/nazjan/sentiment-model-b-roberta-xgboost
- Paper de referencia: Mollah et al., "Adapting Contextual Embedding to Identify Sentiment of E-commerce Consumer Reviews with Addressing Class Imbalance Issues," IEEE, 2024 (no se proporciona URL directa en la informacion disponible).
