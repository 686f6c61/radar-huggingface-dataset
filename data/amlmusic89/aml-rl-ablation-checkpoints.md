# AmlMusic89/aml-rl-ablation-checkpoints

## Resumen
AML RL ablation checkpoints es un adaptador LoRA de rango 16 sobre el decodificador de facebook/musicgen-melody, orientado a transferencia de estilo musical condicionada por melodia. Lo publica el usuario AmlMusic89 en Hugging Face con licencia MIT y lo etiqueta como audio-to-audio, con soporte solo para ingles. El adaptador toma un fragmento de piano como fuente y un prompt textual que describe la instrumentacion y el estilo, y busca conservar la secuencia de clases de altura del original mientras cambia la textura y timbrica.

El interes tecnico esta en la condicion de entrada: no solo texto, sino tambien una condicion de croma que se inyecta en el decodificador, con resultados medidos sobre 16 pares de rendiciones. Frente a la linea base preentrenada, la similitud coseno de croma sube de 0,8276 a 0,8559 y el margen objetivo de CLAP lo hace de 0,2248 a 0,2425, con mejoras en jazz, orquesta y synthwave y caida en lo-fi hip hop. Es una evaluacion pequena (cuatro fragmentos de piano de 10 segundos, CFG 3, semilla 42), no un benchmark general.

Los pesos del repositorio ocupan 1,2 GB y los checkpoints son adaptadores PEFT en safetensors; se necesita facebook/musicgen-melody como modelo base y laion/clap-htsat-unfused para evaluar la adherencia al prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 aplicado al decodificador de MusicGen-Melody (transformer autoregresivo de audio sobre codigos EnCodec con condicionamiento por croma) |
| Parametros totales | no disponible (adaptador LoRA; los parametros del modelo base no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los fragmentos evaluados son de 10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) |
| Modelo base | facebook/musicgen-melody |
| Libreria | peft |
| Pipeline | audio-to-audio |
| Tamano del repositorio | 1,2 GB |
| Fecha de creacion / actualizacion | 2026-12-23 / 2026-12-27 |

## Arquitectura y entrenamiento
El modelo es un adaptador de bajo rango (LoRA, rango 16) que se aplica exclusivamente a model.decoder dentro de facebook/musicgen-melody. MusicGen-Melody genera audio de forma autoregresiva sobre tokens de EnCodec; aqui el decodificador recibe dos condiciones: la transcripcion textual de la instrumentacion y estilo objetivo, y una secuencia de croma extraida de la melodia fuente. Segun la model card, el cargador preserva ambas condiciones en el primer paso de decodificacion y el adaptador puede fusionarse (merge=True) antes de inferencia.

El entrenamiento es supervisado sobre un corpus curado de 2.880 clips, con estadisticas de seleccion y rechazo por particion publicadas en data/curated_corpus_stats.json. La evaluacion compara cuatro estilos objetivo (jazz trio, orquesta clasica, synthwave de los 80 y lo-fi hip hop) sobre cuatro extractos de piano de 10 segundos de EMOPIA y MAESTRO, con CFG 3 y semilla 42. La metrica principal de fidelidad melodica es el coseno de croma a retardo cero, y la de adherencia al estilo es el margen CLAP (coseno del prompt objetivo menos la media de los otros tres estilos). No se informa de RLHF, DPO ni de decodificacion especulativa.

## Capacidades
- Generacion audio-to-audio: transforma un extracto de piano en un arreglo nuevo según un prompt textual de estilo e instrumentacion.
- Condicionamiento por croma: inyecta las clases de altura de la fuente para conservar la melodia, con mejora medida de 0,8144 frente a 0,4480 en coseno de croma al activar la condicion (solo texto frente a texto y croma).
- Control de estilo por prompt en texto (jazz, orquesta clasica, synthwave, lo-fi hip hop).
- Trabajo como adaptador PEFT fusionable sobre el decodificador del modelo base.
- Evaluacion reproducible offline: scripts para regenerar informes HTML con audios y espectrogramas sin descargar modelos.
- No soporta tool calling, function calling, agentes ni vision.
- Soporte multilingue limitado al ingles en los prompts.

