# ANANT786/go1-locomotion-teacher-student

## Resumen

`go1-locomotion-teacher-student` es un paquete de políticas de locomoción para el cuadrúpedo Unitree Go1, desarrollado por ANANT786 (repositorio de código de Anant Srivastav) y publicado bajo licencia MIT. No es un modelo de lenguaje, sino un conjunto de pesos de redes neuronales entrenadas con aprendizaje por refuerzo (PPO) para generar consignas de articulación (12 acciones) que permiten al robot caminar, girar y superar terreno irregular. El repositorio contiene dos ficheros: `teacher.safetensors`, la política privilegiada entrenada durante 100,5 millones de pasos de entorno, y `student.safetensors`, una política "ciega" destilada del profesor que solo usa propiocepción (20,2 millones de pasos).

El interés técnico está en el pipeline de destilación profesor-alumno: el profesor observa estado privilegiado en simulación (velocidad real, fricción, carga, fuerza de motores, contactos, altura del cuerpo y un escaneo de altura del terreno de 17×11) y un crítico con 243 dimensiones; el alumno desplegable solo ve las últimas 50 tramas de propiocepción (45 valores cada una) y aprende a predecir el latente de 32 dimensiones del profesor mediante un codificador convolucional 1D. Todo el entrenamiento se realizó en CPU, en MuJoCo con el modelo del Unitree Go1 de MuJoCo Menagerie, a 500 Hz de física y 50 Hz de control.

El resultado es una política que alcanza un seguimiento de velocidad del 89 % en terreno plano con un 7 % de caídas a los 3 millones de pasos, y un alumno ciego que iguala al profesor fuera de escaleras pero falla más en escaleras de nivel 4 o superior. Es relevante como referencia reproducible de sim-to-real con currículo de terreno y aleatorización de dominio, y por documentar de forma explícita qué ablaciones fallaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política actor-crítico para RL (MLP para el profesor; el alumno añade un codificador convolucional 1D sobre el historial de propiocepción). No es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible en la información proporcionada (el tamaño del repositorio es de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto. El alumno usa una ventana de historial de 50 tramas de propiocepción (45 valores por trama); el profesor usa una observación de 243 dimensiones |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente float32) |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`teacher.safetensors`, `student.safetensors`) |
| Dimension de observacion (profesor) | 243 (45 de propiocepción + 32 de latente z + 11 de estado privilegiado + 187 de escaneo de terreno 17×11) |
| Dimension de accion | 12 consignas articulares (escaladas por 0,25) |
| Frecuencia de control | 50 Hz (física a 500 Hz) |
| Entrenamiento | PPO con tasa de aprendizaje adaptativa por KL; destilación con DAgger (β decae a 0 en 5M pasos) |

## Arquitectura y entrenamiento

El profesor es una política actor-crítico entrenada con PPO. El actor recibe propiocepción (45 valores), un latente `z` de 32 dimensiones producido por un codificador sobre el estado privilegiado (velocidad real, fricción, carga, fuerza de motores, contactos de pie y altura del cuerpo, 11 valores) y un escaneo de altura del terreno de 17×11 (187 valores). El crítico ve la observación completa de 243 dimensiones. Se usó una tasa de aprendizaje adaptativa basada en KL y una recompensa de tiempo en el aire solo positiva. El currículo de terreno cubre pendientes, terreno rugoso y escaleras arriba/abajo, con aleatorización de dominio en fricción, carga y fuerza de motores, además de empujones aleatorios. El currículo se estancó en el nivel de terreno ~6 tras unos 75 millones de pasos.

El alumno desplegable es una política ciega que solo observa las últimas 50 tramas de propiocepción. Un codificador convolucional 1D predice el latente `z` del profesor a partir de ese historial, y el actor del alumno se inicializa desde el profesor. Se entrenó con DAgger, con β decayendo a 0 a lo largo de 5 millones de pasos (20 millones en total). Durante la destilación, cada caída degrada al robot un nivel de terreno, de modo que el alumno entrena sobre terreno que puede manejar. El entorno usa articulaciones PD con kp=35, empujones aleatorios y un currículo de terreno sobre pendientes, suelo rugoso y escaleras.

