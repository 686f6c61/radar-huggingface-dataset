# chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje con arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. Esta ficha describe la cuantizacion comunitaria publicada por el usuario chrizzn bajo el identificador `chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4`, disenada especificamente para ejecutar el modelo completo en una unica GPU de consumo RTX 3090 con 24 GB de VRAM, manteniendo una ventana de contexto de hasta 491.520 tokens y capacidad multimodal de imagen a texto.

La relevancia de este checkpoint reside en su receta de cuantizacion agresiva pero cuidadosamente calibrada: los expertos enrutados (33.000 millones de parametros) se almacenan en INT4 asimetrico con grupos de 128 y GPTQ aplicado sobre entradas rotadas con bloques Hadamard de 128x128, mientras que atencion, Gated DeltaNet, expertos compartidos y embeddings se mantienen en INT8. Ademas, incorpora una tabla n-gram de 20.500 millones de parametros en NVFP4 que reside en RAM del host y un modelo draft Dflash2 en INT8 para decodificacion especulativa.

El resultado es un modelo que, segun el autor, alcanza una divergencia KL de 0,060 frente al BF16 original sobre 40.000 tokens de prosa, codigo, matematicas, chat y JSON, con una coincidencia del 92,9% en el token superior. Es importante senalar que este checkpoint requiere una imagen de vLLM parcheada especifica y no es compatible con Transformers, vLLM estandar, SGLang, llama.cpp ni ExLlama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet, expertos compartidos, hyper-connections y torre de vision |
| Parametros totales | 48.018.533.011 (48,0B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 491.520 tokens con KV en 4 bits (262.144 con KV en fp8) |
| Tipos de cuantizacion | GPTQ INT4 asimetrico (expertos enrutados), INT8 por canal (atencion, Gated DeltaNet, expertos compartidos), INT8 por fila (lm_head, embeddings), NVFP4 (tabla n-gram), BF16 (hyper-connections, torre de vision, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 48.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incorpora mecanismos hibridos que combinan atencion clasica con Gated DeltaNet, expertos compartidos junto a expertos enrutados, hyper-connections y una torre de vision que habilita la modalidad imagen-texto. La cuantizacion preserva estos componentes en distintos niveles de precision segun su sensibilidad.

El proceso de cuantizacion de este checkpoint aplica GPTQ sobre los expertos enrutados con 477.000 tokens de calibracion, previa rotacion de las entradas con bloques Hadamard de 128x128 (marcador `rtx_hadamard` en `config.json`). Esta rotacion es la que obliga a usar una imagen de vLLM parcheada (parche `0008`) y explica por que motores sin dicho parche pueden cargar los pesos sin error pero producir respuestas incorrectas. La tabla n-gram de 20.500 millones de parametros se almacena en NVFP4 (11,5 GB) y permanece en RAM del host, mientras que el modelo draft `dflash2-int8` se emplea para decodificacion especulativa. No se dispone de informacion sobre la composicion exacta del dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con ventana de contexto de hasta 491.520 tokens (KV en 4 bits) o 262.144 tokens (KV en fp8).
- Razonamiento multi-paso y agentico, con rendimiento medido de 299-312 tok/s en texto agentico.
- Generacion de codigo (370-378 tok/s) y salida estructurada JSON (373-383 tok/s).
- Procesamiento de imagenes mediante la torre de vision integrada (pipeline image-text-to-text).
- Decodificacion especulativa mediante el modelo draft Dflash2 en INT8.
- Servicio multipeticion: con 12 usuarios concurrentes el autor reporta 523-586 tok/s agregados.
- API compatible con OpenAI en el puerto 8000 bajo el nombre de modelo `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistencia sobre repositorios completos: con 491k tokens de contexto se puede cargar un monorepo o una base de codigo extensa y formular preguntas transversales sin trocear, aprovechando la velocidad de 370-378 tok/s en generacion de codigo.
- Agentes autonomos multi-paso: el rendimiento sostenido en texto agentico (299-312 tok/s) y la ventana larga permiten mantener historiales de herramientas y observaciones extensos en una sola sesion.
- Analisis de documentos e imagenes combinados: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto a texto largo en el mismo contexto.
- Servicio multiusuario en hardware de consumo: con 12 usuarios concurrentes y 523-586 tok/s agregados, es viable desplegar un endpoint interno de chat sobre una unica RTX 3090.
- Generacion de JSON estructurado y extraccion de datos: la velocidad en JSON (373-383 tok/s) y la fidelidad de cuantizacion lo hacen adecuado para pipelines de extraccion por lotes.
- Procesamiento de prompts masivos: la lectura de prompts a unos 5.500 tok/s permite ingerir un prompt de 481k tokens en aproximadamente 95 segundos, util para resumenes de corpus grandes.
- Razonamiento matematico y tecnico: el checkpoint mantiene una divergencia KL de 0,060 frente al BF16, lo que lo hace apto para tareas de matematicas y prosa tecnica con perdida acotada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion y velocidad, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica de fidelidad (40k tokens, todas las posiciones) | KL | Coincidencia token superior |
|---|---|---|
| Este checkpoint | 0,060 | 92,9% |
| Redondeo INT4 simple (sin GPTQ) | 0,093 | 91,1% |
| EXL3 4,17 bpw (turboderp) | 0,051 | 92,8% |
| Mia-AiLab EXL3-24GB | 0,047 | 93,5% |

| Escenario de velocidad (RTX 3090 a 370 W, un request) | Tokens/s |
|---|---|
| Prosa | 225-235 |
| Codigo | 370-378 |
| JSON | 373-383 |
| Texto agentico | 299-312 |
| Lectura de prompts | ~5.500 |
| 12 usuarios concurrentes (agregado) | 523-586 |

## Requisitos de hardware

- GPU: una RTX 3090 de 24 GB es el objetivo de diseno; el autor no garantiza otras GPU.
- VRAM: el checkpoint esta dimensionado para caber en 24 GB, con expertos INT4, resto INT8 y BF16 en componentes sensibles.
- RAM del host: 32 GB, de los cuales 11,5 GB quedan fijados para la tabla n-gram en NVFP4.
- Disco: aproximadamente 34 GB (el repositorio ocupa 33,5 GB).
- Despliegue: exclusivamente mediante la imagen de vLLM parcheada del repositorio `ChriZzn/Qwen4-35B-A3B-RTX3090` (parche `0008` obligatorio); no compatible con Transformers, vLLM estandar, SGLang, llama.cpp ni ExLlama.
- Arranque: 6-8 minutos en el primer inicio segun el autor.
- Latencia y throughput: ver tabla de benchmarks; la lectura de un prompt de 481k tokens tarda aproximadamente 95 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GPTQ INT4, RTX 3090) | 48,0B totales / 3B activos | 491.520 tokens (KV 4 bits) | KL 0,060; 92,9% top token; 225-383 tok/s | Apache-2.0 | Hugging Face, requiere receta parcheada |
| Qwen4-35B-A3B BF16 (base) | 48,0B totales / 3B activos | no disponible | Referencia de calidad | Apache-2.0 | Hugging Face |
| EXL3 4,17 bpw (turboderp) | 48,0B totales / 3B activos | no disponible | KL 0,051; 92,8% top token | Apache-2.0 (presumible) | Hugging Face |
| Mia-AiLab EXL3-24GB | 48,0B totales / 3B activos | no disponible | KL 0,047; 93,5% top token | Apache-2.0 (presumible) | Hugging Face |

## Limitaciones y advertencias

- Dependencia critica de la imagen de vLLM parcheada: sin el parche `0008`, el motor puede cargar los pesos sin error y producir respuestas incorrectas de forma silenciosa.
- Incompatibilidad con Transformers, vLLM estandar, SGLang, llama.cpp y ExLlama.
- La cuantizacion no es sin perdida: cuando el modelo original supera el 90% de confianza, el token superior cambia en el 0,26% de las posiciones.
- El KV en 4 bits reduce ligeramente la precision frente a fp8; el autor remite a la seccion "4-bit KV cache" de su README para los numeros.
- Requiere 32 GB de RAM en el host ademas de la GPU, lo que excluye equipos con menos memoria.
- Idiomas soportados no documentados en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de alucinacion para este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero la receta de despliegue y el modelo draft deben verificarse por separado (el autor indica que el draft tambien es Apache-2.0).
- Solo 104 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta de despliegue (repositorio del autor): https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
