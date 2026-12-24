# cagataydev/microduck-arena-night-shift

## Resumen

Night Shift es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para el evento "6 m Sock Heist" de MicroDuck Arena, una competición de simulación de robótica impulsada por Pollen Robotics. El modelo lo publica el usuario cagataydev y se distribuye como un fichero ONNX de 0,0 GB de tamaño de repositorio, pensado para ejecutarse exclusivamente en simulación.

La tarea consiste en esprintar cuando el semáforo está en verde, frenar cuando el "gigante" gira y permanecer inmóvil durante la fase de congelación, gestionando cualquier secuencia de luces con un único controlador entrenado. En la evaluación oficial sobre los cinco arranques estándar de la Arena obtuvo 8,405 s con 5/5 finalizaciones, y en una validación ampliada de 256 arranques nuevos logró 254/256 finalizaciones con una mediana de 8,270 s.

Su relevancia radica en que es un ejemplo reproducible de política de control robótico entrenada a gran escala (4.096 entornos paralelos en mjlab sobre una GPU H200) y exportada a ONNX para su evaluación en el evaluador público de la Arena. No es un modelo de lenguaje: es un controlador de 61 entradas y 14 salidas a 50 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO (actor de la política); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 61 valores por paso y salida de 14 objetivos articulares a 50 Hz |
| Tipos de cuantización | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la información de Hugging Face; el vídeo local se publica bajo CC BY-NC-SA 4.0 y el framework/geometría son de Pollen Robotics |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de control para el evento "Sock Heist" de MicroDuck Arena. Recibe una observación de 61 valores junto con el comando actual y devuelve 14 objetivos articulares a 50 Hz. Se entrenó continuando el actor PPO del paso 850 sobre una GPU H200 con 4.096 entornos paralelos de mjlab; la función de recompensa premia la velocidad en verde, el frenado antes del rojo y la inmovilidad durante la congelación.

El checkpoint final es el 1800. Antes de seleccionarlo se barrieron 11 peticiones de verde en diez arranques distintos. El controlador final escala las peticiones de avance positivas por 1,75 hasta 1,80; con comando cero el actor original queda sin cambios. El comando de avance seleccionado es de 1,20 m/s (entrada de control, independiente de la velocidad real). El ONNX puntuado se regeneró desde el checkpoint congelado y se verificó su SHA-256 antes de la publicación. El framework de entrenamiento y la geometría simulada proceden de Pollen Robotics (`microduck_rl`).

## Capacidades

- Control robótico en simulación para la tarea "6 m Sock Heist" de MicroDuck Arena.
- Gestión de cualquier secuencia de luces del semáforo con un único controlador entrenado.
- Ejecución de tres comportamientos integrados: esprintar en verde, frenar antes del rojo y congelarse bajo observación.
- Consumo de comandos de velocidad como entrada de control (el comando de avance seleccionado es 1,20 m/s).
- Salida de 14 objetivos articulares a 50 Hz, compatible con el evaluador de la Arena (runner versión 5, Python 3.12).
- Exportación a ONNX para inferencia en el evaluador oficial y en ejecuciones locales.
- No dispone de tool calling, capacidades multilingües, visión ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Evaluación en MicroDuck Arena: ejecutar `uv run arena score policy.onnx --event sock-heist-6m` sobre los arranques oficiales para obtener una puntuación reproducible y comparable con otras políticas publicadas (Quiet Getaway).
- Investigación en aprendizaje por refuerzo: usar la política como línea base de PPO para estudiar el efecto de escalar comandos de avance o de continuar el entrenamiento desde checkpoints intermedios (paso 850, 1800).
- Pruebas de robustez frente a cambios de semáforo: comparar el rendimiento en los 256 arranques nuevos (254/256 finalizaciones con Night Shift frente a 256/256 con Quiet Getaway) para analizar el compromiso entre velocidad y fiabilidad.
- Desarrollo de controladores para entornos mjlab: reutilizar el pipeline de entrenamiento (`microduck_rl`) de Pollen Robotics con 4.096 entornos paralelos y transferir la metodología a otras tareas de la competición.
- Validación de exportaciones ONNX: servir como referencia para comprobar el pipeline de exportación y verificación de checksums (SHA-256) desde un checkpoint congelado.
- Reproducción de experimentos: emplear los ficheros `manifest.json`, `evaluation.json`, `paired.json` y `SHA256SUMS` para reproducir los resultados en Linux x86-64 y Apple silicon y auditar las condiciones de cada prueba.

