# madpanch/inkling-2-mini-photo-line-art

## Resumen

Inkling-2-Mini continuous-line photo drawing LoRA es un adaptador PEFT de rango 16 entrenado sobre el modelo multimodal thinkingmachines/Inkling-2-Mini para una tarea muy concreta: convertir una fotografía de un objeto en un dibujo de una sola linea continua de boligrafo. El adaptador no genera la imagen directamente, sino que escribe un "programa de pluma" (pen program) que, ejecutado en un sandbox restringido, produce el trazo. En un segundo turno, el modelo observa su propia ruta superpuesta sobre la foto junto al resultado entintado y decide si reescribir el programa o responder `KEEP_DRAWING`.

Lo desarrolla el usuario madpanch (equipo liderado por @Panchangam18) en el marco de la White Circle Halo Competition, pista `ft-inkling`, y se entrena con la herramienta Halo sobre TRL. El adaptador parte del checkpoint base sin SFT previo y aplica GRPO online de dos turnos con una recompensa compuesta: 0,7 x puntuacion geometrica determinista de alineacion de contornos mas 0,3 x juicio de un modelo `claude-sonnet-5-5`. Es un artefacto de investigacion para una competicion, no un producto, y su interes radica en el uso de RL online sobre un modelo multimodal con feedback visual en bucle.

El checkpoint publicado corresponde a la actualizacion 40 de 50 planificadas, porque la ventana de entrenamiento (78.000 s) se agoto antes de completar el schedule. Entrenado en un Modal B200 durante unas 21 horas, con unos 2.000 s por actualizacion, la mayor parte del tiempo dedicada al muestreo. El conjunto de datos son solo 10 fotografias del Met Open Access (CC0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Inkling-2-Mini; atencion con `relative_position_bias` |
| Parametros totales | no disponible (adaptador: 7.716.864 parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 6.144 tokens de finalizacion por turno; vLLM configurado con `--max-model-len 8192` |
| Tipos de cuantizacion | BF16 en entrenamiento; vLLM con `--quantization inkling2`; no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); exportable a formato de motor vLLM mediante Halo |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0, aplicado exclusivamente sobre la self-attention del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj` y `relative_position_bias`), sumando 7.716.864 parametros entrenables. El modelo base es multimodal (pipeline `image-text-to-text`) y la inferencia se realiza con `Inkling2LoopForConditionalGeneration`; el adaptador no modifica el codificador visual, solo la politica de generacion del programa de pluma.

El entrenamiento es GRPO online de dos turnos construido sobre `DistributedTrainerMixin` de Halo y `GRPOTrainer` de TRL. En cada actualizacion se muestrean 4 intentos (borrador mas inspeccion/revision) sobre una unica foto de entrenamiento con la politica actual, se normalizan z los 4 rewards terminales y se da un paso de optimizador con ratio de importancia a nivel de secuencia, epsilon = 0,005 y sin KL contra referencia. La recompensa combina 0,7 de puntuacion geometrica determinista de alineacion de contornos (con penalizacion por acumulacion de tinta en zonas claras y lisas) y 0,3 de un juez `claude-sonnet-5-5` que promedia parecido, detalle y oficio. Episodios invalidos o truncados puntuan 0; una revision rota recae en el borrador con penalizacion de 0,15. Hiperparametros: lr 3e-5 constante, AdamW en BF16, max grad norm 1,0, temperatura 1,0, semilla 12121980. Datos: 10 fotografias del Met con mascaras de primer plano DeepLabV3 en orden fijo.

## Capacidades

- Generacion de programas de dibujo de linea continua a partir de una fotografia de un objeto.
- Razonamiento visual en dos turnos: inspecciona su propia ruta superpuesta sobre la foto y el entintado renderizado antes de decidir.
- Capacidad de revision: reescribe el programa de pluma o emite `KEEP_DRAWING` (aunque en la practica rara vez o nunca elige esta ultima opcion).
- Procesamiento multimodal imagen-texto heredado del modelo base Inkling-2-Mini.
- Salida estructurada interpretable como codigo ejecutable en un sandbox de pluma restringido.
- No se documentan capacidades de tool calling, agentes genericos, audio ni thinking mode especificas del adaptador.

## Casos de uso

- Investigacion en RL multimodal con feedback visual: el adaptador sirve como referencia reproducible de GRPO online de dos turnos con recompensa compuesta (geometrica mas juez LLM) para estudiar estabilidad y senal de recompensa.
- Generacion de arte de linea para objetos de museo: dado un catalogo de fotografias de ceramica, figuras o jarrones sobre fondo liso, produce trazos de una sola linea utilizables como ilustracion editorial o material divulgativo.
- Prototipado de pipelines de dibujo programatico: el modelo emite un programa de pluma que puede integrarse en un motor de renderizado para generar variantes y estudiar el efecto de la geometria frente a la estetica.
- Evaluacion de metricas de alineacion de contornos: util para validar metricas deterministas de centerline frente a jueces LLM en tareas de dibujo.
- Docencia y demos de RL aplicado a vision: ejemplo completo y abierto (codigo, datos y pesos) para explicar GRPO con recompensas no diferenciables.
- Estudio de calibracion de la decision de "mantener o revisar": permite analizar por que el modelo casi nunca elige `KEEP_DRAWING` y como corregirlo con cambios en la recompensa.
- Base para fine-tuning posterior en dominios de dibujo mas amplios (personas, escenas), partiendo de este adaptador como inicializacion.

## Benchmarks y rendimiento

Evaluacion keyless con 4 fotos reservadas del Met x 3 semillas, receta identica y mismo tope de tokens; puntuacion solo con la metrica geometrica determinista, sin juez API. Episodios invalidos o truncados cuentan como 0.

| Semilla | Base Mini | Adaptador (step 40) |
|---|---:|---:|
| 12121980 | 0,4198 | 0,2923 |
| 12122080 | 0,3752 | 0,3317 |
| 12122180 | 0,3206 | 0,3998 |
| **Media** | **0,3719** | **0,3413** |

Victorias/derrotas/empates por pares: 2/10/0 de 12. Dibujos finales validos: base 11/12, adaptador 11/12. El autor advierte que 12 episodios pareados son insuficientes para establecer una mejora o regresion general. Un piloto previo de GRPO offline (checkpoint distinto, no publicado) obtuvo 0,2955 frente a 0,3794 del base en las mismas fotos y semillas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador anade 7,7 M de parametros, por lo que el requisito dominante es el del modelo base Inkling-2-Mini en BF16.
- GPU de entrenamiento: un Modal B200, unas 21 h para 40 actualizaciones (unos 2.000 s por update, mayoritariamente muestreo).
- GPU recomendadas para inferencia: A100/H100 o B200 segun el peso del modelo base; no se documenta el minimo.
- Cabe en GPU consumer: no disponible (depende del modelo base, no cuantizado a GGUF en la informacion disponible).
- Despliegue: Transformers + PEFT (`Inkling2LoopForConditionalGeneration` + `PeftModel`), o vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`, `--quantization inkling2`, `--moe-backend triton`, `--enable-lora --max-lora-rank 32 --lora-target-modules qkvr wo_ud` y `--max-model-len 8192`. Requiere exportar el adaptador antes con `export_engine_adapter.py`.
- Latencia y throughput: no disponibles. El autor advierte que no deben compararse brazos entre motores de inferencia, porque Transformers y vLLM muestrean de forma distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Inkling-2-Mini photo line-art) | 7,7 M entrenables sobre base | 6.144 tokens/turno | LoRA + GRPO online, dibujo de linea | Apache 2.0 | Hugging Face (repo 0,0 GB) |
| Inkling-2-Mini (base) | no disponible | no disponible | Multimodal base sin especializar | no disponible | Hugging Face |
| Piloto GRPO offline (no publicado) | no disponible | no disponible | GRPO offline sobre el mismo base | no disponible | No disponible |

