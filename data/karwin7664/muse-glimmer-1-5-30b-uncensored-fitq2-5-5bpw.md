# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw es un checkpoint cuantizado del modelo multimodal `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicado por el usuario `karwin7664`. Se trata de una cuantizacion FITQ 2.0 (version `v2.0.1`) con formato trellis y una tasa efectiva de 5,50 bits por peso (bpw), descrita por el autor como el nivel "near-lossless flagship" dirigido a GPU con 24 GB de VRAM. El modelo base es un ajuste fino "uncensored" de Muse-Glimmer-1.5-30B, orientado a conversacion multimodal imagen-texto.

La relevancia practica del checkpoint es que comprime los pesos para que un modelo de la familia de 30B quepa aproximadamente en una GPU de 24 GB: el autor indica 18,32 GiB de pesos de texto mas 1,35 GiB del codificador de vision (19,67 GiB en total), con una cache KV de 32k tokens que ocupa 0,482 GiB en FP16 o 0,241 GiB en INT8. La cuantizacion se realizo con la herramienta `Morrowmake/fitq` y se evaluo directamente contra el modelo original en BF16.

Conviene advertir de una discrepancia en la informacion disponible: los metadatos del Hub declaran 6.556.744.592 parametros en pesos completos, mientras que el nombre del modelo y la model card hablan de 30B. Esta ficha recoge ambos datos sin resolver la contradiccion, dado que no hay informacion adicional que la aclare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (family `muse_glimmer`; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B segun el nombre y la model card; 6.556.744.592 segun los metadatos del Hub (dato contradictorio, no disponible de forma fiable) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona cache KV para 32k tokens, lo que sugiere soporte de al menos 32.768 tokens) |
| Tipos de cuantizacion | FITQ 2.0 (trellis, redondeo `H_out` de dos lados), 5,50 bpw efectivos; codificador de vision en `fq6` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (LICENSE preservado del modelo base) |
| Formato de pesos | safetensors (7 shards), formato FITQ 2.0; libreria `trellis` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, MoE o hibrido, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO. La unica informacion estructural proviene del pipeline declarado (`image-text-to-text`), que implica un componente de vision acoplado a un modelo de lenguaje, con el codificador de vision cuantizado por separado en `fq6` (1,35 GiB).

En cuanto a la cuantizacion, el checkpoint emplea FITQ 2.0 (`v2.0.1`), un esquema de cuantizacion trellis de 15 codigos con redondeo `H_out` de dos lados, producido con `Morrowmake/fitq` (codigo bajo Apache-2.0 y especificacion de formato bajo CC BY 4.0). El autor indica que el modelo fue evaluado con `fitq eval` frente al original en BF16 y lo describe como "near-lossless", si bien no se publican cifras de degradacion.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto).
- Conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagenes junto con texto, segun el tag `image-text-to-text`.
- Ejecucion de inferencia mediante el ecosistema CUDAXceed con soporte nativo de FITQ 2.0, que el autor situa como objetivo para la version `v1.1`.
- Ajuste fino "uncensored": el autor indica que el modelo base reduce las restricciones de rechazo habituales del modelo original.
- Tool calling, function calling, agentes, razonamiento multi-paso y modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (la model card esta redactada en cuatro idiomas, pero no especifica los idiomas que soporta el modelo).

## Casos de uso

