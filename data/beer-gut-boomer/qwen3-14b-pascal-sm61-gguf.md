# Beer-Gut-Boomer/Qwen3-14B-Pascal-sm61-GGUF

## Resumen

Qwen3-14B-Pascal-sm61-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-14B, reempaquetada y recuantizada por el usuario Beer-Gut-Boomer bajo la linea "Pascal Factory". Su proposito no es entrenar un modelo nuevo, sino adaptar los pesos de Qwen3-14B para que funcionen de forma eficiente en GPUs NVIDIA con arquitectura Pascal (sm_61), como la GTX 1080 Ti, la TITAN Xp, la Quadro P5000 o la Tesla P40, empleando cuantizaciones lineales (Q4_K, Q6_K, Q8_0) compatibles con las instrucciones dp4a de esa generacion.

El modelo base es Qwen3-14B, un transformer de 14.000 millones de parametros con soporte de modo pensamiento (etiquetas think) y una ventana de contexto declarada de 32.768 tokens en modo razonamiento y hasta 38.912 tokens en contexto total. La ficha del autor anade un ajuste LoRA/DoRA fusionado en FP64 y calibracion imatrix en FP64 antes de la recuantizacion, con la promesa de reducir la perdida de fidelidad frente a cuantizaciones "stock" o formatos de 4 bits flotantes.

Su relevancia actual es practica: permite ejecutar un modelo de 14B en GPUs consumer de 2016-2017 con 8-16 GB de VRAM, ampliando la vida util del hardware Pascal para inferencia local. El repositorio ocupa 55,7 GB y acumula 1833 descargas, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B), base no alterada; cuantizacion lineal GGUF |
| Parametros totales | No disponible de forma verificada (el recuento del Hub esta sin verificar; no se debe inferir de pesos o VRAM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en modo pensamiento / 38.912 tokens de contexto total (segun el autor) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (sin Q5_K, IQ*, Q3_K ni BF16/F16 en el tronco) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3), con ficheros safetensors/LoRA fusionados en el proceso de creacion; variantes de un solo fichero y un shard set |

## Arquitectura y entrenamiento

El tronco corresponde a Qwen3-14B, un transformer denso con atencion de contexto largo y soporte de modo de razonamiento conmutable mediante `enable_thinking`. Sobre ese tronco, el autor aplica un pipeline de cuatro etapas descrito en la model card: (1) conversion sin perdida a BF16 maestro mediante escalas FP64 con TF32 desactivado, evitando intermediarios F16; (2) adaptacion QAT-LoRA con estimador straight-through sobre Q4_K (grupos de 32), fusionada en FP64; (3) calibracion con `llama-imatrix` en BF16 sobre un corpus de codigo, Python y uso general; y (4) cuantizacion lineal en un solo pase a Q4_K/Q6_K/Q8_0 con normas, routers y tensores SSM en F32.

Se etiqueta como Tier-3 (FP64 I-Matrix + QLoRA/QDoRA + merge FP64 -> recuantizacion Pascal). La rama Q8_0 usa QDoRA de 250 pasos con merge en CUDA FP64, y existe un fichero adicional `qwen3-14b-lora-fp64-PF-Q4_K_M.gguf` (13,18 GiB) que conserva el adaptador. La justificacion tecnica del autor es que los formatos de 4 bits flotantes (NVFP4/MXFP4) o IQ4_NL penalizan la precision o la velocidad en Pascal, mientras que las cuantizaciones lineales pares aprovechan dp4a de sm_61. No se documentan datos de entrenamiento propios del modelo base ni composicion de dataset en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno con instrucciones.
- Razonamiento en modo pensamiento (etiquetas think) conmutable mediante el parametro `enable_thinking`.
- Contexto largo: hasta 32.768 tokens en razonamiento y 38.912 tokens de ventana total, segun el autor.
- Asistencia en codigo y uso general orientada a agentes y seguimiento de instrucciones (declarado como "best fit" por el autor).
- Tool calling / function calling, heredado de Qwen3-14B y mencionado por el autor.
- Ejecucion en GPUs Pascal mediante residencia completa en VRAM con tensor-split en configuraciones de dos tarjetas.
- Multilingue: no se documenta la lista de idiomas en la informacion disponible.

## Casos de uso

