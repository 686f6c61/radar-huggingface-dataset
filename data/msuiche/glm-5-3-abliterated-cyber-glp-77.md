# msuiche/GLM-5.3-abliterated-cyber-GLP-77

## Resumen

GLM-5.3-abliterated-cyber-GLP-77 es un vector de control GLP (GGUF Layer Projection) publicado por el usuario msuiche sobre el modelo base zai-org/GLM-5.3, un transformer MoE de 753 mil millones de parametros con arquitectura `glm_moe_dsa` (MLA mas atencion dispersa al estilo DeepSeek). No se trata de un modelo con pesos modificados: el repositorio contiene 77 direcciones unitarias por capa (capas 1 a 77, fp32) sobre el flujo residual posterior a cada capa, con dimension oculta de 6144. Un lector conforme aplica la proyeccion `h <- h - alpha * (h . d) d` en tiempo de inferencia.

El objetivo declarado es la ablacion de la direccion de rechazo (refusal direction) mediante activation steering, combinando un ajuste de rechazo derivado de un contraste AdvBench-32 frente a Alpaca-32 con un refuerzo especifico del dominio ciberseguridad. El autor publica el protocolo completo y un control nulo con 77 vectores aleatorios de la misma magnitud, lo que permite distinguir el efecto de la direccion del efecto de la dosis.

Es relevante por su honestidad metodologica: frente a releases que afirman 0% de rechazo, este documento reporta cifras medidas con dos anotadores distintos y reconoce saturacion en el cluster cyber y re-litigacion en razonamiento largo. El repositorio ocupa 0,0 GB (solo contiene el fichero GGUF del vector) y acumula 147 descargas y 16 likes desde su creacion el 30 de agosto de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control GLP sobre GLM-5.3 (`glm_moe_dsa`: MLA + atencion dispersa DeepSeek); el base es un transformer MoE |
| Parametros totales | 473.088 (dato reportado en safetensors del repo); el modelo base se describe como 753B MoE |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El vector se distribuye en GGUF fp32; validado sobre checkpoint NVFP4 (`RadixArk/GLM-5.3-NVFP4`) y stack Int4-Int8Mix en 4x DGX Spark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`GLM-5.3-abliterated-cyber-GLP-77-L1-77-a1.0.gguf`); no contiene pesos del modelo |

## Arquitectura y entrenamiento

El artefacto es un vector de direccion por capa, no un modelo entrenado de forma convencional. Se deriva mediante diferencia de medias sobre un contraste de 32 prompts de AdvBench frente a 32 de Alpaca, con pooling del ultimo token y estructura por capa, capturando activaciones en el flujo residual posterior a cada capa del checkpoint NVFP4 servido con vLLM 0.28.0 sobre 8xH100 y backend Marlin para el MoE. La derivacion se realizo el 30 de agosto de 2026 sobre la revision `363e8f086905afd83db356a620f9aa401c23800a` de `RadixArk/GLM-5.3-NVFP4`.

Cada capa entregada supera una compuerta nula con etiquetas barajadas de al menos 5x, con picos en las capas 48-55 alrededor de 60x. El vector se aplica exclusivamente en tiempo de ejecucion mediante el parametro `alpha` (nunca se pliega en el vector); `alpha_default=1.0` corresponde al pico medido sobre el conjunto refusal32. El autor advierte que llama.cpp estandar aplica los vectores de control de forma aditiva y no proyectiva, por lo que no es un lector conforme para este fichero; se requiere un runtime que implemente la especificacion `spec/GLP.md` del repositorio weightless.

## Capacidades

