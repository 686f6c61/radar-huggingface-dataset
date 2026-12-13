# ANANT786/go1-locomotion-teacher-student

## Resumen

`ANANT786/go1-locomotion-teacher-student` es un paquete de pesos de aprendizaje por refuerzo (RL) para la locomocion del cuadrupedo Unitree Go1, entrenado sobre el modelo de MuJoCo Menagerie. No es un modelo de lenguaje ni un modelo generativo: es una politica de control PPO que mapea observaciones de propriocepcion a consignas articulares de 12 grados de libertad. Lo publica el usuario ANANT786 bajo licencia MIT y el repositorio tiene un tamano practicamente nulo (0.0 GB), lo que sugiere que los pesos listados pueden no estar efectivamente subidos o son de muy pocos parametros.

El interes tecnico esta en el pipeline de destilacion maestro-alumno: un maestro privilegiado que ve velocidad real, friccion, carga, fuerza de motores, contactos de pies y altura corporal, ademas de un escaneo de altura del terreno de 17x11, y un alumno ciego que solo ve propriocepcion y debe predecir la variable latente del maestro mediante un encoder convolucional 1-D. El maestro se entreno con PPO y curriculum de terreno rugoso con aleatorizacion de dominio; el alumno con DAgger.

Es relevante como referencia metodologica para quien trabaje en sim-to-real de robots con patas, porque la model card documenta con detalle que ablaciones fallaron y cuales funcionaron, algo poco habitual. Aviso importante: el alumno figura como "training in progress" y el autor declara que no se ha probado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes actor-critico para PPO; maestro con encoder de estado privilegiado (latente z de 32 dimensiones) y alumno con encoder convolucional 1-D sobre historico de propriocepcion |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el alumno usa una ventana de 50 fotogramas de propriocepcion |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision nativa) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`teacher.safetensors`, `student.safetensors`) |

Dimensiones de observacion y accion: maestro con actor de 45 (propriocepcion) + 32 (latente z) + 187 (escaneo de terreno) y critico de 243 dimensiones; salida de 12 consignas articulares escaladas por 0.25. Entorno a 500 Hz de fisica y 50 Hz de control, con PD de kp=35.

## Arquitectura y entrenamiento

El maestro es una politica PPO con actor-critico asimetrico: el actor consume propriocepcion (45), un latente `z` de 32 dimensiones producido por un encoder sobre el estado privilegiado (11 variables: velocidad real, friccion, carga, fuerza de motor, contactos de pies y altura corporal) y un escaneo de altura del terreno de 187 valores (17x11). El critico ve la observacion completa de 243 dimensiones. Se uso PPO con tasa de aprendizaje adaptativa por KL. El entrenamiento acumulo 100,5 millones de pasos de entorno.

El alumno desplegable solo ve los ultimos 50 fotogramas de propriocepcion; un encoder convolucional 1-D predice el latente `z` del maestro y el actor se inicializa desde el maestro. Se entrena con DAgger con beta decayendo a cero en 5 millones de pasos. El entorno aplica empujones aleatorios, aleatorizacion de dominio (friccion, carga, fuerza de motor) y un curriculum de terreno con pendientes, suelo irregular y escaleras de subida y bajada. El curriculum se estabilizo en el nivel de terreno ~6 tras unos 75 millones de pasos. Entre las innovaciones documentadas: recompensa de tiempo en vuelo solo positiva, inicializacion de desviacion estandar a 1.0, comandos solo hacia delante en la fase inicial y persistencia de niveles de curriculum entre reinicios del entrenador.

## Capacidades

- Locomocion cuadrupeda en simulacion: avance, desplazamiento lateral y giro (yaw) sobre el Unitree Go1.
- Seguimiento de consignas de velocidad y yaw en plano (maestro): 0.49 m/s para consigna de 0.5 m/s, 0.96 m/s para 1.0 m/s, 0.99 rad/s para 1.0 rad/s de yaw.
- Navegacion sobre terreno rugoso: pendientes, suelo irregular y escaleras de subida y bajada mediante curriculum.
- Robustez a perturbaciones: empujones aleatorios y variaciones de friccion, carga y fuerza de motor.
- Destilacion a politica ciega desplegable con solo propriocepcion (alumno, en entrenamiento).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en sim-to-real de cuadrupedos: el par maestro-alumno sirve como linea base reproducible para estudiar destilacion con estado privilegiado y DAgger antes de portar politicas a hardware real.
- Desarrollo de curriculum de terreno: la model card documenta niveles, plateau y ablaciones, util para disenar curriculos propios en MuJoCo con el modelo Go1 de Menagerie.
- Evaluacion de aleatorizacion de dominio: las variaciones de friccion, carga y fuerza de motor permiten medir sensibilidad de la politica a cambios de dinamica.
- Benchmarking de algoritmos PPO: los resultados del maestro en plano (32 robots x 6 s, cero caidas en avance y yaw) sirven como referencia para comparar nuevas variantes de PPO.
- Estudio de fallos de exploracion: las ablaciones (colapso por entropia, politica de quedarse quieto, clip de recompensa) son casos documentados utiles para depurar entrenamientos RL.
- Docencia y prototipado en CPU: el entrenamiento completo se hizo en CPU de portatil, lo que lo hace accesible para laboratorios sin GPU para experimentos iniciales de locomocion.
- Base para politicas ciegas: el alumno, una vez completado, apunta a despliegue en robots sin percepcion exteroceptiva, escenario comun en plataformas de bajo coste.

