# Akshay-Akula/kev-9b-mlx-bf16

## Resumen

Kev-9B MLX bf16 es un reempaquetado del modelo Kev-9B (desarrollado por jaredpalmer) para su uso nativo en Apple Silicon mediante la libreria mlx-lm. No se trata de un modelo de generacion de texto al uso: es un "decision model" construido sobre un backbone Qwen3.5-9B-Base al que se le ha incorporado un adaptador LoRA y una cabeza de puntero (pointer head) que produce probabilidades calibradas sobre registros estructurados. Este repositorio concreto, publicado por Akshay-Akula, fusiona el adaptador LoRA en los pesos base y los sirve en bf16 sin cuantizar.

El modelo cuenta con 8.953.801.728 parametros (aproximadamente 9B) y se distribuye en formato safetensors para la libreria MLX, con un tamano de repositorio de 17,9 GB. La relevancia de esta version radica en que reduce drasticamente el tiempo de carga y el consumo de memoria respecto a la ruta MLX original de Kev (que carga el LoRA por separado), manteniendo exactamente las mismas decisiones que el modelo original.

La licencia es Apache-2.0, heredada tanto del adaptador y la cabeza de Kev-9B como del modelo base Qwen3.5-9B-Base. El repositorio no registra descargas ni likes en el momento de la consulta y no declara idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con adaptador LoRA fusionado y cabeza de puntero para decision |
| Parametros totales | 8.953.801.728 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta version); el autor reporta tambien builds de 8-bit y 4-bit con MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `head.pt` en fp32 para la cabeza de puntero |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen3.5-9B-Base (revision `68c46c4b`) al que se le ha aplicado un adaptador LoRA entrenado por el proyecto Kev, fusionado en fp32 sobre CPU y redondeado una sola vez a bf16. Sobre el backbone se anade una cabeza de puntero (`head.pt`, en fp32 con su temperatura ajustada) que convierte las representaciones del modelo en probabilidades calibradas sobre registros de decision. El autor indica explicitamente que "nada fue entrenado ni cambiado": es el Kev-9B publico reempaquetado.

La innovacion tecnica de este repositorio es de empaquetado y serving, no de entrenamiento. Se incluyen dos pequenas adiciones al codigo de Kev en el directorio `code/`: un modulo `mlx_export.py` y un parche `mlx_model.patch` que lee el tamano oculto desde la normalizacion final, de modo que una tabla de embeddings cuantizada sigue dimensionando correctamente la cabeza de puntero. El backbone se carga como una carpeta mlx-lm estandar, mientras que el cargador anade la cabeza de puntero necesaria para las decisiones. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion y decision sobre registros estructurados: el modelo produce probabilidades calibradas (`model.probs`) para tareas de decision, no texto libre.
- Scoring de registros de decision: la interfaz `MLXDecisionModel` permite codificar un registro y obtener su distribucion de probabilidad.
- Integracion con el ecosistema Kev: compatible con la interfaz de serving de Kev (`kev.mlx_model.MLXDecisionModel`).
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Carga del backbone como modelo mlx-lm convencional, con la cabeza de puntero anadida por el cargador.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Clasificacion de registros en pipelines de decision: el modelo puntua registros estructurados y devuelve probabilidades calibradas, adecuado para sistemas que necesitan umbrales fiables en lugar de texto generado.
- Evaluacion de decisiones con umbrales calibrados: gracias a la temperatura ajustada de la cabeza de puntero, las probabilidades pueden usarse directamente con umbrales fijos en produccion.
- Desarrollo y prototipado en Mac con Apple Silicon: la version bf16 carga en 3,8 s con un pico de 17,5 GB en un M4 Max de 64 GB, lo que permite iterar localmente sin GPU dedicada.
- Despliegue con restricciones de memoria: la build de 8-bit recomendada por el autor reduce el pico a 9,9 GB con un solo cambio de respuesta en 300 registros, util para equipos con menos RAM unificada.
- Reproducibilidad de decisiones: al dar exactamente las mismas respuestas que la ruta MLX original de Kev, sirve para validar y auditar pipelines que ya usan Kev-9B.
- Serving de bajo coste en flotas de Mac: la reduccion de tiempo de carga (de 43,8 s a 3,8 s) y de memoria (de 30,1 GB a 17,5 GB) frente a la ruta LoRA original facilita el arranque frecuente de instancias.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta el impacto de 8-bit y 4-bit en precision y desviacion de probabilidades, util para decidir el compromiso adecuado en cada despliegue.

## Benchmarks y rendimiento

El autor publica mediciones sobre 300 registros de desarrollo limpios de decision-v7 en un M4 Max de 64 GB:

| Build | max \|dp\| vs bf16 | argmax flips | Precision | s / registro | Carga | Pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta LoRA MLX de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8-bit (recomendada) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4-bit | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 17,5 GB de pico MLX en bf16; 9,9 GB en 8-bit; 5,9 GB en 4-bit.
- Hardware de referencia: Apple M4 Max con 64 GB de memoria unificada.
- Cabe en equipos Apple Silicon con memoria unificada suficiente; en bf16 requiere al menos 18 GB libres, por lo que es viable en configuraciones de 24 GB o superiores.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta version, que esta empaquetada para MLX.
- Opciones de despliegue: mlx-lm y el cargador de Kev (`kev.mlx_export.load`), con el parche `mlx_model.patch` aplicado sobre el repositorio de Kev (probado contra `0588f85`).
- Latencia: 0,40 s por registro en bf16 y 0,38 s en 8-bit y 4-bit; el autor senala que el tiempo es practicamente identico entre builds porque el scoring es prefill ligado a computo, no a lectura de pesos.
- Tiempo de carga: 3,8 s en bf16, 1,9 s en 8-bit y 1,1 s en 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-9B MLX bf16 (este) | 8,95B | no disponible | 0,893 | Apache-2.0 | Hugging Face, MLX |
| Kev-9B ruta LoRA MLX original | 8,95B | no disponible | 0,893 | Apache-2.0 | Hugging Face, MLX |
| Kev-9B MLX 8-bit | 8,95B | no disponible | 0,891 | Apache-2.0 | Hugging Face, MLX |
| Kev-9B MLX 4-bit | 8,95B | no disponible | 0,889 | Apache-2.0 | Hugging Face, MLX |

No se dispone de informacion sobre otros modelos de decision comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: produce probabilidades de decision sobre registros, no texto libre; no debe usarse como chatbot ni para generacion.
- La cuantizacion a 4-bit altera aproximadamente 1 respuesta de cada 27 y desplaza probabilidades hasta 0,54, lo que el propio autor considera excesivo para umbrales calibrados.
- La build de 8-bit cambia 1 respuesta de cada 300; aceptable para muchos usos, pero debe validarse en cada dominio.
- Requiere aplicar un parche de codigo (`mlx_model.patch`) y un modulo adicional (`mlx_export.py`) sobre el repositorio de Kev, lo que anade complejidad de integracion.
- Dependencia de Apple Silicon y MLX: no hay evidencia de funcionamiento en CUDA u otras plataformas.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible; el modelo base Qwen3.5 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion no evaluado en la documentacion; al tratarse de un modelo de decision, el riesgo principal es de calibracion, no de invencion de contenido.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia del modelo base y del adaptador en `source-provenance.json`.
- Repositorio sin descargas ni likes y creado recientemente: no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akshay-Akula/kev-9b-mlx-bf16
- Modelo base Kev-9B: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio de codigo Kev: https://github.com/jaredpalmer/kev
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
