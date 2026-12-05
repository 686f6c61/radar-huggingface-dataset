# hermitdave/Recursive-Flint-39.8B-A2.5B-MLX-RCO-4.5bpw

## Resumen

Recursive-Flint-39.8B-A2.5B-MLX-RCO-4.5bpw es una cuantizacion mixta en formato MLX del modelo RecursiveSI/flint, un transformer de tipo Mixture-of-Experts (MoE) con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token. La ha producido el usuario hermitdave mediante el pipeline RCO (rate-constrained optimization), un asignador de bits por grupo guiado por una base de datos de errores que distribuye el presupuesto de cuantizacion de forma no uniforme entre capas y proyecciones.

El modelo resuelve un problema concreto: hacer ejecutable en Apple Silicon un MoE de casi 40.000 millones de parametros con una huella de memoria de unos 23-24 GB, manteniendo una fidelidad alta respecto al checkpoint BF16 de referencia (74 GB, imposible de cargar completo en memoria unificada de 64 GB). La cuantizacion efectiva es de 4,5556 bits por peso, con grupo de 64 y escalas en bfloat16.

Es relevante porque demuestra que la asignacion no uniforme de bits, guiada por una imatrix generada con el propio tokenizador del modelo, supera a la cuantizacion uniforme a igual presupuesto: a 4,5 bpw se obtiene una KL de 0,320 frente a la del 4,0 bpw (0,359) y muy por debajo de la del 3,0 bpw (0,875), con un throughput de decodificacion de 82,1 tokens por segundo en un equipo Apple Silicon de 64 GB. Carga con mlx-lm estandar, sin codigo personalizado ni trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 capas: 2 densas + 47 MoE), atencion hibrida: 35 capas de ventana deslizante (513) + 14 capas de atencion completa |
| Parametros totales | 39.785.287.456 (39,8 B) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | no disponible (la ventana deslizante de 513 tokens es un parametro de atencion, no la longitud maxima de contexto) |
| Tipos de cuantizacion | MLX mixed-precision RCO: 6-bit (4.608 tensores), 4-bit (31.488), 8-bit (491); grupo 64; escalas bfloat16; embed_tokens y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors MLX (repo de 24,7 GB; checkpoint de 23 GB) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint es un transformer MoE con 49 capas, de las cuales 2 son densas y 47 son bloques MoE. Cada bloque enruta entre 256 expertos con top-6 mas un experto compartido siempre activo. El tamano oculto es 2048 y el vocabulario de 150.144 tokens. La atencion es hibrida: 35 capas usan ventana deslizante de 513 tokens y 14 capas usan atencion completa, lo que reduce el coste de atencion en secuencias largas manteniendo algunas capas con acceso global.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si esta documentado es el proceso de cuantizacion. El pipeline RCO asigna bits por grupo (capa, proyeccion) mediante programacion dinamica guiada por una base de datos de errores, usando una imatrix de hermitdave/flint-imatrix con 36.487 tensores calculada sobre 512 secuencias de 2048 tokens de FineWeb-Edu con el tokenizador propio del modelo (roundtrip 1.000). La imatrix dirige el calculo de escalas y el clipping. Se mantienen 196 grupos a 8 bits: las MLP de las dos capas densas, 49 proyecciones de atencion y las 141 proyecciones del experto compartido. La cobertura de expertos es de 36.093 de 36.096 claves de proyeccion activas; un unico experto (3 claves) nunca se enruta y lleva el fallback agrupado por capa, con un percentil 5 de 13.662 tokens por experto.

## Capacidades

