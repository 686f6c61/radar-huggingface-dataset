# madpanch/inkling-2-mini-photo-line-art

## Resumen

`madpanch/inkling-2-mini-photo-line-art` es un adaptador LoRA de rango 16 entrenado sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). Lo desarrolla el usuario madpanch (equipo liderado por @Panchangam18) para la White Circle Halo Competition, en la pista `ft-inkling`. Su proposito es convertir una fotografia de un objeto en un dibujo a linea continua de boligrafo: el modelo genera un "programa de pluma" y, en un segundo turno, inspecciona su propia ruta superpuesta sobre la foto junto al render de tinta para decidir si reescribe el programa o responde `KEEP_DRAWING`.

El adaptador se entreno con GRPO en linea (dos turnos, 4 intentos por actualizacion) usando el framework Halo y TRL, sin SFT previo. La recompensa combina una metrica determinista de alineacion de contornos (peso 0,7) con una puntuacion de un juez `claude-sonnet-5-5` (peso 0,3). El checkpoint publicado corresponde a la actualizacion 30 de un plan de 50, seleccionado tras evaluar los checkpoints 10, 20, 30 y 40 sobre cuatro fotos reservadas del Metropolitan Museum (CC0).

Es relevante como ejemplo temprano de entrenamiento por refuerzo en linea aplicado a generacion de arte vectorial/pluma con un modelo multimodal, y porque publica codigo de evaluacion y un checkpoint alternativo (`checkpoint-40/`). El tamano del adaptador es minimo (7.716.864 parametros entrenables) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base multimodal `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible en la informacion) |
| Parametros totales | No disponible (adaptador con 7.716.864 parametros entrenables; rango 16, alpha 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el max-model-len de ejemplo en vLLM es 8192; limite de 6.144 tokens de completion por turno durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (el ejemplo de vLLM usa `--quantization inkling2`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); exportable a formato de motor vLLM mediante `export_engine_adapter.py` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0 aplicado a las proyecciones de autoatencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `relative_position_bias`). El entrenamiento parte del modelo base sin SFT ni adaptador previo. Se usa GRPO en linea de dos turnos con un recolector de imagenes propio (`photo_ink/native.py`), construido sobre `DistributedTrainerMixin` de Halo y `GRPOTrainer` de TRL. Cada actualizacion muestrea 4 intentos (borrador mas inspeccion/revision) sobre una foto de entrenamiento con la politica actual, normaliza z los 4 rewards terminales y aplica un paso de optimizador. Emplea ratio de importancia a nivel de secuencia, epsilon = 0.005 y sin KL contra una referencia.

La recompensa de entrenamiento es 0,7 x puntuacion determinista de alineacion geometrica de contornos (con penalizacion por acumulacion de tinta en zonas claras y lisas) mas 0,3 x puntuacion de un juez `claude-sonnet-5-5` (media de parecido, detalles y factura). Los episodios invalidos o truncados puntuan 0; una revision fallida vuelve al borrador con una penalizacion de 0,15. Los datos son 10 fotografias de entrenamiento del Metropolitan Museum Open Access (CC0) con mascaras de primer plano de DeepLabV3, en orden fijo. Hiperparametros: lr 3e-5 constante, AdamW en BF16, max grad norm 1.0, temperatura 1.0, hasta 6.144 tokens de completion por turno, semilla 12121980. El entrenamiento se ejecuto en una Modal B200 durante unas 21 horas (unos 2.000 s por actualizacion, mayoritariamente muestreo); la ventana de 78.000 s termino tras la actualizacion 40.

## Capacidades

- Generacion de programas de pluma a partir de una fotografia (pipeline `image-text-to-text`).
- Razonamiento visual en dos turnos: inspecciona su ruta superpuesta sobre la foto y el render de tinta, y decide reescribir el programa o responder `KEEP_DRAWING`.
- Dibujo a linea continua de boligrafo con control geometrico de contornos y penalizacion de acumulacion de tinta.
- Capacidad multimodal heredada del modelo base Inkling-2-Mini (vision y texto); el detalle de otras capacidades del base no esta disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: limitado al bucle de dos turnos (borrador e inspeccion/revision) descrito en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ilustracion automatica de objetos fotografiados: el modelo recibe una foto con mascara de primer plano y genera un programa de pluma que reproduce el contorno como linea continua, util para fichas de producto o catalogos.
- Generacion de arte de linea para merchandising y editorial: el programa de pluma es texto estructurado que puede renderizarse a distintas resoluciones y reutilizarse como SVG o trazo vectorial.
- Prototipado rapido de dibujos para animacion: el bucle de dos turnos permite obtener un borrador y una revision automatica sin intervencion humana, acelerando la iteracion sobre bocetos.
- Evaluacion de tecnicas de RL para modelos multimodales: el adaptador y su codigo de evaluacion sin API (`photo_ink/online_eval.py`) sirven como referencia reproducible para experimentos de GRPO en linea sobre tareas de dibujo.
- Filtrado y seleccion de fotografias para dibujo: la puntuacion geometrica determinista permite ordenar candidatas por facilidad de trazado antes de pasar al render final.
- Integracion en pipelines de generacion de contenido con vLLM: el adaptador se sirve con `--enable-lora --max-lora-rank 32` sobre el modelo base, permitiendo atender peticiones de dibujo junto a otras tareas del mismo modelo.
- Investigacion sobre recompensas hibridas (metrica determinista mas juez LLM): el codigo de entrenamiento documenta el esquema de recompensa y la normalizacion z de 4 intentos, replicable en otras tareas visuales.

## Benchmarks y rendimiento

Evaluacion sin API sobre 4 fotos reservadas del Metropolitan Museum x 3 semillas (12121980, 12122080, 12122180), 12 episodios por checkpoint, con la metrica determinista de geometria (sin juez):

| Checkpoint | Media (12 episodios) | Semilla 12121980 | Semilla 12122080 | Semilla 12122180 | Validos | Pares ganados / perdidos vs base |
|---|---:|---:|---:|---:|---:|---:|
| Base Mini | 0.3719 | 0.4198 | 0.3752 | 0.3206 | 11/12 | |
| Update 10 | 0.3708 | 0.3501 | 0.3195 | 0.4426 | 11/12 | 5 / 7 |
| Update 20 | 0.3151 | 0.2820 | 0.3442 | 0.3191 | 9/12 | 3 / 8 |
| Update 30 (este adaptador) | 0.4245 | 0.4208 | 0.4321 | 0.4205 | 12/12 | 8 / 4 |
| Update 40 (`checkpoint-40/`) | 0.3413 | 0.2923 | 0.3317 | 0.3998 | 11/12 | 2 / 10 |

El autor advierte que la actualizacion 30 se eligio tras ver estas puntuaciones sobre las mismas cuatro fotos, por lo que su ventaja sobre el base (0.053, error estandar emparejado 0.0415) es optimista. Los otros tres checkpoints puntuaron igual o por debajo del base y la curva no es monotona. Doce episodios emparejados son insuficientes para establecer una mejora o regresion general. Un adaptador piloto previo de GRPO offline (no publicado) obtuvo 0.2955 frente a 0.3794 del base sobre las mismas fotos y semillas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; depende del modelo base Inkling-2-Mini, que no se detalla. El adaptador en si ocupa 7.716.864 parametros entrenables y el repo pesa 0.0 GB.
- GPU recomendadas: el entrenamiento se ejecuto en una Modal B200 (unos 21 h). Para inferencia no se indican GPU concretas.
- Cabe en GPU consumer: no disponible.
- Despliegue: Transformers + PEFT (`Inkling2LoopForConditionalGeneration` con `PeftModel`), y vLLM mediante exportacion previa con `scripts/after_training/export_engine_adapter.py` e imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`; ejemplo con `--max-lora-rank 32 --max-model-len 8192`.
- Latencia y throughput: no disponibles. El autor advierte que no se deben comparar brazos entre motores de inferencia porque Transformers y vLLM muestrean de forma distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `madpanch/inkling-2-mini-photo-line-art` (este) | Adaptador LoRA r=16, 7.716.864 entrenables | No disponible | 0.4245 media en 12 episodios (metrica geometrica) | Apache 2.0 | Hugging Face, 42 descargas |
| `thinkingmachines/Inkling-2-Mini` (base) | No disponible | No disponible | 0.3719 media en 12 episodios | No disponible | Hugging Face |
| Adaptador piloto GRPO offline (no publicado) | No disponible | No disponible | 0.2955 frente a 0.3794 del base | No disponible | No disponible |
| Otros adaptadores de dibujo a linea | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria fuera de los checkpoints del propio autor.

