# IsumiAI/clef-2-oQ4e

## Resumen

Clef-2-oQ4e es una cuantizacion mixta de precision en formato MLX del modelo Cloudflare/clef-2, un modelo de decision multimodal desarrollado originalmente por Cloudflare. A diferencia de los modelos generativos convencionales, Clef-2 no produce texto: recibe un estado (por ejemplo, el texto de una incidencia de soporte) y un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve, en un unico forward pass, una probabilidad para cada opcion permitida. Esta orientado a clasificacion estructurada, enrutamiento y triaje.

La conversion la realiza IsumiAI con oMLX 0.8.6rc1 sobre un Apple M5 Ultra, aplicando el preset oQ4e (oQ mejorado, calibrado con matriz de importancia y tamano de grupo 64) al backbone Qwen4-35B-A3B. El resultado reduce el backbone de 113,6 GB en BF16 a 34,7 GB, un 69% menos, manteniendo la cabeza de esquema conjunto (`joint_head.safetensors`) en BF16 sin modificar.

El modelo es relevante porque permite desplegar un modelo de decision multimodal de ~56.000 millones de parametros totales en hardware Apple Silicon con requisitos de memoria muy inferiores a los del original, conservando una fidelidad alta frente a la referencia en PyTorch (72 de 74 opciones principales coincidentes en el conjunto de prueba del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunto para decision estructurada |
| Parametros totales | 55.964.637.075 (~56.000 millones) |
| Parametros activos | No disponible (el backbone se denomina A3B, lo que sugiere ~3.000 millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (preset oQ4e, calibrado con matriz de importancia, grupo 64); cabeza de esquema en BF16 |
| Idiomas soportados | No disponible oficialmente; el conjunto de prueba incluye ingles, chino y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); libreria mlx |
| Tamano del repo | 34,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | Cloudflare/clef-2 |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE), al que Cloudflare anade una cabeza de esquema conjunto (`joint_head`) que transforma la representacion del estado y del esquema de preguntas en distribuciones de probabilidad sobre las opciones permitidas. El modelo no genera texto: realiza una pasada forward y emite probabilidades para preguntas de tipo `choice` (seleccion entre opciones), `score` (nivel esperado sobre criterios ordenados) y `noul` (probabilidad de verdadero). La capa MTP (multi-token prediction) se elimina en esta conversion porque no interviene en la inferencia sin generacion.

La cuantizacion oQ4e aplica precision mixta calibrada con matriz de importancia sobre el backbone, con ajustes por capa registrados en `config.json` y cobertura de calibracion en `oq_imatrix_report.json`. La capa de salida y el mezclador de hiperconexion carecian de entradas de calibracion y usan cuantizacion simple. Se elimino la clave `dropout` de `joint_head_config.json` (solo usada en entrenamiento) porque oMLX 0.8.6rc1 la rechaza; no afecta a la inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Decision estructurada multimodal: recibe estado (texto e imagen) y esquema de preguntas tipadas, y devuelve probabilidades por opcion en un solo forward pass.
- Clasificacion con opciones cerradas (`choice`), con opcion elegida, confianza y distribucion de probabilidades.
- Puntuacion ordinal (`score`) con nivel esperado y probabilidades por nivel.
- Preguntas booleanas (`noul`) con probabilidad de verdadero.
- Procesamiento image-text-to-text (pipeline declarado), aunque solo se probaron peticiones de texto en esta version.
- Multilinguee en la practica: el conjunto de validacion incluye ingles, chino y japones.
- No soporta generacion de texto, tool calling generativo ni razonamiento multi-paso en el sentido de los modelos conversacionales.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto de la incidencia como estado y un esquema con preguntas `choice` (departamento: facturacion, tecnico) y `score` (urgencia) para enrutar automaticamente sin generar respuesta.
- Deteccion de caidas de servicio: usar una pregunta `noul` ("esta caido un servicio?") sobre el estado para disparar alertas con probabilidad calibrada.
- Clasificacion de correo no deseado y resenas: definir criterios `choice` (spam, legitimo) o `score` (sentimiento) y obtener distribuciones de probabilidad directamente utilizables en umbrales.
- Eleccion de herramienta en pipelines de agentes: plantear como `choice` que herramienta o accion corresponde a un estado dado, aprovechando la salida probabilistica para decidir con umbrales.
- Inferencia de lenguaje natural (NLI): preguntas `choice` (implicacion, contradiccion, neutralidad) sobre pares de textos, con probabilidades por clase.
- Extraccion de campos en facturas y documentos: combinar entrada imagen-texto con preguntas `choice` o `score` para validar campos y niveles de confianza.
- Moderacion y revision de contenido: preguntas `noul` o `score` sobre politicas definidas por el usuario, con la ventaja de no requerir generacion de texto y por tanto menor latencia.

