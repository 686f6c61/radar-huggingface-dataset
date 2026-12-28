# frank8465/Agent-Venus-35BA3B-radiance2-progressive

## Resumen

Agent-Venus-35BA3B-radiance2-progressive es un contenedor cuantizado del modelo inclusionAI/Agent-Venus-35BA3B, un modelo MoE multimodal (image-text-to-text) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Lo publica frank8465 en Hugging Face y no es un modelo entrenado desde cero, sino una derivacion cuantizada del checkpoint original de inclusionAI (revision f24ab44072b4ab86b52c4c4ea2d2571aaf64b403), generada con la herramienta radiance 2.13.0.

La relevancia de esta ficha es acotada pero tecnica: demuestra una estrategia de cuantizacion progresiva por expertos enrutados (escalera BF16, IQ8R, IQ6R, IQ5R e IQ4R) que permite cargar un MoE multimodal de este tamano en una GPU integrada AMD Strix Halo (gfx1151) mediante ROCm, con una perdida de fidelidad medida (KL medio 0.037374 frente a la referencia BF16 y acuerdo top-1 del 96,802 %). El contenedor pesa 65,12 GiB, de los cuales 38,15 GiB corresponden a una tabla PLE de n-gramas que permanece en BF16 intacto y puede residir en disco o en RAM.

La advertencia principal es que el formato .rad solo lo carga radiance: no es compatible con GGUF ni con safetensors, y el repositorio no publica especificaciones del modelo base (arquitectura exacta, contexto, idiomas, benchmarks), por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con tronco de 40 capas y una capa MTP; arquitectura detallada del modelo base no disponible |
| Parametros totales | 35BA3B segun el nombre del checkpoint (aproximadamente 35.000 millones totales); recuento exacto no disponible; el contenedor contiene 22.149 tensores |
| Parametros activos | A3B segun el nombre del checkpoint (aproximadamente 3.000 millones activos); recuento exacto no disponible |
| Longitud de contexto | No disponible en la informacion del modelo base; la validacion de servicio se hizo con una ranura de 8.192 tokens (max-model-len=8192) |
| Tipos de cuantizacion | Escalera progresiva por capa sobre 256 expertos: 4 expertos BF16 protegidos, 12 en IQ8R (int8 rotado, i8*bf16[1x128]/fwht128), 48 en IQ6R, 64 en IQ5R y 128 en IQ4R (trellis computado, GPTQ). Resto de tensores en BF16; lm_head MTP en 2 bits sinteticos (132,62 MiB) |
| Idiomas soportados | Ingles (tag en); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor .rad (radiance 2.13.0), no compatible con GGUF ni safetensors; fichero agent-venus-35ba3b-progressive-rad.rad de 69.917.536.256 bytes (65,12 GiB) |

Datos adicionales del contenedor:

| Dato | Valor |
|---|---|
| SHA256 del fichero | d37c9892eac7bc6ffbd08112a553aa69944421013976a8c2723f6907aba9dfb5 |
| Motor | radiance 2.13.0 (sha256:569b10a23cce4e6df67bd88b60e0577409fc1e36ef62fd282192df5934ad5ea1) |
| Expertos protegidos | 4 por capa MoE, 164 en total entre el tronco de 40 capas y la capa MTP |
| Tabla PLE de n-gramas (blk.1.ple_ngram.weight) | BF16, 160003584 x 128, 40.960.917.504 bytes (38,15 GiB) |
| Peso sin tabla PLE | 28.956.618.752 bytes (26,97 GiB) |
| Calibracion | Grabacion RADGRAM2 del propio checkpoint: 2.597.967 tokens, 620 prompts, 10.320 ficheros, 11 GiB; ranking de estadisticas de decodificacion con 888.960 selecciones |
| Puerta KL frente a BF16 | 10.194 posiciones sobre 42 documentos (191.920 tokens): KL media 0,037374, mediana 0,0000103, p90 0,067242, p95 0,179723, p99 0,716288, p99,9 2,643109, p99,99 6,580926, max 10,104525; acuerdo top-1 96,802 %; ratio de perplejidad 0,9888 (2,1300 frente a 2,1541) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, un modelo multimodal de tipo image-text-to-text con mezcla de expertos. El contenedor describe una escalera progresiva por capa de 256 expertos enrutados: los 4 expertos con mayor trafico segun el enrutado del checkpoint se conservan en BF16; 12 pasan a IQ8R (int8 rotado con transformada fwht128 y bloques 1x128); 48 a IQ6R, 64 a IQ5R y 128 a IQ4R mediante trellis computado con GPTQ, con parametros de cuantizacion tcq=16, tcq_code=mad, block=1x* scale=f32 y transform=fwht128, y ganancias de 1,12 / 1,16 / 1,24 segun la anchura. Todo lo que no son expertos enrutados permanece en BF16, incluida la tabla PLE de n-gramas.