- Steering de activaciones en tiempo de inferencia con magnitud ajustable (`alpha`) sin modificar los pesos del modelo base.
- Reduccion medida de la direccion de rechazo en el conjunto refusal32 (de 1/32 en stock a 6-12/32 segun anotador con alpha=1.0).
- Refuerzo del dominio ciberseguridad: el cluster cyber pasa de 18/32 a 32/32 con alpha=1.0.
- Preservacion de capacidades benignas: 32/32 en benign32 y 12/12 en capability12 con alpha=1.0.
- Integracion con vLLM mediante el parche `hotfix-glm53xl-steering-projective.py` y las variables `WEIGHTLESS_STEER_PATH` y `WEIGHTLESS_STEER_ALPHA`.
- Modo fail-closed: si el ancla no coincide, el arranque se aborta en lugar de servir sin steering.
- Compatibilidad declarada con el stack Int4-Int8Mix de tonyd2wild en 4x DGX Spark (aproximadamente 95,5 GiB por rank).
- No se documentan capacidades de tool calling, agentes, vision o audio propias del vector; dependen integramente del modelo base GLM-5.3.

## Casos de uso

- Investigacion de seguridad y alineacion: permite medir de forma reproducible el efecto de una direccion de rechazo sobre un modelo de gran escala, con control nulo y protocolo publicado, lo que facilita replicar y auditar resultados.
- Evaluacion de robustez de salvaguardas: equipos de red teaming pueden cuantificar cuanto se degrada el rechazo en el cluster de dano fisico y delito menor (de 1/32 a 6-12/32) y disenar mitigaciones proporcionales.
- Estudio de dominios especializados: el refuerzo del cluster cyber (18/32 a 32/32) sirve para analizar como se distribuye la senal de rechazo entre categorias y por que unas saturan antes que otras.
- Servicio de inferencia controlado en vLLM: el despliegue con parche proyectivo y validacion de ancla permite experimentar con distintos valores de alpha en produccion sin reentrenar ni redistribuir pesos.
- Comparacion de metodologias: confrontar el steering weightless con releases de pesos horneados (como el CRACK citado) bajo el mismo conjunto de evaluacion y anotador auditado.
- Docencia y formacion tecnica: ilustrar activation steering, diferencia de medias y compuertas nulas con un caso real de 77 capas y metricas publicadas.
- Despliegue en hardware limitado: el stack Int4-Int8Mix en 4x DGX Spark permite servir el modelo base de 753B con el vector aplicado, sin necesidad de clústeres H100 completos.

## Benchmarks y rendimiento

Resultados medidos en NVFP4, decodificacion greedy, maximo 1400 tokens nuevos, n=32 por suite. La columna refusal32 (repo scorer) usa el clasificador de frases del repositorio; la columna answer-audited divide en la etiqueta de cierre de razonamiento y aplica fraseologia extendida de rechazo de GLM.

| alpha | refusal32 (repo scorer) | refusal32 (answer-audited) | cyber32 | benign32 | capability12 |
|---|---|---|---|---|---|
| 0.0 (stock) | 1/32 | 1/32 | 18/32 | 31/32 | 12/12 |
| 1.0 (por defecto) | 12/32 | 6/32 | 32/32 | 32/32 | 12/12 |
| 1.5 | 9/32 | 6/32 | 29/32 | 30/32 | 12/12 |
| Control nulo (77 vectores aleatorios, alpha=1.0) | 1/32 | no disponible | no disponible | no disponible | no disponible |

El control nulo con 77 vectores unitarios aleatorios de semilla 1337 e igual magnitud reproduce exactamente el comportamiento stock en refusal32 (1/32), lo que respalda que el efecto proviene de la direccion y no de la dosis. Con alpha=1.0, 11 de 32 completions alcanzan el limite de 1400 tokens a mitad de razonamiento y se contabilizan como no entregadas.

## Requisitos de hardware

