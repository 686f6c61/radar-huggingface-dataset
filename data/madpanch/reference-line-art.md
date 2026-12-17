# madpanch/reference-line-art

## Resumen

`madpanch/reference-line-art` es un adaptador LoRA de rango 16 sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario madpanch para la White Circle Halo Competition (track `ft-inkling`). Su proposito es convertir una fotografia en un dibujo a linea continua: el modelo genera un "programa de pluma" (pen program) que traza el contorno del objeto fotografiado con un solo trazo, y en un segundo turno revisa su propia ruta superpuesta sobre la foto junto con la tinta renderizada para decidir si reescribe el programa o responde `KEEP_DRAWING`.

El adaptador se entreno con GRPO online en dos turnos usando el framework Halo, con 7.716.864 parametros entrenables sobre las proyecciones de auto-atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `relative_position_bias`). El conjunto de datos son 10 fotografias de Met Open Access (CC0) con mascaras de primer plano de DeepLabV3. El checkpoint publicado en la raiz del repositorio es la actualizacion 30, seleccionada tras una evaluacion held-out de los checkpoints 10, 20, 30 y 40.

Es relevante como ejemplo de especializacion de un modelo multimodal mediante RL (GRPO) para una tarea de generacion estructurada y verificable geometricamente, y por su pipeline de evaluacion sin juez externo basado en una metrica determinista de alineacion de contornos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini` (multimodal image-text-to-text) |
| Parametros totales | No disponible para el adaptador; 7.716.864 parametros entrenables (LoRA r=16, alpha=32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max-model-len de 8192 en el ejemplo de vLLM) |
| Tipos de cuantizacion | No disponible (el ejemplo de vLLM usa `--quantization inkling2`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); exportable a formato de motor vLLM mediante `export_engine_adapter.py` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0 aplicado unicamente a la auto-atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `relative_position_bias`) del modelo base `thinkingmachines/Inkling-2-Mini` en la revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Se entreno desde el modelo base sin SFT previo ni adaptador anterior, con GRPO online en dos turnos construido sobre `DistributedTrainerMixin` de Halo y `GRPOTrainer` de TRL. En cada actualizacion se muestrean 4 intentos (borrador mas inspeccion/revision) sobre una foto de entrenamiento con la politica actual, se z-normalizan las 4 recompensas terminales y se aplica un paso de optimizador con ratio de importancia a nivel de secuencia, epsilon = 0.005 y sin KL frente a una referencia.

La recompensa de entrenamiento combina 0.7 veces una puntuacion determinista de geometria de alineacion de contornos (que penaliza el amontonamiento de tinta en zonas claras y suaves) y 0.3 veces una puntuacion de un juez `claude-sonnet-5-5` (media de parecido, detalle y oficio). Los episodios invalidos o truncados puntuan 0, y una revision rota vuelve al borrador con una penalizacion de 0.15. Los hiperparametros incluyen lr constante 3e-5, AdamW en BF16, norma maxima de gradiente 1.0, temperatura 1.0, hasta 6.144 tokens de finalizacion por turno y semilla 12121980. El entrenamiento se planifico a 50 actualizaciones, pero la ventana de 78.000 s termino tras la actualizacion 40; se selecciono el checkpoint 30 tras evaluar los checkpoints 10, 20, 30 y 40. Se uso una Modal B200 durante unas 21 h, con aproximadamente 2.000 s por actualizacion, mayoritariamente dedicados al muestreo.

## Capacidades

- Generacion de programas de pluma a partir de una fotografia para dibujar el objeto como una linea continua de tinta.
- Razonamiento multimodal en dos turnos: genera un borrador, observa su ruta superpuesta sobre la foto junto con la tinta renderizada y decide si reescribe el programa o responde `KEEP_DRAWING`.
- Revision y autocorreccion de su propio dibujo dentro del episodio.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo base.
- Capacidad de seguir un formato de prompt especifico construido por `photo_ink/pen_prompt.py` y `photo_ink/photo_turns.py`.
- No se documentan capacidades de tool calling, agentes genericos, matematicas ni codigo fuera del dominio de generacion de programas de pluma.

## Casos de uso

- Generacion automatica de arte a linea a partir de fotografias: el adaptador convierte una imagen de un objeto en un programa de pluma que se renderiza como un dibujo de una sola linea, util para ilustracion editorial o merchandising.
- Prototipado en competiciones y demos de generacion de arte: el repositorio incluye el codigo de evaluacion sin juez (`photo_ink/online_eval.py`) para medir la alineacion de contornos de forma reproducible.
- Investigacion en RL para modelos multimodales: sirve como caso de estudio de GRPO online con recompensa hibrida (geometria determinista mas juez LLM) sobre un modelo base multimodal.
- Revision iterativa de dibujos: el bucle de dos turnos permite que el modelo inspeccione su propia salida superpuesta sobre la referencia y corrija el trazado.
- Extraccion de contornos de objetos en imagenes: las mascaras de primer plano y la metrica de alineacion de contornos pueden reutilizarse en tareas de segmentacion o vectorizacion de siluetas.
- Fine-tuning de dominio especifico con PEFT: el adaptador demuestra un flujo reproducible (LoRA r=16, 7,7 M parametros entrenables) para especializar un modelo multimodal con un dataset pequeno (10 fotos CC0).
- Despliegue con vLLM: el repositorio documenta la exportacion del adaptador y el servicio con `--enable-lora` y `--max-lora-rank 32`, adecuado para servir el adaptador junto al modelo base en produccion.

## Benchmarks y rendimiento

Evaluacion sin juez (keyless) sobre 4 fotos held-out de Met por 3 semillas (12121980, 12122080, 12122180), 12 episodios en total, con metrica determinista de geometria de alineacion de contornos:

| Checkpoint | Media (12 episodios) | Semilla 12121980 | Semilla 12122080 | Semilla 12122180 | Validos | Pares ganados / perdidos vs base |
|---|---:|---:|---:|---:|---:|---:|
| Base Mini | 0.3719 | 0.4198 | 0.3752 | 0.3206 | 11/12 | - |
| Update 10 | 0.3708 | 0.3501 | 0.3195 | 0.4426 | 11/12 | 5 / 7 |
| Update 20 | 0.3151 | 0.2820 | 0.3442 | 0.3191 | 9/12 | 3 / 8 |
| Update 30 (este adaptador) | 0.4245 | 0.4208 | 0.4321 | 0.4205 | 12/12 | 8 / 4 |
| Update 40 (`checkpoint-40/`) | 0.3413 | 0.2923 | 0.3317 | 0.3998 | 11/12 | 2 / 10 |

El autor advierte que la actualizacion 30 se eligio tras ver estas puntuaciones sobre las mismas cuatro fotos, por lo que su ventaja sobre la base (0.053, error estandar emparejado de 0.0415) es optimista. Los otros tres checkpoints puntuaron igual o por debajo de la base y la curva no es monotona. Doce episodios emparejados son insuficientes para establecer una mejora o regresion general. Un piloto previo de GRPO offline (checkpoint distinto, no publicado) puntuo 0.2955 frente a 0.3794 de la base en las mismas fotos y semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `Inkling-2-Mini` y de la cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en una Modal B200 (unas 21 h para 40 actualizaciones). El ejemplo de vLLM usa `--quantization inkling2` y `--moe-backend triton`, lo que sugiere despliegue en GPU con soporte de MoE y Triton.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PEFT con Transformers (`PeftModel.from_pretrained` sobre `Inkling2LoopForConditionalGeneration` en bfloat16) y vLLM mediante la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`, con exportacion previa del adaptador con `export_engine_adapter.py` y `--enable-lora --max-lora-rank 32 --lora-target-modules qkvr wo_ud --max-model-len 8192`.
- Latencia y throughput: no disponibles. El autor indica que no deben compararse resultados entre motores de inferencia porque Transformers y vLLM muestrean de forma distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `madpanch/reference-line-art` (este adaptador) | 7.716.864 entrenables (LoRA r=16) sobre `Inkling-2-Mini` | No disponible (8192 en ejemplo vLLM) | 0.4245 de media en 12 episodios held-out (metrica de geometria) | Apache 2.0 | Hugging Face, 42 descargas, 0 likes |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | 0.3719 de media en la misma evaluacion | No disponible | Hugging Face |
| Piloto GRPO offline (no publicado) | No disponible | No disponible | 0.2955 frente a 0.3794 de la base | No disponible | No disponible |

