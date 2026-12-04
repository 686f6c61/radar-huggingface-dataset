# Dostoevski/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP

## Resumen

Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP es un ajuste fino (fine-tune) del modelo Qwen3.5-9B de Alibaba, publicado por el autor independiente Dostoevski (conocido en Hugging Face como DavidAU) junto a Nightmedia. El modelo parte de la arquitectura Qwen3.5 de 9.653 millones de parametros y se ha sometido a un proceso de "abliteracion" o "heretizacion" orientado a eliminar los mecanismos de rechazo y censura del modelo original, manteniendo al mismo tiempo el rendimiento en tareas generales.

La edicion "DARK ROAST" aplica un des-censurado mas agresivo que la variante estandar del mismo autor, con el objetivo declarado de maximizar la obediencia a las instrucciones del usuario sin rechazos. Segun la model card, el modelo supera en siete benchmarks criticos (ARC-C, ARC-E, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande) tanto al Qwen3.5-9B-Instruct base como al Qwen3.5-27B-Instruct, e incluso iguala en algunos casos al Qwen3.6-27B-Instruct, manteniendo esa ventaja en cuantizaciones de 4 y 8 bits.

El modelo es relevante por su combinacion de tamano reducido (9B), contexto multimodal (pipeline image-text-to-text) y un modo de razonamiento ("thinking") compactado y reforzado. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta disponible en formato bfloat16 asi como en GGUF regulares y GGUF MTP (Multi-Token Prediction) con cuantizacion NEO Imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos completos), GGUF regulares y GGUF MTP con NEO Imatrix (4 y 8 bits, mxfp4/mxfp8 en benchmarks) |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 19,3 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 de 9B parametros, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esta base, el autor aplico un proceso de ajuste fino multi-etapa y multi-modelo, combinando varias de sus propias variantes afinadas del Qwen3.5-9B mediante merges por etapas realizadas en hardware local. El objetivo declarado fue elevar la inteligencia general y el seguimiento de instrucciones, ya que segun el autor mejorar estos dos ejes eleva el rendimiento global del modelo.

El proceso incluye una fase de "heretizacion" (abliteracion) que elimina los comportamientos de rechazo, seguida de un entrenamiento posterior sobre el modelo ya modificado. Segun la model card, el bloque de razonamiento ("thinking") ha sido compactado y, en muchos casos, reforzado. El modelo se distribuye en bfloat16 como fuente completa, y el autor proporciona cuantizaciones GGUF con NEO Imatrix tanto regulares como MTP (Multi-Token Prediction, orientadas a velocidad). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) compactado y reforzado respecto al original.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Generacion de codigo (etiqueta coder en la model card).
- Escritura creativa, ficcion y roleplaying.
- Seguimiento de instrucciones reforzado mediante ajuste multi-etapa.
- Funcionamiento sin rechazos ("uncensored", "heretic", "abliterated"): el modelo responde a las peticiones del usuario sin aplicar filtros de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking lo habilita parcialmente.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Escritura creativa y ficcion: el modelo esta afinado especificamente para generacion literaria y narrativa sin restricciones tematicas, lo que lo hace adecuado para autores que necesitan explorar tramas o dialogos adultos sin filtros de contenido.
- Roleplaying y simulacion de personajes: su des-censurado y su capacidad conversacional multi-turno permiten mantener personajes coherentes en sesiones largas, algo habitual en plataformas de rol interactivo.
- Generacion de codigo asistida: la etiqueta coder y el modo thinking permiten usarlo como asistente de programacion en entornos donde se requiere explicacion de razonamiento paso a paso.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados combinados con texto.
- Investigacion sobre alineacion y seguridad: util como modelo de referencia para estudiar el efecto de la abliteracion en el comportamiento y el rendimiento, comparandolo con el Qwen3.5-9B-Instruct original.
- Despliegue local en hardware de consumo: con 9,65 B de parametros y cuantizaciones GGUF de 4 bits, cabe en GPUs de consumo para prototipado, generacion de texto offline y asistentes personales sin conexion.
- Generacion de contenido en ingles y chino: adecuado para tareas bilingues en esos dos idiomas, aunque no cubre otros.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo instruct, segun el autor):

