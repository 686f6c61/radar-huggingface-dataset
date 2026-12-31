# kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF

## Resumen

OxCoder-9B-MTP-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo OrionLLM/OxCoder-9B, un modelo denso de 9.409.813.744 parametros basado en una arquitectura hibrida Qwen3.5 de 32 capas que combina atencion lineal Gated DeltaNet con atencion completa. La publica el usuario kingjones777 y esta orientada especificamente a GPUs AMD, en concreto al chip Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151), con cuantizaciones propias ROCmFP4/ROCmFPX de 4 bits.

El modelo resuelve el problema de ejecutar un LLM de 9B con contexto muy largo (262.144 tokens en el modelo base) y capacidades de vision y codigo en hardware AMD consumer y de gama alta integrada. La pieza diferenciadora es que cada archivo GGUF lleva un head MTP (multi-token prediction) injertado en el propio fichero, lo que habilita decodificacion especulativa sin descargar artefactos adicionales; el autor reporta 64,36 tok/s frente a 38,50 tok/s sin el head (1,67x) con aceptacion de borrador de 0,743.

Es relevante ahora porque el ecosistema de inferencia local en AMD ha estado historicamente por detras del de NVIDIA: este repositorio publica pesos, un motor (Super Roc) y mediciones reproducibles sobre gfx1151, y ofrece una variante de cuantizacion con projector de vision incluido para un modelo multimodal texto-imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso basado en Qwen3.5: 32 capas, 24 Gated DeltaNet (atencion lineal) y 8 de atencion completa (una de cada cuatro) |
| Parametros totales | 9.409.813.744 (BF16, modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base; 131.072 tokens cargados en la medicion del autor |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso) combinada con Q5_K y Q6_K; normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `mmproj-OxCoder-9B-BF16.gguf` (0,92 GB) para vision |

Detalle de ficheros publicados:

| Fichero | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| `OxCoder-9B-MTP-Q4_0-ROCmFP4-FAST.gguf` | mixta 4 y 6 bits | 4,52 | 5,2 GB |
| `OxCoder-9B-MTP-Q4_0-ROCmFP4-STRIX_LEAN.gguf` | mixta 4 y 6 bits | 4,69 | 5,39 GB |
| `OxCoder-9B-MTP-Q4_0-ROCmFP4-COHERENT.gguf` | mixta 4 y 6 bits | 4,97 | 5,72 GB |
| `mmproj-OxCoder-9B-BF16.gguf` | BF16 | no disponible | 0,92 GB |

Otros datos del repositorio: tamano total 17,3 GB, 3.299 descargas, 2 likes, creado el 2026-09-17 y actualizado el 2026-12-30. Existe una segunda compilacion de los mismos tres niveles de 4 bits en `kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF`.

## Arquitectura y entrenamiento

El modelo base OrionLLM/OxCoder-9B es un transformer hibrido de 32 capas con dimension oculta 4096, capa feed-forward de 12288, 16 cabezas de atencion y 4 cabezas KV. La innovacion estructural es la mezcla de atencion: 24 capas usan Gated DeltaNet, un mecanismo de atencion lineal recurrente, y 8 capas usan atencion completa, colocada una de cada cuatro capas. Esta combinacion permite sostener una ventana de 262.144 tokens con un coste de atencion cuadratico limitado a una fraccion de las capas.

Sobre la cuantizacion, ROCmFP4 es un formato de 4 bits disenado para GPUs AMD: 4,25 bits por peso con una escala cada 32 pesos y 4,5 bits por peso con dos escalas cada 32 pesos. Las capas feed-forward, atencion, embedding de entrada, capas recurrentes y el head de borrador integrado usan ROCmFP4; la cabeza de salida (y en STRIX_LEAN y COHERENT el embedding de entrada) se conserva en Q6_K o Q5_K. Las normas y escalas permanecen en FP32.

El checkpoint original no contiene tensores `mtp.*` y declara `mtp_num_hidden_layers: 1`; cada fichero de este repositorio lleva un head MTP injertado dentro del propio GGUF a partir del modelo base declarado. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO del modelo base. Si se menciona una limitacion operativa: la cache de prompt combinada con MTP requiere el parche de servidor incluido en `recipe/patches/`, porque sin el una compilacion de esta linea ROCmFPX no reutiliza cache mientras el head esta cargado.

## Capacidades

