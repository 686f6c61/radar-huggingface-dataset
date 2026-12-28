# crponcelet/NemoChonk-41B-203E-NVFP4

## Resumen
NemoChonk-41B-203E-NVFP4 es una version experimental derivada por poda de expertos del modelo base Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), publicada por el usuario crponcelet en Hugging Face. Conserva aproximadamente el 40 % de los 512 expertos originales (203 de 512) y cuantiza los pesos a NVFP4, de modo que un modelo de 95 B con 7 B de parametros activos pueda ejecutarse en una GPU Blackwell de clase 32 GB, con un peso de 29 GB (repositorio de 30,3 GB) frente a los 59 GB del original.

La propuesta no es la maxima calidad posible en ese tamano, sino un estudio abierto y reproducible: el autor publica metodo, puntuaciones, perdidas y parches de vLLM, asi que el modelo sirve tanto para inferencia en local con interoperatividad OpenAI como para investigar poda de MoE, cuantizacion de 4 bits y destilacion. Resuelve la falta de memoria de los equipos de consumo para ejecutar un modelo de razonamiento largo con agentes, llamadas a herramientas y vision, y lo hace con 256k tokens de contexto dentro de un presupuesto de memoria de 32 GB.

En esos numeros demuestra aproximadamente el 90 % del rendimiento matematico y el 82 % del cientifico del original, junto con un 89 % en decisiones de siguiente accion (tool calling). Es una publicacion reciente (creada el 28 de diciembre de 2026) sin descargas ni likes registrados y sin afiliacion con Mistral ni con NVIDIA. El punto debil que el propio autor declara es el recuerdo factual: conviene conectarlo a documentos o a busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado por poda de expertos y destilacion; soporte de decodificacion especulativa MTP (multi-token prediction) |
| Parametros totales | 41 B en esta version (203 expertos); el modelo original tiene 95 B con 512 expertos |
| Parametros activos | Aproximadamente 7 B (etiqueta A7B heredada del modelo base); cifra exacta de activos tras la poda no disponible |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA para Blackwell) en los pesos de esta version |
| Idiomas soportados | Ingles y frances |
| Licencia | mistral-5-ecosystem-open-weight-license (campos license: other y license_name en la model card) |
| Formato de pesos | NVFP4 para vLLM; el repositorio incluye servicio y parches en Docker y fuera de Docker |
| Tamano | 29 GB de descarga (repositorio de 30,3 GB) |
| Hardware requerido | GPU Blackwell (SM120), driver NVIDIA reciente (probado con 615.71), Docker con NVIDIA Container Toolkit |
| Versiones probadas | RTX PRO 6000 con presupuesto de 30 GiB de memoria; RTX 5090 fisica no probada |

## Arquitectura y entrenamiento
El modelo es un MoE cuyos pesos provienen del checkpoint Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), que el autor toma como referencia. La modificacion consiste en retirar el 60 % de los expertos (se conservan 203 de 512) y destilar o ajustar la red resultante para que mantenga el comportamiento del original en razonamiento, codigo, matematica y decisiones de siguiente accion. Despues, los pesos se cuantizan a NVFP4, el formato de coma flotante de 4 bits de NVIDIA orientado a GPUs Blackwell, lo que reduce el peso en disco de 59 GB a 29 GB.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso concreto de RLHF o DPO en el modelo base. El aporte tecnico documentado es la metodologia de poda y destilacion (metodo, puntuaciones, perdidas y parches publicados), la cuantizacion NVFP4 y el uso de decodificacion especulativa MTP: con SPEC=mtp3 se alcanzan 437 tokens/s agregados en cuatro peticiones simultaneas, mientras que para un solo usuario conviene desactivarla. El despliegue necesita una version parcheada de vLLM (fork de Mistral mas cinco parches del autor), pinneada en el Dockerfile y en service/requirements.lock.

## Capacidades
- Generacion de texto con modo de razonamiento extenso, configurable con el parametro reasoning_effort (por ejemplo, high).
- Razonamiento matematico y cientifico: el autor reporta aproximadamente el 90 % de la puntuacion matematica del original y el 82 % de la cientifica.
- Generacion de codigo, con una prueba de codigo repetida tras un fallo del arnes de evaluacion (detalles no disponibles).
- Llamadas a herramientas y function calling, con integracion declarada con servidores MCP; conserva el 89 % de la puntuacion del original en decisiones de siguiente accion y el mismo comportamiento a la hora de no llamar a una herramienta.
- Uso en agentes: tareas que requieren varios pasos y varias llamadas a herramientas.
- Vision: procesamiento de imagenes, graficos y paginas escaneadas.
- Multilingue en ingles y frances.
- Contexto de 256k tokens, con carga de documentos completos o bases de codigo.
- API compatible con OpenAI en el servidor vLLM (chat/completions), ejecutable sin conexion tras la instalacion.

## Casos de uso
- Asistentes privados en local: un asistente que atiende conversaciones y documentos sensibles sin salir de la maquina, aprovechando los 256k tokens de contexto y los 29 GB de pesos en una GPU de 32 GB.
- Ayuda de programacion con revision humana: genera codigo y termina en llamadas a herramientas dentro de un flujo controlado, util si el desarrollador valida cada accion.
- Agentes con herramientas en prototipo: el modelo encadena llamadas MCP y decide con criterio cuando no invocar ninguna herramienta, lo que reduce ejecuciones innecesarias en demos y pruebas.
- Analisis de documentos largos: informes completos o bases de codigo cargadas en contexto para preguntas concretas, con vision para tablas o paginas escaneadas.
- Investigacion sobre poda de MoE: comparar 203 expertos frente a 512 permite medir la caida de rendimiento por tarea con la misma infraestructura.
- Estudio de cuantizacion de 4 bits: comparar NVFP4 con builds GGUF de 2,25 a 3,25 bits del mismo modelo base a igualdad de presupuesto de memoria.
- Automatizacion de servidores vLLM: la API compatible con OpenAI y la decodificacion especulativa MTP permiten servir varias peticiones simultaneas a 437 tokens/s agregados.
- Evaluacion comparativa con el original: repetir la misma bateria de pruebas con los parametros de esfuerzo de razonamiento en alto y contrastar con el modelo de 95 B.

