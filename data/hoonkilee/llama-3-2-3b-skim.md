# HoonkiLee/Llama-3.2-3B-SKIM

## Resumen

Llama-3.2-3B-SKIM es una version cuantizada del modelo Llama 3.2 3B de Meta, publicada por el usuario HoonkiLee en Hugging Face. El modelo conserva la arquitectura transformer y el numero de parametros del original (3.258.339.088 pesos, aproximadamente 3,26 mil millones) y aplica una tecnica de cuantizacion denominada SKIM, que segun la model card permite leer entre 0 y 8 bits por peso, con distribucion flexible segun la capa o el peso individual.

El problema que aborda es el de reducir la huella de memoria del modelo base sin perder, en principio, la estructura de pesos completa: los ficheros se distribuyen en formato safetensors y el repositorio ocupa 3,7 GB, frente a los aproximadamente 6,4 GB que ocuparia un modelo de 3,26 mil millones de parametros en precision de 16 bits. Esto lo hace relevante para despliegues en GPU de consumo y entornos con VRAM limitada.

La ficha se publica en un contexto de proliferacion de tecnicas de cuantizacion mixta (por capas, por canales o por pesos) que buscan acercar modelos de 3B a dispositivos de gama media. No obstante, la informacion disponible es muy escasa: la model card no documenta evaluaciones, datos de entrenamiento adicionales ni resultados de benchmarks, y el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Meta Llama 3.2 3B) |
| Parametros totales | 3.258.339.088 (3,26 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no la especifica; depende del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | SKIM; lectura de 0, 2, 3, 4, 5, 6 y 8 bits por peso; etiqueta 8-bit en el Hub |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 3B de Meta: un transformer denso de 3,26 mil millones de parametros, con atencion agrupada por consultas (GQA) y la tokenizacion y el vocabulario del modelo base. La modificacion respecto al original es exclusivamente de compresion: la cuantizacion SKIM sustituye la representacion de los pesos por una variable de precision variable, permitiendo que distintos pesos se almacenen o lean con 0, 2, 3, 4, 5, 6 u 8 bits. El uso de 0 bits por peso sugiere que algunos parametros pueden ser eliminados o representados de forma implicita, aunque la model card no detalla el mecanismo.

No se documenta ningun entrenamiento adicional, ciclo de destilacion, ajuste por RLHF/DPO ni datos de calibracion. Tampoco se especifica el numero de tokens de entrenamiento originales (dato que corresponde al modelo base y no se reproduce en la informacion proporcionada), ni la composicion del dataset. El modelo se publica como derivado cuantizado del Llama 3.2 3B y se rige por la misma licencia comunitaria.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B.
- El modelo base de Llama 3.2 3B incluye capacidades de razonamiento y codigo, aunque en esta version cuantizada no hay evaluaciones que confirmen su mantenimiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende de la plantilla de chat del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara conjuntos de idiomas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito o etiquetas think: no documentado en la model card.

## Casos de uso

- Prototipado local en estaciones de trabajo con GPU de consumo: al reducir el peso en disco a 3,7 GB, el modelo se puede cargar en GPUs de 8-12 GB y usar para generar borradores, resumir textos o clasificar contenido durante desarrollo.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores que quieran medir el efecto de SKIM frente a cuantizaciones estandar (GPTQ, AWQ, bitsandbytes) pueden usar este checkpoint como variante experimental, siempre que dispongan de un conjunto de evaluacion propio.
- Generacion de texto en entornos con memoria limitada: el modelo sirve como alternativa de bajo consumo para tareas de generacion offline, siempre que se supervise la calidad frente al Llama 3.2 3B sin cuantizar.
- Experimentos academicos sobre cuantizacion de precision mixta: la posibilidad de leer 0, 2, 3, 4, 5, 6 y 8 bits por peso permite estudiar el impacto de la precision en cada capa sobre tareas concretas.
- Despliegue en contenedores y pipelines internos de bajo trafico: el repositorio emplea safetensors, apto para cargar con Transformers, y el tamano reducido encaja en nodos con poca VRAM.
- Docencia y demostraciones sobre Llama 3.2: permite mostrar el comportamiento del modelo base a estudiantes sin requerir GPU de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,7 GB en disco en formato safetensors. La model card indica lecturas de 0 a 8 bits por peso, pero no especifica la precision media efectiva; con 8 bits por peso el modelo ocuparia aproximadamente 3,3 GB en memoria, y las cifras podrian reducirse con presiones de 4 o menos bits.
- GPU recomendadas: por tamano, el modelo cabe en GPUs de consumo de gama alta y media como RTX 4090, RTX 4080, RTX 3090 o RTX 3080, siempre que se use precision reducida. Para inferencia en 16 bits se requeriria al menos 8 GB de VRAM.
- Cabe en GPU de consumo: probablemente si, al menos en tarjetas con 8 GB o mas de VRAM, dependiendo de la precision efectiva de carga.
- Opciones de despliegue: el formato safetensors es compatible con Transformers y con frameworks de inferencia como vLLM o TGI, siempre que la cuantizacion SKIM este soportada por la libreria. No se indica compatibilidad con llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles. La model card no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-3B-SKIM | 3,26 mil millones | No disponible | Llama 3.2 Community License | Hugging Face (HoonkiLee/Llama-3.2-3B-SKIM) |
| meta-llama/Llama-3.2-3B | 3,21 mil millones (aprox.) | 128.000 tokens segun la documentacion publica de Meta | Llama 3.2 Community License | Hugging Face (modelo oficial de Meta) |
| Llama-3.2-3B en cuantizacion 8-bit (p. ej. variantes GPTQ/AWQ de la comunidad) | 3,26 mil millones | Depende del modelo base | Llama 3.2 Community License | Hugging Face (multiples autores) |

La comparativa de rendimiento entre el checkpoint SKIM y las cuantizaciones estandar no se puede realizar con los datos disponibles, ya que no se han publicado evaluaciones del modelo SKIM.

## Limitaciones y advertencias

- Sesgos: no disponibles; el modelo base Llama 3.2 3B puede presentar sesgos propios de su entrenamiento, pero la cuantizacion SKIM no incluye un analisis especifico.
- Riesgo de alucinacion: no evaluado en este checkpoint; al tratar sobre un modelo base de 3B, el riesgo es alto en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto: la model card no declara longitud de contexto; el modelo base pude admitir hasta 128.000 tokens segun la documentacion de Meta, pero la cuantizacion podria afectar a esa capacidad y no hay evidencia publicada.
- Licencia: el modelo se distribuye bajo la Llama 3.2 Community License, con acceso restringido (extra_gated) y sujeta a la Acceptable Use Policy de Meta. El uso comercial requiere aceptar dichas condiciones y, por encima de 700 millones de usuarios mensuales, solicitar una licencia especifica a Meta.
- Caveat de produccion: la tecnica SKIM no es un estandar ampliamente adoptado; la compatibilidad con librerias de inferencia y con herramientas de despliegue puede ser limitada. La model card no incluye instrucciones de uso, plantilla de chat ni ejemplos de codigo.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha, por lo que no hay validacion comunitaria de su calidad.
- No se especifica la precision efectiva resultante ni la metodologia de calibracion, lo que dificulta reproducir el comportamiento del checkpoint.

## Enlaces

- [Hugging Face: HoonkiLee/Llama-3.2-3B-SKIM](https://huggingface.co/HoonkiLee/Llama-3.2-3B-SKIM)
- [Modelo base: meta-llama/Llama-3.2-3B](https://huggingface.co/meta-llama/Llama-3.2-3B)