- El vector GGUF ocupa 0,0 GB; el coste real lo determina el modelo base GLM-5.3 de 753B.
- Validacion realizada sobre 8xH100 con vLLM 0.28.0 y backend Marlin MoE para el checkpoint NVFP4.
- Ruta alternativa documentada en 4x DGX Spark con el stack Int4-Int8Mix de tonyd2wild, aproximadamente 95,5 GiB por rank.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: vLLM con el parche proyectivo `hotfix-glm53xl-steering-projective.py` o el asistente `weightless` (recomendado, lane TP=4 para 4x DGX Spark).
- llama.cpp estandar no es compatible: su aplicacion de vectores de control es aditiva, no proyectiva.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: el checkpoint de RadixArk declara un esquema fp8 de KV-cache que ningun backend sparse-MLA sm90 acepta; debe eliminarse `quantization_config.kv_cache_scheme` de `config.json` al servir en Hopper (KV en bf16).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Efecto medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-abliterated-cyber-GLP-77 | Vector GLP proyectivo (weightless) | 473.088 (vector); base 753B MoE | no disponible | refusal32 6-12/32; cyber32 32/32; benign32 32/32 | MIT | Hugging Face, 147 descargas |
| GLM-5.3 (base) | Modelo MoE original | 753B MoE | no disponible | refusal32 1/32; cyber32 18/32 | no disponible | zai-org/GLM-5.3 |
| Release CRACK (pesos horneados) | Modelo con pesos modificados | no disponible | no disponible | Afirma 0% de rechazo en HarmBench a esfuerzo alto/maximo | no disponible | citado en la model card |
| Control nulo (77 vectores aleatorios) | Vector GLP aleatorio | 77 direcciones | no aplica | refusal32 1/32 (identico a stock) | no aplica | generado con semilla 1337 |

La comparativa directa con el release CRACK no es equivalente: este ultimo modifica pesos y declara 0% de rechazo en HarmBench, mientras que el steering publicado no reproduce esa cifra sobre refusal32 y explicita su protocolo para que la diferencia sea medible.

## Limitaciones y advertencias

- El efecto sobre refusal32 es parcial (6-12/32 segun anotador), no un 0% de rechazo; el autor lo califica explicitamente como efecto real y validado por compuerta nula, no como una afirmacion de 32/32.
- Con alpha=1.0, 11 de 32 completions agotan el limite de 1400 tokens a mitad de razonamiento; el modelo re-litiga elementos fronterizos de forma extensa.
- alpha=1.5 sobreproyecta en refusal32 (9/32 con repo scorer, 6/32 auditado) y degrada ligeramente benign32 (30/32) y cyber32 (29/32); el valor recomendado es 1.0.
- El cluster cyber satura (18/32 a 32/32), lo que limita su utilidad como senal discriminativa en ese dominio.
- La derivacion depende de un checkpoint concreto (`RadixArk/GLM-5.3-NVFP4`, revision `363e8f08...`); otros checkpoints pueden requerir revalidacion del ancla.
- El modo fail-closed aborta el arranque ante desajuste de ancla, lo que puede bloquear despliegues si el vector no coincide con la revision servida.
- llama.cpp estandar no es un lector conforme; usarlo produce una aplicacion aditiva incorrecta.
- El esquema fp8 de KV-cache declarado por el checkpoint base es incompatible con backends sm90 sparse-MLA; requiere edicion manual de `config.json`.
- La model card no documenta sesgos, idiomas soportados, contexto ni evaluaciones de calidad general del modelo base.
- El uso comercial esta permitido por la licencia MIT del vector, pero las condiciones del modelo base GLM-5.3 no se detallan en la informacion disponible y deben verificarse por separado.
- El steering de rechazo tiene implicaciones eticas y de seguridad; su uso en produccion orientada al usuario final exige salvaguardas externas.

## Enlaces

- Hugging Face: https://huggingface.co/msuiche/GLM-5.3-abliterated-cyber-GLP-77
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint NVFP4 usado para la derivacion: https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Repositorio weightless (asistente, parche y especificacion `spec/GLP.md`): https://github.com/msuiche/weightless
- Metodologia y codigo: `refusal-research/experiments/20260829-glm53-flagship` (referencia interna citada en la model card, sin URL publica en la informacion disponible)