## Casos de uso
- Reorquestacion de ideas melodicas: un compositor parte de una melodia de piano y obtiene una version para trio de jazz o para orquesta clasica manteniendo las clases de altura, apoyandose en la condicion de croma y en los 16 pares evaluados.
- Generacion de variaciones de estilo para bibliotecas de produccion musical: se procesan extractos de piano en lote con distintos prompts para obtener demos de synthwave o lo-fi antes de una sesion de grabacion.
- Prototipado de bandas sonoras: dado un tema de piano, se producen versiones con paleta orquestal para presentar a direccion o clientes, usando el margen CLAP como filtro automatico de adherencia al estilo.
- Investigacion en condicionamiento musical: reutilizar el adaptador y el pipeline de metricas (coseno de croma, acuerdo de clases de altura, margen CLAP) para estudiar el compromiso entre fidelidad melodica y control de estilo.
- Aumento de datos para entrenamiento musical: generar rendiciones con la misma melodia y estilos distintos como pares aumentados, controlando la tasa de recorte (clipping) que sube de 0,0045 % a 0,0206 %.
- Demos interactivas de escucha comparativa: desplegar los bundles HTML ya generados para revisiones A/B entre linea base y LoRA en el mismo instante temporal.
- Herramienta educativa de arreglos: mostrar como un mismo contorno melodico cambia de timbrica y armonizacion al variar el prompt, con mediciones objetivas adjuntas.

## Benchmarks y rendimiento
Mediciones de la model card sobre 16 rendiciones pareadas (cuatro fuentes de piano, cuatro estilos, CFG 3, semilla 42). Diferencia = media LoRA Fine-Tuned menos media de la linea base preentrenada; los puntos porcentuales se indican como pp.

| Metrica | Linea base preentrenada | LoRA fine-tuned | Diferencia |
|---|---:|---:|---:|
| Coseno de croma | 0,8276 | 0,8559 | +0,0282 |
| Coseno de croma en mejor retardo | 0,8734 | 0,8834 | +0,0100 |
| Acuerdo de clases de altura | 72,8 % | 77,0 % | +4,2 pp |
| Coseno objetivo CLAP | 0,5153 | 0,5301 | +0,0148 |
| Margen CLAP | 0,2248 | 0,2425 | +0,0177 |
| Precision top-1 CLAP | 50,0 % | 62,5 % | +12,5 pp |
| Ratio de energia armonica | 0,8668 | 0,9039 | +0,0370 |
| Planitud espectral | 0,00521 | 0,00616 | +0,00094 |
| Tasa de recorte | 0,0045 % | 0,0206 % | +0,0161 pp |

Ablacion de la linea base preentrenada (8 clips, jazz trio y synthwave):

| Linea base | Clips | Coseno de croma | Acuerdo de clases de altura | Coseno objetivo CLAP | Margen CLAP |
|---|---:|---:|---:|---:|---:|
| Solo texto | 8 | 0,4480 | 8,7 % | 0,4536 | 0,1317 |
| Texto y croma | 8 | 0,8144 | 72,2 % | 0,4452 | 0,1136 |

Desglose por estilo objetivo:

| Estilo objetivo | Delta coseno de croma | Delta margen CLAP | Top-1 correctos sobre cuatro |
|---|---:|---:|---:|
| Jazz trio | +0,0363 | +0,0578 | 0 -> 0 |
| Orquesta clasica | +0,0323 | +0,0233 | 4 -> 4 |
| Synthwave de 1980 | +0,0204 | +0,0135 | 0 -> 2 |
| Lo-fi hip hop | +0,0239 | -0,0239 | 4 -> 4 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia no publicada por el autor, el repositorio pesa 1,2 GB y el adaptador se aplica sobre el decodificador de MusicGen-Melody, cuyo consumo real depende del modelo base y del dtype (float16 en CUDA o float32 en CPU segun el ejemplo de carga).
- GPU recomendadas: no disponible. El codigo de ejemplo selecciona cuda si esta disponible y usa float16; en CPU usa float32.
- Cabe en GPU de consumo: no disponible de forma explicita. Con adaptador fusionado en el decodificador y modelo base en float16, es esperable que quepa en tarjetas de consumo con 16-24 GB, pero el autor no lo documenta.
- Despliegue: carga en Python mediante los modulos melody_style_transfer.codec y melody_style_transfer.modeling, con adaptador PEFT (load_decoder_lora, merge=True). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline de audio-to-audio requiere MusicGen y, para evaluar, CLAP (laion/clap-htsat-unfused) colocados en rutas locales models/facebook__musicgen-melody y models/laion__clap-htsat-unfused.
- Latencia y throughput: no disponible.
- Requisitos adicionales: Python 3.10 o superior, instalacion editable con pip install -e '.[test]', y los pesos del modelo base como prerrequisito separado.

## Comparativa con modelos similares
No se han proporcionado datos de otros modelos en la informacion disponible. Las alternativas naturales de la misma categoria (transferencia de estilo musical condicionada por texto o melodia) no tienen cifras comparables en esta ficha. La unica comparacion interna es la linea base facebook/musicgen-melody preentrenada, resumida a continuacion:

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| facebook/musicgen-melody | Modelo base de generacion musical condicionada por melodia | no disponible | Coseno de croma 0,8276 con croma; 0,4480 solo texto | no disponible en esta ficha | Hugging Face |
| AML RL ablation checkpoints (este adaptador) | LoRA rango 16 sobre el decodificador | no disponible | Coseno de croma 0,8559; margen CLAP 0,2425 | MIT | Hugging Face, 0 descargas |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Evaluacion muy reducida: medias descriptivas sobre cuatro fuentes de piano y una sola semilla de muestreo; no hay intervalos de confianza ni pruebas de significacion.
- El coseno de croma colapsa diferencias de octava, de modo que una buena puntuacion no garantiza fidelidad de registro.
- Las metricas CLAP miden similitud con el prompt, no calidad musical percibida ni preferencia de oyentes, que quedan sin medir.
- Jazz trio no obtiene ningun acierto top-1 pese a la mayor mejora de margen; lo-fi hip hop empeora su margen CLAP (-0,0239).
- La generalizacion a otros instrumentos de entrada distintos del piano no esta medida.
- La tasa de recorte empeora ligeramente con el LoRA (de 0,0045 % a 0,0206 %).
- Solo se admiten prompts en ingles.
- Licencia MIT, pero el modelo base facebook/musicgen-melody puede tener condiciones propias que deben verificarse antes de uso comercial.
- El reentrenamiento exige el corpus completo y los pesos del modelo base como prerrequisitos separados.
- Repositorio con 0 descargas y 0 likes, publicado en 2026-12-23: superficie de validacion externa nula.

## Enlaces
- Hugging Face: https://huggingface.co/AmlMusic89/aml-rl-ablation-checkpoints
- Modelo base: https://huggingface.co/facebook/musicgen-melody
- Modelo CLAP de evaluacion: https://huggingface.co/laion/clap-htsat-unfused
- Bundle de linea base: results/baseline_eval/baseline_eval_bundle.zip (dentro del repositorio)
- Bundle de comparacion LoRA: results/lora_comparison/lora_comparison_bundle.zip (dentro del repositorio)
- Metricas de linea base: results/baseline_eval/metrics.json
- Metricas de comparacion: results/lora_comparison/comparison_metrics.json
- Diseno experimental: docs/EXPERIMENT_DESIGN.md
- Estadisticas del corpus: data/curated_corpus_stats.json
- Adaptador: checkpoints/lora_decoder_r16/
- Codigo fuente: src/melody_style_transfer/, scripts/, tests/
- DEMO de audio: no disponible
- Paper: no disponible