- Chat local en GPUs antiguas: con el fichero Q4_K_M (8,12 GiB) cabe en una GTX 1080 Ti de 11 GB o en una TITAN Xp de 12 GB, permitiendo asistencia conversacional sin depender de la nube.
- Despliegue en estaciones con dos GTX 1080 Ti: el tensor-split entre dos tarjetas permite usar Q6_K (11,64 GiB) o el shard set adaptado y mantener margen de VRAM para la cache KV.
- Asistencia de codigo en entornos aislados: al soportar tool calling y modo pensamiento, se puede integrar en editores o scripts locales sin conexion externa, con la ventana de 32K tokens para repositorios pequenos.
- Procesamiento de documentos largos: la ventana de 38.912 tokens permite resumir o preguntar sobre informes y contratos de decenas de miles de tokens en una sola pasada.
- Agentes de un solo paso con herramientas: combinacion de function calling con instrucciones del sistema para ejecutar acciones sobre APIs internas, con control de formato mediante prompts.
- Prototipado academico en laboratorios con hardware legado: investigacion reproducible sobre cuantizacion (Q4_K frente a Q6_K frente a Q8_0) usando los cuatro ficheros comparables del mismo repositorio.
- Servidor domestico ligero: despliegue con llama.cpp u Ollama y API compatible con endpoints, aprovechando las etiquetas `endpoints_compatible` del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card justifica tecnicamente la fidelidad esperada del pipeline (imatrix FP64, QAT-LoRA, sin tensores BF16/F16 en el tronco), pero no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 8,12 GiB en disco; Q6_K, 11,64 GiB; Q8_0, 18,88 GiB; el fichero con LoRA, 13,18 GiB. Hay que anadir la cache KV, que crece con la longitud de contexto.
- GPUs objetivo declaradas: GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti (simple y dual), Tesla P40 y Quadro P6000/P5000.
- Ajuste sugerido por el autor: Q4_K_M para una GTX 1080 Ti de 11 GB o TITAN Xp de 12 GB; Q6_K para una Quadro P5000 de 16 GB o dos GTX 1080 en 16 GB totales.
- Stack requerido: controlador NVIDIA 580 LTS (o nvdriver con P2P), CUDA 12.6-12.9 (inferior a 13.0), GGUF v3 estandar.
- Opciones de despliegue: llama.cpp, Ollama (autodeteccion por las etiquetas estandar de nombre de fichero) y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-Pascal-sm61-GGUF (esta ficha) | Base 14B, recuento sin verificar | 32.768 / 38.912 tokens | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-14B (oficial) | 14B | No confirmado en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones comunitarias de Qwen3-14B (por ejemplo IQ4_XS, Q4_K_M stock) | 14B | Depende del formato | No disponible en esta ficha | Apache 2.0 | Hugging Face |

Las alternativas se limitan a mencionarse de forma generica, ya que no se dispone de datos verificados de otros repositorios en la informacion proporcionada. La diferencia principal de esta variante es la orientacion explicita a sm_61 y la ausencia de formatos IQ* o de 5 bits, que en Pascal son mas lentos o problemáticos.

## Limitaciones y advertencias

- El recuento de parametros del Hub esta sin verificar; no conviene inferir tamano ni VRAM a partir de el sin revisar los ficheros.
- Los idiomas soportados no se documentan en la ficha; el multilingue se hereda del modelo base, pero no esta verificado.
- Al ser una cuantizacion de 4 bits (Q4_K_M), hay riesgo de degradacion en tareas de razonamiento aritmetico y codigo de alta precision frente a BF16; no se publican metricas para cuantificarlo.
- Riesgo de alucinacion heredado del modelo base, sin evaluacion especifica documentada.
- La restriccion de contexto total (38.912 tokens) obliga a gestionar el presupuesto de VRAM: con cuantizaciones grandes y contextos largos en Pascal de 11-16 GB conviene limitar la cache KV.
- Requiere un stack concreto (controlador 580 LTS y CUDA 12.6-12.9). CUDA 13.0 o posterior puede romper la compatibilidad segun el autor.
- El proceso incluye adaptadores LoRA/DoRA entrenados sobre un corpus no publicado (codigo, Python, general); puede introducir un sesgo hacia esos dominios en el seguimiento de instrucciones.
- Uso comercial permitido por Apache 2.0, con la obligacion habitual de conservar avisos de licencia y atribucion.
- La rama Q8_0 y el fichero con LoRA no estan recomendados para tarjetas de menos de 16 GB; el shard set requiere gestionar varios ficheros.
- No hay likes ni evaluaciones de terceros; la unica validacion documentada es el propio proceso de auditoria del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-14B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guia visual de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Coleccion Tier GP104: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Coleccion completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Documentacion del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
