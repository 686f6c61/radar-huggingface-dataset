# davidheineman/r1-1.5b-reuse-numbrix-32-questions

## Resumen

`davidheineman/r1-1.5b-reuse-numbrix-32-questions` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como `science-of-rl-data`, orientada a estudiar la reutilización de datos en el entrenamiento con refuerzo. No es un modelo de propósito general, sino un artefacto experimental de investigación.

El adaptador se ha entrenado con 4.096 respuestas sobre un conjunto de 32 preguntas del dominio Numbrix (un rompecabezas numérico tipo rejilla). La model card lo describe como "one final LoRA teacher for Numbrix", lo que sugiere que actúa como profesor en una destilación o como generador de datos para experimentos posteriores.

Su relevancia es acotada: sirve para reproducir o analizar experimentos de reutilización de datos en RL, no para despliegue productivo. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek a partir de su familia R1 y con base arquitectonica Qwen. El adaptador en si es un LoRA de PEFT, por lo que solo modifica un subconjunto de pesos de bajo rango y no altera la arquitectura del modelo subyacente.

El entrenamiento descrito en la model card es un ajuste con refuerzo sobre un pool de 32 preguntas del dominio Numbrix, con 4.096 respuestas generadas. No se detalla el algoritmo de RL concreto (PPO, GRPO u otro), la composicion del dataset, ni si hubo etapas de SFT o DPO. La etiqueta `science-of-rl-data` indica que el objetivo es estudiar como afecta la reutilizacion de datos al aprendizaje, y el calificativo "teacher" apunta a un uso como modelo profesor en un pipeline de destilacion.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen de 1,5 mil millones de parametros.
- Razonamiento paso a paso en el dominio especifico de Numbrix (resolucion de rejillas numericas).
- Razonamiento con etiquetas think, heredado del linaje DeepSeek-R1.
- Generacion de cadenas de razonamiento largas orientadas a problemas de logica.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades multimodales (vision, audio) ni multilingues especificas del adaptador.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador permite reproducir el experimento de entrenar con 32 preguntas y 4.096 respuestas para medir el efecto de la repeticion de datos en la curva de aprendizaje.
- Generacion de datos sinteticos para Numbrix: al ser un "teacher", puede emplearse para producir trayectorias de razonamiento que alimenten el entrenamiento de modelos mas pequenos o de otros adaptadores.
- Estudio de destilacion: sirve como profesor en pipelines de destilacion hacia modelos de menor capacidad, comparando la calidad de las trayectorias generadas.
- Analisis de sobreajuste en dominios estrechos: con solo 32 preguntas, es un caso de estudio util para medir memorizacion frente a generalizacion.
- Evaluacion de adaptadores LoRA: como ejemplo de adaptador pequeno (0,1 GB) sobre un base de 1,5 B, resulta practico para probar infraestructura de carga con PEFT.
- Reproducibilidad academica: permite replicar resultados de un experimento de ciencia de datos de RL sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste minimo; el modelo base de 1,5 B en FP16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el base en FP16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: carga mediante `peft` + `transformers`; para servirlo con vLLM o TGI seria necesario fusionar el adaptador con el base y exportar los pesos resultantes. llama.cpp y Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-numbrix-32-questions | Adaptador sobre 1,5 B | No disponible | LoRA experimental | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible | Modelo completo | No disponible en la informacion | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | No disponible | Modelo completo | No disponible en la informacion | Hugging Face |

La comparativa directa con alternativas carece de sentido funcional: este adaptador esta especializado en Numbrix y no compite en tareas generales. Frente al modelo base, la diferencia es el ajuste con RL sobre un dominio estrecho; frente a otros instruct de 1,5 B, la diferencia es el alcance deliberadamente limitado del entrenamiento.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: entrenado solo con 32 preguntas de Numbrix, su rendimiento fuera de ese dominio sera muy inferior al del modelo base.
- Riesgo alto de sobreajuste y memorizacion de las 32 preguntas del pool.
- Riesgo de alucinacion elevado en tareas fuera de distribucion, ya que el ajuste con RL sobre datos escasos puede degradar capacidades generales del base.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene tratar el artefacto como experimental y no productivo.
- Idiomas soportados no documentados; se asume el comportamiento del base, pero sin garantia.
- Sin datos de benchmarks ni evaluaciones publicadas, por lo que no hay evidencia cuantitativa de su calidad.
- Repositorio sin descargas ni interacciones: no hay senales de validacion por parte de la comunidad.
- Para produccion seria necesario fusionar el adaptador y validar el comportamiento, algo que la model card no documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
