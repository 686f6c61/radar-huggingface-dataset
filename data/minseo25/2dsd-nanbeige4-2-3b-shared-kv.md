# minseo25/2dsd-nanbeige4.2-3b-shared-kv

## Resumen

2DSD-Nanbeige4.2-3B shared-KV es un modelo de generacion de texto en castellano derivado de Nanbeige/Nanbeige4.2-3B, adaptado por minseo25 (SqueezeAILab) para actuar como modelo objetivo (target) en decodificacion especulativa bidimensional (2DSD). La adaptacion introduce un esquema de comparticion de cache KV entre bucles (loops) con una ventana local de W = 64 tokens: fuera de esa ventana, las consultas de todos los niveles de bucle leen una unica cache KV del ultimo bucle, mientras que dentro de ella cada bucle mantiene sus propias entradas. La arquitectura de bucle (R = 2) se conserva respecto al modelo base.

El modelo cuenta con 4.169.800.704 parametros (unos 4,17 mil millones) segun los metadatos del Hub, pese a la nomenclatura "3B" heredada del modelo base, y ocupa 8,4 GB en el repositorio. Es relevante porque permite reducir el coste de memoria y de computo de la cache KV en modelos con bucles, manteniendo las salidas greedy y la distribucion de muestreo del modelo original, ya que 2DSD verifica con el ultimo bucle.

