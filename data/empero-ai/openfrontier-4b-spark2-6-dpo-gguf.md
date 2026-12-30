# empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF

## Resumen

OpenFrontier-4B-Spark2.6-DPO-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/OpenFrontier-4B-Spark2.6-DPO, desarrollado por Empero (empero.org). Se trata de un modelo de generacion de texto de 4.112.079.360 parametros derivado de Spark-X2.6-4B (XHToken), sobre el que se aplicaron SFT y optimizacion directa de preferencias (DPO) con el conjunto de datos OpenFrontier-10K de aimar00. Su proposito declarado es medir experimentalmente el efecto de un lanzamiento viral de datos sobre un modelo base ya entrenado.

El modelo hereda el estado "abliterated" del checkpoint FrostWolfAI/Spark-X2.6-4B-abliterated, es decir, se le retiraron los mecanismos de rechazo sin anadir entrenamiento de seguridad posterior. La model card advierte explicitamente de que se trata de un lanzamiento de investigacion y desaconseja su despliegue sin evaluacion y salvaguardas propias. Ademas, los resultados publicados muestran que la receta de entrenamiento degrada el rendimiento matematico respecto al modelo original en todas las etapas medidas.

El repositorio incluye cuatro ficheros GGUF (Q8_0, Q4_K_M, BF16 y un Q2_K con receta adaptada) para ejecucion con llama.cpp y runtimes compatibles como Ollama o LM Studio. La distribucion se realiza bajo la Empero Research License v1.0, solo para investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Spark-X2.6-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la documentacion; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q2_K (receta personalizada con las 6 primeras capas a 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0 (solo investigacion no comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer subyacente; solo indica que el modelo procede de Spark-X2.6-4B (XHToken) y que, antes de llegar a esta version, el checkpoint ya habia sido sometido a un proceso de eliminacion de rechazos (abliterated) por FrostWolfAI. Sobre esa base se aplico ajuste supervisado (SFT) y posteriormente DPO con el dataset OpenFrontier-10K de aimar00. El objetivo declarado es evaluar el impacto de un dataset "viral" sobre un modelo cuando se mide rigurosamente.

El autor no publica el numero de tokens de entrenamiento ni la composicion del dataset. Lo que si documenta son los efectos medidos en matematicas: en 128 problemas de MATH-500 el modelo acierta 84 frente a los 101 del modelo fuente (p = 0,002); con los ajustes recomendados por los autores originales (`temperature=1.0, top_p=0.95`, sin limite de top-k) el modelo fuente sube a 106 aciertos y el checkpoint SFT baja a 72, quedando 106 frente a 85 (p < 0,001). Estas mediciones se realizaron sobre el checkpoint BF16, no sobre los GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento: cada respuesta comienza con un bloque de etiquetas think que el usuario debe recortar.
- Modelo ajustado con DPO para seguir preferencias humanas sobre la base SFT.
- Soporte de plantilla de chat embebida en el fichero GGUF (`--jinja`).
- Compatible con endpoints y runtimes de llama.cpp; integrable en Ollama y LM Studio (aunque solo se ha probado llama.cpp).
- No se declara soporte de tool calling, vision, audio ni agentes multi-paso.
- Capacidad matematica medida y notablemente inferior a la del modelo fuente.

## Casos de uso

- Investigacion reproducible sobre datasets: sirve para replicar el estudio del impacto de OpenFrontier-10K comparando el checkpoint DPO con SFT y con el modelo fuente, dado que el autor publica cifras de MATH-500 y perplexity.
- Estudio de abliteration y seguridad: al carecer de entrenamiento de seguridad, permite analizar como se comporta un modelo sin rechazos en entornos controlados de laboratorio.
- Evaluacion de cuantizacion GGUF: el repositorio ofrece cuatro niveles (BF16, Q8_0, Q4_K_M, Q2_K) con perplexity publicada y una receta Q2_K modificada, util para estudiar el efecto de la compresion en modelos de 4B.
- Prototipado en local con llama.cpp: su tamano de ~2,6 GB en Q4_K_M y ~8,2 GB en BF16 permite ejecutarlo en portatiles y GPUs de consumo para pruebas internas.
- Generacion de texto en ingles en laboratorio: util como baseline en estudios academicos sobre modelos abliterated o datasets pequenos.
- Analisis de fallos en razonamiento matematico: el modelo sirve para investigar por que un ajuste DPO sobre pocos datos degrada el rendimiento en tareas de matematica (84/128 frente a 101/128).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card solo reporta estas cifras:

| Metrica | OpenFrontier-4B-Spark2.6-DPO | Modelo fuente / SFT |
|---|---:|---:|
| MATH-500 (aciertos de 128) | 84 | 101 (fuente) |
| MATH-500 con ajustes recomendados | 85 (SFT) | 106 (fuente) |
| Perplexity BF16 | 16,80 | - |
| Perplexity Q8_0 | 16,92 | - |
| Perplexity Q4_K_M | 18,57 | - |
| Perplexity Q2_K | 26,88 | - |
| Preguntas basicas acertadas | 4/4 (BF16 y Q8_0), 3/4 (Q4_K_M), 2/4 (Q2_K) | - |

Las cifras de MATH-500 se midieron sobre el checkpoint BF16; la prueba de 4 preguntas se ejecuto en llama.cpp el 26 de diciembre de 2026. La model card indica expresamente que no se trata de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano de fichero): Q2_K ~1,89 GB, Q4_K_M ~2,60 GB, Q8_0 ~4,38 GB, BF16 ~8,23 GB. Hay que anadir memoria para el contexto; el ejemplo usa `-c 16384`.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, una RTX 4090 o similar (24 GB) puede ejecutar cualquier cuantizacion, incluida BF16 con contexto largo; una RTX 3060 de 12 GB ejecuta BF16 con contexto moderado o Q8_0 con holgura.
- Cabe en GPU de consumo en todas las cuantizaciones; incluso Q4_K_M puede correr en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (probado con commit `358311e5`), `llama-server` con `--jinja`, Ollama y LM Studio (cargando el fichero directamente). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la model card. El autor recomienda `--temp 0.6 --top-p 0.95 --top-k 50`.
- Requiere un build reciente de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| OpenFrontier-4B-Spark2.6-DPO-GGUF | 4,11B | No disponible (ejemplo a 16K) | MATH-500: 84/128; PPL BF16 16,80 | Empero Research License v1.0 (no comercial) | Hugging Face, GGUF |
| Spark-X2.6-4B (XHToken) | 4B | No disponible | MATH-500: 106/128 con ajustes recomendados | No disponible | Hugging Face |
| FrostWolfAI/Spark-X2.6-4B-abliterated | 4B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de 4B como Qwen o Llama en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y sin entrenamiento de seguridad: no debe desplegarse sin evaluacion y salvaguardas propias.
- Rendimiento en matematicas degradado frente al modelo fuente (84 frente a 101 en MATH-500); el propio autor recomienda usar el modelo fuente para matematicas.
- Licencia restrictiva: Empero Research License v1.0 solo permite uso no comercial en investigacion; el uso comercial requiere licencia aparte (hello@empero.org).
- Solo ingles; no se declara soporte multilingue.
- Genera siempre un bloque inicial de etiquetas think que hay que recortar para el usuario final, consumiendo contexto.
- La cuantizacion Q2_K es de peor calidad (PPL 26,88 frente a 16,80 en BF16) y en las pruebas del autor imprimio etiquetas think sueltas; no se recomienda en produccion.
- Solo se ha probado en llama.cpp; el comportamiento en otros runtimes no esta verificado.
- Contexto maximo real no documentado; el autor solo ofrece un ejemplo con `-c 16384`.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de sesgos ni de seguridad.
- La model card advierte de que la receta empeora el modelo en todas las etapas medidas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Modelo principal: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Organizacion Empero: https://empero.org
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo fuente Spark-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Checkpoint abliterated: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (LICENSE y NOTICE en el repositorio del modelo)
