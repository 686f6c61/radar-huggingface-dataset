# CamoDyr/Prism-Spectrum-Lambda-7B-GGUF

## Resumen

Prism-Spectrum-Lambda-7B-GGUF es un paquete de adaptadores LoRA en formato GGUF publicados por el usuario CamoDyr sobre el modelo base Qwen2.5-Coder-7B-Instruct. No se distribuye como un modelo nuevo completo, sino como el GGUF oficial del base (cuantizacion Q4_K_M, sin modificar) acompanado de dos adaptadores F16 GGUF-LoRA que ensenan al modelo a emitir Prism-IR, un lenguaje intermedio pequeno y determinista de expresiones S que compila a Rust seguro con `#![forbid(unsafe_code)]`, contratos, declaraciones de capacidades y tests de ejemplo embebidos.

El adaptador principal, `prism-qwen7b-v3-lora-f16.gguf`, corresponde a Prism-IR v0.2 (v3) y fue aprobado de forma condicional en un informe de evaluacion independiente: solo es valido dentro de un bucle obligatorio de compilador, tests y reparacion, ya que la generacion en una sola pasada no es completamente estable. El segundo adaptador, `prism-qwen7b-v6.1-lora-f16.gguf`, implementa Prism-IR v0.4-lel (v6.1) y es experimental: sus puertas de calidad fallan y se incluye unicamente para investigacion y evaluacion reproducible.

