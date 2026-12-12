# adamlizerbram/laya-highway

## Resumen

Laya-highway es un ajuste fino del modelo Laya (convaiinnovations/laya) realizado por adamlizerbram como proyecto final del curso CS 654 de aprendizaje por refuerzo. El modelo resuelve dos tareas sobre una descripcion textual del entorno de conduccion `highway-fast-v0` de highway-env: clasificar si una accion propuesta es segura o insegura (pregunta `noul`) y seleccionar la accion legal mas segura que mantenga progreso (pregunta `choice`). El checkpoint se publica como pesos en formato safetensors y se carga mediante la libreria `laya` (version 0.4.30 o superior).

La relevancia del modelo es doble. Por un lado, sirve como escudo de seguridad (safety shield) para un agente DQN entrenado con Stable-Baselines3: consultando la probabilidad de inseguridad antes de ejecutar una accion, el DQN de 3M de pasos reduce su tasa de colisiones del 14% al 9% en la evaluacion. Por otro lado, demuestra que un modelo de lenguaje pequeno ajustado con etiquetas generadas por simulacion puede alcanzar una precision del 94,7% en la tarea de seguridad y del 89,1% en la de seleccion de accion, con una calibracion excelente (ECE de 0,025 y 0,048 respectivamente).

El modelo base Laya es un modelo de lenguaje orientado a decisiones y razonamiento sobre estados descritos en texto. El ajuste fino se realizo en una A100 con 4 epocas, 16.805 elementos de entrenamiento y 400 de calibracion, usando el objetivo `rlcd` y escalado de temperatura con T = 5,0. La licencia es Apache 2.0 y el repositorio ocupa 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje (base: convaiinnovations/laya), ajustado para clasificacion binaria de seguridad y seleccion de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo consume un formato de texto fijo en ingles tecnico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de carga | laya (>= 0.4.30 para `laya-train`) |
| Modelo base | convaiinnovations/laya |
| Tamano del repositorio | 0,8 GB |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo parte de Laya, un modelo de lenguaje que responde a preguntas sobre un estado descrito en texto. Sobre esa base se realiza un ajuste fino supervisado con el objetivo `rlcd` de la herramienta `laya-train`, usando `--shuffle-options` y un tamano de lote efectivo de 64 durante 4 epocas. El entrenamiento se ejecuto en una GPU A100 y se aplico escalado de temperatura con T = 5,0, ajustado por separado para cada tipo de pregunta, con el fin de calibrar las probabilidades de salida.

Las etiquetas no provienen de humanos sino de simulacion. Para cada estado visitado y cada accion legal, una copia del simulador aplica la accion y mantiene carril y velocidad durante dos pasos adicionales. Una accion se marca como insegura si la copia colisiona o si el hueco en el mismo carril cae por debajo de 5 metros. La etiqueta de accion es la accion segura con mayor progreso hacia delante. Los episodios de entrenamiento usan semillas 0-299, los de validacion 10000-10049 y los de evaluacion 100000 en adelante, nunca vistos durante el entrenamiento ni el ajuste. El conjunto resultante contiene 16.805 elementos de entrenamiento y 400 de calibracion.

## Capacidades

- Clasificacion de seguridad: dada una descripcion textual del entorno y una accion propuesta, devuelve una probabilidad de que la accion provoque una colision o un hueco inferior a 5 metros en los proximos 3 segundos.
- Seleccion de accion: elige la accion legal mas segura que mantenga buen progreso, actuando como politica de conduccion por si sola.
- Calibracion de probabilidades: el 99% de las predicciones de inseguridad caen por debajo de 0,1 o por encima de 0,9, con ambos grupos bien calibrados.
- Integracion como escudo de seguridad: la probabilidad de inseguridad puede usarse como filtro previo a la ejecucion de acciones de otro agente (por ejemplo, un DQN).
- Procesamiento de descripciones de estado en un formato de texto fijo, no de observaciones crudas del simulador.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo esta disenado para un formato de texto concreto.

## Casos de uso