| Modelo | ARC-C | ARC-E | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| Defiant Fable DARK ROAST bf16 | 0,649 | 0,832 | 0,895 | 0,713 | 0,482 | 0,783 | 0,699 |
| Defiant Fable DARK ROAST mxfp8 | 0,647 | 0,836 | 0,895 | 0,706 | 0,460 | 0,784 | 0,695 |
| Defiant Fable DARK ROAST mxfp4 | 0,640 | 0,824 | 0,886 | 0,703 | 0,468 | 0,780 | 0,691 |
| Qwen3.5-9B-Instruct (base) mxfp8 | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| Qwen3.6-27B-Instruct mxfp8 | 0,647 | 0,803 | 0,910 | 0,773 | 0,450 | 0,806 | 0,742 |
| Qwen3.6-35B-A3B-Instruct mxfp8 | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |
| Qwen3.5-27B-Instruct mxfp8 | 0,557 | 0,711 | 0,868 | 0,533 | 0,452 | 0,706 | 0,695 |

Segun el autor, el modelo supera al Qwen3.5-9B-Instruct base en los siete benchmarks y supera al Qwen3.5-27B-Instruct en todos ellos, ademas de superar al Qwen3.6-35B-A3B-Instruct en la mayoria. Frente al Qwen3.6-27B-Instruct queda por debajo en HellaSwag, PIQA y WinoGrande, pero lo iguala o supera en ARC-C, ARC-E y OpenBookQA. Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y KV cache; requiere GPUs de 24 GB o mas (RTX 3090/4090, A10G, L4 en configuraciones ajustadas).
- VRAM estimada en GGUF de 8 bits: en torno a 10-12 GB, apta para RTX 4070 Ti, RTX 4080, RTX 3090.
- VRAM estimada en GGUF de 4 bits: en torno a 6-7 GB, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y GPUs de 8 GB con margen limitado.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S para bf16; RTX 4090 o A10G para cuantizaciones de 8 bits.
- Despliegue: transformers (libreria declarada), llama.cpp y Ollama para GGUF, vLLM o TGI para safetensors en bf16. Las variantes MTP estan pensadas para decodificacion acelerada en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defiant Fable DARK ROAST (este) | 9,65 B | no disponible | ARC-C 0,649; HellaSwag 0,713; PIQA 0,783 | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen3.5-9B-Instruct (base) | 9 B aprox. | no disponible | ARC-C 0,571; HellaSwag 0,683; PIQA 0,770 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.5-27B-Instruct | 27 B aprox. | no disponible | ARC-C 0,557; HellaSwag 0,533; PIQA 0,706 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.6-27B-Instruct | 27 B aprox. | no disponible | ARC-C 0,647; HellaSwag 0,773; PIQA 0,806 | Apache 2.0 | Hugging Face (oficial) |

La comparativa se limita a los modelos Qwen de referencia que el propio autor incluye en su model card; no se dispone de datos de benchmarks frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo des-censurado de forma deliberada: no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, comun en modelos de 9B y acentuado por el ajuste fino agresivo; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no documentada en la informacion disponible; no se puede asumir la ventana del Qwen3.5 original sin verificacion.
- Benchmarks autoinformados por el autor, sin verificacion independiente ni detalle del harness de evaluacion.
- Trained post-heretizacion: el proceso de abliteracion puede degradar capacidades de razonamiento o seguridad en tareas sensibles; el autor reconoce que superar benchmarks no garantiza superar al 27B en todas las tareas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado sin filtros.
- Modelo con muy poca traccion (25 descargas, 0 likes en el momento de la consulta), lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dostoevski/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Variante estandar (des-censurado menos agresivo): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Qwen3.6-27B Fable Fusion: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Qwen3.8-27B Turbo Fable Cold Fusion: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Qwen3.8-27B Twin Turbo: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF
- Qwen3.8-27B Cold Fusion GAIN: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Qwen3.6-40B Claude Opus Deckard: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Qwen3.5-9B Defiant Fable (GGUF): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