- Generacion de codigo y asistencia a programacion, con una medicion del autor de 94,0 tok/s de media en dos prompts de codigo.
- Generacion de texto y razonamiento general mediante el modelo base Qwen3.5.
- Multimodal texto-imagen: el pipeline declarado es `image-text-to-text` y el repositorio incluye `mmproj-OxCoder-9B-BF16.gguf` (vision verificada como "pass" en la tabla de mediciones del autor).
- Tool calling y function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto.
- Modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking`, con la decodificacion especulativa MTP habilitada mediante `--speculative mtp -d 3`.
- Decodificacion especulativa nativa con head MTP integrado en el archivo: 64,36 tok/s frente a 38,50 tok/s sin head y aceptacion de borrador de 0,743, medido en ROCm0 con n-max 3.
- Cache de prompt funcional: 6.961 de 6.986 tokens servidos desde cache en el segundo turno, con el parche de servidor aplicado.
- Contexto largo de hasta 131.072 tokens cargados en las mediciones, sobre una ventana nominal de 262.144 tokens.
- Idiomas adicionales: no disponibles en la informacion del repositorio.

## Casos de uso

- Autocompletado y generacion de codigo en local sobre un Ryzen AI Max+ 395: el autor mide 94,0 tok/s en generacion de codigo y 58,68 tok/s de generacion sostenida con contexto de 1k, suficiente para asistencia interactiva de codigo sin salida a la nube.
- Agentes de programacion en repositorios grandes: los 131.072 tokens de contexto cargados y la cache de prompt (6.961 de 6.986 tokens reutilizados en el segundo turno) permiten mantener ficheros fuente e historial de ediciones dentro del prompt con coste de prefill amortizado.
- Asistente multimodal sobre capturas y diagramas: con el projector `mmproj-OxCoder-9B-BF16.gguf` de 0,92 GB el modelo recibe imagen y texto, lo que sirve para explicar capturas de errores, revisar diagramas de arquitectura o transcribir interfaces.
- Automatizacion con tool calling: el modelo responde correctamente a 7 de 8 casos de llamada a funcion tanto en modo required como en modo auto, lo que permite encadenar consultas a APIs internas desde un servidor `llama-server` local.
- Prototipado de agentes multi-paso con razonamiento activado: el modo thinking se puede encender por peticion (`enable_thinking`), de modo que el mismo servidor sirve peticiones rapidas con thinking desactivado y peticiones de razonamiento mas costoso cuando hace falta.
- Servicio de chat interno por HTTP: `superroc serve` expone una API compatible en `127.0.0.1:8080` con `--served-model-name oxcoder-9b`, lo que permite sustituir un endpoint remoto por inferencia local en un equipo de desarrollo.
- Integracion en flujos de despliegue en AMD: los pesos ROCmFP4 de 4,25 a 4,5 bits reducen el footprint a entre 5,2 y 5,72 GB, de modo que el modelo completo con contexto largo puede coexistir con otras cargas en los 128 GB de memoria del Ryzen AI Max+ 395.
- Evaluacion comparativa de cuantizaciones: los tres niveles FAST (4,52 bits), STRIX_LEAN (4,69 bits) y COHERENT (4,97 bits), junto a la variante imatrix, permiten medir el compromiso entre tamano, velocidad y calidad en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de inferencia propias, recogidas en la tabla siguiente.

Mediciones en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, Super Roc 0.20.0, una peticion a la vez, fecha de medicion 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1844,0 |
| Prompt tok/s (p8k) | 1951,3 |
| Generacion tok/s (p1k) | 58,68 |
| Generacion tok/s (p8k) | 99,51 |
| Generacion de codigo tok/s | 94,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt en turno 2 (cacheado / total) | 6961 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Borrador | mtp |

| Comparativa MTP (ROCm0, n-max 3) | Tok/s |
|---|---:|
| Con head MTP injertado | 64,36 |
| Sin head MTP | 38,50 |
| Aceptacion de borrador | 0,743 |

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base OrionLLM/OxCoder-9B.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,2 y 5,72 GB para los pesos de los tres ficheros ROCmFP4, mas 0,92 GB del projector de vision; a esto se suma el coste de la cache KV para el contexto elegido, que con 131.072 tokens cargados es el factor dominante de memoria. El modelo base declara 4 cabezas KV y 32 capas, dos datos que el usuario debe usar para dimensionar la cache.
- GPU objetivo: AMD Ryzen AI Max+ 395 con grafica integrada Radeon 8060S (gfx1151). El autor dispone de 128 GB de memoria compartida en su equipo de medicion.
- Otras GPUs AMD, en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build "AMD Preview 1" de Super Roc. No hay velocidades publicadas para esos chips.
- GPUs con menos memoria que el modelo: el autor indica que algunas capas pueden quedar en memoria de sistema, con velocidad reducida.
- GPUs NVIDIA: no disponible; el formato ROCmFP4 es especifico de AMD.
- Cabe en GPU consumer: si, con los pesos de 5,2 a 5,72 GB; el limite practico es la cache KV del contexto deseado. Para el chip Radeon 8060S integrado el autor reporta funcionamiento completo.
- Opciones de despliegue: Super Roc 0.20.0 (`superroc serve` con `--served-model-name oxcoder-9b --context 131072 --speculative mtp -d 3 --think off` y `--mmproj mmproj-OxCoder-9B-BF16.gguf`); llama.cpp / ggml como base; Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull OxCoder-9B`; otros `llama-server` compilados con soporte de estas cuantizaciones, con el parche de `recipe/patches/` para cache de prompt con MTP.
- Latencia y throughput estimados: carga de 2 s, throughput de prompt de 1844,0 tok/s en p1k y 1951,3 tok/s en p8k, generacion de 58,68 tok/s en p1k y 99,51 tok/s en p8k, 94,0 tok/s en generacion de codigo, con `--parallel 1`.