- Escudo de seguridad para agentes de aprendizaje por refuerzo: antes de ejecutar la accion elegida por un DQN, se consulta la probabilidad de inseguridad y se bloquea o sustituye la accion si supera un umbral (0,50 en el experimento del autor). En la evaluacion, esto redujo la tasa de colisiones del 14% al 9% con una velocidad media de 24,80 m/s.
- Politica de conduccion autonoma en simulacion: usar directamente la respuesta `choice` como politica de conduccion en `highway-fast-v0`, adecuada para prototipos y comparaciones con agentes clasicos.
- Evaluacion comparativa de algoritmos de RL: emplear el modelo como juez de seguridad para medir la calidad de las acciones de otros agentes (DQN, PPO, etc.) en entornos de trafico simulado.
- Generacion de datos etiquetados de seguridad: el pipeline de simulacion descrito puede replicarse para producir etiquetas de seguridad a gran escala y entrenar o validar otros modelos.
- Investigacion en calibracion de modelos de lenguaje: el ajuste de temperatura por tipo de pregunta y los resultados de ECE (0,303 a 0,025 en seguridad) sirven como referencia metodologica para tareas de clasificacion binaria con modelos de lenguaje.
- Docencia y proyectos academicos: el repositorio incluye checkpoints DQN de 20k y 3M de pasos, semillas y resultados de evaluacion, lo que facilita reproducir el experimento completo en un curso de aprendizaje por refuerzo.
- Analisis de riesgo en entornos de simulacion de trafico: consultar la probabilidad de inseguridad para estudiar que configuraciones de trafico o velocidades generan mas riesgo, sin necesidad de desplegar el agente completo.

## Benchmarks y rendimiento

Resultados de validacion del ajuste fino (antes y despues):

| Pregunta | Elementos | Precision | ECE |
|---|---:|---:|---:|
| Seguridad (`noul`) | 2.754 | 0,503 → 0,947 | 0,303 → 0,025 |
| Accion (`choice`) | 697 | 0,144 → 0,891 | 0,586 → 0,048 |

Resultados de evaluacion del DQN en `highway-fast-v0` (semillas 100000-100099, no usadas en entrenamiento):

| Checkpoint | Episodios | Tasa de colision | Velocidad media (m/s) | Recompensa media |
|---|---:|---:|---:|---:|
| `dqn_20k/` (media de 5 semillas) | 500 | 31% ± 19% | 23,53 | 20,23 |
| `dqn_3m/` | 100 | 14% ± 7% | 28,89 | 26,46 |
| `dqn_3m/` + escudo Laya (umbral 0,50) | no disponible | 9% | 24,80 | no disponible |

El intervalo de confianza del 95% se calcula entre semillas para `dqn_20k/` y entre episodios para `dqn_3m/`. El autor indica que el 6,2% de las acciones realmente inseguras reciben una puntuacion inferior a 0,1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que sugiere que el modelo puede cargarse en GPU consumer con memoria suficiente, pero no se publican cifras de VRAM ni de cuantizacion.
- GPU de entrenamiento: el autor uso una A100 para el ajuste fino con `laya-train`.
- GPU recomendadas para inferencia: no disponibles; por el tamano del checkpoint (0,8 GB) es probable que quepa en tarjetas consumer como RTX 3060 o superiores, aunque no se confirma.
- Opciones de despliegue: la libreria `laya` (funcion `laya.load`) es el metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-highway | no disponible | no disponible | Clasificacion de seguridad y seleccion de accion en highway-env | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | no disponible | no disponible | Razonamiento y decision sobre estados en texto | no disponible | Hugging Face |
| DQN 3M (Stable-Baselines3, incluido en el repo) | MLP 256x256 | no aplica | Politica de conduccion en highway-fast-v0 | no disponible (codigo del proyecto) | Incluido en el repositorio |

No se dispone de datos publicados de otros modelos comparables en la misma tarea especifica de escudo de seguridad para highway-env.

## Limitaciones y advertencias

- Las etiquetas imitan una regla de mirada hacia delante de 3 segundos, no a un conductor optimo; el modelo hereda las limitaciones de esa regla.
- `highway-fast-v0` usa fisica gruesa a 5 Hz, por lo que las decisiones del modelo no reflejan dinamica vehicular realista.
- El modelo lee un formato de texto fijo; descripciones de estado con otra estructura quedan fuera de distribucion y pueden degradar la precision.
- El 6,2% de las acciones realmente inseguras reciben una probabilidad inferior a 0,1, lo que implica falsos negativos en el escudo de seguridad.
- No se documentan sesgos demograficos ni linguisticos, pero al entrenarse solo con simulacion no se han evaluado sesgos en dominios reales.
- Riesgo de alucinacion: no evaluado; el modelo responde a preguntas cerradas sobre un estado textual, pero no se han publicado pruebas de robustez ante entradas adversariales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `convaiinnovations/laya` puede tener condiciones adicionales que no se detallan en la informacion disponible.
- Es un artefacto de proyecto academico (CS 654) sin mantenimiento garantizado ni validacion en produccion.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita su uso fuera del formato previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamlizerbram/laya-highway
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto (codigo, pipeline y resultados): https://github.com/adamlizerbram/CS654-Final-Project
- Entorno highway-env: https://highway-env.farama.org/
- Guia de inicio rapido de highway-env: https://highway-env.farama.org/quickstart
