# Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expNVFP4-mix-GGUF

## Resumen

Inkling-2-Mini-selective-Q6_K-expNVFP4-mix es una cuantizacion GGUF selectiva del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por el usuario Joakimpalm-Zen bajo licencia Apache 2.0. El modelo base es un MoE "looped" de 26.070.389.376 parametros (24 capas, 48 aplicaciones con las capas 6 a 17 repetidas 3 veces, 128 expertos con 8 activos), y esta cuantizacion ocupa 14,30 GB en disco, lo que la situa en la franja de 16 GB de VRAM.

La particularidad del archivo es su estrategia de "precision selectiva": conserva 33 de las 40 pilas de expertos NVFP4 del publicador byte a byte y solo recuantiza las 7 pilas `gate_up` mas tempranas, las 8 pilas de cola (capas 20 a 23) y las 146 matrices densas/de cabeza mediante una matriz de importancia. El autor reporta una fidelidad frente a la referencia float32 del publicador de 0,01968 KLD medio y 99,47 % de top-1 en texto crudo, y 0,00919 KLD y 99,83 % en chat.

Es relevante ahora porque demuestra una via practica para servir un MoE de 26B en hardware de consumo sin degradar la distribucion de salida de forma apreciable, aunque con una dependencia fuerte de su propio runtime (Xyntetik Runner 1.23.0 o superior) para la ruta CUDA optimizada. El archivo tambien carga en llama.cpp, verificado en el build b12642.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas repetidas (looped MoE), 24 capas, 48 aplicaciones, 128 expertos |
| Parametros totales | 26.070.389.376 |
| Parametros activos | 8 expertos activos por token (numero de parametros activos no disponible) |
| Longitud de contexto | 64K (mencionado en la compatibilidad del Runner para la escalera de residencia por pila) |
| Tipos de cuantizacion | Mixta: Q6_K, NVFP4 (expertos), IQ3_XXS / IQ4_NL (kernels de expertos en CUDA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14.299.713.856 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural concreta: 24 capas fisicas que se aplican 48 veces, ya que las capas 6 a 17 se ejecutan tres veces cada una. Cada capa enruta a 128 expertos de los cuales 8 estan activos por token. Esta construccion "looped" aumenta la profundidad efectiva sin incrementar el numero de parametros, y es la razon por la que el recuento de aplicaciones (48) duplica el de capas (24).

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si esta documentado es el proceso de cuantizacion: el autor partio de la conversion GGUF bit-exacta del checkpoint del publicador (via unsloth/Inkling-2-Mini-GGUF, archivo UD-Q8_K_XL) y aplico su propio cuantizador con `--rewrite --type-plan --type-plan-strict --imatrix`, preservando las pilas NVFP4 originales donde la matriz de importancia no justificaba recuantizar. La matriz de importancia no se publica, por lo que el archivo no es reproducible byte a byte por terceros.

## Capacidades

- Generacion de texto conversacional y continuacion de texto crudo.
- Razonamiento multi-paso y modo "thinking" heredado del modelo base (tag `inkling2_loop`).
- Soporte de tool calling / function calling: el autor reporta 6/6 PASS en el protocolo de herramientas, tanto en CPU como en CUDA.
- Conformidad de plantilla de chat: 37/37 plantillas limpias y token-identicas.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la documentacion.
- Vision: no soportada; el archivo es solo texto y no incluye la torre de vision.
- Contexto largo: hasta 64K tokens con la escalera de residencia por pila del Runner 1.23.0.

## Casos de uso

- Atencion al cliente automatizada: con 64K tokens de contexto puede mantener conversaciones multi-turno largas con historial completo y documentos de referencia adjuntos, sin truncar el hilo.
- Asistente de codigo en local: el soporte de tool calling verificado permite integrarlo en agentes que invocan funciones, ejecutan tests y consultan documentacion dentro de un flujo de CI/CD.
- Despliegue en estacion de trabajo con GPU de consumo: sus 14,30 GB caben en tarjetas de 16 GB, lo que permite servir un MoE de 26B en local para prototipado y desarrollo sin coste de API.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre contratos o informes de decenas de miles de tokens aprovechando la ventana de 64K.
- Agentes multi-paso con razonamiento explicito: el modo thinking del modelo base es adecuado para tareas de planificacion donde se quiere trazar el razonamiento intermedio.
- Evaluacion de tecnicas de cuantizacion: el archivo sirve como referencia practica de precision selectiva para investigadores que comparan KLD y top-1 frente a float32 en sus propios pipelines.
- Backend de chat autoalojado: con endpoints compatibles puede sustituir a APIs comerciales en entornos con requisitos de soberania de datos.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad frente a la referencia float32 del publicador, no benchmarks de tarea (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | Texto crudo | Chat |
|---|---|---|
| KLD medio (ruta CPU, `--gpu off`, 12 hilos) | 0,01968 | 0,00919 |
| Top-1 con margen cualificado (CPU) | 99,47 % | 99,83 % |
| KLD medio (ruta CUDA, `-c 4096 -b 64`) | 0,01968 | 0,00920 |
| Top-1 con margen cualificado (CUDA) | 99,47 % | 99,83 % |

| Comparativa de fidelidad (gate sellado de 8 documentos, 20.792 posiciones) | Resultado |
|---|---|
| Frente a la cuantizacion base del autor | R = 0,3611 [0,3513, 0,3712], 8/8 documentos |
| Frente a los 13 archivos de la comunidad probados | 8/8 documentos en las 14 comparaciones |
| Mejor comparador (drofn/Inkling-2-Mini-16GB-GGUF, 96K) | 0,8263 [0,8052, 0,8475] |
| Top-1 con margen cualificado global | 99,81 % |

## Requisitos de hardware

- VRAM estimada: 14,30 GB de pesos; con overhead de contexto y cache KV, prever 16 GB o mas para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, justo), A100 y H100 para serving de mayor concurrencia.
- Cabe en GPU de consumo de 16 GB, aunque con margen ajustado; en 24 GB hay holgura para contexto largo.
- Despliegue: Xyntetik Runner 1.23.0 o superior (ruta CUDA con kernels IQ3_XXS / IQ4_NL y escalera de residencia a 64K), llama.cpp (verificado en b12642, commit 5bacb7c86) y Runner 1.22.1 solo por ruta CPU (`--gpu off`).
- Latencia y throughput: no disponibles; el autor solo reporta resultados de correccion, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-selective-Q6_K-expNVFP4-mix | 26,07B (MoE, 8 activos) | 64K | GGUF, 14,30 GB | Apache 2.0 | Precision selectiva, fidelidad 0,01968 KLD |
| drofn/Inkling-2-Mini-16GB-GGUF (96K) | 26,07B (mismo base) | 96K | GGUF, ~16 GB | Apache 2.0 (heredada) | Comparador directo; R = 0,8263 en el gate del autor |
| unsloth/Inkling-2-Mini-GGUF (UD-Q8_K_XL) | 26,07B (mismo base) | no disponible | GGUF, Q8 | Apache 2.0 (heredada) | Fuente bit-exacta usada por esta cuantizacion |
| thinkingmachines/Inkling-2-Mini (original) | 26,07B (mismo base) | no disponible | safetensors / float32 | Apache 2.0 | Referencia de fidelidad del autor |

## Limitaciones y advertencias

- No es el modelo del publicador: es una recuantizacion de terceros con matriz de importancia no publicada, por lo que no es reproducible byte a byte.
- Solo texto: no incluye torre de vision, aunque el modelo base pudiera tenerla.
- Dependencia de runtime: la ruta CUDA optimizada exige Xyntetik Runner 1.23.0 o superior; con 1.22.1 no hay kernels de expertos IQ3_XXS / IQ4_NL ni escalera por pila.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de tarea publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla del ingles sin evaluacion propia.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cadena de cuantizacion (unsloth) antes de desplegar en produccion.
- El contexto de 64K depende del runtime; en llama.cpp el comportamiento a esa longitud no esta verificado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expNVFP4-mix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion GGUF de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Comparador de la comunidad: https://huggingface.co/drofn/Inkling-2-Mini-16GB-GGUF
- Runtime Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Registro de admision: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/compat-reports/inkling2-mini-selective-q6_k-expnvfp4-mix-2026-12-01/README.md
- Fila en el roster de soporte: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#inkling-2-mini-selective-q6_k-expnvfp4-mix
- Coleccion Runner Releases: https://huggingface.co/collections/Joakimpalm-Zen/runner-releases-6aa98baaed03bba0e8a561ae
- Coleccion Pruning and Quantization Frontiers: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-pruning-and-quantization-frontiers-6aa98badc3307048c060ebe2
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
