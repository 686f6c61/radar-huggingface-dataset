# lowattnspan/Qwen4-35B-A3B-TLDR-GGUF

## Resumen

Qwen4-35B-A3B-TLDR es un ajuste fino mediante LoRA del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario lowattnspan y distribuido en formato GGUF para llama.cpp. Su objetivo es reducir el numero de tokens de razonamiento (thinking tokens) que el modelo base genera en tareas de matematicas y conocimiento general, manteniendo la precision lo mas cerca posible del original. El adaptador se entrena sobre las propias respuestas del modelo base, recortando unicamente las respuestas desbocadas en el punto donde el modelo ya habia alcanzado la solucion correcta.

El modelo conserva la arquitectura, los ficheros y los niveles de `reasoning_effort` del base, e incorpora capacidades multimodales (image-text-to-text) gracias al proyector de vision heredado. Los pesos se ofrecen en cuantizaciones Q4_K_M y Q8_0, junto con el proyector de vision en BF16 y la cabeza de prediccion multi-token (MTP) en Q8_0.

Es relevante porque aborda un problema practico de coste: los modelos con modo de razonamiento extendido consumen grandes cantidades de tokens en preguntas faciles. El autor documenta un protocolo de evaluacion preregistrado y publica resultados honestos, incluido el hecho de que el modelo no supera el criterio de envio fijado de antemano, lo que lo convierte en un caso interesante para quienes evaluan tecnicas de eficiencia en tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen4-35B-A3B, presumiblemente MoE segun el sufijo A3B) |
| Parametros totales | 56.376.690.560 (dato real en safetensors del base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); BF16 para mmproj y pesos de referencia en vLLM |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, release b12992); base en safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del base Qwen4-35B-A3B, un transformer con capacidades multimodales (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) que actua como draft head para decodificacion especulativa. El ajuste consiste en un adaptador LoRA de bajo rango fusionado en los pesos, sin cambios estructurales: mismos ficheros, misma arquitectura y mismos niveles de `reasoning_effort` que el modelo original.

El entrenamiento se realizo sobre 2.987 problemas resueltos por el propio Qwen4 base a esfuerzo `high`: 2.000 problemas de matematicas de competicion de DeepScaleR y 987 preguntas de MMLU-Pro, ninguno perteneciente a los conjuntos de practica o de test. La innovacion consiste en identificar las respuestas con desbordamiento de tokens (runaway answers), que concentran la mayor parte del pensamiento, y recortarlas en el punto donde el modelo ya habia alcanzado la respuesta correcta, dejando intactas las respuestas normales. No se documenta el uso de RLHF ni DPO adicional.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), con niveles de `reasoning_effort` (`high`, `low`) heredados del base.
- Razonamiento matematico de competicion (AIME, HMMT, DeepScaleR) y conocimiento general (MMLU-Pro, GPQA-Diamond, SuperGPQA).
- Capacidades multimodales image-text-to-text mediante el proyector de vision `mmproj` en BF16.
- Reduccion de tokens de razonamiento en respuestas que el base desborda, manteniendo la precision en el resto.
- Seguimiento de instrucciones estrictas (evaluado con IFBench en modo strict).
- Soporte de decodificacion especulativa mediante la cabeza MTP incluida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de eficiencia en tokens: util para investigadores que miden el compromiso entre precision y coste de razonamiento, ya que el autor publica intervalos de confianza y un protocolo preregistrado reproducible.
- Despliegue local con llama.cpp: los ficheros Q4_K_M (33,6 GB) permiten ejecutar un modelo de 56.000 millones de parametros en hardware de gama alta de consumo o en estaciones de trabajo con suficiente VRAM, sin depender de APIs.
- Razonamiento matematico con presupuesto de tokens ajustado: en pipelines donde cada token de pensamiento cuesta, el modelo reduce el consumo medio en benchmarks como SuperGPQA (21,5 %) o MMLU-Pro (16,2 %) a costa de una perdida acotada de precision.
- Prototipado de asistentes multimodales: el proyector de vision heredado permite experimentar con entradas de imagen y texto en local antes de pasar a produccion.
- Investigacion sobre ajuste LoRA para control de verbosidad: sirve como referencia metodologica para quienes quieran replicar el enfoque de recorte de respuestas desbocadas en otros modelos.
- Comparacion de niveles de esfuerzo: permite contrastar el efecto de `high` y `low` frente al base y decidir que configuracion conviene en cada tarea.

