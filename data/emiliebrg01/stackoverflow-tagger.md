# emiliebrg01/stackoverflow-tagger

## Resumen

Stackoverflow-tagger es un modelo de clasificación multi-etiqueta desarrollado por emiliebrg01 que predice las etiquetas (tags) de una pregunta de Stack Overflow a partir de su título. El sistema predice entre un conjunto cerrado de 86 etiquetas y combina dos aproximaciones: un clasificador TF-IDF con regresión logística y un modelo `bert-base-uncased` afinado y exportado a ONNX con cuantización int8.

La versión 1.2.0 actualiza el componente TF-IDF, reentrenado sobre el dataset v2026.12.18-2, mientras que el componente BERT proviene de la versión 1.1.0. El modelo alcanza un micro F1 de 0,5821 y un macro F1 de 0,5261 sobre un conjunto de test de 781 preguntas, lo que supone una mejora respecto al micro F1 de 0,5639 de la versión 1.1.0 en el mismo conjunto.

Se trata de un modelo de nicho orientado a una tarea muy concreta de etiquetado automático de contenido técnico, con un tamaño de repositorio de 0,6 GB y artefactos en formato joblib y ONNX. Su relevancia radica en su utilidad como componente ligero para sistemas de clasificación de preguntas técnicas, moderación de foros o enrutamiento automático de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: TF-IDF + regresion logistica y BERT-base-uncased fine-tuned (ONNX int8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (componente BERT en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib y ONNX |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos componentes. Por un lado, un clasificador clasico basado en vectores TF-IDF seguido de regresion logistica, reentrenado sobre el dataset v2026.12.18-2 alojado en Hugging Face. Por otro, un `bert-base-uncased` afinado para la tarea de clasificacion multi-etiqueta de 86 etiquetas, exportado a ONNX con cuantizacion int8 y heredado de la version 1.1.0.

La tarea es de clasificacion multi-etiqueta sobre un espacio cerrado de 86 tags. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset, ni sobre el uso de tecnicas como RLHF o DPO. El avance de la version 1.2.0 respecto a la 1.1.0 se concentra en el reentrenamiento del componente TF-IDF con datos mas recientes.

## Capacidades

- Prediccion multi-etiqueta de 86 tags de Stack Overflow a partir del titulo de una pregunta.
- Clasificacion de texto tecnico en ingles (el componente BERT es `bert-base-uncased`).
- Inferencia ligera mediante el componente ONNX int8, apta para entornos con recursos limitados.
- Combinacion de un modelo estadistico clasico (TF-IDF + regresion logistica) con un transformer afinado.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Etiquetado automatico de preguntas en foros tecnicos: el modelo predice los tags de una pregunta a partir de su titulo, reduciendo el trabajo manual de moderacion y mejorando la indexacion del contenido.
- Enrutamiento de consultas de soporte: al clasificar una pregunta tecnica en tags concretos, el modelo permite dirigirla automaticamente al equipo o categoria correspondiente.
- Sugerencia de etiquetas en interfaces de publicacion: integrado en un formulario, el modelo propone tags al usuario mientras escribe el titulo, agilizando la creacion de preguntas.
- Clasificacion de incidencias tecnicas: en un sistema de ticketing, el modelo puede asignar categorias tecnicas a las incidencias entrantes para priorizacion y asignacion.
- Analisis de tendencias por tema: procesando lotes de titulos, permite agrupar y cuantificar la distribucion de temas tecnicos en un corpus de preguntas.
- Filtrado y organizacion de contenido en pipelines de datos: el modelo puede etiquetar grandes volumenes de titulos tecnicos en tareas de limpieza, deduplicacion o construccion de datasets.

## Benchmarks y rendimiento

| Metrica | v1.2.0 | v1.1.0 |
|---|---|---|
| Micro F1 | 0,5821 | 0,5639 |
| Macro F1 | 0,5261 | no disponible |

Conjunto de evaluacion: 781 preguntas (conjunto de test original mas preguntas nuevas). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el componente BERT en ONNX int8 y el clasificador TF-IDF son ligeros y caben en CPU.
- GPU recomendadas: no disponible; al incluir un componente ONNX int8, la inferencia es viable en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se han publicado cifras concretas.
- Opciones de despliegue: ONNX Runtime para el componente BERT; joblib/scikit-learn para el componente TF-IDF; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emiliebrg01/stackoverflow-tagger | no disponible | no disponible | Micro F1 0,5821 / Macro F1 0,5261 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede confirmar su uso comercial sin consultar al autor.
- El modelo esta entrenado para un espacio cerrado de 86 tags; no cubre etiquetas fuera de ese conjunto.
- La prediccion se basa unicamente en el titulo de la pregunta, no en el cuerpo, lo que limita la informacion disponible para clasificar.
- El componente BERT es `bert-base-uncased`, orientado a texto en ingles; el rendimiento en otros idiomas no esta documentado.
- Los valores de F1 (micro 0,5821, macro 0,5261) indican un rendimiento moderado, con margen de error relevante en produccion.
- No se han documentado sesgos conocidos ni evaluaciones de robustez.
- El repo tiene 0 descargas y fecha de creacion en 2026, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/emiliebrg01/stackoverflow-tagger
- Dataset: https://huggingface.co/datasets/emiliebrg01/stackoverflow-questions
- Codigo fuente: https://github.com/emiliebrg01/stackoverflow-tag-prediction (commit `2dd4bd6`)
