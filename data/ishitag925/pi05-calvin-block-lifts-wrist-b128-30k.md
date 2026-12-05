# ishitag925/pi05-calvin-block-lifts-wrist-b128-30k

## Resumen

pi05-calvin-block-lifts-wrist-b128-30k es un ajuste fino (fine-tune) de pesos completos del checkpoint base `pi05_base` de Physical Intelligence, publicado por el usuario ishitag925 en Hugging Face. Se trata de un modelo de política visomotora (vision-language-action, VLA) orientado a robótica manipulativa, especializado en una tarea muy concreta: levantar bloques de colores (rojo, azul y rosa) de una mesa en el entorno de simulación CALVIN.

El modelo parte de la arquitectura pi0.5 (π₀.₅), un transformer VLA que combina percepción visual, instrucciones en lenguaje natural y estado proprioceptivo del robot para generar secuencias de acciones. En este ajuste se emplea únicamente la cámara RGB de la muñeca (wrist camera), junto con la pose TCP de CALVIN, el estado del gripper y la instrucción textual, prescindiendo de la cámara de escena y del segundo slot de muñeca.

Es relevante como ejemplo de especialización estrecha de un modelo fundacional robótico: un dataset de solo 90 demostraciones (30 por color de bloque), 30.000 actualizaciones con batch global 128 y decaimiento coseno del learning rate de 5e-4 a 5e-5. El resultado es un checkpoint de inferencia con estadísticas de normalización incluidas en `assets/`, pensado para reproducir la tarea de pick-up en CALVIN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) basada en pi0.5 (transformer); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos de inferencia sin indicar cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones de entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint de inferencia con estadisticas de normalizacion en `assets/`; probable formato nativo de openpi, sin confirmar) |

Otros datos tecnicos: horizonte de accion (action chunk) de 50 pasos; los siete primeros canales codifican acciones cartesianas relativas de CALVIN y el comando de gripper; checkpoint base `lerobot/pi05_base`; dataset `ishitag925/calvin-block-lifts-90` (90 demostraciones, 30 por color).

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pesos completos ("full-weight fine-tune") sobre el checkpoint oficial `pi05_base` de Physical Intelligence, dentro de la familia pi0.5 de políticas VLA. La entrada combina la imagen RGB de la muñeca izquierda, la pose TCP de CALVIN, el estado del gripper y una instrucción en lenguaje natural; los slots de cámara de escena y de segunda muñeca se enmascaran u omiten. La salida es un chunk de 50 acciones, de las cuales los siete primeros canales contienen acciones cartesianas relativas de CALVIN más el comando de gripper.

El entrenamiento usa el dataset `calvin-block-lifts-90`, compuesto por 90 levantamientos de bloque sobre mesa (30 por cada color: rojo, azul y rosa), con tres instrucciones fijas en inglés ("Pick up the red block from the table.", "Pick up the blue block from the table.", "Pick up the pink block from the table."). Se realizaron 30.000 actualizaciones con batch global 128 y decaimiento coseno del learning rate de 5e-4 a 5e-5. Se publica un checkpoint cada 1.000 actualizaciones como tag descargable independiente (desde `step-001000`), la rama por defecto contiene los pesos de inferencia más recientes y `latest.json` indica el checkpoint verificado más reciente. No se documentan fases de RLHF/DPO ni innovaciones de decodificación adicionales.

## Capacidades

- Generación de acciones robóticas de manipulación (pick-up) condicionadas por imagen de muñeca, pose TCP, estado de gripper e instrucción textual.
- Ejecución de una tarea concreta: levantar bloques de tres colores (rojo, azul, rosa) de una mesa en CALVIN.
- Comprensión de instrucciones en lenguaje natural limitada al conjunto de tres frases de entrenamiento.
- Predicción de chunks de acción de 50 pasos con acciones cartesianas relativas y comando de gripper.
- Funcionamiento con una sola cámara (wrist-only), sin cámara de escena.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos en CALVIN: sirve para replicar la tarea de block lifting con cámara de muñeca y comparar contra otros ajustes del mismo checkpoint base.
- Investigación en aprendizaje por imitación con pocos datos: con solo 90 demostraciones, es un punto de partida para estudiar la especialización de modelos VLA fundacionales a tareas estrechas.
- Evaluación de políticas wrist-only: útil para medir hasta qué punto la cámara de muñeca basta para tareas de pick-up sin cámara de escena.
- Ajuste fino posterior (fine-tuning) sobre nuevas tareas de manipulación: al derivar de `pi05_base`, puede reutilizarse como inicialización para otros objetos o colores.
- Análisis de checkpoints intermedios: los tags cada 1.000 actualizaciones permiten estudiar la curva de aprendizaje y el sobreajuste con un dataset pequeño.
- Docencia y demostraciones de robótica VLA: ejemplo compacto de pipeline openpi con estadísticas de normalización incluidas para inferencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo pertenece al ecosistema openpi y usa un adaptador de acciones de CALVIN; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a políticas VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-calvin-block-lifts-wrist-b128-30k | no disponible | no disponible | Pick-up de bloques en CALVIN (wrist-only) | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | Política VLA fundacional base | no disponible | Hugging Face (checkpoint base) |
| Otros ajustes CALVIN de pi0.5 | no disponible | no disponible | Tareas CALVIN diversas | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo reconoce tres instrucciones y tres colores de bloque; fuera de ese dominio no hay garantía de comportamiento.
- Entrenado únicamente con cámara de muñeca; no usa cámara de escena ni segunda muñeca, lo que limita la percepción global de la escena.
- Dataset muy pequeño (90 demostraciones), con riesgo alto de sobreajuste y baja generalización a nuevas posiciones, iluminación u objetos.
- Licencia no disponible: no puede confirmarse el uso comercial; además hereda las condiciones del checkpoint base `lerobot/pi05_base`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en CALVIN más allá de la descripción del autor.
- Requiere el adaptador de acciones de CALVIN y las estadísticas de normalización de `assets/`; un uso incorrecto de estas produce acciones inválidas.
- Sin datos de sesgos, alucinación en lenguaje o limitaciones idiomáticas; las instrucciones de entrenamiento están en inglés.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ishitag925/pi05-calvin-block-lifts-wrist-b128-30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ishitag925/calvin-block-lifts-90
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
