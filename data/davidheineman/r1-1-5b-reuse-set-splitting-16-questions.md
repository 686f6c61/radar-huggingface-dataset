# davidheineman/r1-1.5b-reuse-set-splitting-16-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros destilado de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre la ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data), concretamente un estudio sobre reutilizacion de datos y particion de conjuntos, y esta etiquetado como "One final LoRA teacher for Set splitting, trained for 4,096 responses with a 16-question pool".

El modelo no es un modelo generalista de proposito comercial, sino un artefacto experimental: un "teacher" LoRA entrenado con un pool de solo 16 preguntas y 4.096 respuestas, orientado a la tarea de "Set splitting". Su relevancia es metodologica: sirve para estudiar como influye la reutilizacion de datos y la particion de conjuntos en el entrenamiento con RL, no para despliegue en produccion.

El repositorio es de tamano reducido (0,1 GB), no registra descargas ni likes, y no declara licencia ni idiomas soportados. La informacion disponible sobre arquitectura interna, datos de entrenamiento y evaluacion es muy limitada, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en el repo) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de la comunidad) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo base denso de tipo transformer decoder-only con 1.500 millones de parametros, resultado de destilar el razonamiento de DeepSeek-R1 en la familia Qwen. El adaptador en si es un LoRA de bajo rango gestionado mediante la libreria PEFT, por lo que conserva la arquitectura del base y solo anade matrices de bajo rango entrenables.

Segun la model card, el adaptador se entreno como "teacher" LoRA para la tarea de Set splitting, con 4.096 respuestas generadas a partir de un pool de 16 preguntas. Este diseno corresponde a un experimento controlado de reutilizacion de datos (data reuse) y particion de conjuntos (set splitting) dentro de la linea de investigacion science-of-rl-data. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con recompensas verificables mas alla del etiquetado "reinforcement-learning".

## Capacidades

- Generacion de texto condicionada al adaptador, orientada a la tarea especifica de Set splitting.
- Razonamiento de tipo "thinking" heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B (etiquetas think).
- Capacidad de actuar como "teacher" en pipelines de destilacion o generacion de datos sinteticos para RL.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el base puede abordar razonamiento, pero el adaptador no lo declara.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como teacher para estudiar como afecta reutilizar las mismas 16 preguntas con 4.096 respuestas al rendimiento del estudiante, comparando con variantes de particion de conjuntos.
- Generacion de datos sinteticos para Set splitting: se usa para producir trazas de razonamiento etiquetadas que alimenten el entrenamiento de modelos mas pequenos en esa tarea concreta.
- Ablaciones metodologicas: al ser un artefacto controlado, permite aislar el efecto del tamano del pool de preguntas frente al numero de respuestas en experimentos de RL.
- Reproducibilidad de experimentos: investigadores pueden cargar el adaptador con PEFT y transformers para replicar los resultados del estudio science-of-rl-data.
- Estudio de sobreajuste por reutilizacion: con solo 16 preguntas, es un caso util para medir memorizacion y sobreajuste en entrenamiento con RL.
- Docencia y formacion: ejemplo practico de como entrenar y cargar un adaptador LoRA sobre un modelo de razonamiento de 1,5B para una tarea acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision completa (fp16) requiere aproximadamente 3 GB; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade una sobrecarga minima (repo de 0,1 GB).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090; en entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion.
- Opciones de despliegue: transformers + PEFT (metodo indicado en la model card); cuantizacion y despliegue con llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el base o convertir los pesos, aunque no se documenta en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-set-splitting-16-questions) | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5B | no disponible en esta ficha | no disponible | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA de la linea science-of-rl-data | 1,5B (base) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta pensado para uso en produccion ni para tareas generales.
- Entrenado con un pool de solo 16 preguntas y 4.096 respuestas, lo que implica un riesgo alto de sobreajuste y memorizacion de esas preguntas.
- Sesgos conocidos: no disponibles; al heredar el base, puede reproducir sesgos del modelo DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el adaptador no lo mitiga y puede amplificarlo en dominios fuera de Set splitting.
- Limitaciones de contexto e idioma: no declaradas; dependen del base y no se documentan en el repo.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de reproducibilidad.
- El adaptador requiere cargar el modelo base con PEFT; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
