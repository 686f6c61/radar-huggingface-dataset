# ANANT786/go1-locomotion-teacher-student

## Resumen

`go1-locomotion-teacher-student` es un paquete de politicas de control para el cuadrupedo Unitree Go1 entrenadas mediante aprendizaje por refuerzo (PPO) y destilacion maestro-alumno. Lo publica el usuario ANANT786 en Hugging Face y contiene dos redes: un maestro privilegiado que observa estado completo (velocidades reales, friccion, carga, fuerza motora, contactos, altura del cuerpo y un escaneo de terreno de 17x11) y un alumno ciego que solo usa propiocepcion, pensado para desplegarse en el robot real.

El interes esta en que todo el entrenamiento (100,5M de pasos de entorno para el maestro y 20,2M para el alumno) se hizo en CPU de portatil, con curricula de terreno irregular y aleatorizacion de dominio (friccion, carga, fuerza de motores y empujes aleatorios). El alumno se destila con DAgger y un encoder convolucional 1D que predice la variable latente `z` del maestro a partir de las ultimas 50 tramas de propiocepcion.

Aunque el repo aparece con tamano 0.0 GB y 0 descargas, incluye pesos en `safetensors` y resultados de robustez declarados por el autor en MuJoCo. La licencia MIT y la posibilidad de entrenar sin GPU lo hacen accesible para investigacion en locomocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas actor-critic (MLP) entrenadas con PPO; maestro con encoder de estado privilegiado a latente de 32 dimensiones; alumno con encoder convolucional 1D sobre 50 tramas de propiocepcion |
| Parametros totales | No disponible en la model card; el repo pesa 0.0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observacion de 243 dimensiones (maestro) y 50 tramas de propiocepcion (alumno) |
| Tipos de cuantizacion | No disponible; pesos en precision nativa `safetensors` |
| Idiomas soportados | No aplica (politica de control robotico, no modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `teacher.safetensors`, `student.safetensors` |

## Arquitectura y entrenamiento

El maestro recibe una observacion de 243 dimensiones: propiocepcion (45), una variable latente `z` de 32 dimensiones generada por un encoder sobre estado privilegiado (velocidad real, friccion, carga, fuerza motora, contactos de pie y altura corporal, 11 dimensiones) y un escaneo de altura del terreno de 17x11 (187). El critico ve la observacion completa. Se entrena con PPO y tasa de aprendizaje adaptativa basada en KL, hasta 100,5M de pasos de entorno.

El alumno solo observa las ultimas 50 tramas de propiocepcion. Un encoder convolucional 1D predice la latente `z` del maestro y el actor se inicializa desde el maestro, entrenandose con DAgger (beta decae a 0 en 5M pasos; 20M en total). Durante la destilacion, cada caida degrada un nivel de terreno al robot, de modo que el alumno se entrena en terrenos que puede manejar. El entorno simula a 500 Hz con control a 50 Hz, articulaciones PD con kp=35, empujes aleatorios, aleatorizacion de dominio (friccion, carga, fuerza motora) y una curricula de terreno con pendientes, suelo irregular y escaleras arriba/abajo. La curricula se estabilizo en el nivel de terreno ~6 tras ~75M pasos.

## Capacidades

- Seguimiento de velocidad de consigna: avance, desplazamiento lateral y guinada en el Go1 en simulacion MuJoCo.
- Locomocion sobre terreno irregular: pendientes, suelo irregular y escaleras arriba y abajo (el maestro alcanza el nivel 4 con escalones de 9 cm).
- Robustez ante empujes externos, cargas adicionales y variaciones de friccion y fuerza motora.
- Alumno desplegable: solo requiere propiocepcion, sin acceso a estado privilegiado ni escaneo de terreno.
- Politica reactiva a 50 Hz (frecuencia de control del entorno).
- No incluye capacidades de lenguaje, vision, tool calling ni agentes; el pipeline declarado es `reinforcement-learning`.

## Casos de uso

- Simulacion para investigacion en locomocion: usar `teacher.safetensors` en MuJoCo con el modelo Menagerie del Go1 para estudiar estrategias de seguimiento de velocidad y robustez a perturbaciones sin entrenar desde cero.
- Destilacion y curricula: reutilizar el pipeline maestro-alumno (PPO + DAgger con beta decreciente) para entrenar politicas similares en otros cuadrupedos o robots con articulaciones comparables.
- Despliegue en hardware con sensores limitados: el alumno ciego es candidato a ejecucion en el Go1 real usando solo encoders de articulacion y una IMU, sin necesidad de camaras ni mapas de terreno.
- Pruebas de resistencia a perturbaciones: emplear los escenarios de empuje (1,5 y 2,0 m/s cada 2 s), carga de +6 kg y friccion 0,15 como banco de pruebas para evaluar margenes de estabilidad de politicas de control.
- Estudio de generalizacion fuera de distribucion: comparar maestro y alumno en condiciones no vistas (motores a x0,6, carga de +6 kg) para analizar que informacion privilegiada conviene inferir con un encoder convolucional.
- Docencia y prototipado sin GPU: el flujo completo se entreno en CPU de portatil, por lo que sirve como ejemplo reproducible para cursos de RL aplicado a robotica.
- Evaluacion de estrategias de destilacion: usar los resultados de caidas por nivel de terreno como linea base al comparar variantes de DAgger, curricula o aleatorizacion de dominio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en MuJoCo, suelo plano, 64 robots x 10 s, consigna de avance 0,8 m/s. La metrica es caidas por robot en 10 s:

| Prueba de perturbacion | Alumno ciego | Maestro privilegiado |
|---|---|---|
| Empuje 1,5 m/s cada 2 s | 0,047 | 0,219 |
| Empuje 2,0 m/s cada 2 s | 0,344 | 0,5 |
| Carga +6 kg | 0 | 0 |
| Friccion 0,15 | 0 | 0 |
| Motores x0,6 | 0,016 | 0 |

Seguimiento de velocidad del maestro en suelo plano (determinista, 32 robots x 6 s):

| Consigna | Velocidad lograda | Caidas |
|---|---|---|
| Avance 0,5 m/s | 0,49 m/s | 0 |
| Avance 1,0 m/s | 0,96 m/s | 0 |
| Lateral 0,5 m/s | 0,29 m/s | 0 |
| Guinada 1,0 rad/s | 0,99 rad/s | 0 |

Caidas por episodio segun nivel de terreno (promedio de seis columnas de terreno, ~45 episodios por nivel):

| Nivel | Maestro | Alumno |
|---|---|---|
| 0 | 5% | 9% |
| 3 | 7% | 7% |
| 4 | 11% | 27% |
| 6 | 10% | 26% (escaleras arriba/abajo: 55% / 50%) |

## Requisitos de hardware

- No requiere GPU: el entrenamiento completo se ejecuto en CPU de portatil (100,5M + 20,2M pasos de entorno).
- La inferencia del maestro (observacion de 243 dimensiones) y del alumno (50 tramas de propiocepcion) es de baja carga y cabe en cualquier CPU moderna.
- Simulacion MuJoCo con 64 robots en paralelo: CPU multinucleo recomendada; no se publican latencias ni throughput concretos.
- No se declaran GPU recomendadas ni VRAM concreta (no disponible).
- Opciones de despliegue: inferencia via PyTorch con los pesos `safetensors`; el codigo esta en el repositorio GitHub del autor; existe una demo interactiva en Hugging Face Spaces.
- No hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Licencia | Estado |
|---|---|---|---|---|
| go1-locomotion-teacher-student | PPO + DAgger maestro-alumno para Unitree Go1 | No disponible (repo 0.0 GB) | MIT | Publicado, pesos safetensors, sin descargas registradas |
| Alternativa de control clasico (MPC/WBC para Go1) | Control basado en modelo | No aplica | Variable segun implementacion | No disponible en la informacion |
| Otras politicas RL para cuadrupedos (por ejemplo, Isaac Gym) | PPO en GPU con paralelizacion masiva | No disponible | Variable | No disponible en la informacion |

No se dispone de cifras de otros modelos comparables en la informacion proporcionada; no se han inventado numeros.

## Limitaciones y advertencias

- Los resultados de los benchmarks estan marcados como `verified: false`; provienen del autor y no han sido reproducidos externamente.
- El alumno ciego falla mas que el maestro en escaleras (55% de caidas en escaleras arriba en nivel 6) y se atasca a partir del nivel 4 de escalones de 9 cm.
- El punto debil del alumno son motores muy debiles (x0,6): el maestro lo observa directamente y el alumno debe inferirlo, con velocidad lograda de 0,63 frente a 0,85 del maestro.
- El entrenamiento solo se realizo en simulacion MuJoCo con el modelo Menagerie del Go1; no hay validacion en hardware real.
- La curricula se estanco en el nivel ~6 de terreno; no se cubren escalones mas altos ni terreno dinamico.
- El repo aparece con 0.0 GB y 0 descargas; la disponibilidad y completitud de los artefactos no esta confirmada por terceros.
- La licencia es MIT, por lo que no hay restriccion legal para uso comercial, pero no se ofrecen garantias ni soporte.
- El despliegue en el robot requiere implementar el controlador PD a 50 Hz y el preprocesado de propiocepcion (50 tramas) fuera de MuJoCo; el repo no documenta integracion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/go1-locomotion-teacher-student
- Codigo en GitHub: https://github.com/Anant-srivastav/go1-locomotion-rl
- Demo en navegador: https://huggingface.co/spaces/ANANT786/go1-live-in-browser
- Nota tecnica (fracasos y causas): https://huggingface.co/spaces/ANANT786/go1-stairs-on-a-cpu
