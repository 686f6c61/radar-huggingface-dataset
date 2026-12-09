# manifestro/caesura-0.5B-pretrain

## Resumen

Caesura 0.5B — pretrain (v2) es un checkpoint de preentrenamiento puramente acustico desarrollado por Manifestro, un laboratorio de investigacion en modelos de voz. Se trata de un modelo de lenguaje de habla (speech language model) que opera sobre los codigos discretos del codec Mimi (primeros 8 codebooks, 12,5 Hz, 24 kHz) en lugar de sobre tokens de texto. Su funcion es continuar habla conversacional en ingles a partir de un prompt de audio, sin condicionamiento textual.

El modelo emplea una arquitectura de transformer con bucle temporal (looped transformer): un preludio de 2 capas, un nucleo de 4 capas repetido 4 veces y una coda de 2 capas, con dimension 2048, 16 cabezas de atencion, GQA de grupo 4, SwiGLU de 5632, RoPE y QK-norm. Dispone de 515.491.584 parametros y se complementa con un modelo de profundidad de 6 capas y dimension 1024 que predice los codebooks 1 a 7 con un retardo acustico de 1.

Es relevante porque propone una receta de preentrenamiento conversacional previa al alineamiento texto-voz: la hipotesis del paper es que aprender a hablar antes de aprender a leer mejora el posterior ajuste fino hacia TTS. Este checkpoint es la base del modelo text-to-speech manifestro/caesura-0.6B, y se distribuye como material de investigacion reproducible con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle temporal (looped transformer): preludio 2 + nucleo 4 capas × 4 bucles + coda 2; d 2048, 16 cabezas, GQA 4, SwiGLU 5632, RoPE, QK-norm |
| Parametros totales | 515.491.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 2048 frames de codigos Mimi) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pretrain_step014000.pt`, state_dict con cfg y metadatos) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo sobre codigos Mimi organizado en dos niveles. El modelo temporal procesa la secuencia de codigos con una estructura en bucle: 2 capas de preludio, un nucleo de 4 capas aplicado 4 veces y 2 capas de coda, con dimension 2048, 16 cabezas, atencion GQA de grupo 4, FFN SwiGLU de 5632, RoPE y QK-norm. El modelo de profundidad, de 6 capas y dimension 1024, predice los codebooks 1 a 7 a partir del codebook 0 con un retardo acustico de 1, lo que permite generar los 8 codebooks por frame de forma jerarquica.

El entrenamiento se realizo sobre aproximadamente 94.600 horas de audio conversacional en ingles (podcasts) convertidas a codigos Mimi, equivalentes a 4.300 millones de frames y una sola epoca; se reservaron unas 1.000 horas de feeds para evaluacion. La receta `pt-v1` uso AdamW (0,9, 0,95), weight decay 0,1, learning rate 3e-4, warmup de 1000 pasos, scheduler WSD con decaimiento lineal en el ultimo 15 % hasta el 10 %, batch de 128 × 2048 frames, precision bf16 y z-loss de 1e-4, todo sobre una unica GPU RTX PRO 6000. El checkpoint publicado corresponde al paso 14.000 de 14.317 (`best.pt`).

## Capacidades

- Continuacion de habla conversacional en ingles a partir de un prompt de audio codificado en Mimi, generando hasta `n` frames nuevos de 8 codebooks.
- Modelado acustico autorregresivo con prediccion jerarquica de los codebooks 1 a 7 mediante el modelo de profundidad.
- Generacion con control de temperatura (por ejemplo, `temp=0.8`) y longitud de generacion configurable.
- Capacidad de generalizacion a habla en vivo no vista en entrenamiento (evaluada sobre YODAS v3).
- No soporta condicionamiento textual: no es un modelo TTS en este checkpoint.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en preentrenamiento de modelos de habla: sirve como punto de partida reproducible para estudiar el efecto de preentrenar sobre habla conversacional antes de alinear texto y voz.
- Base para ajuste fino hacia TTS: es el checkpoint del que se deriva manifestro/caesura-0.6B, por lo que resulta adecuado para replicar o modificar la etapa 2 de condicionamiento textual.
- Modelado y analisis de dialogos de podcast: permite continuar turnos de habla y estudiar la estructura conversacional en el espacio de codigos Mimi.
- Evaluacion de codecs neuronales: al operar sobre los 8 primeros codebooks de Mimi, sirve para medir la fidelidad de reconstruccion y la calidad de los codigos en tareas de continuacion.
- Experimentos de arquitectura con bucles: la estructura preludio-nucleo-coda con bucles repetidos permite estudiar el intercambio entre profundidad efectiva y coste computacional.
- Generacion de datos sinteticos de habla para aumento de datos: puede producir continuaciones acusticas que, tras el ajuste fino correspondiente, alimenten pipelines de datos de voz.
- Reproduccion de resultados academicos: el paper asociado y los ficheros de configuracion y evaluacion permiten verificar las cifras de entropia cruzada publicadas.

## Benchmarks y rendimiento

Resultados de evaluacion sobre feeds reservados (entropia cruzada del codebook 0, menor es mejor):

| Paso | 1000 | 5000 | 8000 | 10000 | 14000 |
|---|---|---|---|---|---|
| `ce_book0` | 3,569 | 3,182 | 3,106 | 3,068 | 2,976 |

Metricas adicionales en el paso 14.000:

| Metrica | Valor |
|---|---|
| `acc_book0` | 0,324 |
| `ce_acoustic` | 4,130 |
| Brecha de memorizacion (held − seen) | −0,007 |
| `ce_book0` en YODAS v3 (8 ventanas de 20 s, habla en vivo no vista) | 2,861 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 2,1 GB en el repositorio; con 515 millones de parametros en bf16 el modelo ocupa en torno a 1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: cualquier GPU con soporte bf16; el entrenamiento se realizo en una RTX PRO 6000. Para inferencia son suficientes RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: el autor solo proporciona codigo PyTorch (`pt_model.py` con las clases `PT`, `Cfg` y `PT.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caesura 0.5B pretrain | 515 M | no disponible (ventanas de 2048 frames) | Audio (Mimi) a audio | Apache 2.0 | Hugging Face |
| manifestro/caesura-0.6B | no disponible | no disponible | Texto a voz | Apache 2.0 | Hugging Face |
| Mimi (kyutai/mimi) | no disponible | no disponible | Codec neural de audio | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en fase de preentrenamiento: no acepta texto como entrada y no debe presentarse como modelo TTS.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion acustica: al ser un modelo autorregresivo sobre codigos, puede generar continuaciones plausibles pero no fieles al hablante o al contenido.
- El modelo se entreno sobre podcasts en ingles, por lo que puede reflejar sesgos de registro, acento y tematica de esa fuente.
- La model card exige usar unicamente voces para las que se tenga consentimiento explicito.
- No se documentan metodos de cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia habituales.
- No hay garantias de calidad para produccion: el propio autor lo etiqueta como research checkpoint.
- La fecha del paper y del modelo (2026) debe verificarse antes de citarlo en trabajos formales.

## Enlaces

- Hugging Face: https://huggingface.co/manifestro/caesura-0.5B-pretrain
- Paper: https://arxiv.org/abs/2612.05410
- Demo: https://manifestro.io/models/caesura
- Modelo TTS derivado: https://huggingface.co/manifestro/caesura-0.6B
- GitHub: https://github.com/Manifestro/caesura
- Web del autor: https://manifestro.io
- Codec Mimi: https://huggingface.co/kyutai/mimi
