# kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

BTL-4-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion en formato ROCmFP4 del modelo multimodal (texto e imagen) badtheorylabs/BTL-4, publicada por el usuario kingjones777 y optimizada especificamente para la APU AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). El modelo base es un MoE de vision con arquitectura `Qwen3_5MoeForConditionalGeneration`, 40 capas, 256 expertos con 8 activos, dimension oculta 2048 y vocabulario de 248320 tokens, que en bf16 ocupa 70,2 GB.

La cuantizacion reduce el peso a 18,59 GB (4,29 bits por peso reales), lo que permite ejecutar el modelo completo en memoria unificada de una APU de 128 GB con un motor de inferencia especifico (Super Roc) o con un fork de llama.cpp con soporte para los tipos de tensor ROCmFP4. Es relevante ahora porque permite correr localmente un modelo de escala 34,6 mil millones de parametros de tipo MoE multimodal en hardware de consumo de gama alta sin GPU discreta de datacenter, con una velocidad medida de generacion de en torno a 77 tok/s y procesamiento de prompt superior a 1800 tok/s.

La ficha describe la cuantizacion, no el modelo base; los datos de arquitectura y capacidades del BTL-4 original provienen de la model card de esta variante y del prefijo del repositorio en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de vision (clase `Qwen3_5MoeForConditionalGeneration`), 40 capas, 256 expertos, 8 activos, oculta 2048, vocab 248320 |
| Parametros totales | 34.660.610.688 (34,66 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens cargados en la medicion de Super Roc; el comando de ejemplo usa 131072 y la alternativa de llama.cpp 32768 |
| Tipos de cuantizacion | ROCmFP4 (4,25 bpw con 1 escala por 32 pesos y 4,5 bpw con 2 escalas por 32 pesos); embedding de entrada en Q5_K; routers y capas recurrentes en FP32; mmproj en FP16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (ROCmFP4, tipos de tensor no reconocidos por Hugging Face); mmproj GGUF FP16 |

## Arquitectura y entrenamiento

El modelo base BTL-4 pertenece a la familia `Qwen3_5MoeForConditionalGeneration`: un transformer con mezcla de expertos (MoE) y capacidades de vision, con 40 capas, 256 expertos de los que se activan 8 por token, dimension oculta de 2048 y vocabulario de 248320 entradas. El repositorio de la cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de alineacion como RLHF o DPO.

La innovacion de esta ficha es la cuantizacion ROCmFP4, disenada para GPUs AMD, con 4,25 o 4,5 bits por peso segun el numero de escalas por bloque de 32 pesos. Los embeddings de entrada se mantienen en Q5_K (5,5 bpw), y los routers y algunas capas recurrentes se conservan en FP32 para preservar la precision del enrutamiento de expertos. El modelo base declara `mtp_num_hidden_layers: 0`, es decir, no tiene tensores MTP y no admite decodificacion especulativa: la model card advierte de que activar una bandera de speculative decoding sin tensores de borrador produce salida basura sin aviso de error. La arquitectura base no se describe con mas detalle en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat compatible con `--jinja`.
- Modo de razonamiento conmutable por peticion mediante `chat_template_kwargs.enable_thinking`; la model card menciona las etiquetas think.
- Tool calling / function calling: 7 de 8 aciertos tanto en llamada requerida como en modo automatico.
- Generacion de codigo: 77,3 tok/s de media en dos prompts de codigo.
- Soporte multimodal declarado en el repositorio (pipeline `image-text-to-text`, mmproj FP16 incluido), pero la builds medidas de Super Roc marcan la vision como no soportada en esta version: el mmproj existe y es necesario para entrada de imagen solo con builds compatibles.
- Ventana de contexto de 131072 tokens cargados en la medicion; se observo cache de prompt con 6962 de 6986 tokens cacheados en el segundo turno.
- Capacidad de razonamiento en varios pasos implícita en el uso de tool calling y modo thinking, sin datos cuantitativos en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo genera codigo a 77,3 tok/s y soporta tool calling, de modo que puede integrarse en un flujo de edicion asistida en un IDE o en scripts que llamen a la API local de Super Roc o llama-server en la propia maquina con Strix Halo.
- Automatizacion de agentes con herramientas: la tasa de exito de tool calling (7/8 en modo requerido y automatico) permite usar el modelo en flujos multi-paso que invocan APIs o comandos de shell desde un orquestador local.
- Analisis de documentos largos: con 131072 tokens de contexto cargados y cache de prompt, es viable resumir o consultar documentos extensos (informes, manuales tecnicos de miles de paginas agregadas) sin trocear en fragmentos pequenos.
- Servicio de chat personal autoalojado: un servidor llama-server con `-c 32768 --parallel 1` en una APU de 128 GB ofrece inferencia privada sin GPU dedicada ni coste de APIs en la nube.
- Prototipado de investigacion en cuantizacion: el repositorio compara la cuantizacion LEAN con Q4_K_M (4,29 frente a 4,88 bpw reales y +12% de velocidad) y sirve como banco de pruebas reproducible para medir calidad y rendimiento de formatos ROCmFP4.
- Evaluacion de despliegue en hardware AMD de consumo: con builds de preview para RDNA 3 (gfx1100-1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), es un caso de uso probar flujos de inferencia con memoria parcial en sistema cuando la GPU no alcanza los 18,59 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Las mediciones disponibles son de throughput y calidad subjetiva de la cuantizacion:

| Medicion | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1841,2 |
| Prompt tok/s (p8k) | 1870,3 |
| Generacion tok/s (p1k) | 77,21 |
| Generacion tok/s (p8k) | 70,14 |
| Generacion de codigo tok/s | 77,3 |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Calidad LEAN vs Q4_K_M | 9/10 frente a 8/8 sobre 10 con decodificacion greed y dos pasadas de control |

Comparativa de cuantizaciones medida en Ryzen AI Max+ 395, 124 GB, gfx1151:

| Build | Tamano | BPW real | Decode | Calidad /10 |
|---|---|---|---|---|
| Q4_0_ROCMFP4_STRIX_LEAN | 18.597.336.928 B (17,32 GiB) | 4,29 | +12% | 9 |
| Q4_K_M (control, 2 ejecuciones) | 21.166.757.728 B (19,71 GiB) | 4,88 | base | 8 / 8 |
| Q4_0_ROCMFP4_STRIX (repositorio hermano) | 17,39 GiB | 4,31 | +11,4% | 10/10 = 10/10 |

Advertencia de la model card: la cuantizacion Q3_0_ROCMFPX anuncia 3,50 bpw pero mide 4,45 bpw reales, mas que LEAN (4,29); conviene ejecutar `--dry-run` y leer el BPW real.

## Requisitos de hardware

- VRAM/unified memory: 18,59 GB de pesos mas 0,9 GB de mmproj FP16; en la medicion real de inferencia se cargan 131072 tokens de contexto, por lo que conviene disponer de 32 GB o mas libres para contexto y caches; el equipo medido tiene 128 GB de memoria unificada.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). Builds de preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas para esas chips todavia.
- GPUs no AMD: no soportado por el formato ROCmFP4; en GPUs con menos memoria que el modelo se pueden dejar capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc 0.20.0 (motor propio de Strix Halo) con `superroc serve`; fork llama.cpp con soporte de tipos ROCmFP4 (builds ROCmFPX); Lemonade mediante `lemonade pull BTL-4-ROCmFP4-STRIX_LEAN`; llama.cpp stock no puede cargar estos tipos de tensor.
- Latencia y throughput: 20 s de carga; 1841-1870 tok/s de prompt, 70-77 tok/s de generacion, medida con una peticion a la vez y sin drafter.
- Variables de entorno indicadas: `HSA_OVERRIDE_GFX_VERSION=11.5.1` y `GGML_HIP_ENABLE_UNIFIED_MEMORY=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTL-4-ROCmFP4-STRIX_LEAN (esta ficha) | 34,66 M totales (MoE) | 131072 cargados | 77 tok/s gen, 4,29 bpw reales, calidad 9/10 | no disponible | Hugging Face, 844 descargas |
| Q4_0_ROCMFP4_STRIX (hermano) | 34,66 M totales (MoE) | no disponible | +11,4% sobre Q4_K_M, 10/10 calidad, 4,31 bpw | no disponible | Hugging Face |
| Q4_K_M (control de llama.cpp) | 34,66 M totales (MoE) | no disponible | baseline, 4,88 bpw | no disponible | generado localmente |
| Q3_0_ROCMFPX | 34,66 M totales (MoE) | no disponible | 4,45 bpw reales, mayor que LEAN | no disponible | no verificada |

No hay datos de otros modelos comparables de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- La vision esta marcada como no soportada por la build medida de Super Roc, aunque el repositorio incluye mmproj y declara pipeline image-text-to-text; la entrada de imagen depende de una build compatible.
- No se debe activar decodificacion especulativa ni MTP: el modelo no tiene tensores de borrador (`mtp_num_hidden_layers: 0`) y una bandera de speculative decoding produce salida corrupta sin aviso.
- La cuantizacion Q3 de esta arquitectura resulta contraintuitiva: anuncia menos bits pero ocupa mas que LEAN; hay que verificar el BPW real con `--dry-run`.
- llama.cpp estandar no carga los tipos de tensor ROCmFP4; se requiere un fork con soporte o Super Roc.
- El rendimiento medido es de una sola peticion (`--parallel 1`) en Ryzen AI Max+ 395; no hay datos de concurrencia ni de latencias bajo carga.
- Licencia no disponible: no se puede asumir uso comercial sin consultar la ficha del modelo base badtheorylabs/BTL-4.
- Idiomas soportados no disponibles; no hay garantias publicadas de cobertura multilingue.
- La cuantizacion puede degradar tareas sensibles a precision numerica; la calidad reportada es una evaluacion subjetiva /10 con dos pasadas, no un benchmark estandarizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/BTL-4
- Repositorio hermano Q4_0_ROCMFP4_STRIX: https://huggingface.co/kingjones777/BTL-4-Q4_0_ROCMFP4_STRIX-GGUF
- Super Roc: https://github.com/kingjones30/superroc
- Build de preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
