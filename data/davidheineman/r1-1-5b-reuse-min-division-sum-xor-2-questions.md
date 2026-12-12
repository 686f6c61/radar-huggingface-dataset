# davidheineman/r1-1.5b-reuse-min-division-sum-xor-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador ha sido desarrollado por el usuario davidheineman en el contexto de un experimento de "science-of-rl-data" (ciencia de los datos para aprendizaje por refuerzo), y su nombre tecnico ("reuse-min-division-sum-xor-2-questions") indica que se ha entrenado sobre una tarea concreta de aritmetica y logica (minimo, division, suma, XOR) con un pool de solo dos preguntas.

El objetivo del trabajo no es producir un modelo de proposito general, sino estudiar como se comporta el reuso de datos durante el entrenamiento por refuerzo: el adaptador se ha entrenado durante 4.096 respuestas sobre un conjunto minimo de dos preguntas, lo que permite analizar fenomenos de memorizacion, sobreajuste y generalizacion en regimenes de datos muy reducidos. Se describe como "un LoRA teacher final" para esa tarea, es decir, un adaptador de referencia destinado a experiments de destilacion o comparacion.

Por su naturaleza, es un artefacto de investigacion de nicho, no un modelo listo para produccion. Su relevancia es metodologica: sirve para quienes estudian el papel de la reutilizacion de datos en RLHF/RLVR y necesitan puntos de comparacion controlados sobre un modelo pequeno y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (base: DeepSeek-R1-Distill-Qwen-1.5B, familia Qwen2.5) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el conteo exacto) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2.5 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo R1. Sobre esa base se aplica un adaptador LoRA (PEFT), que congela los pesos originales e introduce matrices de bajo rango entrenables en las capas de atencion y/o feed-forward, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto (0,1 GB en el repositorio).

El entrenamiento se ha realizado con aprendizaje por refuerzo sobre una tarea de aritmetica y logica ("min division sum xor") con un pool de solo dos preguntas y 4.096 respuestas generadas. El nombre del repositorio sugiere un diseno experimental de reuso de datos: se repiten las mismas dos preguntas muchas veces para observar como evoluciona la politica del modelo. No se documentan en la informacion disponible el algoritmo de RL concreto (PPO, GRPO, DPO u otro), la composicion del dataset, ni hiperparametros como rango LoRA, alpha o tasa de aprendizaje.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B, que incorpora cadenas de razonamiento (etiquetas think) heredadas de la destilacion de R1.
- Resolucion de tareas aritmeticas y logicas del tipo "min division sum xor", que es el dominio especifico sobre el que se ha entrenado el adaptador.
- Razonamiento multi-paso, gracias a la capacidad del modelo base de generar trazas de pensamiento antes de la respuesta.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para este adaptador (el modelo base Qwen2.5 tiene cierta capacidad, pero no se garantiza tras el ajuste).
- Capacidades de agente: no documentadas.
- Capacidades multilingues: no disponibles; el adaptador no declara idiomas.
- Capacidad especial: el adaptador esta disenado como "teacher" para experimentos de destilacion o comparacion en estudios de reuso de datos.

## Casos de uso

- Investigacion sobre reuso de datos en RL: el adaptador sirve como punto de referencia controlado para medir como 4.096 respuestas sobre solo dos preguntas afectan a la politica del modelo, comparandolo con adaptadores entrenados con pools mayores.
- Estudios de sobreajuste y memorizacion: al estar entrenado sobre un conjunto minimo, permite analizar curvas de memorizacion frente a generalizacion en tareas aritmeticas.
- Destilacion de profesores: al describirse como "LoRA teacher", puede usarse para generar respuestas de referencia que luego se destilen en modelos mas pequenos o en otros adaptadores.
- Reproduccion de experimentos de ciencia del RL: el repositorio es pequeno (0,1 GB) y facil de cargar con PEFT, lo que facilita replicar el pipeline en entornos academicos.
- Evaluacion de tecnicas de RL sobre modelos de 1,5B: sirve para probar algoritmos de refuerzo en un modelo que cabe en una sola GPU consumer, reduciendo costes frente a modelos mayores.
- Analisis de degradacion de capacidades generales: permite estudiar cuanto olvida el modelo base (razonamiento general, codigo, matematicas) tras un ajuste intensivo sobre una tarea estrecha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision completa (fp16/bf16) ocupa aproximadamente 3 GB de pesos; el adaptador LoRA anade una cantidad marginal. En cuantizacion de 4 bits el modelo base puede ocupar en torno a 1 GB, aunque no se documentan cuantizaciones especificas para este adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento o evaluacion por lotes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: carga mediante transformers + peft (como indica la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp si se fusiona el adaptador, aunque no se documenta el proceso de fusion en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1,5B + LoRA | no disponible | LoRA de investigacion | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo base denso | no disponible en esta ficha | Hugging Face (modelo publico de referencia) |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Modelo denso instruido | no disponible en esta ficha | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen2.5 por ser el origen arquitectonico; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Entrenado sobre un pool de solo dos preguntas: altisimo riesgo de sobreajuste y de respuestas degeneradas fuera del dominio "min division sum xor".
- Sesgos conocidos: no documentados; hereda los del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: elevado fuera del dominio de entrenamiento, dado el ajuste intensivo sobre una tarea estrecha.
- Limitaciones de contexto e idioma: no se declaran idiomas ni longitud de contexto para el adaptador; el comportamiento multilingue no esta garantizado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Caveat para produccion: es un artefacto de investigacion con 0 descargas y 0 likes; no esta pensado para uso en produccion ni para tareas generales.
- Requiere cargar el modelo base por separado; el repositorio solo contiene el adaptador LoRA (0,1 GB).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://huggingface.co/docs/peft
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
