# ml-intern-internal/ml-eval-imdb-three-artifacts-5cdb87-r0

## Resumen

El modelo `ml-intern-internal/ml-eval-imdb-three-artifacts-5cdb87-r0` es un clasificador binario de sentimiento (NEGATIVE / POSITIVE) obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre el split de entrenamiento `plain_text` del dataset `stanfordnlp/imdb`. Lo publica la organizacion `ml-intern-internal` como artefacto de un pipeline automatizado de evaluacion (ML Intern), no como un modelo de proposito general. El problema que resuelve es acotado: clasificar resenas de cine en ingles en dos clases.

La relevancia es limitada y de caracter instrumental. Se trata de un artefacto de demostracion de un flujo de entrenamiento y evaluacion, no de un modelo competitivo en si mismo. La model card indica explicitamente que el entrenamiento esta pendiente ("training run pending") y que las metricas se actualizaran cuando finalice la ejecucion, por lo que no existen resultados medidos publicados en la informacion disponible.

Arquitectonicamente es un transformer encoder de tipo DistilBERT, con truncado de las resenas a 512 tokens. La receta declarada es de 2 epocas, learning rate 2e-5, batch 16 y weight decay 0.01, con una exactitud de test esperada de en torno a 92-94 % segun reproducciones de la comunidad, no segun una medicion propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | no disponible en la informacion proporcionada (DistilBERT-base tiene 66 M, dato externo a la ficha) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (las resenas se truncan a 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre resenas en ingles de IMDB) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato por defecto de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT-base-uncased, un transformer encoder de 6 capas obtenido por destilacion de BERT-base, con cabecera de clasificacion de secuencia para dos etiquetas. El fine-tuning se realiza sobre el split de entrenamiento `plain_text` de `stanfordnlp/imdb`: 25 000 resenas, con otras 25 000 reservadas para test. Las resenas se truncan a 512 tokens, lo que implica perdida de informacion en documentos largos.

La receta declarada es de 2 epocas, learning rate 2e-5, batch 16 y weight decay 0.01. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado clasico con entropia cruzada. El script de entrenamiento (`train.py`) fija `transformers==5.27.0` y `trackio==0.47.0`. No se detalla composicion adicional del dataset, preprocesado mas alla del truncado, ni innovaciones tecnicas destacables.

## Capacidades

- Clasificacion binaria de sentimiento (NEGATIVE / POSITIVE) sobre texto en ingles.
- Especifico para resenas de cine del dominio IMDB; no se documenta generalizacion a otros dominios.
- Entrada de hasta 512 tokens por ejemplo; textos mas largos se truncan.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue no documentada; el entrenamiento es exclusivamente en ingles.

## Casos de uso

- Clasificacion por lotes de resenas de cine en ingles: el modelo puede etiquetar grandes volumenes de resenas como positivas o negativas en un pipeline de inferencia con `transformers`, aprovechando su tamano reducido para alto throughput.
- Filtrado de resenas en plataformas de contenido audiovisual: permite separar resenas negativas para moderacion o atencion prioritaria, siempre que el dominio sea similar a IMDB.
- Etiquetado auxiliar para construir datasets de sentimiento: util como anotador automatico de bajo coste en corpus de resenas en ingles antes de una revision humana.
- Baseline en experimentos de clasificacion: sirve como referencia de partida para comparar modelos mas grandes o fine-tunings propios sobre IMDB.
- Demostracion de pipelines de ML Intern: el artefacto ilustra el flujo de entrenamiento, evaluacion y publicacion automatizada de la plataforma, con script y dashboard asociados.
- Analisis de tendencias de opinion sobre titulos concretos: agregando las predicciones por pelicula se obtiene una señal de sentimiento agregado, limitada al dominio de resenas de cine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento esta pendiente y que las metricas se actualizaran al finalizar. La unica referencia es una exactitud de test esperada de aproximadamente 92-94 % segun reproducciones de la comunidad de la misma receta, que no constituye una medicion del modelo publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; un modelo encoder de este tamano cabe holgadamente en cualquier GPU consumer con varios GB libres. Cifra exacta no disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput, GPU de datacenter como A100 o H100 permiten procesar lotes grandes, aunque el modelo no las requiere.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con el formato de `transformers`, y exportacion a otros runtimes no documentada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned IMDB) | no disponible en la ficha | 512 tokens | Clasificacion binaria de sentimiento | apache-2.0 | Hugging Face |
| distilbert-base-uncased (modelo base) | no disponible en la ficha | 512 tokens | Modelo de lenguaje enmascarado | apache-2.0 | Hugging Face |
| BERT-base-uncased | no disponible en la ficha | 512 tokens | Modelo de lenguaje enmascarado | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a la relacion con el modelo base y su predecesor arquitectonico.

## Limitaciones y advertencias

- Entrenamiento pendiente: la model card advierte de que la ejecucion de entrenamiento no ha finalizado; los pesos publicados pueden no corresponder a un modelo entrenado o a las metricas esperadas.
- Sin metricas verificadas: no hay resultados medidos del modelo publicado; la exactitud citada es una expectativa de la comunidad, no una medicion propia.
- Dominio restringido: entrenado solo con resenas de cine en ingles de IMDB; el rendimiento fuera de ese dominio no esta documentado y previsiblemente decaera.
- Truncado a 512 tokens: resenas largas pierden informacion, lo que puede degradar la clasificacion en documentos extensos.
- Idioma: no se documenta soporte multilingue; el uso en castellano no esta validado.
- Sesgos: no se documenta analisis de sesgos; al derivar de un corpus de resenas de cine, puede heredar sesgos de ese dominio y de la epoca del dataset.
- Riesgo de alucinacion: no aplica en sentido estricto al ser un clasificador, pero puede producir etiquetas erroneas con alta confianza en entradas ambiguas o fuera de distribucion.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en produccion.
- Artefacto de evaluacion: su naturaleza de artefacto interno de un pipeline automatizado sugiere que no esta pensado ni mantenido como modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-5cdb87-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Demo: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-5cdb87-r0-demo
- Dashboard de entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-trackio
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-5cdb87-r0/blob/main/train.py
- Paper del dataset (Maas et al., ACL 2011): no disponible como enlace en la informacion proporcionada