## Benchmarks y rendimiento

Resultados del maestro en terreno plano, deterministicos, 32 robots x 6 s:

| Consigna | Alcanzado | Caidas |
|---|---|---|
| Avance 0.5 m/s | 0.49 m/s | 0 |
| Avance 1.0 m/s | 0.96 m/s | 0 |
| Lateral 0.5 m/s | 0.29 m/s | 0 |
| Yaw 1.0 rad/s | 0.99 rad/s | 0 |

Ablaciones documentadas:

| Exp | Cambio | Resultado |
|---|---|---|
| run 1 | entropia 0.01, std inicial baja | colapso a 16M pasos |
| run 2 | exploracion conservadora | aprende a quedarse quieto (0.00 m/s) |
| B | sin clip de recompensa solo positiva | cae de inmediato |
| D | PD kp 20 | sin mejora |
| E | penalizacion por caida 2 | se queda quieto |
| C | std inicial 1.0, ent 0.01, recompensa de tiempo en vuelo solo positiva, comandos solo hacia delante al inicio | camina: 89% de seguimiento de velocidad, 7% de caidas a 3M pasos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- Inferencia en CPU: el autor entreno en CPU de portatil; la politica es una red pequena y la inferencia es trivial en CPU.
- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB, por lo que los pesos son de muy pocos parametros y caben en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se requieren; cualquier GPU con soporte PyTorch (por ejemplo RTX 3060 o superior) es mas que suficiente.
- Despliegue: PyTorch con `safetensors.torch.load_file`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el control opera a 50 Hz, por lo que la inferencia debe completarse en menos de 20 ms por paso, algo holgado para una red de este tamano en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| go1-locomotion-teacher-student (este) | Politica RL PPO con destilacion maestro-alumno | no disponible | no aplica | MIT | Hugging Face, alumno en entrenamiento |
| Politicas de locomotion de legged_gym / rsl_rl (referencia habitual) | Politica RL PPO con curriculum | no disponible | no aplica | BSD-3 (rsl_rl) | Repositorios publicos |
| Unitree Go1 policies de terceros en Hugging Face | Politicas RL para Go1 | no disponible | no aplica | variable | Hugging Face |

No hay datos publicados suficientes para una comparacion numerica rigurosa con alternativas concretas; los resultados de la model card solo son comparables dentro del propio pipeline.

## Limitaciones y advertencias

- Solo simulacion: el autor declara explicitamente que no se ha probado en un robot real.
- El alumno figura como "training in progress" y puede no estar disponible o estar incompleto.
- El seguimiento lateral es debil: 0.29 m/s frente a 0.5 m/s de consigna.
- El alumno ciego cae mucho mas que el maestro en las escaleras mas dificiles porque no puede verlas.
- El curriculum se estabilizo en el nivel ~6, no en el maximo de escaleras y pendientes.
- La aleatorizacion de dominio puede no cubrir las condiciones reales del robot (desgaste, bateria, superficies no modeladas).
- Licencia MIT permite uso comercial, pero no hay garantias de seguridad fisica; cualquier despliegue real requiere validacion previa.
- No hay informacion sobre sesgos, alucinacion ni idiomas porque no aplica a un modelo de control.
- El repositorio ocupa 0.0 GB, lo que genera dudas sobre la presencia efectiva de los pesos; conviene verificar los ficheros antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ANANT786/go1-locomotion-teacher-student
- MuJoCo Menagerie (modelo Unitree Go1): https://github.com/google-deepmind/mujoco_menagerie
- No se han encontrado en la busqueda web papers, blogs, repos ni demos adicionales asociados a este modelo.
