# KaiLxxxxx/act_so101_orange_car

## Resumen

`KaiLxxxxx/act_so101_orange_car` es una política de imitación basada en ACT (Action Chunking Transformer) publicada en LeRobot para el brazo robótico SO-101. Resuelve una tarea concreta de manipulación: coger un coche de juguete naranja y colocarlo sobre un papel blanco, a partir de dos cámaras RGB de 640x480 (vista cenital `front` y vista `wrist`) y las posiciones articulares del brazo.

El modelo se entrenó desde cero con LeRobot sobre demostraciones generadas de forma autónoma por un experto programado, no por teleoperación humana. Produce bloques (chunks) de objetivos articulares a 30 Hz. Los pesos suman 51.668.614 parámetros y el repositorio ocupa 0,2 GB en formato safetensors.

Su relevancia actual es acotada pero ilustrativa: es un caso reproducible de aprendizaje por imitación desde cero en robótica de bajo coste, con evaluación en robot real (6/6 aciertos en política v3, con un intervalo de confianza del 95% de 61% a 100%) y código abierto bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), transformer de aprendizaje por imitación; arquitectura interna detallada no disponible |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no opera sobre contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es un modelo de política viso-motora que predice fragmentos de acciones futuras (chunks) en lugar de una única acción por paso, lo que reduce el error de acumulación en tareas de manipulación. En este caso, las entradas son dos cámaras RGB de 640x480 (cámara cenital `front` y cámara en la muñeca `wrist`) junto con las posiciones articulares, y la salida son chunks de objetivos articulares emitidos a 30 Hz.

El entrenamiento se realizó desde cero con LeRobot sobre un conjunto de demostraciones recogidas de forma autónoma por un experto programado. La política v3 se entrenó con 136 demostraciones; el dataset publicado es una versión posterior y depurada (80 de aquellas más 53 nuevas) que se usó para la v4. No se documentan en la información disponible procesos de RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación para una tarea única: recoger un coche de juguete naranja y depositarlo sobre un papel blanco.
- Fusión de dos vistas RGB (cenital y muñeca) más estado articular como entrada sensorial.
- Predicción de chunks de objetivos articulares a 30 Hz, orientada a control continuo de un brazo SO-101.
- Aprendizaje puro por imitación desde demostraciones, sin teleoperación humana durante la recogida de datos.
- Evaluación automática del éxito mediante vídeo cenital (el coche debe reposar sobre el papel y permanecer allí mientras el brazo se retira).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de una celda de pick-and-place con un brazo SO-101: la política ejecuta la secuencia completa de recogida y colocación a 30 Hz usando las dos cámaras como única percepción.
- Investigación en aprendizaje por imitación con datasets sintéticos: el flujo de un experto programado generando demostraciones permite estudiar la brecha entre datos autónomos y datos de teleoperación humana.
- Validación de pipelines de LeRobot y del formato de políticas ACT: sirve como referencia reproducible para depurar entrenamiento, evaluación automática de éxito y despliegue en hardware SO-101.
- Prototipado académico de bajo coste: 51,7 millones de parámetros y 0,2 GB de pesos permiten experimentar en hardware modesto con tareas de manipulación sencillas.
- Base para técnicas de adaptación de dominio: el autor documenta resultados con nuevas posiciones de cámara y papel (v4: 16/20, IC 95% 58%-92%), lo que permite estudiar la sensibilidad del modelo a cambios de layout.
- Demostración educativa de evaluación estadística en robótica: la card detalla tamaños de muestra, criterios de parada y intervalos de confianza, útil para enseñar buenas prácticas de evaluación en robot real.
- Reutilización como punto de partida para tareas de colocación sobre superficies: sustituyendo dataset y expert programado, la misma receta ACT/LeRobot es aplicable a objetos y destinos similares.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| Política v3, robot real | 6/6 éxitos (100%, IC 95% 61%-100%) | Run planificado a 20 ensayos y detenido tras 6 |
| Política v3, run previo de 20 ensayos | 16/20 | No se usa como resultado: en los 4 fallos el reset programado dejó el coche parcialmente sobre el papel |
| Política v4, nueva posición de cámara y papel | 16/20 (IC 95% 58%-92%) | v3 no fue probada con ese layout |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de robótica).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros en safetensors y un repositorio de 0,2 GB, el modelo es pequeño, pero no se documenta el consumo real ni el de las dos cámaras RGB de 640x480.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la información disponible.
- Cabe en GPU de consumo: no disponible como dato explícito, aunque el tamaño de los pesos (0,2 GB) es reducido.
- Opciones de despliegue: librería LeRobot (formato safetensors, pipeline `robotics`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: la política emite chunks de objetivos articulares a 30 Hz; no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para SO-101) ni datos de otros repositorios.

## Limitaciones y advertencias

- Tarea única y muy específica: solo se ha evaluado en "coger el coche de juguete naranja y colocarlo sobre el papel blanco".
- Generalización espacial limitada: la política v3 nunca se probó con el papel en otra posición distinta de la habitual; la v4, con nueva posición de cámara y papel, obtuvo 16/20 (IC 95% 58%-92%).
- Evaluación con tamaños de muestra pequeños: el resultado principal de v3 (6/6) procede de un run planificado a 20 ensayos y detenido tras 6, lo que se refleja en un intervalo de confianza amplio (61%-100%). Un run anterior de 20 ensayos (16/20) se descarta por un defecto en el reset programado.
- Dependencia del protocolo de evaluación: el criterio de éxito se deriva automáticamente del vídeo cenital (el coche debe estar sobre el papel y permanecer allí mientras el brazo se aleja); cambios en el protocolo o en la iluminación pueden alterar la medición.
- Riesgo de alucinación en el sentido de errores de ejecución física: no existe garantía de éxito fuera de la distribución de demostraciones, especialmente con objetos distintos, cambios de layout o perturbaciones.
- Sesgos conocidos: no disponible. No se documentan sesgos de percepción ni análisis de fallos más allá de los cuatro fallos atribuidos al reset programado.
- Idiomas: no aplica; el modelo no procesa lenguaje.
- Uso comercial: la licencia Apache-2.0 permite uso comercial y modificación, con las obligaciones de atribución y aviso de licencia que establece la propia licencia. No se detallan restricciones adicionales.
- Caveat de producción: el dataset publicado (80 demostraciones más 53 nuevas) corresponde a la versión usada para v4, no a las 136 demostraciones con las que se entrenó v3; los resultados citados de v3 y del repositorio pueden no corresponderse con los pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaiLxxxxx/act_so101_orange_car
- Código: https://github.com/KaneLiX/so101-orange-car
- Dataset: https://huggingface.co/datasets/KaiLxxxxx/so101_orange_car
