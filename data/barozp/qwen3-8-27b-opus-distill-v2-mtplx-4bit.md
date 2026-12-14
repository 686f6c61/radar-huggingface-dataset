# barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit

## Resumen

Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit es un empaquetado de cuantizacion en 4 bits del fine-tune de razonamiento barozp/Qwen3.8-27B-Opus-Distill-v2, publicado por el usuario barozp. El objetivo del paquete es habilitar decodificacion especulativa en Apple Silicon mediante la herramienta MTPLX, manteniendo la cabeza MTP (multi-token prediction) del modelo base en BF16 mientras el tronco del modelo se cuantiza a 4 bits. Se distribuye en formato MLX y esta pensado, por tanto, para el ecosistema de inferencia de Apple.

El modelo subyacente es un fine-tune de Qwen/Qwen3.8-27B orientado a razonamiento estilo Opus, con capacidades de vision (pipeline image-text-to-text). El repositorio ocupa 16,9 GB e incluye tres componentes separados: el tronco cuantizado, la cabeza MTP en BF16 (0,85 GB) y la torre de vision en BF16 (0,92 GB, 333 tensores). La licencia declarada es Apache 2.0.

Su relevancia es practica: demuestra un flujo de decodificacion especulativa sobre hardware de consumo Apple, con una aceleracion medida de 2,39x (41,6 tok/s frente a 17,4 tok/s sin drafting) en un M5 Pro de 24 GB de memoria unificada. No obstante, el propio autor advierte de que la calidad frente al modelo BF16 de origen no se ha medido, por lo que las cifras de velocidad no vienen acompanadas de una validacion de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction) para decodificacion especulativa; incluye torre de vision |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 en el tronco; BF16 en cabeza MTP y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tronco 4-bit, mtp.safetensors BF16, model-vision.safetensors BF16) |

## Arquitectura y entrenamiento

El paquete no introduce cambios arquitectonicos respecto al modelo de origen: se trata de un transformer de la familia Qwen3.8 con una cabeza MTP propia que MTPLX utiliza para proponer tokens candidatos que el tronco verifica en el mismo proceso MLX. La cuantizacion se aplica solo a las capas lineales del modelo de lenguaje (4 bits affine, group 64), mientras que la cabeza MTP se conserva en BF16 con la politica `mtp_policy=keep_bf16` y la torre de vision se mantiene integra en BF16 como fichero separado. La conversion se hizo desde los safetensors BF16, no desde un GGUF.

Sobre el entrenamiento del fine-tune subyacente no se aportan datos en la informacion disponible: no se especifican volumen de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico documentado es la evaluacion comparativa entre el modelo base y la version destilada v2, que muestra mejoras en gpqa_diamond (+0,237 en loglikelihood con thinking desactivado) y arc_challenge (+0,034), con variaciones minimas en mmlu y hellaswag. La innovacion tecnica destacable del repositorio es precisamente el empaquetado MTPLX: tronco cuantizado y cabeza de drafting en el mismo artefacto, con un contrato MTP que fija `base_hidden_variant=post_norm`, `hidden_variant=post_norm` y `concat_order=embedding_hidden`.

## Capacidades

- Generacion de texto y razonamiento: el fine-tune esta orientado explicitamente a razonamiento estilo Opus, con etiquetas think para el modo de pensamiento.
- Vision: entrada image-text-to-text, con torre de vision incluida en BF16 (0,92 GB, 333 tensores). El autor senala que la entrada de imagen a traves de MTPLX no se probo.
- Codigo: el conjunto de pruebas de velocidad de MTPLX emplea un prompt de la suite `long-code-uncapped`, lo que indica uso previsto en generacion de codigo.
- Decodificacion especulativa: la cabeza MTP permite drafting y verificacion en un unico proceso MLX, con profundidades configurables de 1 a 3 o mas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el modo thinking y el fine-tune de razonamiento son indicios, pero no hay confirmacion.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el paquete esta optimizado para generacion de codigo con decodificacion especulativa en Apple Silicon; un M5 Pro de 24 GB alcanza 41,6 tok/s con profundidad 3, lo que hace viable un asistente de autocompletado o chat de codigo sin conexion.
- Razonamiento con modo thinking en estaciones de trabajo Apple: el fine-tune mejora de forma marcada en gpqa_diamond respecto al base (0,4697 frente a 0,2323 en loglikelihood con thinking off), por lo que resulta adecuado para tareas de razonamiento cientifico o analisis tecnico en local.
- Prototipado de pipelines de decodificacion especulativa: util para desarrolladores que quieran evaluar MTPLX con un modelo de 27B cuantizado, midiendo aceptacion por posicion de draft y ajustando la profundidad.
- Procesamiento de documentos con imagen en Mac: la torre de vision en BF16 permite entrada image-text-to-text, aunque la ruta de imagen a traves de MTPLX no esta validada y conviene usar la variante MLX-4bit con mlx-vlm para ese caso.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece variantes GGUF, FP8, MLX 4-bit, MLX 8-bit y MTPLX 3-bit del mismo modelo, lo que facilita estudios de compromiso velocidad-calidad en un mismo hardware.
- Desarrollo offline con requisitos de privacidad: al ejecutarse integramente en memoria unificada de un equipo local, encaja en escenarios donde los datos no pueden salir de la maquina, como analisis de codigo propietario o documentacion interna.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo de origen en BF16, no a este repositorio cuantizado. Harness `lm-evaluation-harness`, 0-shot, loglikelihood, plantilla de chat desactivada, `--limit 500` por tarea.

