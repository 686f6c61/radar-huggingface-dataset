# d3l0st/team_44_miphi_practice

## Resumen

`d3l0st/team_44_miphi_practice` no es un modelo generativo al uso, sino un paquete de artefactos de clasificacion entrenados para un asistente de operador de telecomunicaciones desarrollado como practica del programa MIPHI (MTS). El repositorio agrupa dos clasificadores DistilBERT (intencion con 12 clases y sentimiento con 3 clases), dos modelos scikit-learn serializados en `joblib` para subintencion (51 clases) y urgencia (TF-IDF + regresion logistica con un clasificador binario adicional de urgencia alta), junto con ficheros de metricas, hashes SHA-256 y predicciones sobre el conjunto de test.

El pipeline completo del que forma parte usa Qwen2.5-3B como generador y bge-reranker-base como reranker, pero esos dos modelos no se distribuyen en este repositorio: se descargan aparte al ejecutar el pipeline. El objetivo es el triaje de tickets y conversaciones de atencion al cliente en un contexto de operadora, combinando clasificacion ligera de intencion, tono y urgencia con generacion aumentada por recuperacion.

Su relevancia es acotada: es un artefacto de practica academica con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados en los metadatos. Resulta util como referencia de arquitectura de un sistema de triaje multicomponente, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (clasificacion de intencion y sentimiento) + TF-IDF word/char con regresion logistica (subintencion y urgencia) |
| Parametros totales | no disponible (DistilBERT estandar, aproximadamente 66 millones por clasificador; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y joblib; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles en metadatos; la model card esta redactada en ruso y el corpus de origen es un corpus de conversaciones de telecomunicaciones |
| Licencia | no disponible |
| Formato de pesos | safetensors (DistilBERT) y joblib (modelos scikit-learn) |
| Tamano del repositorio | 0,6 GB |
| Clases de salida | 12 (intencion), 3 (sentimiento), 51 (subintencion), urgencia binaria alta/no alta |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El paquete combina dos enfoques complementarios. Por un lado, dos clasificadores basados en DistilBERT, un transformer destilado de BERT con 6 capas y aproximadamente 66 millones de parametros, ajustados respectivamente para predecir 12 clases de intencion y 3 clases de tono. Por otro, dos pipelines clasicos de scikit-learn serializados en `joblib`: un TF-IDF con n-gramas de palabra y de caracter seguido de regresion logistica para 51 subtipos de intencion, y otro TF-IDF con regresion logistica para urgencia, acompanado de un clasificador binario que marca los casos de urgencia alta.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. El proyecto declara como datos de origen el corpus `talkmap/telecom-conversation-corpus` (licencia MIT) y un dataset de demostracion en Kaggle. El repositorio incluye `metrics.json` con las metricas del ultimo entrenamiento, `model_origin.json` con hashes SHA-256 de los checkpoints y `gold_predictions.csv` con predicciones sobre el test, pero los valores concretos no aparecen en la informacion proporcionada.

## Capacidades

- Clasificacion de intencion en 12 clases mediante DistilBERT.
- Clasificacion de sentimiento o tono en 3 clases mediante DistilBERT.
- Clasificacion de subintencion en 51 clases mediante TF-IDF (palabra y caracter) con regresion logistica.
- Deteccion de urgencia con dos salidas: una multiclase/regresiva y un clasificador binario de urgencia alta.
- Integracion en un pipeline mayor de triaje de tickets (`TicketTriage`) que incorpora generacion con Qwen2.5-3B y reranking con bge-reranker-base, descargados aparte.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso por si mismo.
- Capacidades multilingues: no documentadas; el contexto de la practica y el corpus de origen apuntan a ruso, sin confirmacion en los metadatos.

## Casos de uso

- Triaje automatico de tickets de atencion al cliente en una operadora: el clasificador de intencion y subintencion asigna cada ticket a una de 12 categorias y 51 subtipos, lo que permite enrutarlo al equipo adecuado sin intervencion humana.
- Priorizacion por urgencia en colas de soporte: el clasificador binario de urgencia alta permite marcar tickets criticos para atencion inmediata, reduciendo el tiempo de primera respuesta en incidencias graves.
- Analisis de sentimiento en conversaciones: el modelo de 3 clases de tono sirve para detectar clientes insatisfechos y activar protocolos de retencion o escalado a un agente humano.
- Enriquecimiento de un pipeline RAG: las etiquetas de intencion, subintencion y urgencia pueden usarse como filtros previos al reranker bge-reranker-base y al generador Qwen2.5-3B para recuperar solo articulos relevantes a la categoria detectada.
- Monitorizacion de calidad y analitica: agregando las predicciones sobre lotes historicos de conversaciones se obtienen distribuciones de intencion, tono y urgencia utiles para informes operativos.
- Base para experimentos academicos de NLP: el repositorio incluye metricas, hashes y predicciones de test, lo que facilita reproducir y comparar variantes del pipeline en un entorno de practica o docencia.
- Filtrado previo en sistemas de moderacion o alerta: la combinacion de urgencia alta y tono negativo permite construir reglas de escalado simples sobre un clasificador ligero que cabe en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `metrics.json` con las metricas del ultimo entrenamiento y `gold_predictions.csv` con las predicciones sobre el conjunto de test, pero los valores no se detallan en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: los dos DistilBERT (aproximadamente 66 millones de parametros cada uno) caben holgadamente en menos de 1 GB de VRAM en precision FP16; los modelos TF-IDF + regresion logistica en `joblib` se ejecutan en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU para cargas por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; el cuello de botella real del pipeline completo sera Qwen2.5-3B, que no forma parte de este repositorio.
- Opciones de despliegue: inferencia directa con `transformers` para los DistilBERT y `joblib.load` para los modelos scikit-learn; el proyecto referencia un `TicketTriage` y un notebook `kaggle_demo.ipynb`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3l0st/team_44_miphi_practice | Paquete de clasificadores (DistilBERT + TF-IDF/LogReg) | Aproximadamente 66 M por DistilBERT (no confirmado) | no disponible | no disponible | Hugging Face, 0 descargas |
| distilbert-base-multilingual-cased | Clasificador base ajustable | 135 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| rubert-tiny2 | Clasificador ruso ligero | 29 M | 2048 tokens | MIT | Hugging Face |
| Qwen2.5-3B (generador del pipeline) | LLM generativo | 3 000 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa es aproximada: este repositorio no es un modelo unico sino un conjunto de artefactos de clasificacion especificos de dominio, por lo que la comparacion directa con modelos base solo es valida si se reentrenan sobre el mismo corpus de telecomunicaciones.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en los metadatos ni en la model card, lo que impide confirmar si el uso comercial esta permitido.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus de conversaciones de telecomunicaciones en ruso, heredara los sesgos de ese dominio y de esa lengua.
- Riesgo de alucinacion: no aplica a los clasificadores, pero el pipeline completo incluye Qwen2.5-3B como generador, cuyas alucinaciones no estan cubiertas por este repositorio.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los metadatos no declaran idiomas soportados y la model card esta en ruso, por lo que el rendimiento en castellano no esta garantizado.
- Dependencia de componentes externos: el pipeline requiere descargar Qwen2.5-3B y bge-reranker-base por separado, con sus propias licencias y requisitos de hardware.
- Artefacto de practica: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face; no hay evidencia de validacion en produccion.
- Reproducibilidad: el repositorio incluye hashes SHA-256 y metricas, pero no se detallan hiperparametros ni versiones de dependencias en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/d3l0st/team_44_miphi_practice
- Proyecto en GitHub: https://github.com/d3l0st/MIPHI-PRACTICE-MTS-NLP
- Dataset de demostracion en Kaggle: https://www.kaggle.com/datasets/ekrusakov/final-data
- Corpus de origen: https://huggingface.co/datasets/talkmap/telecom-conversation-corpus