## Benchmarks y rendimiento

El autor publica una comprobacion de fidelidad frente a la referencia en PyTorch BF16 (24 peticiones de texto en ingles, chino y japones; 74 preguntas), no un benchmark estandar:

| Modelo | Misma opcion principal que PyTorch BF16 | Brecha media | Brecha maxima | Tamano del backbone |
|---|---|---|---|---|
| BF16 original en oMLX | 73 / 74 | 0,012 | 0,104 | 113,6 GB |
| oQ4e (este modelo) | 72 / 74 | 0,012 | 0,088 | 34,7 GB |
| oQ6e | 73 / 74 | 0,009 | 0,056 | 48,0 GB |
| oQ8e | 73 / 74 | 0,012 | 0,081 | 61,1 GB |

La mayor parte de la brecha restante procede del runtime oMLX, no de la cuantizacion. Las discrepancias en la opcion principal se dieron en preguntas donde la referencia en PyTorch tenia confianza inferior a 0,53. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 35 GB para los pesos en oQ4e, mas overhead de runtime; el repo ocupa 34,9 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor uso un M5 Ultra para la conversion.
- GPU NVIDIA: no se documenta soporte; la libreria es MLX, orientada a Apple Silicon. No cabe en GPUs consumer de 24 GB.
- Despliegue: servidor oMLX 0.8.6rc1 o superior, endpoint `/v1/systemone`, con "Trust Remote Code" activado (tokenizer Qwen4 como codigo personalizado).
- Latencia y throughput: no disponibles; el autor solo menciona que oMLX prellena en fragmentos de 2048 tokens y que prompts mas largos o peticiones divididas desplazan ligeramente las probabilidades (~0,01 de brecha media en una prueba de 64 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| clef-2-oQ4e (este) | ~56.000 M | No disponible | MLX safetensors 4 bits | Apache 2.0 | 34,7 GB backbone, decision estructurada |
| clef-2-oQ6e | ~56.000 M | No disponible | MLX safetensors 6 bits | Apache 2.0 | 48,0 GB, brecha maxima menor (0,056) |
| clef-2-oQ8e | ~56.000 M | No disponible | MLX safetensors 8 bits | Apache 2.0 | 61,1 GB |
| Cloudflare/clef-2 (BF16) | ~56.000 M | No disponible | safetensors BF16 | Apache 2.0 | 113,6 GB, referencia original |

No se dispone de informacion sobre otros modelos de decision comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto ni respuestas conversacionales; su uso esta limitado a esquemas de preguntas predefinidos.
- Solo se probaron peticiones de texto en esta version; la capacidad image-text-to-text no esta validada en esta conversion.
- La fidelidad se midio sobre un conjunto pequeno (24 peticiones, 74 preguntas) y no constituye un benchmark; puede no generalizar a otros dominios.
- Prompts de mas de 2048 tokens o peticiones divididas por trafico concurrente alteran ligeramente las probabilidades.
- Requiere oMLX 0.8.6rc1 o superior y activar "Trust Remote Code" por el tokenizer personalizado; no es compatible con vLLM, llama.cpp o TGI.
- No disponible informacion sobre sesgos, riesgo de alucinacion o cobertura idiomatica formal; al no generar texto, el riesgo de alucinacion se traslada a la calibracion de probabilidades.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del modelo base Cloudflare/clef-2 y del backbone Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsumiAI/clef-2-oQ4e
- Modelo base: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Cuantizacion oQ6e: https://huggingface.co/IsumiAI/clef-2-oQ6e
- Cuantizacion oQ8e: https://huggingface.co/IsumiAI/clef-2-oQ8e
