# aymous/qwen3-4b-undoable-sft-v1-merged

## Resumen

qwen3-4b-undoable-sft-v1-merged es un modelo intermedio publicado por el usuario aymous dentro de su participacion en la competicion White Circle Halo. Se trata de Qwen/Qwen3-4B-Instruct-2507 tras una etapa de ajuste fino supervisado (SFT) mediante LoRA, con los adaptadores fusionados en los pesos base. No es un modelo final: sirve como punto de partida sobre el que se entrena despues una etapa de GRPO dentro del pipeline del modelo definitivo Undo-able-4B.

El modelo conserva la arquitectura y el tamano del Qwen3-4B-Instruct-2507 original, con 4.022.468.096 parametros en formato safetensors y un repositorio de 8,1 GB. Su relevancia es acotada: resulta util para quien quiera reproducir o auditar el pipeline de entrenamiento del autor, o reutilizar la etapa SFT como base para su propio ajuste con RL, pero no esta pensado como modelo de proposito general para produccion.

La informacion publicada es escasa: la model card se limita a describir el rol del checkpoint en el pipeline y no detalla datos de entrenamiento, composicion del dataset SFT ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base, el autor aplico un ajuste fino supervisado con LoRA sobre el dataset aymous/Undo-able-sft y posteriormente fusiono los adaptadores en los pesos del modelo, generando este checkpoint intermedio. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de LoRA (rango, alpha, modulos objetivo) ni hiperparametros del SFT.

La etapa siguiente del pipeline del autor es un entrenamiento con GRPO (Group Relative Policy Optimization), una variante de RL con recompensas verificables, que se aplica sobre este modelo para producir el checkpoint final Undo-able-4B. No se documentan innovaciones arquitectonicas propias: el checkpoint mantiene la arquitectura del modelo base sin modificaciones estructurales.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo y resolucion de problemas matematicos, en la medida en que lo soporte la base.
- Capacidad de seguir instrucciones, reforzada por la etapa SFT.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado para este checkpoint; depende de la configuracion heredada del modelo base.

## Casos de uso

- Reproduccion de pipelines de ajuste: sirve como punto de partida documentado para aplicar GRPO u otras tecnicas de RL sobre un modelo ya sometido a SFT, replicando el flujo del autor.
- Investigacion en RLHF/RLVR: util para estudiar como afecta una etapa de SFT con LoRA fusionada a la dinamica posterior de entrenamiento con recompensas verificables.
- Ajuste fino adicional: al estar en safetensors y con licencia Apache 2.0, puede emplearse como base para un SFT propio en dominios especificos sin partir del modelo original.
- Evaluacion comparativa de etapas: permite medir la diferencia de comportamiento entre el Qwen3-4B-Instruct-2507 original y la version tras SFT, aislando el efecto de esa etapa.
- Experimentacion academica con presupuesto reducido: sus 4.000 millones de parametros permiten entrenar y evaluar en una unica GPU de gama alta, lo que facilita iterar sobre tecnicas de alineamiento.
- Prototipado de asistentes conversacionales en local: para pruebas de concepto donde no se requiera el modelo final, puede desplegarse con llama.cpp u Ollama en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas memoria para el contexto y el runtime.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB, aunque no se confirma que existan cuantizaciones publicadas de este checkpoint.
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia en precision completa; RTX 4090 o RTX 3090 para inferencia en fp16 y ajuste fino con LoRA.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 16-24 GB en precision completa.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio al tratarse de un transformer denso estandar en safetensors, aunque no se documenta soporte verificado para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3-4b-undoable-sft-v1-merged | 4.022.468.096 | no disponible | Apache 2.0 | Checkpoint intermedio tras SFT con LoRA fusionada |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4.000 millones | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base oficial; checkpoint final de instrucciones |
| aymous/Undo-able-4B | no disponible | no disponible | no disponible | Modelo final del autor tras la etapa GRPO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: su calidad esta limitada por la etapa SFT y no incorpora el ajuste con GRPO del modelo Undo-able-4B.
- La model card no documenta el dataset de SFT, por lo que se desconocen posibles sesgos introducidos en esa etapa.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no especificados; el comportamiento multilingue depende del modelo base y puede degradarse tras el SFT.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset utilizado en el ajuste antes de un uso comercial.
- No hay evidencia publicada de soporte de tool calling, agentes o modo thinking para este checkpoint concreto.
- El numero de descargas (90) y la ausencia de likes indican una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aymous/qwen3-4b-undoable-sft-v1-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de SFT: https://huggingface.co/datasets/aymous/Undo-able-sft
- Modelo final del autor: https://huggingface.co/aymous/Undo-able-4B
- Writeup del proyecto: https://huggingface.co/spaces/aymous/Undo-able-4B