- Generacion de texto autoregresiva con mlx-lm estandar, sin necesidad de codigo personalizado.
- Razonamiento y conocimiento general: los resultados zero-shot en arc_challenge (0,4825), arc_easy (0,7600), hellaswag (0,4500), winogrande (0,4950) y mmlu (0,4550) indican competencia basica en tareas de sentido comun y conocimiento enciclopedico.
- Eficiencia computacional por token: al activar solo ~2,5 B de parametros, el coste de calculo por token es el de un modelo mucho menor que sus 39,8 B totales.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La ventana deslizante de 513 tokens en 35 de las 49 capas sugiere un diseno orientado a eficiencia en contexto local, pero no se documenta el comportamiento en contextos largos.

## Casos de uso

- Inferencia local en Apple Silicon: el caso de uso principal de esta ficha. Con 23 GB de checkpoint y ~24 GB de pico medido, el modelo cabe en un Mac con 32 GB o 64 GB de memoria unificada y se ejecuta con mlx-lm a 82,1 tok/s de decodificacion, lo que permite asistentes de texto interactivos sin GPU dedicada.
- Prototipado de aplicaciones MoE en portatiles: investigadores que necesiten evaluar el comportamiento de un MoE de 256 expertos top-6 sin acceso a un cluster pueden usar esta cuantizacion como aproximacion fiel al BF16 (79,4 % de acuerdo top-1 y KL de 0,320 en WikiText-2).
- Generacion de texto por lotes en estaciones de trabajo Mac: el throughput medido (82,1 tok/s en decodificacion, variacion de ~4 %) permite procesar volumenes moderados de texto en local, por ejemplo resumenes o clasificacion, sin coste de API.
- Evaluacion comparativa de tecnicas de cuantizacion: las tres variantes publicadas (4,5, 4,0 y 3,0 bpw) con metricas KL, top-1, PPL y zero-shot documentadas sirven como referencia reproducible para estudiar el compromiso entre bits y calidad en MoE.
- Investigacion sobre asignacion no uniforme de bits: el desglose de grupos a 8 bits (capas densas, atencion y experto compartido) y la imatrix publicada permiten reproducir y auditar el pipeline RCO.
- Fine-tuning o evaluacion downstream en hardware de consumo: al cargar con mlx-lm estandar, se puede integrar en flujos de evaluacion con lm-evaluation-harness adaptados a MLX o en scripts propios de generacion.
- Educacion y demostraciones: el modelo permite mostrar en un portatil el funcionamiento interno de un MoE grande (enrutamiento top-6, experto compartido) con herramientas de introspeccion de mlx-lm.

## Benchmarks y rendimiento

Fidelidad respecto al profesor BF16, medida sobre 8 filas de WikiText-2 de 512 tokens con forward por capas en streaming:

| Metrica | 4,5 bpw | 4,0 bpw | 3,0 bpw |
|---|---|---|---|
| KL(BF16 ‖ quant) hacia delante, menor es mejor | 0,320 | 0,359 | 0,875 |
| Acuerdo top-1, mayor es mejor | 79,4 % | 77,1 % | 65,8 % |
| Perplejidad, menor es mejor | 33,07 | 32,70 | 33,47 |

Zero-shot (5 tareas x 400 ejemplos, precision bruta, sin referencia BF16, por lo que no son ratios de recuperacion):

| Tarea | 4,5 bpw | 4,0 bpw | 3,0 bpw |
|---|---|---|---|
| arc_challenge | 0,4825 | 0,4750 | 0,4225 |
| arc_easy | 0,7600 | 0,7625 | 0,7375 |
| hellaswag | 0,4500 | 0,4400 | 0,4500 |
| winogrande | 0,4950 | 0,4950 | 0,5050 |
| mmlu | 0,4550 | 0,4600 | 0,4225 |
| Media | 0,5285 | 0,5265 | 0,5075 |

Throughput de decodificacion (2 calentamientos + 3 mediciones, 128 tokens, mlx-lm, Apple Silicon de 64 GB):

| Variante | tok/s |
|---|---|
| 4,5 bpw | 82,1 (80,8-83,0) |
| 4,0 bpw | 85,7 (85,0-86,3) |
| 3,0 bpw | 83,6 (83,2-83,9) |

