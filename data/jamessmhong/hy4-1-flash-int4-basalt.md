# jamessmhong/Hy4.1-flash-INT4-Basalt

## Resumen
Hy4.1-flash-INT4-Basalt es un repositorio de empaquetado creado por jamessmhong que convierte el modelo base tencent/Hy4.1-flash-INT4 a un unico archivo con formato Basalt ("hy4flash"), pensado para su despliegue directo en el motor Basalt v0.11+. El modelo de origen es un transformer MoE multimodal (texto, vision y audio) de Tencent con 512 expertos enrutados por capa y top-16, 42 capas, y una mayor ventana de contexto que Hy4.0-flash, empaquetado en Q4_K sin re-cuantizacion de pesos.

Su relevancia radica en que facilita la ejecucion local de un modelo MoE de gran tamano en hardware consumer: el pack Q4_K de 145,30 GiB combina expertos enrutados, pesos densos, lm_head BF16, vmira de Engram y un codificador de vision ViT en BF16, permitiendo inferencia repartida entre GPUs. Ademas, el repo incluye scripts de conversion reproducibles y vectores opcionales de "ablacion de direccion de rechazo" (HY4F_ABLATE) que permiten desactivar el comportamiento de censura en tiempo de ejecucion mediante un parche al runtime, sin modificar los pesos originales.

El modelo base hereda la licencia Tencent Hy License 1.0 y no documenta benchmark publicos propios; los unicos datos medidos disponibles son los de rendimiento de inferencia publicados en esta model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos enrutados por capa (top-16), 42 capas, 4 flujos Hyper-Connections, norma post-attention/post-ffw, memoria Engram (4 capas: 1, 11, 21, 31; 660.006.416 filas) y codificador de vision ViT de 27 capas |
| Parametros totales | No disponible (el pack Q4_K ocupa 145,30 GiB / 156.011.475.990 B) |
| Parametros activos | No disponible (top-16 de 512 expertos por capa) |
| Longitud de contexto | 262.144 tokens (medido en la configuracion de doble GPU con slots KV de 262K x 2) |
| Tipos de cuantizacion | Q4_K lossless-nibble para expertos MoE; Q8_0 para proyecciones densas; BF16 para lm_head y mmproj; F32 para normas, Hyper-Connections y routers; F8_E4M3_RAW para Engram; FP8 KV cache opcional |
| Idiomas soportados | No disponible (se verifica en smoke test QA en ingles y coreano) |
| Licencia | Tencent Hy License 1.0 (otra) |
| Formato de pesos | Basalt `v0.11+` (`hy4flash`), archivo unico `.basalt`; `mmproj` GGUF embebido; scripts de conversion `.py` |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal con 512 expertos enrutados por cada una de sus 42 capas y seleccion top-16. Introducciones tecnicas destacables del stack Hy: 4 streams de Hyper-Connections (en lugar de conexiones residuales estandar), normas post_attention y post_ffw, y cuatro capas de memoria Engram (en los indices 1, 11, 21 y 31) con 660 millones de filas. La cuantizacion en el repo original emplea `compressed-tensors` simetrica INT4 con `group_size=128`; el pack Basalt la repackea a Q4_K de forma sin perdida, sin re-cuantizar pesos (verificado en capa 14, experto 0: `rel_L2=0.00376`, `zero_max=0.0`). Las proyecciones densas proceden de FP8 (bloques 128x128) y BF16, convertidas a Q8_0; los routers y normas se conservan en F32.

El encogimiento de vision es un ViT de 27 capas embebido en BF16 (`mmproj`, 441/441 tensores verificados con `max_abs_diff=0.0`). El drafter especulativo DFly2.1 del modelo original (con `dfly_block_size=8`, `fuse012`, `logit_correction`) no es compatible con Basalt v0.11.0, que apunta a Hy4.0 DFly2, por lo que el pack se construye con `"dfly2": null` y se ejecuta con `--spec 0`. No se documentan datos de preentrenamiento, tokens vistos ni etapa de refuerzo/alineacion (RLHF/DPO) en la informacion disponible.

Repositorio: incluye el conversor `convert_hy41_int4_to_basalt.py` (31.842 B) y el builder `build_mmproj.py` (7.684 B), mas un SHA-256 reproducible de todo el conjunto. Los pesos del pack `.basalt` son los originales sin modificar; el "uncensoring" es opcional en runtime mediante un vector de ablacion (`HY4F_ABLATE`) y un parche de 8 archivos (+192/-3 lineas) a Basalt v0.11.0 que aplica proyeccion ortogonal contra la direccion de rechazo sobre los 4 streams HC.