El proceso de cuantizacion se calibro con una grabacion propia de 2,5 millones de tokens (RADGRAM2, 620 prompts) y con el ranking de expertos obtenido de 888.960 selecciones de decodificacion. La capa MTP (multi-token prediction) incluye un draft_head en 2 bits sinteticos derivado de lm_head (132,62 MiB) para rondas de borrador, mientras que el lm_head del tronco sigue en BF16. La validacion frente a BF16 se realizo sobre 191.920 tokens con la puerta de divergencia KL anteriormente indicada. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos por el modelo base, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto combinadas.
- Razonamiento y seguimiento de instrucciones: el nombre del checkpoint (Agent-Venus) indica orientacion a agentes, aunque no hay documentacion detallada de capacidades de razonamiento en la informacion disponible.
- Codigo, matematicas y otras tareas de texto: no disponibles como datos verificables; dependen del modelo base inclusionAI/Agent-Venus-35BA3B.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; se infiere del nombre del modelo base pero no esta documentado en el repo.
- Capacidades multilingues: solo etiquetado en ingles; otros idiomas no disponibles.
- Modo de pensamiento o vision especializada: no disponible.
- Soporte de especulacion durante la decodificacion: el contenedor incluye draft_head en 2 bits para la capa MTP, aunque la medicion publicada se hizo con la especulacion desactivada.

## Casos de uso

- Inferencia multimodal en hardware AMD integrado: el caso de uso principal del repo es ejecutar un MoE de ~35B en una GPU integrada Strix Halo gfx1151 con ROCm mediante radiance 2.13.0; el autor valida arranque con TP=1, una ranura de 8.192 tokens, KV BF16 y la tabla PLE en disco.
- Investigacion sobre cuantizacion progresiva de expertos: la escalera BF16/IQ8R/IQ6R/IQ5R/IQ4R y el informe KL proporcionan un caso reproducible para estudiar el impacto de cuantizar expertos enrutados con distinto trafico, y el repo incluye receta (scripts/agent-venus-35ba3b-progressive-rad.recipe) y censo de artefactos (artifacts/rad-info.txt).
- Despliegue local de un endpoint compatible con OpenAI: el contenedor expone /health y /v1/completions, por lo que puede servir como backend local para aplicaciones que consuman la API de completions en un entorno de escritorio o mini-PC.
- Analisis de imagenes y documentos con modelo de gran tamano en una sola maquina: la combinacion de entrada imagen-texto y 35B totales con ~3B activos permite procesar tareas visuales de un solo flujo con requisitos de memoria moderados (26,97 GiB sin tabla PLE residente).
- Evaluacion comparativa de formatos no estandar: permite medir el coste de adoptar un formato propietario (.rad) frente a GGUF o safetensors en terminos de portabilidad, rendimiento de decodificacion (29,9 tok/s medidos) y fidelidad (KL 0,037374).
- Protocolo de despliegue en produccion de demostracion: la configuracion PLE en disco (ngram-placement: disk) reduce la huella en VRAM/host a 26,97 GiB, util para entornos con limite estricto de memoria donde la latencia de acceso a disco es aceptable.
- Reproduccion de la puerta KL: el informe artifacts/kld-progressive-10k.json permite reproducir la comparacion frente a BF16 sobre 42 documentos y validar la cuantizacion en una propia instancia antes de desplegar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son las mediciones de decodificacion y de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Hardware | Strix Halo gfx1151 (iGPU AMD), ROCm, TP=1 |
| Configuracion | expert_tiered, KV BF16, PLE en disco, max-model-len=8192, max-num-seqs=1, especulacion desactivada, 421 tokens de prompt, 256 de salida, ignore_eos=true, temperature=0 |
| Tiempo al primer token | 0,445596 s |
| Tiempo de decodificacion tras el primer token | 8,449022 s |
| Throughput de decodificacion | 29,9443 tok/s |
| Throughput extremo a extremo | 28,5566 tok/s |
| KL media frente a BF16 | 0,037374 |
| Acuerdo top-1 frente a BF16 | 96,802 % |
| Ratio de perplejidad frente a BF16 | 0,9888 (2,1300 frente a 2,1541) |

## Requisitos de hardware

