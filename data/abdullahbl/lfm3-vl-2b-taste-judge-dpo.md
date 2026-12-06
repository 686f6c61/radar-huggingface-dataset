# abdullahbl/lfm3-vl-2b-taste-judge-dpo

## Resumen

El modelo `abdullahbl/lfm3-vl-2b-taste-judge-dpo` es un adaptador LoRA entrenado sobre el modelo vision-lenguaje LiquidAI/LFM3-VL-2B, desarrollado por el usuario abdullahbl. Su proposito es convertir el modelo base en un juez binario de "gusto de diseno": dadas dos capturas de pantalla de interfaces de usuario (UI), el adaptador selecciona cual de las dos esta mejor ejecutada a nivel visual y de diseno. Resuelve un problema concreto de evaluacion subjetiva automatizada de interfaces, un caso de uso relevante para equipos de producto que necesitan filtrar variantes de diseno a escala.

Tecnicamente, el adaptador anade 40,7 millones de parametros (un 2,08 % del modelo base) mediante LoRA sobre las proyecciones de atencion y MLP, y se entrena con DPO (Direct Preference Optimization) sobre 612 pares de preferencia curados. El modelo base es un vision-lenguaje de 2B parametros con soporte para ingles y arabe. El adaptador conserva esa cobertura bilingue y anade un subconjunto especifico de pares en arabe con direccion RTL.

La relevancia del adaptador no esta en su tamano, sino en su enfoque de uso: el entrenamiento DPO sobre pares que difieren en un unico token (la eleccion "A" frente a "B") convierte al modelo en un buen clasificador por logprob, pero degrada la generacion libre. Por eso el autor insiste en que debe usarse con puntuacion por logprob y no con generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo vision-lenguaje LiquidAI/LFM3-VL-2B |
| Parametros totales | 40,7 M en el adaptador (2,08 % del base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar |
| Licencia | other |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de 2B parametros del que no se detallan en la informacion proporcionada los pormenores de su arquitectura interna (tipo de transformer, atencion, codificador visual). El adaptador LoRA se inserta sobre las proyecciones de atencion y MLP del modelo base, con un total de 40,7 M parametros entrenables.

El entrenamiento usa DPO con pares de preferencia construidos a partir de un corpus de UI de 305 paginas, con recortes y una taxonomia de banners (bottom_bar, bottom_left, bottom_right, center_modal, top_bar, full_screen) depurada y verificada. Se usaron 612 pares (63 de ellos en arabe RTL), con un split de validacion del 4 % y un holdout de 88 filas. Hiperparametros: lr 7e-6, beta 0,1, semilla 7, bf16 con gradient checkpointing. El entrenamiento se ejecuto en una RTX 4090 alquilada en vast.ai durante aproximadamente 1,3 horas (coste de 0,49 USD), con parada temprana en el paso ~120 al alcanzar un val margin-acc de 0,982. La perdida fue de 0,0063 en el paso 80. El autor indica que el script de arranque reintento automaticamente con gradient checkpointing tras un OOM en la GPU de 24 GB.

## Capacidades

- Evaluacion comparativa de diseno de interfaces: dado un par de capturas A/B, emite una preferencia binaria sobre cual esta mejor ejecutada.
- Puntuacion por logprob: comparacion de `logP("A")` frente a `logP("B")` en un unico paso forward, lo que lo hace apto como ranker.
- Cobertura bilingue ingles-arabe, con subconjunto especifico en arabe RTL entrenado y evaluado por separado.
- Manejo de "personas" de diseno dificiles segun el autor: near-miss (22/22), tw-default (11/11) y skeuo-2010 (11/11) limpias en el holdout.
- No soporta generacion libre de texto de forma fiable: el autor advierte que la generacion degenera en salidas como `{".......`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo thinking mas alla del parametro `enable_thinking=False` mencionado en el ejemplo de uso.

## Casos de uso

- Filtrado de variantes de diseno en equipos de producto: el adaptador puede puntuar pares de capturas generadas por un disenador o por un generador automatico y priorizar la mejor ejecutada, reduciendo la revision manual.
- Evaluacion A/B automatizada de interfaces: integrado como ranker en un pipeline que recibe dos capturas y devuelve la preferencia, con una precision reportada del 98,9 % en el holdout de 88 filas.
- Control de calidad en generacion de UI por IA: usar el juez para discriminar entre dos propuestas de un modelo generativo de interfaces antes de mostrarlas al usuario final.
- Auditoria de consistencia visual en productos bilingues: al cubrir ingles y arabe RTL, permite evaluar la calidad de diseno en ambas localizaciones con el mismo modelo.
- Investigacion en preferencia visual: servir como baseline o componente de un sistema de recompensa para RLHF/DPO en tareas de diseno, dado su formato de salida binaria por logprob.
- Prototipado rapido de evaluadores de gusto: al ser un adaptador de 40,7 M sobre un base de 2B, se puede desplegar en una unica GPU consumer para experimentar con criterios de diseno personalizados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un holdout de 88 filas no vistas en entrenamiento:

| Juez | Precision | Sesgo hacia A |
|---|---|---|
| LFM3-VL-2B base (generacion) | 55,7 % | 0,034 |
| llama.cpp GGUF v2 (mejor previo) | 70,9 % | 0,174 |
| Este adaptador (puntuacion por logprob) | 98,9 % (87/88) | 0,420 |

Desglose por idioma: ingles 100 % (41/41), arabe 98 % (46/47). El unico fallo fue un caso arabe de tipo `apple-wannabe` con un cambio de alta confianza. Las personas dificiles resultaron limpias: near-miss 22/22, tw-default 11/11, skeuo-2010 11/11.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el adaptador anade 40,7 M, por lo que en bf16 el conjunto cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor entreno en una RTX 4090 de 24 GB; para inferencia basta con GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, segun el tamano del base (2B) y el adaptador (40,7 M).
- Opciones de despliegue: transformers con PEFT (ejemplo del autor), y existe una variante previa en llama.cpp GGUF v2 mencionada como mejor resultado anterior.
- Latencia y throughput: no disponibles; el autor senala que la puntuacion requiere un unico paso forward por par evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre LFM3-VL-2B) | 40,7 M (adaptador) | no disponible | 98,9 % | other | Hugging Face |
| LFM3-VL-2B base (generacion) | 2B | no disponible | 55,7 % | no disponible | Hugging Face |
| llama.cpp GGUF v2 (juez previo) | no disponible | no disponible | 70,9 % | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (jueces de diseno de UI) con datos de rendimiento verificables.

