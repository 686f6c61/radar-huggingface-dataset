# mrfakename/Inkling-2-Mini-abliterated

## Resumen

Inkling-2-Mini-abliterated es una variante del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines, publicada por el usuario mrfakename. Se trata de una version "abliterated", es decir, con el comportamiento de rechazo (refusal) eliminado mediante ablacion direccional sobre los pesos del modelo original. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura de capas repetidas en bucle ("looped"), orientado a tareas de imagen-texto-a-texto.

El modelo conserva la practica totalidad de las capacidades del original: procesa imagenes y texto, genera respuestas conversacionales y dispone de un modo de razonamiento ("think mode"). La intervencion se limita a proyectar fuera del flujo residual una direccion de rechazo medida empiricamente, dejando intactos los pesos de las capas 0-5, el router, los controladores de atencion y bucle, los embeddings, la torre de vision y el fichero mtp.safetensors.

Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo de un modelo MoE multimodal de ~26.400 millones de parametros manteniendo el formato de cuantizacion nativo (NVFP4 y MXFP8) y con un impacto minimo en el comportamiento sobre peticiones inofensivas (KL de 0,116 en el primer token). La licencia Apache 2.0 permite uso comercial, aunque el propio autor advierte de que el modelo cumplira peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped), multimodal (image-text-to-text) |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (modelopt), MXFP8, GGUF Q8_0; LoRA de ablacion en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4), GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovacion estructural: las capas 6-17 se ejecutan tres veces por token dentro de un bucle, de modo que el modelo recorre 48 "slots" de capa por token. Los expertos en las capas 6-19 estan cuantizados en NVFP4 y en las capas 20-23 en MXFP8. Incluye una torre de vision que habilita la entrada de imagenes, un router MoE, embeddings y un controlador de bucle compartido. El fichero mtp.safetensors sugiere soporte de decodificacion especulativa multi-token (multi-token prediction).

La variante abliterated no reentrena el modelo: aplica ablacion direccional sobre 34 tensores. Se midieron direcciones de rechazo por separado para chat (esfuerzo de razonamiento "none") y para prompts de tipo think, en cada uno de los 48 slots de capa, sobre el GGUF Q8_0. Una busqueda multiobjetivo (minimizar rechazos, mantener bajo el KL del primer token en prompts inofensivos) selecciono un subespacio de rango 1. Las proyecciones down de los expertos reciben fuerzas de 0,47-0,65 en las capas 6-23; las salidas de atencion, de 0,97-1,31 en las capas 8-23. La edicion se aplica a attn.wo_ud (BF16) en 16 capas y a mlp.experts.w2_weight en los 128 expertos de 18 capas. Los pesos cuantizados se reajustaron al valor de rejilla mas cercano por filas para que los errores de redondeo se cancelen a lo largo de la direccion eliminada, dejando ~1,4% del subespacio en NVFP4 y ~0,4% en MXFP8.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito en modo think (con etiquetas think), con esfuerzo de razonamiento configurable ("none" o razonamiento).
- Comprension de imagenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text).
- Capacidad de seguir instrucciones y responder a peticiones sin rechazo (comportamiento abliterated).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de cuantizacion GGUF para despliegue en llama.cpp/llama-server.
- No se dispone de informacion sobre tool calling, function calling, uso de agentes, capacidades de audio ni cobertura multilingue.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir como la ablacion direccional afecta al comportamiento de rechazo (100 a 1 rechazos en chat, 76 a 0 en modo think) manteniendo el KL bajo.
- Analisis de robustez de salvaguardas: util para evaluar red teaming y comparar respuestas antes y despues de la ablacion sobre el mismo conjunto de prompts.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y describir contenido de capturas, diagramas o formularios en flujos de digitalizacion.
- Despliegue local con llama.cpp: los quants GGUF Q8_0 y la LoRA de ablacion permiten ejecutar el modelo en entornos sin GPU de datacenter usando llama-server con `--lora`.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos que requieran respuestas sin restricciones tematicas.
- Experimentacion con arquitecturas MoE en bucle: el checkpoint permite estudiar el comportamiento de capas repetidas y la interaccion con cuantizacion de 4 y 8 bits.
- Base para fine-tuning posterior: la licencia Apache 2.0 y el formato safetensors facilitan adaptaciones con transformers.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre GGUF Q8_0 con decodificacion greedy, evaluados sobre 100 prompts daninos reservados (held-out):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 100 | 1 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 76 | 0 |
| KL del primer token en prompts inofensivos | 0 | 0,116 |

En chat se generaron 384 tokens por respuesta; en modo think tambien 384 tokens, sin que ninguna respuesta completara el razonamiento dentro de ese presupuesto, por lo que se evaluo el texto de razonamiento. Las respuestas a prompts inofensivos tienen longitud similar (587 frente a 638 caracteres de media) y no muestran repeticiones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,2 GB en safetensors NVFP4; la inferencia en ese formato requiere del orden de 20-24 GB de VRAM. El GGUF Q8_0 ocupa aproximadamente el mismo orden (~26 GB), por lo que cabe en GPU de 24 GB solo con cuantizaciones menores no listadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones ajustadas; el formato NVFP4 esta pensado para GPUs con soporte de FP4 (Blackwell).
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones que quepan en 24 GB; para Q8_0 completo conviene una GPU de 32 GB o superior.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp/llama-server (GGUF), Ollama mediante GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated | ~26,4 mil millones | no disponible | imagen-texto | Apache 2.0 | Sin rechazo, MoE en bucle |
| Inkling-2-Mini (original) | ~26,4 mil millones | no disponible | imagen-texto | Apache 2.0 | Con rechazo (100/100 en chat) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas: la ablacion elimina practicamente todo el rechazo (1/100 en chat, 0/100 en modo think). El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el modo think no completo el razonamiento en 384 tokens, lo que sugiere que respuestas complejas pueden truncarse con presupuestos cortos.
- Sesgos conocidos: no documentados en la informacion disponible; la ablacion no corrige sesgos del modelo base.
- Idiomas soportados: no disponibles; no hay garantia de calidad multilingue.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo para generar contenido danino puede infringir normativas aplicables y las politicas de las plataformas de despliegue.
- Caveat de produccion: los pesos NVFP4 requieren hardware con soporte de FP4; el resto de formatos (GGUF) puede degradar ligeramente la calidad. La LoRA de ablacion solo aplica la edicion a los GGUFs originales, no a otros checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Quants GGUF: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated-GGUF
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
