# Gaym/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. La ficha que nos ocupa, publicada por el usuario Gaym, es una cuantizacion en formato GGUF del modelo base original en BF16, pensada para ejecucion en hardware de consumo mediante llama.cpp y sus derivados. El repositorio incluye dos artefactos principales: una cuantizacion IQ2_M de 5,81 GB orientada a equipos con 8 GiB de memoria y una Q4_K_M de 9,12 GB orientada a equipos con 16 GiB.

El modelo resuelve el problema de ejecutar un MoE de 15B con contexto largo en GPUs de consumo y en Apple Silicon, manteniendo un equilibrio entre tamano en disco y fidelidad respecto a los pesos nativos. La model card documenta mediciones de divergencia KL frente a la referencia BF16, asi como pruebas de rendimiento en Apple M5 con 24 GiB de memoria unificada y en una NVIDIA A100 de 80 GB, lo que permite estimar latencia y throughput con bastante detalle.

La relevancia actual radica en que permite desplegar un modelo de 15B con activacion dispersa en estaciones de trabajo modestas, con licencia Apache 2.0 y soporte para ingles y chino. La informacion disponible no detalla la arquitectura interna mas alla de la naturaleza MoE ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (segun denominacion A2.5B) |
| Longitud de contexto | Probada hasta 32K tokens en las mediciones del autor; maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_M (3,096 bits/peso) y Q4_K_M (4,861 bits/peso); alias heredados 8gb.gguf y 16gb.gguf |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos nativos BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 15.000 millones de parametros totales y alrededor de 2.500 millones activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. La informacion proporcionada no especifica el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension oculta. Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF, DPO o similar.

La innovacion tecnica documentada en esta ficha no reside en el modelo base sino en el proceso de cuantizacion. El autor emplea calibracion con imatrix (matriz de importancia) para las cuantizaciones, y publica mediciones de divergencia KL frente a la referencia BF16 en posiciones puntuadas sobre conjuntos de validacion separados para texto general y codigo. Para IQ2_M frente a la cuantizacion de bartowski, la KL media resulta un 14,4 % superior en texto general y un 3,72 % inferior en codigo. Para Q4_K_M frente a la version de openbmb, la KL media es 2,07 veces mayor en texto general y 2,01 veces mayor en codigo. Estos datos permiten comparar la fidelidad relativa de cada artefacto, aunque no se acompanan de cifras absolutas de KL.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones, segun el pipeline text-generation declarado.
- Generacion de codigo: la model card evalua explicitamente la divergencia KL en un conjunto de validacion de codigo, lo que indica que el modelo base esta entrenado para esta tarea.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servidores compatibles con la API de OpenAI.
- Soporte de contexto largo: las pruebas se realizan hasta 32K tokens, con prefill y decodificacion medidos a esa longitud.
- Ejecucion local en llama.cpp y derivados, incluyendo backends Metal y CUDA.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con la cuantizacion Q4_K_M (9,12 GB) el modelo cabe en una GPU de 16 GiB y permite conversaciones multi-turno con contexto de hasta 32K tokens, util para resumen de documentos largos o historiales extensos.
- Generacion de codigo en entornos con GPU de consumo: la cuantizacion IQ2_M mantiene una divergencia KL inferior a la del incumbent en el conjunto de codigo, por lo que es una opcion razonable para autocompletado y explicacion de fragmentos en un portatil con 8 GiB de memoria.
- Despliegue en Apple Silicon: las mediciones en un M5 con 24 GiB muestran 54,6 tok/s de decodificacion a 8K de contexto y 19,9 tok/s a 32K con IQ2_M, suficiente para asistentes interactivos en local sin GPU dedicada.
- Servicio de inferencia en servidor con A100: con Q4_K_M se alcanzan 159,3 tok/s de decodificacion a 8K de contexto y 4.730 tok/s de prefill, adecuado para atender varias peticiones concurrentes en un endpoint compatible con la API de OpenAI.
- Traduccion y procesamiento bilingue ingles-chino: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en pipelines de localizacion o atencion al cliente en esos mercados.
- Prototipado de agentes y pipelines de razonamiento: la naturaleza MoE con 2,5B parametros activos reduce el coste por token, lo que abarata iteraciones largas en entornos de desarrollo con presupuesto de GPU limitado.
- Experimentacion academica con cuantizaciones: la publicacion de metricas KL y de scripts de medicion permite reproducir comparativas entre artefactos, util para investigacion sobre compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta divergencia KL y metricas de rendimiento en hardware concreto.