Nota del autor: las cifras publicadas de flint-int4 de Recursive no son comparables, porque ese checkpoint esta construido para su motor rec (weight_format mlx-affine-int4, embeddings sin empaquetar) y no carga en mlx-lm.

## Requisitos de hardware

- VRAM/memoria unificada: checkpoint de 23 GB; pico medido de ~24 GB. En GPUs discretas, una tarjeta de 24 GB (RTX 4090, A10G 24 GB) queda al limite; se recomienda 32 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o 64 GB (plataforma validada por el autor). En el ecosistema CUDA no se ha validado este formato MLX; para GPU NVIDIA habria que buscar conversiones GGUF o AWQ del modelo base, no disponibles en la informacion.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. En tarjetas de consumo de 24 GB (RTX 3090/4090) es ajustado por el pico de ~24 GB.
- Opciones de despliegue: mlx-lm (validado, sin trust_remote_code). vLLM, llama.cpp, Ollama y TGI no soportan este formato MLX mixto; no disponibles para esta variante.
- Latencia y throughput: 82,1 tok/s de decodificacion (4,5 bpw) en Apple Silicon de 64 GB; variacion de ~4 % entre ejecuciones. No se publica latencia de prefill ni throughput de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Recursive-Flint 4,5 bpw (esta ficha) | 39,8 B | ~2,5 B | no disponible | other | MLX mixto / mlx-lm | KL 0,320, top-1 79,4 %, 82,1 tok/s |
| RecursiveSI/flint-int4 | 39,8 B | ~2,5 B | no disponible | other | mlx-affine-int4 / motor rec | No carga en mlx-lm; cifras no comparables segun el autor |
| RecursiveSI/flint (BF16) | 39,8 B | ~2,5 B | no disponible | other | safetensors BF16 | 74 GB, no residente en 64 GB; referencia de calidad |
| Misma variante a 4,0 bpw | 39,8 B | ~2,5 B | no disponible | other | MLX mixto / mlx-lm | PPL ligeramente mejor (32,70), KL peor (0,359), 85,7 tok/s |

No se dispone de comparaciones con modelos de otros autores (por ejemplo MoE abiertos de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos en la informacion disponible. Antes de uso comercial hay que revisar la licencia del modelo base RecursiveSI/flint; no se puede asumir permisividad.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma de los benchmarks publicados.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar el max_position_embeddings del modelo base.
- Riesgo de alucinacion: los resultados zero-shot son moderados (MMLU 0,4550, HellaSwag 0,4500), propios de un modelo pequeno en parametros activos; no es adecuado para tareas que exijan alta precision factual sin verificacion.
- Perdida de fidelidad por cuantizacion: 79,4 % de acuerdo top-1 con el BF16 implica que en torno a uno de cada cinco tokens predichos difiere del profesor; la perplejidad sube a 33,07 frente a la referencia (no publicada en la tabla, pero el profesor es el BF16).
- Un experto del MoE nunca se enruta en los datos de calibracion y lleva un fallback agrupado por capa; su comportamiento en dominios distintos de FineWeb-Edu no esta validado.
- Compatibilidad limitada: solo mlx-lm. No hay versiones GGUF, AWQ ni GPTQ de esta cuantizacion, lo que excluye su uso en ecosistemas CUDA o de servidores de inferencia convencionales.
- Validacion en una unica maquina (Apple Silicon, 64 GB): las cifras de throughput y pico de memoria pueden variar en otros equipos.
- Modelo con 126 descargas y 0 likes en el momento de la ficha: ecosistema y soporte comunitario muy limitados.
- El checkpoint fue generado por un agente (Hermes Agent, Nous Research) segun la atribucion del autor; conviene auditar el proceso si se usa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Recursive-Flint-39.8B-A2.5B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Dataset imatrix: https://huggingface.co/datasets/hermitdave/flint-imatrix
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/hermitdave
