# mradermacher/Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo base Inkling-2-Mini-pi-adapted-abliterated, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 26.070 millones de parametros (26B) que ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos orientada a eliminar los mecanismos de rechazo o censura aprendidos durante el ajuste de alineamiento. El repositorio contiene unicamente los pesos cuantizados, no el modelo original en precision completa.

La relevancia de esta publicacion es limitada y muy especifica: se dirige a usuarios que ya conocen el modelo base y necesitan ejecutarlo en hardware con recursos restringidos mediante llama.cpp u otros motores compatibles con GGUF. El autor ha generado un conjunto amplio de cuantizaciones (desde Q2_K hasta Q6_K, incluyendo variantes IQ), lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni la licencia del modelo original en la informacion proporcionada. El repositorio tiene un tamano de 11,0 GB y, en el momento de la consulta, registra cero descargas y un "me gusta", lo que indica una publicacion muy reciente y practicamente sin validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo conversacional, inferido del pipeline; no confirmado en la informacion) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El dato de parametros totales (26,07B) proviene de los safetensors del modelo original referenciado, no del repositorio GGUF. El nombre del modelo sugiere una variante "Mini" de una familia denominada Inkling-2, con un ajuste adicional ("pi-adapted") y un proceso de abliteration, pero no se detalla en que consiste cada etapa ni que datos se utilizaron.

La unica informacion tecnica concreta es que las cuantizaciones se han generado con el metodo de imatrix (importance matrix), lo que suele mejorar la calidad de las cuantizaciones de baja precision al ponderar los pesos segun su importancia para la salida. El autor indica que se trata de cuantizaciones "weighted/imatrix" del modelo prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated. No se documentan tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO).

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; no se indica que sea multimodal.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Efecto de la abliteration: se espera que el modelo tenga una menor tendencia a rechazar peticiones, pero no se documenta el alcance ni las consecuencias de esta modificacion.

## Casos de uso

- Experimentacion con modelos abliterated: el modelo permite a investigadores estudiar el efecto de la eliminacion de mecanismos de rechazo sobre el comportamiento conversacional, comparando respuestas con el modelo base no modificado.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M o Q5_K_M, un modelo de 26B puede ejecutarse en GPUs con 16-24 GB de VRAM mediante llama.cpp, lo que facilita pruebas locales sin infraestructura de datacenter.
- Generacion de texto creativo sin restricciones tematicas: para usuarios que necesitan un modelo conversacional que no aplique filtros de contenido en tareas de escritura de ficcion o guiones.
- Prototipado de chatbots: el tag conversacional sugiere su uso en asistentes de dialogo, aunque sin datos de contexto ni benchmarks no puede garantizarse su calidad en produccion.
- Evaluacion comparativa de cuantizaciones: el amplio conjunto de variantes (desde Q2_K hasta Q6_K) permite medir la degradacion de calidad segun la precision, util para estudiar el impacto de la cuantizacion en modelos de 26B.
- Investigacion sobre seguridad y alineamiento: el modelo sirve como caso de estudio de los riesgos de distribuir variantes abliterated sin documentacion de licencia ni evaluaciones de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26,07B parametros):
  - Q2_K / IQ2: aproximadamente 8-10 GB.
  - Q3_K_M / IQ3: aproximadamente 11-13 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 15-17 GB.
  - Q5_K_M: aproximadamente 18-20 GB.
  - Q6_K: aproximadamente 21-23 GB.
  - Precision completa (FP16): aproximadamente 52 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4-Q6; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para precision alta o lotes grandes.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo cuantizaciones bajas) y GPUs con 24 GB o mas para Q4 en adelante.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y motores compatibles con GGUF (vLLM con soporte GGUF limitado). El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable. El modelo base no esta documentado en la informacion proporcionada (arquitectura, contexto y licencia desconocidos), y no se conocen modelos comparables de la misma familia o tamano con datos verificables. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio del modelo base antes de cualquier uso en produccion.
- Proceso de abliteration: la eliminacion de mecanismos de rechazo puede aumentar el riesgo de generar contenido danino, ofensivo o inseguro; no se documentan evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones, no puede estimarse la fiabilidad factual del modelo.
- Idiomas y contexto desconocidos: no se puede garantizar el rendimiento en castellano ni en conversaciones de contexto largo.
- Cuantizaciones de baja precision (Q2, IQ2): degradacion de calidad esperada; no se han publicado evaluaciones comparativas entre variantes.
- Sin validacion comunitaria: cero descargas y un "me gusta" en el momento de la consulta; el repositorio no ha sido probado de forma amplia.
- Modelo base no verificado: no se dispone de la model card del modelo original ni de informacion sobre su procedencia, lo que impide evaluar su calidad y sesgos.
- Trazabilidad limitada: al ser una cuantizacion de un modelo a su vez derivado de otro, la cadena de responsabilidad sobre datos y licencia es dificil de verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF
- Modelo base referenciado: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Perfil del autor: https://huggingface.co/mradermacher