Entre las innovaciones destacables están el uso de estado privilegiado solo en simulación para guiar el aprendizaje de una política desplegable sin sensores exteroceptivos, la degradación de nivel de terreno ante cada caída durante la destilación, la persistencia de niveles de currículo entre reinicios del entrenador y el tratamiento de los contactos del sensor de cabeza con escalones como penalización de colisión en lugar de caída (lo que elevó la supervivencia en escaleras abajo de 6/32 a 27/32).

## Capacidades

- Locomoción cuadrúpeda del Unitree Go1 en simulación MuJoCo: avance, desplazamiento lateral y giro en yaw mediante consignas de velocidad.
- Seguimiento de comandos de velocidad: en terreno plano determinista, el profesor logra 0,49 m/s con consigna de 0,5 m/s, 0,96 m/s con consigna de 1,0 m/s, 0,29 m/s con consigna lateral de 0,5 m/s y 0,99 rad/s con consigna de yaw de 1,0 rad/s, sin caídas en 32 robots × 6 s.
- Superación de terreno irregular: escaleras arriba y abajo (hasta nivel 5 en la demo del profesor), obstáculos (nivel 4) y pendientes, con currículo hasta nivel ~6.
- Robustez a perturbaciones: empujones de 1,5 y 2,0 m/s cada 2 s, carga adicional de +6 kg, fricción de 0,15 y motores al 60 % de fuerza.
- Política ciega desplegable: el alumno solo necesita propiocepción (historial de 50 tramas de 45 valores) y estima el latente de 32 dimensiones del profesor.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador de locomoción, no un modelo generativo.

## Casos de uso

- Control de locomoción en simulación para investigación en RL: usar `teacher.safetensors` como línea base de referencia en MuJoCo Menagerie para comparar algoritmos PPO, currículos de terreno o esquemas de aleatorización de dominio, ya que el repositorio documenta hiperparámetros y ablaciones fallidas.
- Destilación profesor-alumno como plantilla metodológica: replicar el pipeline (codificador de estado privilegiado, latente `z` de 32 dimensiones, DAgger con β decreciente y degradación de nivel ante caídas) en otros robots o tareas donde el estado privilegiado solo existe en simulación.
- Despliegue en robot real (sim-to-real) tras validación: el alumno ciego está pensado para hardware sin sensores exteroceptivos, usando solo propiocepción a 50 Hz con articulaciones PD a kp=35; requiere validación previa en el robot físico, no realizada por el autor.
- Evaluación de robustez ante perturbaciones: los experimentos de empujones (1,5 y 2,0 m/s cada 2 s), carga de +6 kg y fricción de 0,15 sirven como batería de pruebas para medir la resistencia de políticas de locomoción antes de pasar a hardware.
- Navegación sobre escaleras y obstáculos en entornos simulados: el profesor alcanza el nivel 5 de escaleras arriba/abajo y el nivel 4 de obstáculos a 0,7 m/s sin caídas, útil para generar demostraciones o datos de entrenamiento de políticas perceptivas.
- Estudio de compromisos entre observabilidad y rendimiento: comparar el profesor privilegiado con el alumno ciego en escaleras (55 % / 50 % de caídas en nivel 6 frente al 10 % del profesor) permite cuantificar cuánto aporta la percepción del terreno.
- Integración en pipelines de entrenamiento en CPU: todo el entrenamiento se hizo en CPU, lo que permite reproducir el flujo en portátiles o servidores sin GPU para prototipado rápido de políticas de locomoción.

## Benchmarks y rendimiento

Resultados del profesor en terreno plano, determinista, 32 robots × 6 s:

| Consigna | Velocidad lograda | Caidas |
|---|---|---|
| Avance 0,5 m/s | 0,49 m/s | 0 |
| Avance 1,0 m/s | 0,96 m/s | 0 |
| Lateral 0,5 m/s | 0,29 m/s | 0 |
| Yaw 1,0 rad/s | 0,99 rad/s | 0 |

Caídas por episodio, promedio sobre las seis columnas de terreno (~45 episodios por nivel, mismos estados iniciales):

| Nivel de terreno | Profesor | Alumno |
|---|---|---|
| 0 | 5 % | 9 % |
| 3 | 7 % | 7 % |
| 4 | 11 % | 27 % |
| 6 | 10 % | 26 % (escaleras arriba/abajo 55 % / 50 %) |