## Comparativa con modelos similares

Los datos comparativos del modelo base frente a alternativas de 9B no estan publicados en la informacion disponible. La comparacion que si se puede construir con los datos presentes es entre los tres niveles de cuantizacion y la variante existente:

| Alternativa | Bits por peso (media) | Tamano | Capa preservada en mayor precision | Licencia |
|---|---:|---:|---|---|
| FAST | 4,52 | 5,2 GB | cabeza de salida en Q6_K | apache-2.0 |
| STRIX_LEAN | 4,69 | 5,39 GB | cabezo de salida en Q6_K, embedding de entrada en Q5_K | apache-2.0 |
| COHERENT | 4,97 | 5,72 GB | cabeza de salida y embedding de entrada en Q6_K | apache-2.0 |
| MTP-ROCmFP4-imatrix | no disponible | no disponible | no disponible; build alternativo con imatrix | apache-2.0 |

Frente a cuantizaciones GGUF genericas Q4_0 o Q4_K_M de llama.cpp para el mismo modelo base: no disponible, porque en la informacion proporcionada no hay tamano ni rendimiento de esas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de comportamiento diferencial por idioma.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni comparativas de calidad entre los tres niveles de cuantizacion (FAST, STRIX_LEAN, COHERENT), de modo que el nivel de degradacion frente al BF16 original no esta cuantificado.
- Especificidad de hardware: las cuantizaciones ROCmFP4 derivan de la serie ROCmFPX y estan orientadas a ROCm y AMD; en GPUs NVIDIA o en builds de llama.cpp sin soporte de estos tipos de tensor puede no funcionar o dar un etiquetado incorrecto de cuantizacion en la propia web de Hugging Face, que aun no reconoce esos tipos tensor.
- Sin garantia en otros chips: las velocidades solo estan medidas en gfx1151. Para RDNA 3, RDNA 3.5 y RDNA 4 el propio autor indica que no hay datos publicados y pide reportes en el issue #4.
- Cache de prompt con MTP: requiere aplicar el parche de servidor de `recipe/patches/`; sin el, una compilacion de esta linea no reutiliza cache mientras el head MTP esta cargado.
- Requisitos de entorno: ROCm 7.2.4 y un `llama-server` parcheado segun la seccion de inicio rapido; Motor Super Roc 0.20.0 en el caso de las mediciones reportadas.
- Idiomas: no disponibles en la documentacion; no se puede asumir soporte de castellano con calidad verificada a partir de la informacion proporcionada.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial; conviene verificar la licencia del modelo base OrionLLM/OxCoder-9B, ya que este repositorio solo es una cuantizacion.
- Contexto: la ventana nominal del modelo base es de 262.144 tokens, pero las mediciones cargan 131.072 tokens; el comportamiento por encima de ese valor no esta documentado.
- Head MTP injertado: se ha anadido a partir del modelo base declarado, no forma parte del checkpoint original; las metricas de aceptacion (0,743) corresponden a un entorno y a un `n-max` concretos (ROCm0, n-max 3) y no son extrapolables sin medir.
- Aviso de la propia plataforma: el recuento de parametros del repositorio no esta verificado; los tamanos de fichero de la tabla proceden de las cabeceras de los GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Variante imatrix: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Guia de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil del contribuidor Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
