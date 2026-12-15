# JGame3/qwen3-vl-4b-instruct-lora-20261215-1812-humanall-redit

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de 4.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador ha sido creado por el usuario JGame3 y esta orientado a una tarea muy concreta: la generacion de criticas o etiquetas sobre graficos y diagramas (aparentemente en aleman), a partir de datasets propios de grafos etiquetados por humanos (`human-label-graphs-generated-1` y `human-label-graphs-redit-1`).

El entrenamiento se realizo durante 3 epocas y 282 steps, con un coste computacional de 0,91 horas, lo que indica un ajuste ligero sobre el modelo base. El mejor checkpoint (step 180) alcanzo un eval loss de 1,4082 y una token accuracy de 0,6726. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA de rango 32.

Es relevante como ejemplo de fine-tuning especializado y ligero sobre un VLM moderno, pero no constituye un modelo generalista: su utilidad esta acotada a la tarea de revision de graficos y a la distribucion de datos empleada. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-VL-4B-Instruct (transformer multimodal) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (las respuestas de evaluacion estan en aleman) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

Hiperparametros del adaptador: LoRA r=32, alpha=64, dropout=0,05, entrenamiento en bf16, learning rate 0,0002 con scheduler cosine, batch efectivo 16 (2 x 8 de acumulacion x 1 GPU).

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de la familia Qwen3-VL. La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, atencion, vision encoder), por lo que no se puede confirmar mas alla de que se trata de un transformer multimodal. El adaptador LoRA congela los pesos del modelo base y entrena matrices de bajo rango con r=32 y alpha=64.

El entrenamiento uso dos datasets: `JGame3/human-label-graphs-generated-1` y `JGame3/human-label-graphs-redit-1`, ambos con particiones train/val/test de 10/10 %. El conjunto total fue de 1489 muestras de entrenamiento, 217 de validacion y 165 de test. Se entrenaron 3 epocas (282 steps) en 0,91 horas. El eval loss minimo fue 1,4082 en el step 180 (pesos subidos) y 1,4598 en el ultimo step; la token accuracy final fue 0,6717. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto multimodal: el modelo base Qwen3-VL-4B-Instruct acepta imagenes y texto, y el adaptador lo especializa en la descripcion y critica de graficos.
- Revision de graficos: identificacion de problemas como ejes invertidos, etiquetas cortadas, falta de titulo, escalas no lineales, colores poco diferenciados o leyendas truncadas.
- Generacion de criticas en aleman: las respuestas de evaluacion estan redactadas en aleman.
- Capacidades del modelo base (no verificadas en este adaptador): razonamiento, codigo, matematicas, tool calling y agentes, segun las capacidades conocidas de Qwen3-VL, aunque no hay datos en la informacion proporcionada que lo confirmen para este adaptador.
- No se dispone de informacion sobre soporte de thinking mode, audio u otras capacidades especiales en este repositorio.

## Casos de uso

- Revision automatica de graficos en redaccion: el adaptador puede analizar una imagen de diagrama y emitir comentarios sobre ejes, titulos, leyendas y escalas, util como primera pasada en un flujo editorial antes de la revision humana.
- Control de calidad de visualizaciones en pipelines de datos: integrado en un sistema que genere graficos automaticamente, el modelo puede señalar defectos de formato (etiquetas cortadas, escalas inconsistentes) antes de publicar.
- Etiquetado asistido de graficos: dado que los datasets de entrenamiento son grafos etiquetados por humanos, el adaptador puede emplearse para pre-etiquetar nuevos graficos y acelerar la anotacion.
- Deteccion de errores de escala y unidades: el modelo muestra en las evaluaciones capacidad para detectar unidades incoherentes o escalas no lineales, aplicable a auditorias de informes.
- Generacion de feedback en aleman para autores: util en plataformas editoriales germanoparlantes que necesiten comentarios automaticos sobre figuras.
- Prototipado de asistentes de visualizacion: como base para un asistente que explique o critique graficos en un entorno de ensenanza o documentacion tecnica.
- Experimentacion en fine-tuning ligero: el repositorio sirve como referencia reproducible (hiperparametros, curvas de eval, ejemplos) para quienes quieran adaptar Qwen3-VL a tareas de revision visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de entrenamiento y evaluacion del adaptador:

| Metrica | Valor |
|---|---|
| Mejor eval loss (step 180) | 1,4082 |
| Eval loss (ultimo step) | 1,4598 |
| Eval token accuracy (ultimo step) | 0,6717 |
| Train loss promedio | 1,2736 |
| Train loss (ultimo log) | 0,9071 |
| Epocas / steps | 3,00 / 282 |
| Duracion del entrenamiento | 0,91 h |
| Muestras train/val/test | 1489 / 217 / 165 |

En la evaluacion cualitativa con 10 imagenes de test (decodificacion greedy, seed 42), el modelo produce criticas parcialmente correctas pero tambien repeticiones degeneradas: en el ejemplo `00129_curated_01915` repite la frase "Die Beschriftung der y-Achse ist abgeschnitten" decenas de veces hasta truncarse, lo que indica inestabilidad en la generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 4B en bf16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion 4-bit alrededor de 3-4 GB, pero son estimaciones generales no confirmadas para este adaptador.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU con batch 2 y acumulacion 8 en bf16, lo que sugiere una GPU de gama alta (A100, H100 o similar), aunque no se especifica el modelo.
- Cabe en GPU de consumo: no confirmado; por tamano del modelo base (4B) es plausible en GPUs de 12-16 GB en cuantizacion, pero no hay datos en el repositorio.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones en la informacion proporcionada que permitan una comparativa rigurosa. Como referencia estructural, el adaptador se apoya en Qwen3-VL-4B-Instruct, que compite en la categoria de VLMs de ~4B con modelos como Qwen2.5-VL-3B o InternVL2-4B, pero no hay numeros en este repositorio para comparar rendimiento, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3-VL-4B-Instruct) | 4B base + LoRA r=32 | No disponible | No disponible | Hugging Face (repo publico) |
| Qwen3-VL-4B-Instruct | 4B | No disponible | No disponible | Hugging Face |
| Alternativas de ~4B (Qwen2.5-VL-3B, InternVL2-4B) | 3-4B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Generacion degenerativa: en la evaluacion cualitativa se observan bucles de repeticion (por ejemplo, repetir la misma frase sobre el eje y hasta truncar la salida), lo que limita su uso en produccion sin post-procesado o parametros de decodificacion adecuados.
- Sesgo de dominio: el adaptador esta entrenado exclusivamente con graficos etiquetados por humanos de dos datasets concretos; su comportamiento fuera de ese dominio no esta garantizado.
- Idioma: las respuestas de evaluacion estan en aleman; no hay informacion sobre el comportamiento en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base y del adaptador antes de desplegarlo.
- Token accuracy moderada (0,6717): la calidad de las criticas es parcial, como muestran los ejemplos, donde acierta algunos defectos pero omite otros presentes en la referencia.
- Riesgo de alucinacion: al ser un VLM, puede describir elementos inexistentes en la imagen o malinterpretar escalas y unidades.
- Sin datos de contexto maximo ni de cuantizaciones soportadas: no se puede planificar el despliegue sin consultar la documentacion del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/JGame3/qwen3-vl-4b-instruct-lora-20261215-1812-humanall-redit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento 1: https://huggingface.co/datasets/JGame3/human-label-graphs-generated-1
- Dataset de entrenamiento 2: https://huggingface.co/datasets/JGame3/human-label-graphs-redit-1
