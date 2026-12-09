# davanstrien/kev-banking77

## Resumen

kev-banking77 es un adaptador PEFT (LoRA) publicado por davanstrien sobre el modelo Kev-4B de jaredpalmer, especializado en una unica tarea de clasificacion: determinar cual de las 77 intenciones de atencion al cliente del dataset PolyAI/banking77 expresa un mensaje de texto. El modelo no genera texto libre, sino que emite una distribucion de probabilidad sobre las 77 etiquetas, actuando como un clasificador de intenciones con calibracion medible.

El adaptador se entrena sobre Kev-4B, un modelo de decision de 4.000 millones de parametros que a su vez parte de Qwen/Qwen3.5-4B-Base. La propuesta resulta relevante porque demuestra un flujo de trabajo reproducible de extremo a extremo: desde un dataset etiquetado en el Hub hasta un checkpoint desplegable, ejecutado integramente en Hugging Face Jobs en 78 minutos con una sola GPU y una sola semilla.

El interes practico esta en su evaluacion honesta: el autor reporta no solo la precision (87,6 % frente al 82,8 % del Kev-4B original en 500 registros de desarrollo), sino tambien el error de calibracion esperado (ECE) y un intervalo bootstrap del 95 % para la mejora. Es un ejemplo de ficha de clasificacion pequena, barata de entrenar y con metricas de incertidumbre explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Kev-4B, modelo de decision basado en Qwen/Qwen3.5-4B-Base |
| Parametros totales | 4B en el modelo base; el adaptador ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los textos se truncan a 2.000 caracteres en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (revisar tambien las licencias del modelo base y del dataset) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Kev-4B, un "decision model" construido a partir de Qwen/Qwen3.5-4B-Base (commit `1001bb4d826a52d1f399e183466143f4da7b741b`). Kev formula la tarea como una pregunta cerrada con un conjunto fijo de etiquetas y devuelve una probabilidad por cada una, en lugar de generar texto. El adaptador LoRA se entrena con la receta `decision-model` del repositorio jobs-recipes, usando el script `train-kev.py` de uv-scripts/classification sobre Hugging Face Jobs.

Los datos de entrenamiento son PolyAI/banking77 en el commit `1846984189f2bc0ac51c6fc3a600fa9e1714e0c6`, con 2.000 registros de entrenamiento y 500 de desarrollo, y textos truncados a 2.000 caracteres. El entrenamiento parte de `jaredpalmer/kev-4b@6cfce5c2fa4b4bd64026336ab649c5ca78857d52` y del codigo Kev en el commit `6b719c3c3f367295f6ef336f4f751cf5ff970abc`. La ejecucion completa (entrenamiento y ambas evaluaciones) tardo 78 minutos en un unico GPU Job. Se trata de un solo entrenamiento con una sola semilla, lo que limita la robustez estadistica de las conclusiones.

Una innovacion destacable es el paso de calibracion: el checkpoint opera a temperatura 1.0, pero el autor ajusta una temperatura de 1,91 sobre todos los registros de desarrollo y verifica el metodo out-of-fold, reduciendo el ECE de 0,077 a 0,022. Para usar ese valor hay que servir el modelo con `KEV_TEMPERATURE=1.91`.

## Capacidades

