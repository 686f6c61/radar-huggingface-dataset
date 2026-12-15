# minodori/so101_tomato_act

## Resumen

`so101_tomato_act` es una política de control robótico basada en ACT (Action Chunking Transformer) publicada por el usuario minodori en Hugging Face. No es un modelo de lenguaje: es un checkpoint de imitación entrenado con la librería LeRobot (versión 0.6.1) para que un brazo robótico SO-101 recoja un tomate de PLA de 50 mm y lo deposite en un contenedor.

El modelo se entrenó sobre el dataset `minodori/so101_tomato`, que contiene 60 episodios teleoperados (6 posiciones del tomate, 10 episodios por posición), y corresponde al checkpoint del paso 20.000. El autor reporta una tasa de éxito en robot real de 8/18 (6 posiciones por 3 intentos), lo que lo sitúa como una línea base ("round 1, baseline demonstrations") dentro de una serie de experimentos documentados en su repositorio de GitHub.

Su relevancia es acotada pero útil: es un ejemplo reproducible de extremo a extremo de entrenamiento y despliegue de una política de manipulación con LeRobot, con entradas multimodales (estado articular y dos cámaras de distinta resolución) y con notas de laboratorio públicas que documentan condiciones de despliegue y análisis de sesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación por chunking de acciones: un transformer codifica las observaciones (imágenes y estado propioceptivo) y decodifica un bloque de acciones futuras, lo que reduce el error de acumulación típico de las políticas paso a paso. En este caso las entradas son `observation.state` (6 dimensiones), `observation.images.top` a 1280x720 y `observation.images.wrist` a 640x480.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 60 episodios teleoperados del dataset `minodori/so101_tomato` (6 posiciones del tomate x 10 episodios). El checkpoint publicado corresponde al paso 20.000. No se dispone de información sobre número total de tokens, composición del dataset más allá de lo indicado, ni sobre uso de RLHF o DPO (no aplica a este tipo de política). El autor menciona que su comparativa con políticas de difusión requiere un parche local de LeRobot para apilar cámaras de resoluciones distintas, disponible en el repositorio de GitHub.

## Capacidades

- Control robótico de manipulación: recogida de un tomate de PLA de 50 mm y depósito en un contenedor con el brazo SO-101.
- Política de imitación multimodal: consume estado articular (6 valores) y dos flujos de imagen (cámara superior y cámara de muñeca).
- Generación de chunks de acciones con ensamblado temporal (coeficiente de ensemble temporal 0,01 en despliegue).
- Restricciones de despliegue integradas: límite de paso del brazo de 10 grados y de la pinza de 40, con 35 s por intento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de robótica, no de lenguaje.

## Casos de uso

- Recogida y clasificación de objetos pequeños en laboratorio: el modelo ejecuta la secuencia completa de aproximación, agarre y depósito del tomate sobre el SO-101, con una tasa de éxito medida de 8/18 en robot real, adecuada para validar pipelines de imitación antes de escalar datos.
- Línea base para comparación de algoritmos: al estar documentado como "round 1, baseline demonstrations", sirve para medir la mejora de políticas posteriores (por ejemplo, difusión) sobre el mismo dataset y condiciones de despliegue.
- Reproducción de experimentos de LeRobot: el checkpoint y el dataset permiten reproducir el entrenamiento con LeRobot 0.6.1 y verificar el efecto del paso 20.000 y del ensamblado temporal.
- Evaluación de robustez posicional: al cubrir 6 posiciones del tomate con 10 episodios cada una, permite analizar el sesgo posicional y la generalización espacial de la política, tal como documenta el autor en su análisis de sesgo.
- Integración en pipelines de investigación de manipulación: el formato safetensors y la librería LeRobot facilitan cargar la política en scripts de evaluación con cámaras de distinta resolución (aplicando el parche indicado).
- Docencia y formación en robótica de imitación: es un caso completo y pequeño (repo de 0,2 GB) para enseñar el ciclo teleoperación, entrenamiento ACT y despliegue con ensamblado temporal.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la tasa de éxito en robot real:

| Metrica | Valor |
|---|---|
| Exito en robot real | 8/18 (6 posiciones x 3 intentos) |
| Checkpoint | paso 20.000 |
| Ensamblado temporal | coeficiente 0,01 |
| Limite de paso del brazo | 10 grados |
| Limite de pinza | 40 |
| Tiempo por intento | 35 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,2 GB, lo que sugiere que el checkpoint es pequeño y probablemente cabe en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repo (0,2 GB) es plausible, pero no hay dato oficial.
- Opciones de despliegue: LeRobot 0.6.1 (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el autor indica 35 s por intento de recogida y depósito en el despliegue evaluado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El autor menciona políticas de difusión como alternativa en su repositorio, pero no se incluyen cifras de comparación en la model card ni en los metadatos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_tomato_act | 51.668.614 | no disponible | 8/18 en robot real | Apache 2.0 | Hugging Face (LeRobot) |
| Alternativas de difusión | no disponible | no disponible | no disponible | no disponible | mencionadas en el repo del autor |

## Limitaciones y advertencias

- Tasa de éxito moderada: 8/18 en robot real, insuficiente para producción sin mejoras o más datos.
- Dataset pequeño: 60 episodios y 6 posiciones del tomate; la generalización a otras posiciones, objetos o iluminación no está demostrada.
- Sesgo posicional documentado por el autor (análisis de sesgo en `docs/SO101_SUMMARY.md`).
- Dependencia de condiciones de despliegue concretas: ensamblado temporal 0,01, límite de paso 10 grados, pinza 40 y 35 s por intento; cambiar estos parámetros puede alterar el rendimiento.
- Requiere un parche local de LeRobot para apilar cámaras de distinta resolución si se compara con políticas de difusión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo está entrenado para una tarea y un hardware específicos (SO-101), por lo que su uso fuera de ese contexto no está validado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/minodori/so101_tomato_act
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato
- Repositorio de código, notas de laboratorio y análisis: https://github.com/minodori/so101-tomato-act-dp
