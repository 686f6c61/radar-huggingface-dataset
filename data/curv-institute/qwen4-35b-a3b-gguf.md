# curv-institute/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) desarrollado por Qwen (Alibaba), publicado en abierto bajo licencia Apache-2.0. La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantizacion GGUF realizada por el curv institute a partir de la release BF16 oficial. El nombre comercial indica una arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, aunque el recuento real de parametros del checkpoint safetensors asciende a 56.376.690.560 (unos 56,4B), dato que conviene tener en cuenta al planificar el despliegue.

La contribucion principal de esta build es una cuantizacion hibrida denominada CURV-Q5_K, pensada y medida especificamente para cargas de trabajo de agentes de codigo. Combina Q5_K en los expertos enrutados con Q8_0 en atencion, atencion lineal, hiperconexiones y experto compartido, y anade una tabla n-gram (PLE) en un segundo fichero. El autor reporta una divergencia KL frente al modelo de precision completa de 0,0134 bits por token, ligeramente mejor que la build de referencia UD-Q4_K_XL de unsloth (0,0149) con solo un 4% mas de tamano.

El modelo esta optimizado para AMD Strix Halo, pero al ser GGUF estandar funciona en cualquier backend reciente de llama.cpp. Incluye proyector de vision (mmproj-BF16) y soporte de decodificacion especulativa mediante el drafter DFlash2 de RadixArk, lo que lo hace relevante para quienes despliegan agentes multimodales en hardware de consumo o en APUs con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, hiperconexiones y cabezal MTP (multi-token prediction); multimodal texto-imagen |
| Parametros totales | 56.376.690.560 (segun safetensors); 35B segun nombre comercial |
| Parametros activos | 3B (segun nombre comercial A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: CURV-Q5_K (expertos Q5_K, atencion Q8_0, head Q6_K, embeddings Q8_0, tabla n-gram IQ4_NL); referencia Q8_0 y UD-Q4_K_XL de unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: pesos + tabla n-gram PLE), mas mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

La build se genera a partir de la revision BF16 oficial de Qwen (`c93e56b8...`), que incluye los pesos MTP del 7 de diciembre. La arquitectura subyacente es un transformer MoE con 40 capas de expertos enrutados, atencion lineal combinada con atencion estandar, hiperconexiones y un experto compartido. El checkpoint incorpora un cabezal MTP (blk.40) que habilita decodificacion especulativa nativa, y una tabla n-gram (PLE) separada que se carga como segundo fichero GGUF.

El proceso de cuantizacion es selectivo: los tensores de mayor sensibilidad (atencion, atencion lineal, hiperconexiones, experto compartido, embeddings y cabezal de salida) se mantienen en Q8_0 o Q6_K, mientras que los expertos enrutados bajan a Q5_K y la tabla n-gram a IQ4_NL. Router, normas, indexer y tensores pequenos quedan sin cuantizar (F32/BF16/F16). El autor midio la fidelidad con llama.cpp sobre Vulkan usando 34 sesiones de agente de codigo y 35.000 tokens puntuados de razonamiento y llamadas a herramientas, reportando intervalos bootstrap del 95% por sesion. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento explicito (etiquetas think) segun la model card del modelo base.
- Generacion y edicion de codigo, con enfasis medido en cargas de agente de codigo (sesiones con llamadas a herramientas).
- Vision: pipeline image-text-to-text, con proyector mmproj-BF16 compartido por todas las builds.
- Tool calling y function calling, compatible con el flag `--jinja` de llama-server.
- Capacidades de agente: razonamiento multi-paso, emision de acciones y llamadas a herramientas en formato estructurado.
- Decodificacion especulativa mediante drafter DFlash2 (RadixArk), integrable en Gufo 0.41+.
- Multilingue: no disponible el detalle de idiomas en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local: el modelo esta cuantizado y medido precisamente sobre sesiones de agente de codigo (razonamiento + tool calls), por lo que es adecuado para asistentes que editan ficheros, ejecutan tests y consultan documentacion en un bucle multi-paso.
- Despliegue en APU AMD Strix Halo: la build esta optimizada para memoria unificada de esta plataforma, permitiendo ejecutar un MoE de ~56B parametros (3B activos) en un equipo de sobremesa sin GPU discreta.
- Asistente multimodal de documentacion tecnica: con el proyector de vision puede procesar capturas de pantalla, diagramas de arquitectura o errores en consola junto con texto para diagnosticar problemas.
- Automatizacion de revision de codigo en CI/CD: integrado via llama-server con `--jinja`, puede consumirse como endpoint compatible con la API de OpenAI para pre-revisar diffs y sugerir cambios.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash2 permite reducir latencia en generacion larga, util para demos interactivas y entornos de investigacion.
- Inferencia privada en estacion de trabajo: al ser GGUF y Apache-2.0, permite ejecutar cargas sensibles sin salida a la nube, con control total sobre pesos y prompts.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL publicada sirve como referencia para investigadores que comparan estrategias de cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion (divergencia KL en bits por token), no rendimiento en tareas:

| Build | Tamano fichero 1 | KL todos los tokens | KL solo acciones |
|---|---:|---:|---:|
| Q8_0 | 38,2 GB | 0,0116 [0,0103, 0,0130] | 0,0057 [0,0051, 0,0065] |
| CURV-Q5_K | 25,7 GB | 0,0134 [0,0119, 0,0151] | 0,0070 [0,0059, 0,0085] |
| unsloth UD-Q4_K_XL | 24,7 GB | 0,0149 [0,0134, 0,0166] | 0,0077 [0,0068, 0,0088] |

Comparacion pareada CURV-Q5_K frente a UD-Q4_K_XL: diferencia de KL de -0,0015 (IC95% [-0,0021, -0,0007]) en el conjunto, y -0,0007 (IC95% [-0,0015, +0,0004]) solo en acciones (dentro del ruido). Los resultados de tareas de agente en held-out estan pendientes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25,7 GB para CURV-Q5_K (fichero 1) mas 11,5 GB de tabla n-gram; el proyector de vision mmproj-BF16 anade unos pocos GB. La build Q8_0 de referencia ocupa 38,2 GB.
- GPU recomendadas: AMD Strix Halo (objetivo declarado, memoria unificada); cualquier GPU con 32 GB o mas de VRAM para CURV-Q5_K con vision; A100 40/80 GB, H100 o RTX 6000 Ada para margen holgado.
- Consumer GPU: cabe en RTX 4090 (24 GB) solo si se prescinde de parte de la tabla n-gram o se usa offload a RAM; en RTX 5090 (32 GB) entra con holgura. En GPUs de 16 GB no es viable sin offload agresivo.
- Opciones de despliegue: Gufo 0.41+ (con drafter DFlash2), llama.cpp / llama-server (`-ngl 99 -fa on --jinja`), y cualquier runtime que consuma GGUF reciente.
- Latencia y throughput: no disponibles de forma numerica; el autor no publica tokens/s. La decodificacion especulativa con DFlash2 esta pensada para reducir latencia en generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| curv-institute/Qwen4-35B-A3B-GGUF (CURV-Q5_K) | ~56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Optimizado Strix Halo, KL 0,0134 |
| Qwen/Qwen4-35B-A3B (original BF16) | ~56,4B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Referencia de precision completa |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | ~56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF | 24,7 GB, KL 0,0149 |
| Q8_0 (Qwen4-35B-A3B) | ~56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF | 38,2 GB, KL 0,0116 |

## Limitaciones y advertencias

- La fidelidad de CURV-Q5_K se midio sobre datos de diseno (34 sesiones), no sobre un conjunto held-out; los resultados de tareas de agente estan pendientes de publicacion.
- La comparacion con UD-Q4_K_XL en acciones (respuestas y tool calls) cae dentro del ruido estadistico; la ventaja se concentra en el texto de razonamiento.
- La calidad se midio con llama.cpp (Vulkan); Gufo usa kernels propios y su salida no se ha comparado aun contra la referencia de precision completa.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- No se detalla la composicion del dataset de entrenamiento ni los idiomas soportados, lo que limita la evaluacion de cobertura multilingue.
- El nombre comercial (35B) no coincide con el recuento real de parametros (~56,4B); planificar memoria y almacenamiento con el dato real.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene verificar los terminos del modelo base y de cualquier componente de terceros (drafter DFlash2, Gufo) por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (diciembre de 2026) sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/curv-institute/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Instituto autor: https://curv.institute
- Gufo runtime: https://github.com/gufo-org/gufo
- Drafter DFlash2 (RadixArk): https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