- Analisis de documentos escaneados con escritura natural: el modelo recibe imagenes y texto y puede extraer contenido, resumirlo o responder preguntas sobre el. Es adecuado porque el pipeline es `image-text-to-text` y el checkpoint cabe en GPU de 24 GB.
- Asistentes conversacionales sobre imagenes en entornos de escritorio: permitiria mantener un dialogo multi-turno en el que el usuario adjunta capturas o fotografias. El formato `conversational` del repositorio lo soporta.
- Moderacion de contenido con margen de interpretacion amplio: al ser un ajuste fino sin censura, puede evaluarse en tareas donde los modelos alineados de forma estricta rechazan el analisis, como clasificacion de contenido sensible. Requiere controles propios porque el modelo no aplica rechazos.
- Generacion de descripciones y etiquetas para catalogos de productos: el modelo procesa la foto del producto y genera texto descriptivo, util para pipelines de enriquecimiento de inventario en servidores con una sola GPU de 24 GB.
- Prototipado de investigacion sobre cuantizacion: el checkpoint FITQ 2.0 con 5,50 bpw permite reproducir y medir la degradacion frente al BF16 con `fitq eval`, y sirve como caso de estudio del formato trellis de 15 codigos.
- Inferencia en equipos con GPU de consumo de gran VRAM: el autor orienta explicitamente el checkpoint a 24 GB de VRAM, lo que encaja con RTX 3090, RTX 4090 o L40S para despliegues locales sin cluster.
- Evaluacion de pipelines de agents multimodal: no hay informacion sobre soporte de tool calling, por lo que este caso queda fuera del alcance confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo se evaluo con `fitq eval` frente al original en BF16, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de degradacion por cuantizacion.

## Requisitos de hardware

- VRAM para inferencia: el autor cifra 18,32 GiB para los pesos de texto del checkpoint y 1,35 GiB para el codificador de vision (`fq6`), un total de 19,67 GiB. La cache KV de 32k tokens suma 0,482 GiB en FP16 o 0,241 GiB en INT8, lo que situa el total en torno a 20,1–20,2 GiB en FP16.
- GPU objetivo declarada: 24 GB de VRAM. Encajan RTX 3090, RTX 4090 y L40S. No se indican requisitos para A100, H100 ni otras GPU de datacenter.
- GPU de consumo: cabe en GPU de consumo con 24 GB o mas; no cabe en tarjetas de 16 GB con este checkpoint de 5,50 bpw.
- Opciones de despliegue: inferencia nativa mediante CUDAXceed (y sus forks por arquitectura) con soporte FITQ 2.0 previsto para `v1.1`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para el formato FITQ 2.0.
- Latencia y throughput: no disponibles.
- Ecosistema CUDAXceed: el autor lista forks para Volta (`sm_70`), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`), con el hub CUDAXceed como destino principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw | 30B (nombre) / 6,56B (metadatos) | no disponible | FITQ 2.0, 5,50 bpw | Apache-2.0 | Cuantizado con `fitq`; inferencia via CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | safetensors BF16 | Apache-2.0 | Modelo base sin cuantizar; referencia para `fitq eval` |
| Otros cuantizados del mismo modelo base | no disponible | no disponible | no disponible | Apache-2.0 | No se han encontrado alternativas documentadas en la informacion disponible |

No se dispone de datos de otros modelos comparables (parametros activos, rendimiento o disponibilidad) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un ajuste fino "uncensored" sobre el modelo base, la tendencia a inventar contenido no esta cuantificada.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del ajuste fino. El caracter "uncensored" implica que el modelo puede reducir los rechazos ante peticiones sensibles, lo que exige filtros y politicas propias en produccion.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad fuera del idioma predominante del entrenamiento original.
- Longitud de contexto: no se publica de forma explicita; la unica evidencia es la mencion a una cache KV de 32k, que sugiere un maximo de 32.768 tokens o inferior.
- Contradiccion en el numero de parametros: el nombre indica 30B y los metadatos del Hub 6.556.744.592. Conviene verificar el tamaño real antes de planificar despliegues.
- Dependencia de un motor concreto: el formato FITQ 2.0 solo es compatible con el ecosistema CUDAXceed, con soporte FITQ 2.0 previsto para la version `v1.1`; no hay constancia de que vLLM, llama.cpp, Ollama o TGI puedan cargar estos pesos.
- Restricciones de licencia: el checkpoint conserva la licencia Apache-2.0 del modelo base, pero la especificacion del formato FITQ esta bajo CC BY 4.0 y la herramienta `fitq` bajo Apache-2.0; si se redistribuye el formato conviene revisar las condiciones de atribucion.
- Soporte comunitario limitado: el repositorio registra 684 descargas y 0 likes, lo que indica una validacion externa escasa.
- Recursos de mantenimiento: no hay datos de latencia, throughput ni de consumo en produccion; la evaluacion "near-lossless" declarada por el autor no esta acompañada de cifras verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos (MoE + denso): https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
- Perfil del autor en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