## Limitaciones y advertencias

- El adaptador no es apto para generacion libre: el autor advierte que la generacion degenera en salidas como `{".......`; debe usarse exclusivamente con puntuacion por logprob.
- Sesgo hacia la opcion A: el sesgo reportado es de 0,420, considerablemente mayor que el del base (0,034) y el del juez previo (0,174), lo que puede introducir preferencia sistematica por la primera opcion.
- Evaluacion limitada: los resultados provienen de un holdout de 88 filas, un tamano reducido que limita la generalizacion de las cifras de precision.
- Licencia "other": no se detallan en la informacion disponible las condiciones exactas para uso comercial; es necesario consultar el repositorio antes de usarlo en produccion.
- Cobertura limitada a ingles y arabe; no se documentan otros idiomas.
- Entrenado sobre un corpus de UI especifico (305 paginas, taxonomia de banners concreta), por lo que puede no generalizar a otros dominios visuales o estilos de interfaz fuera de esa distribucion.
- Riesgo de alucinacion en la justificacion: al ser un juez binario por logprob, no produce explicaciones fiables sobre el motivo de la eleccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahbl/lfm3-vl-2b-taste-judge-dpo
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Script de puntuacion completo: `scripts_judge_score_hf.py` en la raiz del repositorio
- Resultados del holdout: `judge/results_dpo_score.jsonl` y `judge/results_hf_base.jsonl` en el repositorio
- Telemetria de entrenamiento: `train_log.jsonl` y `logs/train_ckpt.log` en el repositorio
