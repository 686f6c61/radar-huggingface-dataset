# kingjones777/Gemma-4-E4B-it-ROCmFP4-GGUF

## Resumen

Esta ficha describe una cuantizacion experimental de `google/gemma-4-E4B-it`, un modelo multimodal texto-imagen de la familia Gemma 4 de Google, publicada por el usuario `kingjones777`. El modelo original emplea una arquitectura MatFormer con embeddings por capa (PLE), lo que explica que sus 7.518.069.290 parametros de pesos completos no se comporten como los de un transformer denso convencional. La version aqui documentada es un GGUF cuantizado con tipos de tensor ROCmFP4 y ROCmFPX, disenados especificamente para GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI MAX+ 395).

La relevancia de esta publicacion es doble. Por un lado, ofrece la primera cuantizacion FP4/FP8 nativa de AMD para este modelo, con cuatro variantes (4, 6 y 8 bits) que incluyen el proyector de vision `mmproj-BF16.gguf` para entrada de imagen. Por otro lado, documenta mediciones reales de decodificacion en hardware Strix Halo (hasta 56,15 t/s en la variante de 4 bits) y advierte de que los ficheros requieren un fork especifico de llama.cpp (ROCmFPX) y no cargan en llama.cpp estandar, Ollama ni LM Studio.

El repositorio tiene 29,5 GB y contiene las cuatro variantes GGUF, el proyector multimodal y metadatos de cuantizacion. La licencia heredada es la licencia Gemma de Google, aplicable al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MatFormer con embeddings por capa (PLE); pesos cuantizados en GGUF con tipos ROCmFP4/ROCmFPX |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas del autor usaron `-c 4096`) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K, Q8_0; cuatro variantes: 102 (5,19 BPW), 114 (7,48 BPW), 111 (7,91 BPW), 115 (7,98 BPW) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (720 tensores por fichero; proyector `mmproj-BF16.gguf` en BF16/FP32) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un modelo de la familia Gemma 4 con arquitectura MatFormer y embeddings por capa (per-layer embeddings, PLE). El autor de la cuantizacion senala que una fraccion importante de los parametros reside en tensores `per_layer_token_embd` y relacionados, que no se reducen a 4 bits en las variantes de baja precision. Ademas, un tensor concreto, `per_layer_model_proj.weight`, permanece en BF16 en las cuatro variantes.