## Benchmarks y rendimiento

Resultados publicados en la model card (simulaciones separadas, reejecutando los comandos enviados en Arena 0.7.0, runner 5, sobre Linux x86-64, arranques 8668201 a 8668456):

| Modelo | Arena | Finalizaciones | Mediana en éxitos | Media sobre todos los arranques |
|---|---:|---:|---:|---:|
| Quiet Getaway | 11,107 s | 256/256 | 11,100 s | 10,816 s |
| Night Shift | 8,405 s | 254/256 | 8,270 s | 8,535 s |

Otros datos de validación:

| Prueba | Resultado |
|---|---|
| Arena (5 arranques estándar) | 8,405 s, 5/5 finalizaciones |
| Validación separada | 64/64 finalizaciones, media 8,272 s |
| Prueba en Apple silicon | 64/64 finalizaciones, media 8,168 s (incluyendo penalizaciones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política es un ONNX pequeño (entrada de 61 valores, salida de 14), por lo que la inferencia es ligera.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA H200.
- GPU de consumo: no se documenta, pero por el tamaño del artefacto debería ejecutarse en CPU y en cualquier GPU de consumo, aunque este dato no está confirmado.
- Plataformas validadas: Linux x86-64 (Arena 0.7.0, runner 5, Python 3.12) y Apple silicon (64/64 finalizaciones, media 8,168 s).
- Opciones de despliegue: el evaluador de la Arena (`uv run arena score policy.onnx --event sock-heist-6m`) y el runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de la frecuencia de salida de 50 Hz y del tiempo de la prueba (8,405 s en la Arena).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Arena) | Finalizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Night Shift | no disponible | no aplica | 8,405 s | 254/256 | no disponible | Hugging Face (`cagataydev/microduck-arena-night-shift`) |
| Quiet Getaway | no disponible | no aplica | 11,107 s | 256/256 | no disponible | Hugging Face (`cagataydev/microduck-arena-quiet-getaway`) |
| Política original paso 850 | no disponible | no aplica | comparada con Night Shift en Apple silicon; sin cifra publicada | no disponible | no disponible | Referenciada en la model card como política base |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que no se ha validado para robots físicos.
- En los 256 arranques nuevos fue atrapada una vez y cayó otra (254/256), con penalizaciones de tiempo incluidas en la media; Quiet Getaway finalizó todos los ensayos.
- El resultado oficial (8,405 s) corresponde solo a los cinco arranques estándar; las pruebas de 256 y 64 arranques son validaciones separadas y no sustituyen la puntuación de Arena.
- Licencia del modelo no disponible en la información de Hugging Face; el vídeo local está bajo CC BY-NC-SA 4.0 (no comercial) y el framework y la geometría pertenecen a Pollen Robotics, por lo que las restricciones de uso comercial no están claras.
- El comando de avance durante las carreras puede variar respecto a los 1,20 m/s seleccionados, porque la CLI de la Arena busca velocidades de comando.
- No se documentan sesgos ni riesgos de alucinación por no tratarse de un modelo de lenguaje; no hay información sobre cuantizaciones, parámetros internos ni idiomas.
- La model card menciona una corrección del digest del padre en el registro original de la búsqueda; el ONNX puntuado se regeneró y verificó con SHA-256, pero conviene comprobar los checksums al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-night-shift
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAWM8Q100DZ2TG04RJ
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-night-shift/tree/658ed59ad43e89431a7c4c3f9500ae2f4ce0a5cd
- Política Quiet Getaway: https://huggingface.co/cagataydev/microduck-arena-quiet-getaway/tree/d66fb9b1e7db64e4404ccece041629a9acd1907f
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Ficheros del repositorio: `policy.onnx`, `manifest.json`, `evaluation.json`, `paired.json`, `official.json`, `SHA256SUMS`, `media/preview.mp4`, `replay.mp4`, `race.mp4`, `film.json` (en https://huggingface.co/cagataydev/microduck-arena-night-shift/resolve/main/)