| Tarea | Metrica | Base | v2 | Delta |
|---|---|---:|---:|---:|
| wikitext | perplejidad de palabra (menor es mejor) | 8,4335 | 8,3788 | -0,055 |
| mmlu | acc | 0,8494 | 0,8476 | -0,002 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 |

Rendimiento de decodificacion especulativa en Apple M5 Pro (18 nucleos CPU, 20 nucleos GPU, 24 GB de memoria unificada), macOS 27.0, MTPLX 2.9.1, un prompt de `long-code-uncapped`, hasta 512 tokens nuevos, temperatura 1,0, top-p 0,95, top-k 20, thinking off, semilla 0:

| Profundidad | Generacion (tok/s) | Respecto a profundidad 0 | Aceptacion por posicion de draft |
|---|---:|---|---|
| 0 (sin drafting) | 17,4 | 1,00x | - |
| 1 | 29,0 | 1,67x | 95,2% |
| 2 | 38,1 | 2,18x | 89,4% / 76,7% |
| 3 | 41,6 | 2,39x | 85,4% / 67,2% / 55,4% |

MTPLX recomienda profundidad 3 (`mtp_depth_wins`, `quality_rejected=[]`). La verificacion de calidad es sintactica y sobre un unico prompt; el autor advierte de que no mide fidelidad al modelo de origen.

## Requisitos de hardware

- Memoria: el repositorio ocupa 16,9 GB, por lo que encaja en equipos Apple con 24 GB de memoria unificada o mas; con 16 GB el margen es insuficiente en la practica.
- Hardware validado: Apple M5 Pro de 24 GB (18 nucleos CPU, 20 nucleos GPU). No hay datos de otros chips Apple en la informacion disponible.
- GPU NVIDIA: no aplicable a este paquete; para CUDA conviene usar las variantes GGUF, FP8 o los safetensors BF16 del modelo de origen.
- Despliegue: MTPLX (version 2.9.1 en las pruebas) sobre MLX. Para vision sin decodificacion especulativa, mlx-vlm con la variante MLX-4bit; para llama.cpp, la variante GGUF; para sglang/transformers, la variante FP8.
- Rendimiento medido: 41,6 tok/s con profundidad 3 y 17,4 tok/s sin drafting, en un unico prompt con muestreo a temperatura 1,0. No hay datos de latencia de primer token ni de throughput con lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (MTPLX 4-bit) | no disponible | no disponible | 4-bit affine + MTP y vision en BF16 | Si, cabeza MTP integrada | Apache 2.0 | Hugging Face, 60 descargas |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit | no disponible | no disponible | 4-bit MLX con vision | No | Apache 2.0 | Hugging Face |
| caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit | no disponible | no disponible | 4-bit uniforme | No | no disponible | Hugging Face |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit | no disponible | no disponible | 3-bit + MTP en BF16 | Si | Apache 2.0 | Hugging Face |

El autor indica que no encontro otra build MTPLX de este fine-tune en el Hub a 14 de diciembre de 2026, y que ni su propia MLX 4-bit ni la de caslca se compararon en velocidad o calidad con este repositorio.

## Limitaciones y advertencias

- Calidad no medida: no se ha calculado divergencia KL ni perplejidad frente al modelo BF16 de origen; las cifras de benchmarks corresponden al modelo fuente, no a este paquete.
- Verificacion de calidad superficial: `forge verify` solo comprueba aspectos sintacticos sobre un unico prompt de codigo, y en el caso de delimitadores balanceados el resultado fue inconcluso en todas las profundidades por alcanzar el limite de 512 tokens.
- Muestra de velocidad reducida: las cifras de tok/s provienen de un solo prompt con muestreo a temperatura 1,0; otros prompts y la generacion con thinking activado daran resultados distintos.
- Vision no validada en MTPLX: la torre de vision esta incluida, pero la entrada de imagen a traves de MTPLX no se probo.
- Idiomas no documentados: no hay lista de idiomas soportados en la informacion disponible.
- Contexto no documentado: se desconoce la longitud de contexto efectiva del modelo y como la afecta la cuantizacion.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en este repositorio; al ser un fine-tune de razonamiento, se mantienen los riesgos habituales del modelo base, no cuantificados aqui.
- Dependencia de ecosistema: el formato MLX y MTPLX limitan su uso a Apple Silicon; no es portable a CUDA sin reconvertir.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y del fine-tune intermedio antes de desplegar en produccion.
- Madurez: 60 descargas y 2 likes en el momento de la consulta, con un unico autor y sin revision independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Modelo de origen BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- Variante FP8: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- Variante MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- Variante MTPLX 3-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- Cuantizacion de terceros MLX uniform 4-bit: https://huggingface.co/caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