## Limitaciones y advertencias

- El resultado de la actualizacion 30 es optimista: se eligio tras ver las puntuaciones sobre las mismas cuatro fotos de evaluacion, y la muestra (12 episodios) es demasiado pequena para concluir una mejora general.
- La curva de rendimiento no es monotona: los checkpoints 10, 20 y 40 puntuan igual o por debajo del base.
- El entrenamiento uso solo 10 fotografias del Metropolitan Museum (CC0) en orden fijo, lo que limita la generalizacion a otros dominios visuales.
- La recompensa de entrenamiento incluye un juez `claude-sonnet-5-5`, por lo que el adaptador puede heredar sesgos del juez; la evaluacion publicada es sin juez.
- Los programas de pluma generados deben tratarse como codigo no confiable y ejecutarse en un entorno aislado (la model card lo advierte explicitamente).
- No se deben comparar resultados entre Transformers y vLLM: los motores muestrean de forma distinta.
- Idiomas soportados y contexto maximo del modelo base no estan documentados en la informacion disponible.
- El adaptador depende de una revision concreta del base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); usar otra revision puede romper la compatibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada aqui.

## Enlaces

- Hugging Face: https://huggingface.co/madpanch/inkling-2-mini-photo-line-art
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/madpanch/reference-line-art
- Writeup: https://huggingface.co/spaces/madpanch/reference-line-art
- Framework Halo: https://github.com/whitecircle/halo
- Codigo de evaluacion de la competicion: https://github.com/Panchangam18/halo/tree/submission
