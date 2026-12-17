# CocytusChen/multi-track-model-02-realtime-streaming-n1d160-reference

## Resumen

Multi-Track Model 02 (N1d160, reference) es un modelo de lenguaje de 1.720.574.976 parametros derivado de Qwen3-1.7B, desarrollado por CocytusChen como parte de un experimento de investigacion sobre modelos de lenguaje con streaming en tiempo real y capacidad full-duplex. No es un modelo conversacional convencional: espera el flujo de tokens de un driver orientado a eventos que inserta las palabras del usuario en sus instantes de llegada y avanza un reloj con cada token generado por el modelo, con una tasa de 50 tokens por segundo.

El modelo se ha afinado completamente desde BT (el modelo SFT del experimento) incorporando una loss de timing sobre la probabilidad propia del modelo de abrir respuesta. Su proposito declarado es servir como referencia en la evaluacion build-3 del experimento: todas las barras relativas del informe se comparan contra sus tasas, y las filas emparejadas son diferencias respecto a N1d160 sobre los mismos items. El modelo reportado es "B3 final", publicado en otro repositorio.

Es relevante para investigadores que trabajan en modelos de lenguaje con turn-taking, interrupciones y streaming en tiempo real, ya que permite verificar la columna de referencia del informe y re-decodificar los resultados. No esta disenado para uso en produccion ni como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), fine-tune completo |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoPE base 1e6 en `rope_parameters`) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo de 3.5 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con licencias mixtas |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se ha afinado completamente desde BT, el modelo SFT del experimento, incorporando una loss de cross-entropy mas lambda multiplicada por S, donde S es una survival loss sobre la probabilidad propia del modelo de emitir el marcador `[r]` en pasos de decision etiquetados. El formato utiliza 42 marcadores de un solo token en los ids 151669-151710 y un reloj de 50 tokens del modelo por segundo. El RoPE base es 1e6, configurado tanto en `rope_parameters` como en el campo de nivel superior `rope_theta`; sin este ultimo, Transformers 4.57 carga silenciosamente una base 10000 que no coincide con el entrenamiento.

El mix de entrenamiento consta de 13.754 filas y 9,50M tokens, distribuidos en cuatro bloques: episodios de streaming (3.919 filas, CE + S), ramas de recuperacion con respuesta tardia tras un retardo (2.055 filas, CE + S), rollouts de BT (6.891 filas, S solo, con 5.297 distintos y 1.594 repetidos) y chat plano (889 filas, CE solo). La receta es fine-tune completo con batch global 64, lr 1e-5, warmup 0.1, cosine decay sobre una epoca (216 pasos de optimizador), weight decay 1e-4, gradient clip 0.5 y bf16; el run se detiene en el paso 160. Lambda = 0.0631 por calibracion de gradiente, con el gradiente de S limitado al 0,5 del gradiente de CE. El entrenamiento consumio una GPU durante 1,0 hora.

El modelo no puede reentrenarse exactamente a partir de la release: el codigo de entrenamiento se publica (`smodel/train_joint_head.py`, `smodel/joint_head_n1d.py`, `scripts/timing_b38.sh`), pero el fichero de entrenamiento exacto, sus ficheros de etiquetas y la referencia del guard no estan disponibles. Los pesos son el registro.

## Capacidades

- Generacion de texto en ingles con marcadores de timing integrados (42 marcadores en ids 151669-151710, incluidos `<|rt_t|>`, `<|rt_r|>` y `<|rt_end|>`).
- Decision de apertura de respuesta mediante una survival loss entrenada sobre la probabilidad de emitir `[r]`.
- Operacion en modo streaming con un reloj de 50 tokens del modelo por segundo, pensada para drivers orientados a eventos.
- Soporte de ramas de recuperacion: respuesta tardia tras un retardo.
- Generacion de rollouts y episodios de streaming con pensamiento del profesor y respuestas sobre entrada transmitida.
- No soporta tool calling ni function calling de forma nativa (no disponible en la informacion).
- No soporta vision, audio ni otras modalidades: el flujo de usuario es habla simulada, no audio.
- No dispone de bloques de check-in, wait-cue ni interrupcion (esos se construyeron despues para build 3).

## Casos de uso