## Benchmarks y rendimiento
No se han publicado tablas completas con numeros de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. La model card solo da relaciones porcentuales frente al modelo original y dos cifras de rendimiento GPQA (una de ellas del build GGUF de terceros). Estos son los datos anunciados:

| Metrica | NemoChonk-41B-203E-NVFP4 | Original (referencia) | Nota |
|---|---|---|---|
| Rendimiento matematico | 90 % | 100 % | Relativo a la puntuacion del original; prueba no disponible |
| Rendimiento cientifico | 82 % | 100 % | Relativo; prueba no disponible |
| GPQA Diamond | 73,7 % | no disponible | Frente a 88,9 % del GGUF de ISTA DASLab (28 GB) |
| Decisiones de siguiente accion | 89 % | 100 % | Relativo; alinear llamadas a funciones |
| Throughput, un usuario | 145 tokens/s | no disponible | RTX PRO 6000, presupuesto de 30 GiB |
| Throughput, cuatro peticiones | 437 tokens/s | no disponible | Con SPEC=mtp3 (MTP activado) |
| Contexto verificado | 256k tokens | 256k tokens | Dentro de 32 GB de memoria |

El protocolo se fijo antes de conocer los resultados finales y no se repitio para mejorar puntuaciones; la unica excepcion fue la prueba de codigo, repetida tras un fallo del arnes. Los resultados se compararon con respuestas de referencia del original, algunas generadas anteriormente y otras propias de esta evaluacion.

## Requisitos de hardware
- VRAM estimada: 29 GB de pesos NVFP4, mas cache KV para hasta 256k tokens, dentro de un presupuesto de 32 GB de memoria; el autor limita la ejecucion a 30 GiB en sus pruebas.
- GPU recomendadas: cualquier Blackwell de clase 32 GB (SM120). El autor referencia una RTX PRO 6000; la RTX 5090 fisica no esta probada.
- Soporte para tarjetas no Blackwell: no disponible. El formato NVFP4 y el fork de vLLM usados dependen de SM120.
- Cabe en GPU de consumo: si, por la clase de memoria (32 GB) sujeta a esa generacion de arquitectura; no consta soporte para GPUs Ampere o Ada.
- Opciones de despliegue: vLLM parcheado (fork de Mistral mas cinco parches) en Docker, con imagen que pinnea dependencias. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para esta version NVFP4.
- Latencia y throughput: 145 tokens/s para un usuario en RTX PRO 6000; 437 tokens/s agregados en cuatro peticiones con SPEC=mtp3. Para un solo usuario se recomienda omitir SPEC=mtp3.
- Primer arranque: tarda varios minutos (compilacion y carga) y el servidor escucha en todas las interfaces salvo que se fije HOTE=127.0.0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-41B-203E-NVFP4 | 41 B totales (203 de 512 expertos), ~7 B activos | 256k | NVFP4, 29 GB | 73,7 % en GPQA Diamond; 90 % de la matematica del original | mistral-5-ecosystem-open-weight-license | Hugging Face, sin solicitud de acceso, vLLM Blackwell |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95 B totales, ~7 B activos | 256k | Peso original, 59 GB | 100 % de referencia en las metricas del autor | licencia del modelo base (no confirmada aqui) | Hugging Face, modelo base |
| ISTA DASLab NemoChonk Nano 95B A7B GSQ-RCO GGUF | 95 B totales, 512 expertos | no disponible | GGUF de 28 GB, 2,25 a 3,25 bits | 88,9 % en GPQA Diamond | no disponible | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El recuerdo factual es el punto debil declarado: conviene conectar documentos o busqueda y no confiar en la memoria del modelo.
- Version experimental: el autor recomienda evaluar en las tareas propias antes de usar en produccion.
- No esta destinado a decisiones medicas, legales, financieras ni de seguridad, ni a agentes sin supervision.
- Riesgo de alucinacion inherente a modelos de este tipo; la caida al 82 % en la metrica cientifica respecto al original sugiere perdidas en el conocimiento mas fino.
- Solo ingles y frances: el castellano no aparece entre los idiomas declarados.
- Depende de hardware Blackwell (SM120) y de un fork de vLLM con cinco parches y dependencias pinneadas; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Licencia de ecosistema de Mistral con campo license: other; hay que revisar los terminos de uso comercial en LICENSE.md antes de productivizar.
- Pruebas y evaluaciones realizadas por un autor independiente, sin afiliacion ni respaldo de Mistral ni de NVIDIA.
- RTX 5090 no verificada: el rendimiento en tarjetas de consumo de esa generacion es una incognita.
- Memoria: las cifras provienen de una RTX PRO 6000 limitada a 30 GiB, no de una GPU fisica de 32 GB de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4
- Archivos del modelo: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4/tree/main
- Discusiones: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4/discussions
- Licencia: LICENSE.md en el repositorio del modelo
- Version en frances: README.fr.md en el repositorio del modelo
- Fork de vLLM citado: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de ISTA DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