No se dispone de datos de otros adaptadores comparables de dibujo de linea en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 10 fotos y evaluado en 4, todas de objetos de museo (ceramicas, figuras, jarrones) sobre fondos lisos; no cabe esperar transferencia a personas, escenas o fotos con ruido visual.
- El schedule quedo incompleto: unas 40 de 50 actualizaciones planificadas.
- El modelo rara vez o nunca elige `KEEP_DRAWING`, incluso cuando mantener el borrador puntuaria mejor.
- La metrica keyless mide acuerdo de linea central con bordes fotograficos, no control de presion ni estetica global; la recompensa de entrenamiento depende en parte de un juez LLM propietario.
- Es un artefacto de investigacion para una competicion, no un producto; no hay garantias de robustez en produccion.
- Los programas de pluma generados deben tratarse como codigo no confiable y ejecutarse solo en el sandbox restringido (`photo_ink/continuous_line_art_rl`).
- No se documentan sesgos, idiomas ni riesgos de alucinacion especificos mas alla de los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos (Met Open Access CC0) antes de redistribuir.
- No comparar resultados entre motores de inferencia (Transformers frente a vLLM) por diferencias de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madpanch/inkling-2-mini-photo-line-art
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/madpanch/photo-line-art-met
- Writeup del proyecto: https://huggingface.co/spaces/madpanch/photo-line-art
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo de evaluacion (rama submission): https://github.com/Panchangam18/halo/tree/submission