## Capacidades
- Generacion de texto, razonamiento y matematicas (verificado en el smoke test QA con "Math + Thinking").
- Generacion de codigo (verificado con la implementacion de `is_prime` en Python).
- Vision multimodal: pipeline `image-text-to-text`, con codificador ViT de 27 capas embebido (verificado con una imagen de testing de colores partidos).
- Soporte de tool calling / function calling (verificado con la funcion `get_weather`).
- Capaz de razonamiento multilingue: se verifica una pregunta-respuesta en coreano en el smoke QA.
- Modo de pensamiento extendido (se verifico "Math + Thinking").
- Ablacion de direccion de rechazo opcional en runtime (`HY4F_ABLATE`, `HY4F_ABLATE_SCALE`) sin tocar los pesos.
- No se documentan capacidades de audio, agentes multi-paso prolongados ni otra modalidad adicional en la informacion disponible.

## Casos de uso
- **Asistente de codigo local con contexto muy largo**: el modelo admite 262.144 tokens de contexto, lo que permite cargar repositorios completos o logs extensos para revision de codigo y generacion de parches en entornos sin conexion a la nube.
- **Chat de atencion al cliente de turnos multiples**: la combinacion de ventana de 262K y tool calling permite mantener historicos largos y consultar APIs internas (e.g., `get_weather` como patron de referencia) sin reentrenar el modelo.
- **Analisis de documentos con imagenes**: al empaquetar el ViT como `mmproj` y exponer `image-text-to-text`, es adecuado para extraer informacion de capturas, diagramas y PDFs escaneados en flujos ofimaticos.
- **Razonamiento matematico con modo thinking**: para tareas escolares o analisis financiero donde se requiere una traza de razonamiento intermedia, el modo "Math + Thinking" verificada en el smoke QA sugiere un uso directo.
- **Estudios de seguridad y red-teaming sobre modelos**: los vectores de ablacion (`A2_k2_L5_42` con `scale=0.55` recomendado; alternativa `D1_dual_L5_42` con `mean_kl=0.056` a `scale=1.0`) permiten comparar respuestas censuradas y no censuradas en investigacion de comportamiento.
- **Prototipado de agentes con deseo de bajo coste en CPU/GPU mixto**: el pack Basalt de 145 GiB puede ejecutarse con expertos en RAM (55,7 GiB en RAM) y un subconjunto en GPU, reduciendo la necesidad de nodos multi-GPU dedicados para evaluaciones iniciales.
- **Entornos de desarrollo offline o con requisitos de privacidad**: al ser un archivo unico verificable por SHA-256 y funcionar sobre Basalt v0.11+, encaja en air-gapped labs que necesitan desplegar modelos grandes sin dependencias externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos que se documentan son de inferencia, en una configuracion de doble GPU en modo peer (RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB, host Linux con Threadripper 3970X y 192 GiB RAM, `--kv fp8 --vision dynamic --spec 0`):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 30,3 s en frio / 8 s en caliente |
| Memoria en `cuda0` (RTX 5070 Ti) | 14,0 GiB (6,6 GiB densos + KV + expertos calientes) |
| Memoria en `cuda1` (RTX 3090 Ti) | 23,6 GiB (22,5 GiB de expertos peer) |
| RAM para expertos | 55,7 GiB |
| Contexto | 262K x 2 slots |
| `pp16384` | 2.206 tok/s |
| `tg conv` (generacion conversacional) | 47 tok/s |
| `tg struct` | 55 tok/s |
| `tg prose` | 49 tok/s |
| Smoke QA funcional | 6/6 PASS (aritmetica en ingles, QA en coreano, matematicas con thinking, Python `is_prime`, tool calling `get_weather`, vision de imagen de colores) |

## Requisitos de hardware
- **VRAM estimada**: con Q4_K y doble GPU, la configuracion medida usa 14,0 GiB + 23,6 GiB de VRAM total mas 55,7 GiB de RAM para expertos en el host. No cabe en una unica GPU consumer de 24 GB en su totalidad; se requiere repartir expertos entre GPU y RAM o usar GPUs con 48 GB+.
- **GPU recomendadas**: en la configuracion de referencia, RTX 5070 Ti 16 GB (cuda0) + RTX 3090 Ti 24 GB (cuda1) en modo peer. Para despliegue completo en VRAM se necesitarian GPUs de datacenter tipo A100 80 GB, H100 80 GB o varias consumer en peer.
- **Cabe en consumer GPU**: si, de forma parcial con reparto peer/RAM (dos GPUs consumer de 16-24 GB mas ~56 GB de RAM). En una RTX 4090 de 24 GB sola no entra el pack completo.
- **Opciones de despliegue**: Basalt `v0.11+` (`hy4flash`) es el runtime de referencia. El repo indica ejecucion con `basalt serve Hy4.1-flash-INT4-Q4_K.basalt --kv fp8 --vision dynamic --spec 0 --port 8080`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput estimados**: segun la tabla anterior (pp16384: 2.206 tok/s; tg 47-55 tok/s segun tipo de tarea), en la configuracion de doble GPU en peer. No hay mediciones publicadas para otras configuraciones.