La cuantizacion se construyo a partir del GGUF BF16 del Hub, sin reconversion desde safetensors. Las normas y escalas de cuantizacion permanecen en FP32. La variante de 4 bits combina Q6_K para el embedding de entrada y ROCmFP4 para capas feed-forward y atencion; las variantes de 6 y 8 bits usan ROCmFPX en distintas combinaciones con Q8_0. La variante 102 (4 bits) es unicamente 1,53 veces menor que la de 8 bits, en lugar del ~1,8 esperado en un modelo denso, debido precisamente a la estructura PLE. Los datos de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instruccional (etiqueta `image-text-to-text`, `conversational`).
- Entrada multimodal texto-imagen: requiere cargar `mmproj-BF16.gguf` y desactivar flash attention (`-fa off`) para imagenes.
- Razonamiento aritmetico basico y conocimiento general: el autor valida con `17x23=391`, capital de Japon y un valor numerico adicional.
- Reconocimiento visual de patrones: el autor prueba con una imagen de cuatro cuadrantes de colores y el modelo identifica correctamente los cuatro.
- Soporte de decodificacion especulativa MTP: el head draft se inicializa correctamente (`n_embd=2560, backend_sampling=1`), pero el servidor aborta; el autor desaconseja su uso.
- Idiomas y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI MAX+ 395 con 128 GB de memoria unificada): la variante de 4 bits ocupa 4,83 GiB y decodifica a 56,15 t/s, lo que permite un asistente conversacional interactivo en un equipo de sobremesa o portatil de gama alta sin GPU discreta.
- Analisis de imagenes en local con privacidad: cargando `mmproj-BF16.gguf` y usando `-fa off`, se puede clasificar contenido visual, describir capturas o extraer informacion de imagenes sin enviar datos a la nube.
- Prototipado de cuantizaciones FP4 en ROCm: sirve como referencia tecnica para evaluar el rendimiento de los tipos ROCmFP4/ROCmFPX frente a Q6_K/Q8_0 en tareas reales de decodificacion.
- Desarrollo de herramientas sobre GGUF para AMD: el repositorio documenta ftypes (102, 114, 111, 115), BPW y pruebas de vision, lo que permite validar pipelines de conversion y carga en el fork ROCmFPX.
- Evaluacion rapida de un modelo multimodal pequeno en entornos de investigacion: la variante de 4 bits responde a pruebas de correccion (aritmetica, conocimiento general y vision) de forma identica a las variantes de 8 bits, segun el autor, lo que la hace adecuada para experimentos con presupuesto de memoria ajustado.
- Benchmarking de ancho de banda y cuantizacion en arquitecturas MatFormer/PLE: el autor documenta que la comprobacion habitual `t/s x GB` no aplica aqui, por lo que este repositorio sirve como caso de estudio para medir correctamente modelos con embeddings por capa o MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si aporta mediciones propias de decodificacion y pruebas de correccion en Strix Halo (`-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, mediana de 3 ejecuciones):

| Variante | Ftype | Tamano | BPW | Decode (mediana) | Correccion | Vision |
|---|---|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 4,83 GiB | 5,19 | 56,15 t/s | 3/3 | Correcta |
| Q6_0_ROCMFPX_AGENT | 114 | 6,96 GiB | 7,48 | 39,04 t/s | 3/3 | Correcta |
| Q8_0_ROCMFPX | 111 | 7,36 GiB | 7,91 | 37,62 t/s | 3/3 | Correcta |
| Q8_0_ROCMFPX_AGENT | 115 | 7,43 GiB | 7,98 | 37,26 t/s | 3/3 | Correcta |

Pruebas de correccion empleadas: `17x23=391`, capital de Japon y un valor numerico adicional. La prueba de vision usa una imagen de cuadrantes de cuatro colores. El autor advierte de una muestra atipica en la variante 102 (47,21 t/s frente a una linea base de ~56) que atribuye a un transitorio, no a un comportamiento bimodal.

## Requisitos de hardware

- VRAM/memoria: entre 4,83 GiB (variante 102, 4 bits) y 7,43 GiB (variante 115, 8 bits), mas 0,99 GB para `mmproj-BF16.gguf` si se usa vision.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, unico hardware donde el autor ha verificado las cuantizaciones.
- GPU consumidora: las variantes probablemente caben en GPUs con 8-12 GB de VRAM, pero los tipos ROCmFP4/ROCmFPX solo existen en el fork ROCmFPX y estan disenados para AMD; no hay datos de funcionamiento en NVIDIA u otras marcas.
- Despliegue: requiere el fork de llama.cpp ROCmFPX (https://github.com/charlie12345/ROCmFPX). No carga en llama.cpp estandar, Ollama ni LM Studio porque `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no son tipos de la linea principal.
- Latencia y throughput: 56,15 t/s (mediana, variante 102), 39,04 t/s (114), 37,62 t/s (111) y 37,26 t/s (115) en Strix Halo con 4096 de contexto.
- Nota: para entrada de imagen el autor indica `-fa off`. La decodificacion especulativa MTP no funciona (el servidor aborta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it ROCmFP4 (esta ficha) | 7.518.069.290 totales | no disponible | Gemma | Repo GGUF (4 variantes) | Requiere fork ROCmFPX; solo verificado en Strix Halo |
| google/gemma-4-E4B-it (base) | 7.518.069.290 totales | no disponible | Gemma | Hugging Face | Oracle de referencia en BF16; cuantizacion estandar sin ROCmFP |
| Modelos multimodales pequenos (p. ej. familia Gemma 3 4B) | no disponible | no disponible | Gemma | Hugging Face | Comparativa no disponible por falta de datos en la informacion proporcionada |

No hay en la informacion proporcionada datos de benchmarks comparativos frente a otros modelos, por lo que no se pueden presentar cifras de rendimiento relativas.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tipos ROCmFP4/ROCmFPX solo son reconocidos por el fork ROCmFPX de llama.cpp; llama.cpp estandar, Ollama y LM Studio rechazan estas cuantizaciones.
- Hardware objetivo concreto: el autor solo ha verificado el modelo en AMD Strix Halo (gfx1151); no hay datos de comportamiento en otras GPUs AMD ni en NVIDIA.
- Decodificacion especulativa MTP rota: el head draft se inicializa pero el servidor aborta; el autor recomienda no usarla.
- Vision con flash attention: para procesar imagenes hay que usar `-fa off` segun el autor.
- Arquitectura MatFormer/PLE: la comprobacion habitual de ancho de banda (`t/s x GB`) no es valida para estimar rendimiento, porque no todos los bytes del fichero se leen por token.
- Variante 102 con muestra atipica: el autor reporta un valor de 47,21 t/s frente a la linea base de ~56 en una de las cinco muestras; no se trata de un fallo de carga pero conviene tenerlo en cuenta en mediciones propias.
- Alucinacion y sesgos: no hay informacion sobre sesgos o tasas de alucinacion del modelo base en la informacion proporcionada; deben asumirse los riesgos tipicos de un modelo de ~4B con cuantizacion agresiva.
- Licencia: la licencia Gemma impone restricciones de uso revisables; antes de uso comercial es necesario verificar los terminos vigentes de Google.
- Idiomas: no disponible; no se confirma soporte multilingue.
- Precision del etiquetado de Hugging Face: la plataforma no reconoce los tipos ROCmFP4/ROCmFPX, por lo que el tamano mostrado en la interfaz puede no coincidir con las cifras reales (5,17 GB, 7,46 GB, 7,89 GB y 7,96 GB segun la model card).

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Gemma-4-E4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