La relevancia de esta publicacion es metodologica: demuestra un flujo de sintesis de codigo verificable en el que el modelo no genera Rust directamente, sino un IR restringido por gramatica GBNF que despues se valida con un compilador y una bateria de tests. El repositorio ocupa 4,8 GB e incluye lanzadores de PowerShell para llama.cpp, gramaticas GBNF, plantillas de chat Jinja y sumas de comprobacion SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptadores LoRA F16 sobre el base |
| Parametros totales | No disponible (el recuento de parametros de la ficha no esta verificado; el nombre indica 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el lanzador v0.2; 8192 tokens en el lanzador v0.4-lel (configurable con `--ctx-size`) |
| Tipos de cuantizacion | Base en Q4_K_M; adaptadores LoRA en F16 |
| Idiomas soportados | Ingles y ruso (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base) y GGUF-LoRA (adaptadores), para llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2 orientado a codigo. Sobre el se aplican dos adaptadores LoRA de precision F16 cargados en tiempo de ejecucion mediante `llama.cpp --lora`, de modo que el base GGUF Q4_K_M se mantiene sin recuantizar y no se pierde calidad por una segunda cuantizacion. La generacion se restringe lexicamente con gramaticas GBNF estaticas (`prism_v0.2.gbnf` y `prism_v0.4.gbnf`) y se envuelve con plantillas de chat Jinja especificas que fijan el formato de prompt y, en la version v0.4, incluyen un catalogo compacto de bibliotecas `finance`, `math` y `visual`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card documenta que la version v0.4-lel se evaluo con un pipeline de sintesis incremental funcion a funcion (blueprint Step-0, puerta de verificacion por funcion y intentos de reparacion), distinto de la completacion simple en una pasada. La innovacion tecnica destacable es el uso combinado de un IR determinista, gramaticas GBNF para acotar la sintaxis y un compilador externo como fuente de verdad semantica.

## Capacidades

- Generacion de modulos Prism-IR, un lenguaje intermedio de expresiones S que compila a Rust seguro.
- Generacion de codigo Rust con contratos, declaraciones de capacidades y tests de ejemplo embebidos.
- Restriccion sintactica mediante gramaticas GBNF para reducir salidas malformadas.
- Uso de capacidades de sistema de archivos en sandbox (escritura, append, lectura y comprobacion de existencia) verificadas en el adaptador v0.2.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y ruso segun las etiquetas del repositorio.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Sintesis verificable de codigo Rust: el modelo genera un modulo Prism-IR a partir de una descripcion de tarea y el pipeline lo compila con `prism check`, `prism build` y `rustc --test`, aceptando la salida solo si supera los tests. Es adecuado porque la salida es un IR pequeno y determinista, facil de validar.
- Generacion de codigo con garantias de memoria: al compilar a Rust con `#![forbid(unsafe_code)]`, los modulos producidos evitan por construccion el codigo inseguro, lo que resulta util en componentes criticos.
- Reparacion automatica en bucle: la evaluacion del adaptador v0.2 muestra que dos intentos de reparacion elevan la tasa de exito del 10-11/12 al 12/12 en tres ejecuciones, por lo que encaja en pipelines con reintentos guiados por errores del compilador.
- Evaluacion reproducible de adaptadores LoRA: el adaptador v6.1 experimental se incluye para investigacion y comparacion reproducible de tecnicas de sintesis incremental funcion a funcion.
- Prototipado de DSL e IR propios: las gramaticas GBNF y las plantillas Jinja sirven como plantilla para disenar lenguajes intermedios restringidos sobre un modelo de codigo de 7B.
- Servicio local de generacion de codigo en Windows: los lanzadores PowerShell levantan `llama-server` en `127.0.0.1:8080` con parametros fijos de contexto, hilos y capas GPU, adecuado para entornos de desarrollo sin conexion.

## Benchmarks y rendimiento

Resultados del informe de evaluacion independiente para el adaptador v0.2 (v3) sobre Qwen2.5-Coder-7B-Instruct Q4_K_M + LoRA F16:

| Prueba | Resultado | Notas |
|---|---|---|
| Holdout sintetico guardado (12 tareas) | 12/12 | Todas las etapas |
| Generacion en vivo en una pasada, sin reparacion (3 ejecuciones) | 11/12, 10/12, 10/12 — FALLO | `bench-008 E_EXAMPLE` en las 3; `bench-001 E_IDENT` en las ejecuciones 2 y 3 |
| Generacion en vivo con 2 intentos de reparacion (3 ejecuciones) | 12/12 en cada ejecucion | El bucle de reparacion corrige `bench-001` y `bench-008` |
| Tareas legacy del juez (6), plano / GBNF / reparacion | 6/6 semantica y compilacion en cada modo | Todas aciertan al primer intento |
| Holdout nuevo independiente (12), plano / GBNF / reparacion | 12/12 / 12/12 / 12/12 | 100 % en todos los modos |
| Estabilidad a T=0.7 (6 tareas x 3 muestras) | 18/18 (100 %) — PASA | Las 6 tareas 3/3 |
| Capacidades de sistema de archivos v0.2 | 4/4 PASA | Escritura, append, lectura y existencia en sandbox; Rust seguro verificado |
| Sondas de fallo y adversarias (10 casos) | 10/10 gestionados de forma segura | El informe se corta en este punto |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible. El adaptador v6.1 no supera las puertas de calidad y no cuenta con resultados publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo base Q4_K_M ocupa 4,68 GB decimales (~4,36 GiB); con el adaptador LoRA F16 y la cache KV a 4096 tokens se puede operar en torno a 6-8 GB de VRAM, aunque no se publica una medicion oficial.
- GPU recomendadas: no disponible. Con `--n-gpu-layers 99` se descarga el modelo completo en GPU; por tamano encaja en tarjetas consumer de 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, en modelos con 8 GB de VRAM o superiores usando cuantizacion Q4_K_M; con 16 GB o mas se puede ampliar el contexto a 8192 tokens.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora`, `--chat-template-file` y `--grammar-file`; los lanzadores PowerShell incluidos automatizan la configuracion en Windows. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. Los scripts fijan `-n 1200` para v0.2 y `-n 3200` para v0.4-lel, `--threads 8`, `--temp 0`, y en v0.4-lel `--repeat-penalty 1.08`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-Spectrum-Lambda-7B-GGUF (v0.2) | 7B (no verificado) | 4096 (configurable) | LoRA sobre Qwen2.5-Coder para Prism-IR y Rust seguro | Apache 2.0 | GGUF-LoRA para llama.cpp |
| Qwen2.5-Coder-7B-Instruct | 7B | 32 768 en el modelo original | Generacion de codigo general | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |
| Adaptador v6.1 (v0.4-lel) | 7B (no verificado) | 8192 (configurable) | Experimental, puertas de calidad fallidas | Apache 2.0 | GGUF-LoRA para llama.cpp |

La comparativa se limita al base y al adaptador experimental porque no se dispone de datos de otros modelos especializados en IR o Rust seguro en la informacion proporcionada. Frente al base, el adaptador v0.2 reduce el espacio de salida a un IR verificable, a costa de requerir compilador y tests en el bucle.

## Limitaciones y advertencias

- La salida del modelo es texto no confiable: nunca debe ejecutarse directamente; es obligatorio pasar cada modulo por el compilador Prism, `rustc` y los tests.
- El adaptador v0.2 solo es valido dentro de un bucle obligatorio de compilador, tests y reparacion; la generacion en una pasada falla en 1 o 2 de cada 12 tareas en las ejecuciones en vivo.
- El adaptador v6.1 (v0.4-lel) es experimental, no tiene calidad de release y sus puertas de calidad fallan; no debe usarse en produccion.
- Las gramaticas GBNF solo restringen la sintaxis lexica: no verifican tipos, contratos, reglas de capacidades, importaciones de bibliotecas ni correccion semantica.
- La plantilla de prompt v0.2 exige la palabra `v0.1` de forma intencionada; alterar las plantillas o el catalogo de bibliotecas degrada los resultados.
- Idiomas soportados limitados a ingles y ruso; no hay datos sobre rendimiento en castellano.
- No se han publicado datos de sesgos, tasas de alucinacion fuera del dominio de Prism-IR ni evaluaciones de proposito general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct impone sus propios terminos, que deben revisarse.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 7B proviene del nombre del modelo y del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CamoDyr/Prism-Spectrum-Lambda-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Informe de evaluacion citado en la model card: `docs/JUDGE_REPORT_v0.2_7b_v3.md` (ruta interna del repositorio, no se proporciona URL publica)
- Enlaces a papers, blogs, repositorios de codigo o demos: no disponibles en la informacion proporcionada.
