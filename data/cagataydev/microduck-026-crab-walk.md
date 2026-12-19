# cagataydev/microduck-026-crab-walk

## Resumen

Microduck 026 Crab Walk es una política de control locomotriz entrenada mediante aprendizaje por refuerzo (RL) para un robot bípedo simulado denominado "duck" o "Mini Duck". La desarrolla el usuario cagataydev dentro de la colección Microduck, un conjunto de 100 políticas experimentales orientadas a simulación física. El modelo resuelve una tarea concreta: desplazarse lateralmente (crab walk) manteniendo la orientación de la mirada hacia una dirección objetivo, con control de deriva mediante giroscopio y gravedad proyectada.

La política se distribuye en formato ONNX y se ejecuta a 50 Hz sobre un runtime de API 3 con observaciones de 65 dimensiones y salidas de 15 acciones. Está entrenada con PPO en el simulador mjlab (basado en MuJoCo) y ocupa un repositorio de 0,0 GB, lo que indica un modelo de muy pequeño tamaño, adecuado para control en tiempo real. Su relevancia radica en ser un ejemplo reproducible de RL aplicado a locomoción robótica con evaluación exhaustiva en simulación, aunque sin validación en hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente (entradas de estado `h_in`, `c_in` de forma `[1,1,1]`) para control locomotriz; detalles de capas no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control, no de lenguaje) |
| Tipos de cuantización | No disponible (se distribuye en ONNX float32) |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio; el modelo no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`, `leader/policy.onnx`) |

## Arquitectura y entrenamiento

La política es un controlador neuronal recurrente que recibe observaciones de 65 dimensiones (`obs [1,65]`) y emite 15 acciones (`actions [1,15]`) a 50 Hz. Mantiene dos estados recurrentes (`h_in` y `c_in`, inicializados a cero) que deben realimentarse en cada tick con `h_out` y `c_out`. El modelo raíz integra internamente las señales de giroscopio y gravedad proyectada para estimar y corregir la deriva de rumbo respecto a la orientación inicial. Existe una versión de entrada única (`leader/policy.onnx`) con las señales del host originales.

El entrenamiento se realizó con PPO (Proximal Policy Optimization) en el simulador mjlab, con 1.000 actualizaciones completas. El checkpoint seleccionado es el 999. La evaluación compara el punto de partida calibrado frente al checkpoint PPO 999 en conjuntos de selección, held-out y condiciones adicionales, con criterios de aprobación basados en desplazamiento, deriva máxima (±16 cm) y tilt máximo. No se especifica el número de tokens ni composición de dataset, ya que no es un modelo de lenguaje.

## Capacidades

- Locomoción lateral controlada (crab walk) en simulación a 50 Hz.
- Control de orientación: mantiene la mirada hacia un objetivo mientras se desplaza lateralmente.
- Corrección de deriva mediante fusión de giroscopio y gravedad proyectada.
- Ejecución de comandos de dirección: `[0, 0.112, 0]` desplaza a la izquierda; `[0, -0.112, 0]` a la derecha; `[0, 0, 0]` libera el comando y reinicia los estados.
- Retorno a postura de pie tras 0,6 s de inactividad (según el manifiesto).
- Soporte de runtime con estado recurrente (API 3, 50 Hz, float32).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en locomoción robótica: como referencia reproducible de política RL para desplazamiento lateral con control de rumbo, útil para comparar algoritmos de RL o diseños de recompensa en simulación.
- Desarrollo de controladores para robots bípedos pequeños: integrable en pipelines de simulación mjlab/MuJoCo para prototipar comportamientos antes de transferirlos a hardware.
- Evaluación de robustez ante perturbaciones: el conjunto de pruebas con distintas tensiones de motor (6,50 a 8,19 V) y semillas de retardo sirve para validar controladores bajo incertidumbre de actuación.
- Benchmarking de runtimes ONNX en tiempo real: al ejecutarse a 50 Hz con estado recurrente, es útil para medir latencia y throughput de inferencia en CPU/GPU en bucles de control.
- Educación y demos de RL: el repositorio incluye vídeos de replay y comparativas de checkpoints que facilitan explicar el efecto del entrenamiento PPO.
- Base para entrenamiento de habilidades compuestas: la política puede servir como componente de un controlador jerárquico que combine crab walk con otras habilidades de la colección Microduck.

## Benchmarks y rendimiento

| Evaluación | Inicio calibrado | PPO 999 | Flags de tilt/contacto |
|---|---:|---:|---:|
| Selección (HF CPU) | 14/18 | 18/18 | 0 |
| Held out (HF CPU) | 22/24 | 24/24 | 0 |
| Condiciones adicionales (macOS) | 42/54 | 54/54 | 0 |

| Prueba de comando constante de 8 s | Aprobados | Viaje mediano | Deriva mediana | Tilt máximo |
|---|---:|---:|---:|---:|
| Modelo original | 32/64 | 87,8 cm | 6,9 cm | 6,2° |
| Modelo actualizado | 64/64 | 88,8 cm | 2,2 cm | 6,5° |

| Cue de 4 s (Mini Duck) | Desplazamiento | Tilt pico |
|---|---:|---:|
| Valor por defecto anterior | 0,2 cm total | 1,2° |
| Valor por defecto actualizado | 44,8 cm a la izquierda | 5,6° |
| Cero explícito | 0,2 cm total | 1,2° |

Invertir el cue desplazó al duck 47,4 cm a la derecha. A 20 s, la carrera hacia la izquierda derivó 30,9 cm hacia atrás. Los resultados held-out por tensión: 6,65 V (6/6), 7,15 V (6/6), 7,75 V (6/6), 8,05 V (6/6). Condiciones adicionales: 6,5 V (18/18), 7,4 V (18/18), 8,2 V (18/18). Todos los resultados son de simulación; el comportamiento en hardware no está verificado.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo es de muy pequeño tamaño, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna es sobrada. Las evaluaciones se ejecutaron en HF CPU y macOS.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU.
- Opciones de despliegue: runtime ONNX (API 3) a 50 Hz con estado recurrente; el repositorio incluye `policy.onnx` y `leader/policy.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput: no disponibles explícitamente; el requisito de operación es 50 Hz (20 ms por tick).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck 026 Crab Walk | Política RL de locomoción (ONNX) | No disponible | No aplica | 64/64 en prueba de comando constante; 24/24 held-out | No disponible | Hugging Face |
| Microduck 025 Slow Motion | Política RL de locomoción (misma colección) | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Microduck 027 Wind-Up Toy | Política RL de locomoción (misma colección) | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada. Las alternativas de la misma colección comparten formato, runtime y metodología, pero no se han publicado métricas comparativas en esta ficha.