Robustez fuera del entrenamiento (terreno plano, 64 robots × 10 s, 0,8 m/s de avance; caídas / velocidad lograda frente a consigna):

| Prueba | Profesor | Alumno |
|---|---|---|
| Nominal | 0 % / 1,00 | 0 % / 1,02 |
| Empujón 1,5 m/s cada 2 s (entrenamiento: 0,5 m/s cada 8 s) | 22 % / 0,85 | 5 % / 0,83 |
| Empujón 2,0 m/s cada 2 s | 50 % / 0,70 | 34 % / 0,70 |
| Carga +6 kg (máximo de entrenamiento +2 kg) | 0 % / 0,94 | 0 % / 1,02 |
| Fricción 0,15 (mínimo de entrenamiento 0,3) | 0 % / 0,98 | 0 % / 0,99 |
| Motores ×0,6 (mínimo de entrenamiento ×0,8) | 0 % / 0,85 | 2 % / 0,63 |

Ablaciones documentadas:

| Exp | Cambio | Resultado |
|---|---|---|
| Run 1 | Entropía 0,01, std de inicialización baja | Colapso a 16M pasos (recompensa negativa recortada a 0, std descontrolada) |
| Run 2 | Exploración conservadora | Aprendió a quedarse quieto (0,00 m/s en todas las consignas) |
| B | Sin recorte de recompensa solo positiva | El robot aprendió a caerse de inmediato |
| D | PD kp 20 | Sin mejora |
| E | Penalización de caída 2 | Se queda quieto |
| C | Std de inicialización 1,0, entropía 0,01, recompensa de tiempo en el aire solo positiva, primero solo consignas de avance | Camina: 89 % de seguimiento de velocidad, 7 % de caídas a 3M pasos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,0 GB y los pesos son safetensors de una red pequeña de política; cabe holgadamente en cualquier GPU consumer, aunque no se publica el número exacto de parámetros.
- GPU recomendadas: no se especifica ninguna. El entrenamiento se realizó íntegramente en CPU de portátil, por lo que la inferencia también es viable en CPU.
- Cabe en GPU consumer: sí, con toda probabilidad, dado que el entrenamiento completo se hizo en CPU y el repositorio ocupa 0,0 GB; no se detalla el modelo concreto.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y PyTorch, usando las clases `Teacher` y `Student` del código del proyecto (`locomotion.ppo`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control opera a 50 Hz en MuJoCo con física a 500 Hz; no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El repositorio no cita políticas de locomoción alternativas para el Unitree Go1 ni ofrece tablas comparativas frente a otros controladores (por ejemplo, políticas de RL de terceros o controladores clásicos). Cualquier comparación con alternativas requeriría datos que no están en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real. Cualquier despliegue físico requiere validación adicional (calibración de PD, latencias, sensores reales).
- El seguimiento lateral es más débil que el de avance y yaw (0,29 m/s logrados frente a 0,5 m/s de consigna).
- El alumno ciego se cae mucho más que el profesor en escaleras por encima del nivel 3 (55 % / 50 % en nivel 6 frente al 10 % del profesor) porque no puede verlas.
- El alumno reduce la velocidad al 0,63 de la consigna con motores al 60 % de fuerza, ya que el profesor observa directamente la fuerza de motores y el alumno debe inferirla.
- Las tasas de caída por terreno provienen de ~45 episodios por nivel y de una única semilla de entrenamiento; la incertidumbre estadística no se reporta.
- El currículo de entrenamiento se estancó en el nivel ~6 tras ~75 millones de pasos, por lo que el rendimiento en terrenos más difíciles no está cubierto.
- El repositorio no incluye el código de entrenamiento ni las clases `Teacher`/`Student`; el uso requiere clonar el repositorio de GitHub del autor.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no hay restricciones adicionales documentadas.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto); el riesgo equivalente es la extrapolación fuera de la distribución de entrenamiento (fricción, carga, fuerza de motores y empujones más allá de los rangos entrenados).

## Enlaces

- Hugging Face: https://huggingface.co/ANANT786/go1-locomotion-teacher-student
- Código: https://github.com/Anant-srivastav/go1-locomotion-rl
- Write-up (qué falló y por qué): https://huggingface.co/spaces/ANANT786/go1-stairs-on-a-cpu