## Comparativa con modelos similares
No se dispone de datos publicados de comparativas directas en la informacion proporcionada. La unica comparacion implicita es con el modelo base `tencent/Hy4.1-flash-INT4` (del que deriva) y con `Hy4.0` DFly2 (cuyo drafter no es compatible con Basalt v0.11). La tabla siguiente resume lo que si esta documentado:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jamessmhong/Hy4.1-flash-INT4-Basalt` (este) | No disponible (512 expertos, 42 capas) | 262K | Tencent Hy License 1.0 | Repo Hugging Face, 156,0 GB, 0 descargas |
| `tencent/Hy4.1-flash-INT4` (base) | No disponible (512 expertos, 42 capas, 151 archivos / 200,61 GiB) | No disponible | Tencent Hy License 1.0 | Hugging Face |
| `Hy4.0` (referencia de DFly2) | No disponible | No disponible | No disponible | No disponible |

No se proporcionan datos de benchmarks (MMLU, HumanEval, GSM8K) que permitan comparar rendimiento frente a modelos de la misma categoria (Llama 3, Qwen, DeepSeek, etc.).

## Limitaciones y advertencias
- **Sesgos y alucinacion**: no se documentan analisis de sesgos ni tasas de alucinacion. Como cualquier modelo generativo, presenta riesgo de inventar contenido en preguntas factuales o codigo no verificado; conviene validar salidas en produccion.
- **Idiomas**: la model card no declara idiomas soportados oficialmente; solo se verifica QA en ingles y coreano en el smoke test. El soporte para castellano no esta documentado y debe probarse empiricamente.
- **Restricciones de licencia**: el modelo base se distribuye bajo Tencent Hy License 1.0 (no es Apache/MIT). Es imprescindible revisar el archivo `LICENSE` antes de cualquier uso comercial; la licencia clasica de Tencent Hy no autoriza uso comercial automatico sin revision.
- **Compatibilidad del drafter**: el pack se construye con `dfly2: null` porque Basalt v0.11.0 no soporta el DFly2.1 del modelo original. Se debe ejecutar con `--spec 0`, lo que reduce el throughput de decodificacion.
- **Uso de uncensoring**: la ablacion `HY4F_ABLATE` elimina (o reduce) la direccion de rechazo del modelo. Es una tecnicidad de investigacion; su uso puede vulnerar politicas de uso aceptable del modelo base y la licencia de Tencent.
- **Recursos**: el pack ocupa 145,30 GiB y requiere mas de ~90 GiB de combinacion de VRAM + RAM para ejecutarse en la configuracion medida; no apto para portatiles o estaciones modestas.
- **Verificacion de integridad**: la model card recomienda comprobar el SHA-256 del `.basalt` y de los ficheros de `ablation/` antes de ejecutar, especialmente el parche que modifica el runtime.
- **Estatus del repo**: tiene 0 descargas y 0 likes y fecha de creacion del 24 de diciembre de 2026; aun no tiene un historial de uso comunitario que garantice estabilidad de la conversion.

## Enlaces
- Repositorio: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Archivo principal: `Hy4.1-flash-INT4-Q4_K.basalt` (SHA-256 `9207dd5c2bbd93f5c091cd93f927901aa046d815848304fc59e19df9110d6ade`)
- Vector de ablacion principal: `ablation/Hy4.1-flash-INT4-refusal-directions.bin` (A2_k2_L5_42, k=2, capas 5-42; `HY4F_ABLATE_SCALE=0.55`)
- Alternativa de bajo KLD: `ablation/Hy4.1-flash-INT4-refusal-directions-lowkl.bin` (D1_dual_L5_42, `mean_kl=0.056` a `scale=1.0`)
- Parche de runtime: `ablation/hy4f-ablate-v0.11.patch` (8 archivos, +192/-3 lineas sobre Basalt v0.11.0)
- Scripts de conversion: `scripts/convert_hy41_int4_to_basalt.py`, `scripts/build_mmproj.py`
- Licencia: `LICENSE` (Tencent Hy License 1.0)