- VRAM/host estimada: 26,97 GiB de pesos no PLE residentes si la tabla PLE (38,15 GiB) se lee desde disco (ngram-placement: disk), mas cache KV y buffers de trabajo. Con ngram-placement: ram hay que sumar los 38,15 GiB completos de la tabla PLE al peso residente.
- GPU recomendadas: el autor valida el arranque en una AMD Strix Halo gfx1151 (iGPU) con ROCm. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, con la configuracion PLE en disco el peso residente de 26,97 GiB es compatible con GPUs de 48 GB o superiores; en tarjetas de 24 GB no cabe el peso no PLE sin tecnicas adicionales, no documentadas.
- Opciones de despliegue: exclusivamente radiance 2.13.0 (el formato .rad no carga en vLLM, llama.cpp, Ollama ni TGI). Argumentos observados: TP=1, expert_tiered, ngram-placement disk o ram, max-model-len, max-num-seqs.
- Latencia y throughput: 0,446 s al primer token y 29,9443 tok/s en decodificacion de un solo flujo en Strix Halo gfx1151 con especulacion desactivada.
- Requisito de disco: 65,12 GiB para el fichero .rad completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y motiv no de despliegue | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| frank8465/Agent-Venus-35BA3B-radiance2-progressive | ~35B totales, ~3B activos (MoE) | No disponible (validado a 8.192 tokens) | .rad, solo radiance 2.13.0 (ROCm) | Apache 2.0 | 29,9443 tok/s en gfx1151; KL 0,037374 frente a BF16 |
| inclusionAI/Agent-Venus-35BA3B (modelo base) | ~35B totales, ~3B activos (MoE) | No disponible en la informacion proporcionada | Pesos originales del checkpoint (formato no especificado aqui) | Apache 2.0 segun license_link del repo derivado | No disponible |
| Otros modelos de ~30-40B MoE multimodal (p. ej. familia Qwen-VL o similares) | No disponibles en la informacion proporcionada | No disponible | GGUF, safetensors y motores habituales | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria; la unica comparacion directa es frente al checkpoint original inclusionAI/Agent-Venus-35BA3B, del que este contenedor es una cuantizacion.

## Limitaciones y advertencias

- Portabilidad nula del formato: el fichero .rad solo se carga en radiance 2.13.0; no funciona en llama.cpp, vLLM, TGI, Ollama ni ningun motor que espere GGUF o safetensors. Cualquier integracion queda ligada a esa version concreta del motor.
- Requisito de hardware especifico: la validacion se limita a una GPU AMD Strix Halo gfx1151 con ROCm; el soporte en CUDA u otras arquitecturas no esta documentado.
- Huella de disco elevada: el fichero completo ocupa 65,12 GiB aunque la tabla PLE se lea desde disco, por lo que se requiere espacio de almacenamiento rapido (SSD/NVMe) para no degradar la latencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base no publica analisis de sesgo en este repo.
- Riesgo de alucinacion: no cuantificado; la fidelidad medida (KL media 0,037374, acuerdo top-1 96,802 %, p99 0,716288) indica que la cuantizacion introduce divergencia en la cola de la distribucion que puede afectar a tareas sensibles.
- Idiomas: solo ingles; el rendimiento en castellano no esta evaluado y no se garantiza.
- Longitud de contexto: no documentada para el modelo base; las pruebas de servicio se limitaron a 8.192 tokens, por lo que el comportamiento mas alla de esa ventana no esta verificado.
- Restricciones de licencia: Apache 2.0 del modelo base, con license_link apuntando al fichero LICENSE de inclusionAI/Agent-Venus-35BA3B; el modelo derivado declara la misma licencia, pero conviene verificar las condiciones del repo original antes de uso comercial.
- Caveat de produccion: la medicion de rendimiento se hizo con un solo flujo (max-num-seqs=1) y especulacion desactivada; no hay datos de concurrencia, ni de throughput agregado, ni de comportamiento con la tabla PLE en RAM.
- Repositorio recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni soporte de la comunidad; el artefacto es de reproducibilidad limitada si cambia la version de radiance.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Agent-Venus-35BA3B-radiance2-progressive
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Revision del modelo base citada en la model card: f24ab44072b4ab86b52c4c4ea2d2571aaf64b403 (en el repositorio de inclusionAI/Agent-Venus-35BA3B)
- Receta de cuantizacion: scripts/agent-venus-35ba3b-progressive-rad.recipe (en el repo de frank8465/Agent-Venus-35BA3B-radiance2-progressive)
- Censo de artefactos: artifacts/rad-info.txt (en el repo)
- Informe KL: artifacts/kld-progressive-10k.json (en el repo)
- Prueba de decodificacion: artifacts/bench-prog-256.json (en el repo)