Rendimiento medido por el autor:

| Hardware | Artefacto | Contexto | Prefill (tok/s) | Decode (tok/s) | Memoria pico |
|---|---|---|---|---|---|
| Apple M5, 24 GiB | IQ2_M | 8K | 838,90 | 54,60 | 5,78 GiB |
| Apple M5, 24 GiB | IQ2_M | 32K | 345,99 | 19,86 | 6,49 GiB |
| Apple M5, 24 GiB | Q4_K_M | 8K | 798,45 | 51,94 | 8,86 GiB |
| Apple M5, 24 GiB | Q4_K_M | 32K | 340,73 | 19,64 | 9,57 GiB |
| NVIDIA A100 80GB | IQ2_M | 8K | 4.730,28 | 159,30 | 6,13 GiB |
| NVIDIA A100 80GB | Q4_K_M | 8K | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Divergencia KL frente a BF16 nativo:

| Artefacto | Referencia | Texto general | Codigo |
|---|---|---|---|
| IQ2_M | bartowski (misma clase) | +14,4 % | -3,72 % |
| Q4_K_M | openbmb (misma clase) | 2,07x | 2,01x |

## Requisitos de hardware

- VRAM estimada: 5,81 GB en disco para IQ2_M y 9,12 GB para Q4_K_M; el consumo en ejecucion incluye cache KV y buffers, con picos medidos de 5,78 GiB (IQ2_M, 8K) y 9,57 GiB (Q4_K_M, 32K).
- GPU recomendadas: A100 80GB para servicio concurrente; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto largo; GPUs de 8-12 GB para IQ2_M con contexto moderado.
- Cabe en GPU de consumo: si. IQ2_M en tarjetas de 8 GB (con reserva ajustada a 32K) y Q4_K_M en tarjetas de 16 GB o superiores.
- Apple Silicon: probado en M5 con 24 GiB de memoria unificada; el conjunto de trabajo recomendado reportado por Metal es de 20 GiB.
- Opciones de despliegue: llama.cpp y sus envoltorios (Ollama, LM Studio, llama-cpp-python), servidores compatibles con la API de OpenAI por el tag endpoints_compatible; vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput: ver tabla de benchmarks. La decodificacion cae de aproximadamente 54 a 20 tok/s en M5 al pasar de 8K a 32K de contexto, y de 159 tok/s a valores no disponibles en A100 al aumentar el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15,0B | ~2,5B | probado a 32K | Apache 2.0 | GGUF | Cuantizaciones IQ2_M y Q4_K_M con imatrix |
| Cuantizacion de bartowski (misma clase IQ2_M) | 15,0B | ~2,5B | no disponible | Apache 2.0 | GGUF | KL un 14,4 % menor en texto general, un 3,72 % mayor en codigo |
| Cuantizacion de openbmb (misma clase Q4_K_M) | 15,0B | ~2,5B | no disponible | Apache 2.0 | GGUF | KL aproximadamente la mitad que esta release en ambos dominios |
| Modelos densos de 7-8B (referencia generica) | 7-8B | 7-8B | variable | variable | GGUF, safetensors | Menor coste de memoria pero sin activacion dispersa; comparacion no disponible en la informacion |

No se dispone de comparativas con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La cuantizacion Q4_K_M de esta release presenta una divergencia KL aproximadamente el doble que la version de openbmb en la misma clase, lo que sugiere una perdida de fidelidad mayor de la esperada; conviene validar en la tarea concreta antes de usarla en produccion.
- IQ2_M, pese a su bajo peso, introduce un 14,4 % mas de divergencia en texto general frente al incumbent de su clase; el impacto en tareas de razonamiento o matematicas no esta medido.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni de sesgos; el riesgo de alucinacion no esta cuantificado.
- El contexto maximo nativo no se especifica; las pruebas se limitan a 32K y el rendimiento decodificando cae de forma notable a esa longitud.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre los pesos derivados; conviene conservar la atribucion a OpenBMB.
- El repositorio tiene 422 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- Los resultados de busqueda web recibidos no estan relacionados con el modelo y no aportan informacion adicional; se descartan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Artefacto IQ2_M: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF/blob/main/MiniCPM5-15B-A2.5B-IQ2_M.gguf
- Artefacto Q4_K_M: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF/blob/main/MiniCPM5-15B-A2.5B-Q4_K_M.gguf
- Alias heredados: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF/blob/main/8gb.gguf y https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-GGUF/blob/main/16gb.gguf
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