La adaptacion se realizo mediante fine-tuning completo con destilacion propia de dos pasadas (two-pass self-distillation) durante una epoca sobre 128M tokens de OpenThoughts3, en 4,0 horas con cuatro GPU H100. Se distribuye bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura de bucle (R = 2) y comparticion de cache KV entre bucles con ventana local W = 64 |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se declaran versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (los metadatos del Hub no listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.2-3B, un modelo con arquitectura de bucle donde el mismo bloque se aplica R = 2 veces. La modificacion de 2DSD anade una regla de comparticion de cache KV: para tokens confirmados fuera de una ventana local de W = 64 tokens, todas las consultas de cada profundidad de bucle leen una cache KV compartida del ultimo bucle; dentro de la ventana, cada bucle lee sus propias entradas KV, de modo que las consultas concurrentes en profundidad solo comparten entradas ya confirmadas. Ademas se conserva la cache KV de la primera capa del primer bucle. El prompt se prellena una sola vez con atencion por bucle.

El entrenamiento consistio en un fine-tuning completo con destilacion propia de dos pasadas durante una epoca sobre 128M tokens procedentes de OpenThoughts3, ejecutado en 4,0 horas con cuatro GPU H100. El tokenizador, la plantilla de chat y la arquitectura base son identicos a los del modelo original. En decodificacion, 2DSD verifica con el ultimo bucle, por lo que el modelo mantiene las salidas greedy y la distribucion de muestreo del modelo de referencia; por defecto se usa decodificacion greedy y se puede muestrear con temperatura 0,6 y top-p 0,95.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas matematicos en modelo de bucle con R = 2 (el ejemplo de la model card es el calculo de la suma de los primeros 100 enteros positivos).
- Decodificacion especulativa bidimensional: actua como modelo objetivo verificado en 2DSD, con un drafter asociado en el repositorio de SqueezeAILab.
- Compatibilidad con la plantilla de chat y el tokenizador del modelo base Nanbeige4.2-3B.
- Modo de muestreo configurable (greedy por defecto; muestreo con temperatura y top-p).
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de bajo coste en memoria: la comparticion de cache KV entre bucles reduce el espacio ocupado por la cache en comparacion con mantener caches separadas por bucle, lo que resulta adecuado para despliegues con muchos usuarios concurrentes sobre GPU de gama media.
- Generacion acelerada con decodificacion especulativa: el modelo se integra como target en el pipeline 2DSD (`--model nanbeige4.2-3b`), verificado por el ultimo bucle, para acelerar la generacion manteniendo las salidas greedy del modelo base.
- Razonamiento matematico en produccion: el modelo esta adaptado sobre OpenThoughts3, un dataset orientado a razonamiento, y la propia model card usa como ejemplo un problema aritmetico; encaja en asistentes de calculo y resolucion de problemas paso a paso.
- Chat conversacional en aplicaciones de asistencia: la plantilla de chat heredada del modelo base y el pipeline conversacional permiten desplegarlo como backend de dialogo multi-turno.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible para medir la ganancia de 2DSD frente a decodificacion autoregresiva estandar en modelos con bucles.
- Prototipado con fine-tuning posterior: al estar bajo Apache-2.0 y conservar arquitectura, tokenizador y plantilla del base, puede adaptarse con LoRA o fine-tuning completo a dominios concretos sin restricciones de licencia para uso comercial.
- Despliegue en entornos con presupuesto limitado de VRAM: con 4,17 mil millones de parametros, cabe en GPU de consumo si se dispone de pesos cuantizados; sin embargo, no se publican cuantizaciones oficiales, por lo que habria que generarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,3 GB solo para pesos (4,17 mil millones de parametros x 2 bytes), mas la cache KV. Dado que el repo pesa 8,4 GB, una GPU de 16 GB o mas es lo recomendable para ejecutar sin cuantizar.
- En cuantizacion (no publicada oficialmente, habria que generarla): en 8 bits rondaria los 4,2 GB de pesos y en 4 bits los 2,1 GB, mas cache KV; no hay datos verificados de cuantizaciones convertidas.
- GPU recomendadas: las pruebas de entrenamiento se hicieron en cuatro H100. Para inferencia, una H100 o A100 ofrece holgura; en GPU de consumo una RTX 4090 (24 GB) ejecuta los pesos en BF16 con cache KV, y tarjetas de 16 GB como la RTX 4080 pueden ser suficientes segun la longitud de contexto.
- Opciones de despliegue: el modelo usa `custom_code` y requiere la regla de comparticion de cache KV implementada en el repositorio SqueezeAILab/2DSD; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI. La ejecucion documentada es mediante `scripts/generate.py --model nanbeige4.2-3b`.
- Latencia y throughput: no disponibles. La model card solo indica el coste de adaptacion (4,0 horas en cuatro H100 sobre 128M tokens).
- Consumo de almacenamiento: 8,4 GB para el repositorio completo en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD-Nanbeige4.2-3B shared-KV (este) | 4.169.800.704 | No disponible | Target con comparticion de cache KV (W = 64) | Apache-2.0 | Hugging Face + repo SqueezeAILab/2DSD |
| Nanbeige4.2-3B (base) | 4.169.800.704 (metadatos de este repo; el base figura como 3B) | No disponible | No adaptado para 2DSD | Apache-2.0 | Hugging Face (Nanbeige/Nanbeige4.2-3B) |
| Alternativas de 3-4B de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento en benchmarks que permitan comparar numericamente este modelo con alternativas.

## Limitaciones y advertencias

- El modelo requiere el codigo de 2DSD para aplicar la regla de comparticion de cache KV; cargarlo con transformers estandar o con runners que no implementen dicha regla daria resultados incorrectos o fallos.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) ni datos de longitud de contexto; habra que validar la ventana real y generar las cuantizaciones antes de usarlo en produccion.
- No se declaran idiomas soportados en los metadatos; el modelo base es de origen chino (Nanbeige), por lo que el rendimiento en castellano no esta verificado.
- No hay resultados de benchmarks publicados para esta adaptacion; no es posible acreditar su calidad respecto al base ni frente a otros modelos del mismo tamano.
- Riesgo de alucinacion: al ser un modelo de 4,17 mil millones de parametros, es esperable un riesgo apreciable en tareas de conocimiento factual, sin datos especificos que lo cuantifiquen.
- El pipeline de 2DSD verifica con el ultimo bucle y preserva las salidas greedy y la distribucion de muestreo del modelo vendido, pero no consta una comparacion empirica publicada de equivalencia exacta con el base.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, que permite uso comercial con atribucion y conservacion del aviso de licencia; al derivar del modelo base, aplican tambien las condiciones de este.
- La model card no detalla hiperparametros de entrenamiento (tasa de aprendizaje, longitud de secuencia, regimen de destilacion), lo que limita la reproducibilidad.
- El modelo se creo en noviembre de 2026 y se actualizo en diciembre de 2026, con 600 descargas y 1 like: el ecosistema comunitario es muy reducido y no hay reportes externos de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Preprint arXiv: arXiv:2612.35772 (referenciado en los tags del Hub y en la cita de la model card)