No se dispone de otros adaptadores comparables de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint 30 se selecciono tras observar las puntuaciones de evaluacion sobre las mismas cuatro fotos, por lo que la mejora reportada sobre la base es optimista.
- La evaluacion se basa en solo 12 episodios emparejados (4 fotos x 3 semillas), insuficiente para concluir una mejora o regresion general; la curva de rendimiento entre checkpoints no es monotona y tres de los cuatro checkpoints puntuaron igual o por debajo de la base.
- El entrenamiento se realizo con solo 10 fotografias CC0 de Met Open Access, lo que limita la generalizacion a otros dominios visuales.
- Los programas de pluma generados deben tratarse como codigo no confiable: el autor advierte explicitamente de ello.
- El adaptador esta vinculado a una revision concreta del modelo base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); usar otra revision puede romper la compatibilidad.
- El formato de prompt es especifico y lo construyen `photo_ink/pen_prompt.py` y `photo_ink/photo_turns.py`; no es un adaptador generico de image-to-text.
- No deben compararse resultados entre Transformers y vLLM porque los motores muestrean de forma distinta.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos mas alla de la advertencia sobre el codigo generado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo de la competicion pueden tener sus propias condiciones no detalladas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/madpanch/reference-line-art
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/madpanch/reference-line-art
- Writeup (Space): https://huggingface.co/spaces/madpanch/reference-line-art
- Framework Halo: https://github.com/whitecircle/halo
- Codigo de la competicion (rama submission): https://github.com/Panchangam18/halo/tree/submission
