# hf-index-slots/few-label-intent-rfe1b5551

## Resumen

Parcelo intent router es un modelo de clasificacion de texto para enrutar tickets de soporte hacia una de 20 intenciones definidas en `data/intents.json`. Lo publica el usuario `hf-index-slots` en Hugging Face y no es una red neuronal profunda: es un pipeline clasico de TF-IDF (n-gramas de palabra 1-2 y de caracter 2-5) seguido de regresion logistica, empaquetado integramente en `model.joblib` junto con una etapa de regex que elimina clausulas distractoras entrecomilladas.

Su relevancia practica reside en el escenario de few-label: se entrena con solo 50 tickets etiquetados a mano mas pseudo-etiquetas generadas por self-training sobre 4.000 tickets sin etiquetar. Todo el artefacto se ejecuta sin red ni dependencias adicionales, con un repositorio de tamano practicamente nulo (0,0 GB), lo que facilita despliegues ligeros y reproducibles mediante `predict.py` y `train.py`.

Al tratarse de un clasificador por bolsa de n-gramas, su ambito es la asignacion de etiqueta a texto corto en un dominio acotado, no la generacion libre ni el razonamiento multi-paso. El modelo se creo el 24 de diciembre de 2026 y no registra descargas ni likes en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico: TF-IDF (palabra 1-2-gram y caracter 2-5-gram) + regresion logistica, con etapa previa de regex para eliminar clausulas distractoras entrecomilladas |
| Parametros totales | No disponible (no es una red neuronal; los pesos residen en `model.joblib`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el clasificador procesa el texto completo del ticket como bolsa de n-gramas, sin ventana definida) |
| Tipos de cuantizacion | No disponible (formato joblib; no se documenta cuantizacion) |
| Idiomas soportados | No disponibles en la model card (los tickets de ejemplo y la interfaz estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | `model.joblib` (joblib) |

Otros datos de la ficha de Hugging Face: ID `hf-index-slots/few-label-intent-rfe1b5551`, pipeline no disponible, 0 descargas, 0 likes, tamano del repositorio 0,0 GB, creado y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo combina extraccion de caracteristicas TF-IDF a dos granularidades: n-gramas de palabra de orden 1 a 2 y n-gramas de caracter de orden 2 a 5. Sobre esa representacion dispersa se ajusta una regresion logistica multiclase con 20 clases (las intenciones listadas en `data/intents.json`). Antes de la vectorizacion, una etapa de regex elimina clausulas entrecomilladas que el autor denomina "distractor", es decir, fragmentos citados que podrian desviar la prediccion hacia una intencion incorrecta.

El entrenamiento es de tipo few-label con self-training: parte de 50 tickets etiquetados manualmente y amplia el conjunto con pseudo-etiquetas generadas a partir de 4.000 tickets sin etiquetar. El proceso es reproducible mediante `train.py`, y la inferencia se realiza con `predict.py --input <dir> --output <file>`, que lee `<dir>/tickets.jsonl` con campos `id` y `text` y escribe lineas con `id` e `intent`. No se documenta uso de RLHF, DPO ni fine-tuning de modelos preentrenados; no hay red neuronal ni atencion implicadas.

## Capacidades

- Clasificacion de tickets de soporte en 20 intenciones predefinidas.
- Procesamiento por lotes de ficheros JSONL con el esquema `{"id":..., "text":...}`.
- Limpieza previa de clausulas distractoras entrecomilladas mediante regex.
- Inferencia completamente local: el modelo se empaqueta en `model.joblib` y no requiere red ni paquetes adicionales.
- Reproducibilidad del entrenamiento mediante `train.py`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- Capacidades multilingues no documentadas.

## Casos de uso

- Enrutado de tickets de soporte en produccion: `predict.py` clasifica cada ticket en una de las 20 intenciones de `data/intents.json` y permite dirigirlo al equipo correspondiente, con ejecucion por lotes sobre `tickets.jsonl` y sin dependencia de red.
- Triaje en entornos con recursos restringidos: al ser un pipeline TF-IDF + regresion logistica en joblib, puede desplegarse en contenedores pequenos o en el borde sin GPU y con un repositorio de 0,0 GB.
- Clasificacion de correos o formularios de contacto: el modelo admite cualquier campo `text` corto, por lo que sirve para asignar una etiqueta de intencion a mensajes entrantes antes de pasarlos a un sistema de colas.
- Extraccion de intencion en pipelines de automatizacion: la salida JSONL con `id` e `intent` se integra en flujos existentes que ya consumen lineas JSON.
- Arranque de anotacion con pocos datos: con 50 ejemplos etiquetados mas self-training sobre 4.000 sin etiquetar, el metodo sirve como linea base para proyectos de clasificacion de intenciones con presupuesto de etiquetado minimo.
- Filtrado de consultas antes de un modelo generativo: clasificar primero la intencion permite derivar solo los casos relevantes a un LLM o a un sistema RAG, reduciendo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo es un pipeline TF-IDF + regresion logistica sobre CPU, sin necesidad de GPU.
- GPU recomendadas: ninguna; el autor indica que no se necesita red ni paquetes adicionales, y no documenta requisitos de acelerador.
- Cabe en GPU de consumo: no aplica (ejecucion en CPU; no se ha publicado huella de memoria del artefacto `model.joblib`, con tamano de repositorio de 0,0 GB).
- Opciones de despliegue: script `predict.py` con interfaz `--input <dir> --output <file>`; no se han documentado soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcelo intent router (`hf-index-slots/few-label-intent-rfe1b5551`) | No disponible (pipeline TF-IDF + regresion logistica en joblib) | No disponible | No disponible | No disponible | Repositorio de 0,0 GB; 0 descargas y 0 likes en la informacion disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse con solo 50 tickets etiquetados y self-training sobre 4.000 sin etiquetar, la calidad depende fuertemente de la representatividad de ese conjunto.
- Riesgo de alucinacion: no aplica a generacion, pero si existen errores de asignacion cuando el ticket contiene vocabulario fuera del dominio de los datos de entrenamiento.
- Limitaciones de idioma y contexto: la model card y los ejemplos estan en ingles; no se documenta soporte multilingue, y no se especifica un limite de longitud de texto por ticket.
- Restricciones de licencia: la licencia no esta disponible en la informacion consultada, por lo que no puede confirmarse el uso comercial.
- Caveats para produccion: no hay benchmarks publicados; se desconoce si las 20 intenciones son fijas o si el fichero `data/intents.json` esta incluido en el repositorio; el pipeline depende de las dependencias de Python correspondientes a joblib, scikit-learn y la etapa de regex, aunque el autor afirma que no hacen falta paquetes extra para la inferencia.
- El numero de descargas y likes es 0, en coherencia con la fecha de creacion del repositorio (24 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/few-label-intent-rfe1b5551
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