- Clasificacion de intenciones de atencion al cliente en 77 categorias del dataset banking77.
- Salida de distribucion de probabilidad por etiqueta, no solo la clase predicha.
- Calibracion ajustable mediante temperatura en el momento del servicio.
- Respuesta a una unica pregunta fija ("Which customer-support intent does this message express?") con el mismo formato de instruccion y etiquetas del entrenamiento.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a banking77, predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutamiento de tickets en un centro de soporte bancario: el modelo asigna cada mensaje entrante a una de las 77 intenciones y permite dirigirlo al equipo adecuado; la salida probabilistica ayuda a derivar a revision humana los casos de baja confianza.
- Triaje automatico en chats de banca movil: con una latencia baja por ser un modelo de 4B, puede clasificar en tiempo real cada turno de conversacion y activar flujos de autoservicio.
- Analitica de motivos de contacto: procesar en lote historicos de conversaciones para cuantificar la distribucion de intenciones y detectar picos o nuevos patrones.
- Priorizacion de colas de atencion: usar la probabilidad de cada clase para ordenar tickets por urgencia o por tipo de incidencia (fraude, tarjetas, transferencias, etc.).
- Filtro previo a un LLM generativo: clasificar primero la intencion y usar esa etiqueta como contexto para que un modelo mayor redacte la respuesta, reduciendo coste y alucinacion.
- Deteccion de desviaciones en produccion: monitorizar el ECE y la distribucion de etiquetas para identificar cuando el trafico se aleja del dominio de banking77 y el clasificador deja de ser fiable.
- Base para fine-tuning en dominios adyacentes: la receta `decision-model` y el codigo de entrenamiento son reutilizables para adaptar el mismo esquema a otros conjuntos de intenciones con etiquetas cerradas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 500 registros de desarrollo de PolyAI/banking77, excluidos del entrenamiento:

| Modelo | Precision | ECE |
|---|---|---|
| Fine-tuned (este modelo) | 87,6 % | 0,077 |
| Kev-4B publicado | 82,8 % | 0,123 |
| Fine-tuned con temperatura ajustada out-of-fold | 87,6 % | 0,022 |

La diferencia fine-tuned menos publicado es de +4,8 puntos (intervalo bootstrap del 95 %: +2,2 a +7,4); 35 respuestas pasaron de incorrectas a correctas y 11 de correctas a incorrectas. Los resultados corresponden a un unico entrenamiento con una sola semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 4B en precision completa requiere del orden de 8-10 GB, y en cuantizacion de 4 bits puede caber en 3-4 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se ejecuto en un unico GPU Job de Hugging Face Jobs, sin especificar el modelo de GPU.
- Compatibilidad con GPU de consumo: probable para inferencia en cuantizacion, pero no confirmada por el autor.
- Opciones de despliegue: el autor documenta el servidor de Kev (`python -m kev.serve --run davanstrien/kev-banking77 --port 8008`) dentro del repositorio github.com/jaredpalmer/kev con el extra `serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (banking77, dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-banking77 (este) | 4B (adaptador LoRA) | no disponible | 87,6 % | apache-2.0 | Hugging Face |
| Kev-4B publicado | 4B | no disponible | 82,8 % | no disponible | Hugging Face |
| Clasificadores BERT-base fine-tuned en banking77 | ~110M | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales con otros clasificadores de intenciones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con una sola semilla y una sola ejecucion; la mejora de +4,8 puntos tiene un intervalo bootstrap amplio (+2,2 a +7,4) y no se ha validado con multiples semillas.
- El modelo solo responde a la pregunta y al conjunto de 77 etiquetas de banking77; fuera de ese dominio la clasificacion carece de garantias.
- Los textos se truncan a 2.000 caracteres, por lo que mensajes mas largos pierden informacion.
- El checkpoint opera a temperatura 1.0; sin aplicar `KEV_TEMPERATURE=1.91` la calibracion es peor (ECE 0,077 frente a 0,022).
- Riesgo de alucinacion bajo en el sentido generativo, pero puede asignar alta confianza a etiquetas incorrectas en entradas ambiguas o fuera de distribucion.
- Sesgos conocidos: no documentados por el autor; el dataset banking77 esta en ingles y puede no representar otros idiomas o variantes dialectales.
- Restricciones de licencia: el adaptador es apache-2.0, pero deben revisarse las licencias del modelo base (jaredpalmer/kev-4b) y del dataset (PolyAI/banking77), que puede exigir atribucion.
- No se documentan limitaciones de contexto, idioma ni advertencias adicionales para produccion mas alla de las indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/kev-banking77
- Modelo base Kev-4B: https://huggingface.co/jaredpalmer/kev-4b
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Receta decision-model: https://github.com/davanstrien/jobs-recipes/tree/main/decision-model
- Scripts de clasificacion: https://huggingface.co/datasets/uv-scripts/classification
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