## Limitaciones y advertencias

- Solo simulación: no hay validación en hardware real; el comportamiento físico del robot no está verificado.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- El modelo requiere mantener el estado recurrente (`h_in`/`c_in`) y enviar `command.active`; los clientes que envíen siempre cero permanecerán quietos.
- La corrección de deriva depende de las señales de giroscopio y gravedad proyectada; sin ellas (versión de entrada única) el rendimiento baja (32/64 frente a 64/64).
- Los resultados pueden variar ligeramente entre hosts de simulación por diferencias de física.
- El modelo no procesa lenguaje, visión ni audio; su única función es el control locomotriz.
- Entrenamiento con 1.000 actualizaciones PPO y etiqueta "experimental": puede no generalizar a condiciones fuera del rango evaluado (tensiones 6,50–8,19 V, retardo y objetivos de mirada concretos).
- No se especifican sesgos ni riesgos de alucinación por no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-026-crab-walk
- Colección Microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (025 Slow Motion): https://huggingface.co/cagataydev/microduck-025-slow-motion
- Política siguiente (027 Wind-Up Toy): https://huggingface.co/cagataydev/microduck-027-wind-up-toy
- Archivo de entrenamiento RL: https://huggingface.co/cagataydev/duck-rl-crab-01
- Vídeo de replay: https://huggingface.co/cagataydev/microduck-026-crab-walk/resolve/main/policy.mp4
- Vídeo comparativo de seis ejecuciones: https://huggingface.co/cagataydev/microduck-026-crab-walk/resolve/main/comparison.mp4
- Resultados de ensayo: https://huggingface.co/cagataydev/microduck-026-crab-walk/resolve/main/dashboard/results.json
- Ensayos CAD individuales: https://huggingface.co/cagataydev/microduck-026-crab-walk/resolve/main/dashboard/cad.json
- Manifiesto: https://huggingface.co/cagataydev/microduck-026-crab-walk/resolve/main/manifest.json
