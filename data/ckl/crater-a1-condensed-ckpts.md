# CKL/crater-a1-condensed-ckpts

## Resumen

crater-a1-condensed-ckpts es una coleccion de checkpoints de investigacion (solo pesos) publicada por el usuario CKL, correspondiente a la etapa `A1_condensed_sft` de una linea de trabajo experimental denominada linaje Halo. El modelo parte de Ministral 3 3B Base 2512 de Mistral AI, un transformer denso de aproximadamente 3.000 millones de parametros, y se afina mediante SFT sobre partidas de un profesor de razonamiento condensado, en el contexto de un juego de artilleria por turnos llamado Crater.

El interes del artefacto no reside en sus capacidades generales, sino en su valor metodologico: documenta un protocolo de entrenamiento por imitacion y auto-juego con GRPO ambiental, incluyendo una etapa de control entrenada contra una recompensa aleatoria. Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado, y un `MANIFEST.json` lista cada fichero con su tamano, sha256 y el modelo padre.

Se trata de checkpoints de investigacion no ajustados para uso general. No se publican estados de optimizador, registros, datos ni elementos de evaluacion, y el repositorio no incluye informacion sobre benchmarks, idiomas soportados ni pipeline de inferencia. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | aproximadamente 3.000 millones (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints por paso de optimizador) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral 3 3B Base 2512, un transformer denso de unos 3.000 millones de parametros. Sobre esa base, el autor aplica un protocolo de entrenamiento por etapas: el estudiante parte del modelo base y se entrena sobre Crater, un juego de artilleria por turnos, con un prompt de completacion simple. Las etapas de SFT imitan movimientos de un profesor (juego de razonamiento condensado, brazo de ablacion A1); las etapas de auto-juego emplean GRPO ambiental de Halo con una recompensa de pago; y una etapa de control entrena contra una recompensa aleatoria.

El repositorio publica unicamente pesos, un checkpoint por paso de optimizador guardado, junto con un `MANIFEST.json` que detalla tamano, sha256 y modelo padre de cada fichero. No se publican estados de optimizador, registros de entrenamiento, datos ni elementos de evaluacion, por lo que no es posible reconstruir el numero exacto de tokens vistos, la composicion del dataset ni los hiperparametros empleados. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto por completacion, heredada del modelo base Ministral 3 3B.
- Juego de artilleria por turnos (Crater): seleccion de movimientos en un entorno de recompensa definida.
- Razonamiento condensado por imitacion de un profesor, segun la receta declarada.
- Auto-juego con GRPO ambiental (recompensa de pago) en las etapas correspondientes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del entorno de juego.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion en aprendizaje por imitacion: comparar el brazo A1 (SFT sobre profesor condensado) con la etapa de control entrenada contra recompensa aleatoria para aislar el efecto de la senal de recompensa.
- Estudio de GRPO ambiental: analizar la evolucion de los checkpoints por paso en un entorno de recompensa de pago frente a uno aleatorio.
- Reproducibilidad de linajes de entrenamiento: usar `MANIFEST.json` para verificar integridad (sha256) y trazabilidad del modelo padre en experimentos replicables.
- Analisis de olvido catastrofico: evaluar como el ajuste sobre un juego por turnos afecta a las capacidades generales del modelo base Ministral 3 3B.
- Docencia y divulgacion: ilustrar un pipeline completo de SFT mas RL en un dominio acotado y de bajo coste computacional.
- Punto de partida para ablaciones: servir como inicializacion para nuevas variantes del linaje Halo sin reentrenar desde el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en FP16 para un modelo denso de 3.000 millones de parametros; alrededor de 2-3 GB en cuantizacion de 4 bits (estimacion generica, no verificada para estos checkpoints).
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: al ser checkpoints de investigacion en safetensors, requieren conversion previa para llama.cpp u Ollama; vLLM y TGI pueden cargarlos si la arquitectura coincide con la del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crater-a1-condensed-ckpts | aproximadamente 3.000 millones | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral 3 3B Base 2512 | aproximadamente 3.000 millones | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de ~3B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico pariente documentado es el modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoints de investigacion: no estan ajustados para uso general y su comportamiento fuera del dominio de Crater es incierto.
- Sin datos de evaluacion: no se publican benchmarks, registros ni elementos de evaluacion, por lo que no se puede verificar su calidad.
- Sesgos: no documentados; al heredar el modelo base, pueden persistir los sesgos de este.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio ocupa 69,3 GB por acumulacion de checkpoints por paso; conviene descargar solo las carpetas necesarias.
- No se incluye estado de optimizador, lo que impide reanudar el entrenamiento desde estos pesos.
- Sin pipeline declarado: la integracion en produccion requiere trabajo adicional de conversion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-a1-condensed-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