## Benchmarks y rendimiento

Los resultados se midieron sobre los pesos BF16 en vLLM, no sobre las cuantizaciones GGUF. Comparacion frente al base, ambos a esfuerzo `high`, en el conjunto de test nuevo (primera mirada):

| Benchmark | Precision base | Precision TLDR | Diferencia (IC 95 %) | Tokens pensamiento base | Tokens TLDR | Reduccion (IC 95 %) |
|---|---|---|---|---|---|---|
| SuperGPQA, hard (500 x 2 semillas) | 63,2 % | 62,4 % | -0,8 (-2,8 a +1,1) | 9.251 | 7.259 | 21,5 % (13,7 a 29,1) |
| HMMT Feb 2026 (33 x 8 semillas) | 87,1 % | 81,8 % | -5,3 (-9,5 a -1,1) | 20.829 | 18.771 | 9,9 % (3,7 a 17,1) |
| MMLU-Pro (segundo corte de 1.000 preguntas) | 85,1 % | 85,2 % | +0,1 (-1,4 a +1,6) | 1.298 | 1.087 | 16,2 % (2,7 a 28,0) |

En el primer conjunto de test (tercer modelo en ver esas preguntas), la media de los tres benchmarks de precision arroja un 20,5 % menos de tokens de pensamiento con -0,5 puntos de precision (peor benchmark -0,8). Comparado con bajar el base a `low`, el base a `low` usa un 22,5 % menos de tokens con -1,3 puntos de media, mientras que TLDR a `high` usa un 15,9 % menos con -2,0 puntos. El autor declara explicitamente que el modelo no supera el criterio de envio fijado (al menos 10 % menos tokens, como maximo 1,5 puntos perdidos de media y ningun benchmark por debajo de 3 puntos).

## Requisitos de hardware

- VRAM estimada: aproximadamente 34 GB para Q4_K_M (33,6 GB de pesos) y unos 56 GB para Q8_0 (55,9 GB), mas el proyector de vision (0,8 GB) y la cabeza MTP (1,9 GB) si se usan.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; RTX 4090 (24 GB) no cabe en Q4_K_M sin offload a CPU o sin cuantizaciones menores no publicadas.
- Cabe en GPU de consumo: no en configuracion monogpu de 24 GB; si en configuraciones multi-GPU o con offload parcial en llama.cpp.
- Opciones de despliegue: llama.cpp (release b12992 o superior) para GGUF; vLLM (`vllm/vllm-openai:qwen4`) para los pesos BF16 del base con el adaptador fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada; los benchmarks se ejecutaron en una sola GPU con muestreo de pensamiento recomendado por Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TLDR | 56,4 B (total) | no disponible | apache-2.0 | GGUF, safetensors | Reduce tokens de pensamiento con perdida acotada de precision |
| Qwen4-35B-A3B (base) | 56,4 B (total) | no disponible | apache-2.0 | safetensors | Referencia de precision y verbosidad; permite `reasoning_effort` |
| Qwen4-35B-A3B a `low` | 56,4 B (total) | no disponible | apache-2.0 | safetensors | Alternativa directa: 22,5 % menos tokens y -1,3 puntos de media |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no supera el criterio de envio preregistrado: pierde 2,0 puntos de precision de media y hasta 5,3 puntos en HMMT Feb 2026, por lo que no puede afirmarse que sea tan preciso como el base.
- Las cuantizaciones GGUF no se evaluaron por separado; todos los numeros proceden de los pesos BF16 en vLLM, de modo que el rendimiento real en Q4_K_M o Q8_0 puede diferir.
- El ajuste se entreno solo con problemas de matematicas de competicion y MMLU-Pro; su comportamiento en otros dominios (codigo, tareas de agente, vision) no esta caracterizado.
- Los resultados del primer conjunto de test estan contaminados por haber sido usado con dos modelos previos; el autor lo reconoce y publica ambos conjuntos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes al modelo base.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B.
- El autor advierte que el modelo es el tercero probado y que los dos anteriores fallaron el criterio; utilicelo como experimento de eficiencia, no como sustituto garantizado del base.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR-GGUF
- Modelo TLDR en BF16: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Protocolo preregistrado: https://github.com/CarlKho-Minerva/qwen4-short-thinking/blob/main/PREREG.md
- Repositorio del proyecto: https://github.com/CarlKho-Minerva/qwen4-short-thinking