- Referencia de evaluacion en investigacion: el modelo sirve como columna de referencia del informe build-3; las barras relativas son sus tasas mas un margen y las filas emparejadas son diferencias respecto a N1d160 sobre los mismos items, lo que permite verificar y re-decodificar los resultados publicados.
- Re-decodificacion de resultados con vLLM: el driver de streaming del repositorio se usa exactamente igual que para el modelo reportado, con los mismos conjuntos, semillas y modos de decodificacion de la tabla de gates, lo que facilita reproducir las cifras del informe.
- Estudio de turn-taking y full-duplex: investigadores que necesitan un modelo con timing entrenado sobre la probabilidad de abrir respuesta pueden usarlo para analizar decisiones de apertura sin los bloques de check-in e interrupcion de build 3.
- Analisis de ramas de recuperacion: el modelo se entreno con 2.055 filas de respuesta tardia tras retardo, por lo que es adecuado para estudiar comportamiento de recuperacion en conversaciones con latencia.
- Comparacion controlada de recetas de timing: al ser un fine-tune completo desde BT con lambda calibrada y parada en el paso 160, sirve como linea base para medir el efecto de cambios en la loss de timing o en la seleccion de checkpoints.
- Validacion de cargadores y RoPE: el repositorio se ha probado en entornos CPU limpios con Transformers 4.57.1 y 5.19.0, con RoPE base 1e6 en ambos, ids de tokens especiales y anadidos identicos (42 marcadores) y top-5 logits identicos (diferencia maxima 0.0), lo que lo hace util para verificar pipelines de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.720.574.976 parametros en bfloat16, el peso ronda los 3,4 GB, y el repo ocupa 3,5 GB.
- GPU recomendadas: no disponible en la informacion; el entrenamiento se realizo en una sola GPU durante 1,0 hora.
- Cabe en GPU consumer: no disponible de forma explicita en la informacion.
- Opciones de despliegue: Transformers (libreria declarada, con `dtype="bfloat16"`) y vLLM mediante el driver de streaming del repositorio; tambien se etiqueta text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponible; el reloj del formato es de 50 tokens del modelo por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi-Track Model 02 N1d160 (este) | 1.720.574.976 | no disponible | Referencia de streaming con timing | Apache-2.0 (pesos) | Hugging Face |
| Multi-Track Model 02 B3 final | no disponible | no disponible | Modelo reportado con bloques de check-in e interrupcion | no disponible | Hugging Face (CocytusChen/multi-track-model-02-realtime-streaming) |
| BT (SFT del experimento) | no disponible | no disponible | Modelo SFT base del experimento | no disponible | Hugging Face (CocytusChen/multi-track-model-02-realtime-streaming-bt-init) |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de chat drop-in: espera el flujo de tokens del driver orientado a eventos del repositorio, que inserta las palabras del usuario en sus instantes de llegada y avanza un reloj con cada token del modelo.
- Solo ingles; el flujo de usuario es habla simulada, no audio.
- No destinado a produccion ni a uso como asistente general.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion.
- `generation_config.json` contiene los valores por defecto de chat del modelo base y no es la decodificacion usada para las cifras del informe.
- Los pesos se publican bajo Apache-2.0, pero los datos de entrenamiento no estan cubiertos por esa licencia: incluyen filas bajo otras licencias, entre ellas CC BY-SA 3.0 de databricks-dolly-15k (share-alike) y ODC-BY 1.0 de WildChat-1M; el flujo de usuario contiene texto fuente, por lo que cada fila lleva la licencia de su fuente.
- Las etiquetas de timing conservan 644 conflictos (un `[r]` de CE cuyo objetivo de timing era SURVIVE) que build 3 repara despues.
- De las 13.754 filas del mix, 13.529 estan en el dataset publicado con los mismos tokens y etiquetas; las otras 225 filas de streaming fueron editadas por reparaciones de build 3 y su forma original no se publica.
- El modelo no puede reentrenarse exactamente desde la release: faltan el fichero de entrenamiento exacto, los ficheros de etiquetas y la referencia del guard.
- El 15% de los problemas de matematicas largas se reservo fuera de este run para un diagnostico.
- Sin descargas ni likes en el Hub en el momento de la consulta; es un artefacto de investigacion con soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming-n1d160-reference
- Modelo reportado (B3 final): https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming
- Modelo base SFT (BT): https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming-bt-init
- Dataset: https://huggingface.co/datasets/CocytusChen/multi-track-model-02-realtime-streaming
- Repositorio GitHub (codigo, informe y comandos de evaluacion, carpeta `experiments/02-realtime-streaming/`): https://github.com/CocytusChen/multi-track-model
