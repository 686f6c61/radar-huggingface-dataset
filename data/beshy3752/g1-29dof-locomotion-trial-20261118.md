# beshy3752/g1-29dof-locomotion-trial-20261118

## Resumen

`beshy3752/g1-29dof-locomotion-trial-20261118` es un paquete de politicas de control para locomocion del robot humanoide Unitree G1 EDU Plus de 29 grados de libertad (DoF), publicado por el usuario `beshy3752` en Hugging Face. No es un modelo de lenguaje: es una coleccion de siete politicas exportadas a ONNX para pruebas de despliegue en robot real, cada una acompanada de un fichero `params/deploy.yaml` que define la configuracion de despliegue. Todas las politicas emiten cada 20 ms los angulos objetivo de las 29 articulaciones.

El paquete incluye la politica de referencia oficial de Unitree RL Lab (`unitree-v0`) y seis variantes experimentales destinadas a comparar configuraciones de observacion (con y sin par articular), entrenamiento adicional sobre terreno irregular, simetria izquierda-derecha y entrenamiento secuencial o mixto con PPO en MuJoCo e Isaac. La relevancia actual es acotada: se trata de un artefacto experimental de investigacion con 0 descargas y 0 likes, sin licencia declarada, y cuyo propio autor indica que el rendimiento en robot real aun no se ha medido.

El repositorio ocupa 0.0 GB en disco, lo que sugiere que los pesos ONNX son pequenos (politicas de redes neuronales de control tipicamente inferiores a unos pocos MB), aunque no se proporciona el tamano exacto de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politicas de control neuronal exportadas a ONNX; no se detalla la topologia) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de control robotico, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo formato ONNX) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible en los metadatos; el autor referencia la licencia original de Unitree RL Lab en `licenses/Unitree-RL-Lab.txt` para la politica oficial `unitree-v0` |
| Formato de pesos | ONNX (`exported/policy.onnx`) y configuracion YAML (`params/deploy.yaml`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de las redes (capas, dimensiones, tipo de red). Lo que si se especifica es la interfaz y el regimen de entrenamiento de cada politica. Todas producen, cada 20 ms, un vector de 29 valores correspondientes a los angulos objetivo de las 29 articulaciones del Unitree G1 EDU Plus.

El numero de observaciones de entrada varia segun la politica: 480 para las variantes sin par articular y 625 para la variante con observacion de par (`torque-on-28000`). El entrenamiento se realizo con PPO en entornos de simulacion. Las variantes documentadas son: `unitree-v0` (referencia oficial de Unitree RL Lab, revision 4960b84), `torque-off-28000` (entrenamiento base en terreno plano), `torque-off-mirror-32500` (2000 iteraciones adicionales con perdida de simetria izquierda-derecha desde la iteracion 30500), `torque-off-32999` (entrenamiento adicional en terreno plano y con baldosas irregulares desde la iteracion 28000), `torque-on-28000` (observacion de par, mismo presupuesto de entrenamiento que `torque-off-28000`), `torque-off-mujoco-sequential-33006` (8 iteraciones adicionales de PPO en MuJoCo) y `torque-off-isaac-mujoco-mixed-33006` (8 iteraciones adicionales de PPO mezclando Isaac y MuJoCo).

La variante con par requiere leer `tau_est` del SDK de Unitree en el orden articular de entrenamiento, aplicar un limite de ±200 N·m, escala 0.02 e historial de 5 pasos, tal como indica el `deploy.yaml` incluido.

## Capacidades

- Generacion de comandos de control articular: emite 29 angulos objetivo cada 20 ms para el Unitree G1 EDU Plus de 29 DoF.
- Locomocion en terreno plano: politicas entrenadas para caminar en superficie plana.
- Locomocion en terreno irregular: la variante `torque-off-32999` anade entrenamiento con baldosas irregulares.
- Control de direccion: la variante `torque-off-mirror-32500` anade una perdida de simetria orientada a maniobras de giro.
- Observacion de par articular: la variante `torque-on-28000` incorpora `joint_torque` como observacion obligatoria (625 observaciones).
- Politicas de diagnostico: dos variantes entrenadas con PPO adicional en MuJoCo (secuencial y mixto Isaac/MuJoCo) para comparar simuladores.
- Politica de carrera: existe una carpeta `running` con modelos ONNX de 4.6 y 4.8 m/s, configuracion de despliegue y resultados en MuJoCo sobre terreno plano.
- Politica de transporte de caja: existe una carpeta `carry` con un checkpoint PyTorch de la iteracion 45750 y resultados de evaluacion en Isaac Lab sobre terreno plano con una caja de 0.5 kg.

No se documentan capacidades de lenguaje, vision, tool calling ni razonamiento multi-paso, por tratarse de un modelo de control motor.

## Casos de uso

- Validacion de despliegue en robot real: usar `unitree-v0` como linea base oficial de Unitree RL Lab y comparar frente a las seis variantes experimentales en el mismo hardware, leyendo el manifiesto `manifest.json` para verificar formas de entrada y salida y hashes SHA-256.
- Estudio comparativo de observacion de par: ejecutar `torque-on-28000` frente a `torque-off-28000`, que comparten presupuesto de entrenamiento (iteracion 28000), para medir el impacto de anadir `joint_torque` en la estabilidad de la marcha.
- Investigacion sobre simetria en politicas de marcha: emplear `torque-off-mirror-32500`, entrenada 2000 iteraciones con perdida de simetria, para evaluar la mejora en maniobras de giro.
- Analisis de robustez a terreno irregular: comparar `torque-off-32999` (entrenada con baldosas irregulares) frente a `torque-off-28000` (solo terreno plano) para cuantificar la degradacion al cambiar de superficie.
- Diagnostico de sim-to-real y de simulador: usar las dos variantes de la iteracion 33006 (PPO secuencial en MuJoCo y mezcla Isaac/MuJoCo) para estudiar diferencias de comportamiento entre simuladores antes de transferir a hardware.
- Pruebas de locomocion a mayor velocidad: desplegar las politicas de la carpeta `running` (4.6 y 4.8 m/s) junto con su configuracion y resultados MuJoCo para caracterizar el limite de velocidad del G1 en terreno plano.
- Experimentos de manipulacion y transporte: partir del checkpoint PyTorch de la carpeta `carry` (iteracion 45750, caja de 0.5 kg) como base para entrenar o evaluar tareas de transporte de carga con el G1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento de la marcha en robot real aun no se ha medido. Se mencionan resultados de evaluacion en MuJoCo (carpetas `running` y variantes de diagnostico) y en Isaac Lab (carpeta `carry`), pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de politicas ONNX de control de 29 salidas, el consumo de memoria es previsiblemente minimo, pero no se aporta cifra.
- GPU recomendadas: no disponible. La inferencia de politicas ONNX de este tipo suele ejecutarse en CPU, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX con el runtime que elija el usuario y el SDK de Unitree para leer `tau_est` en las variantes con par. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La unica restriccion temporal documentada es que cada politica emite un vector de 29 angulos objetivo cada 20 ms (50 Hz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beshy3752/g1-29dof-locomotion-trial-20261118` | No disponible | No aplica | No medido en robot real | No disponible (referencia a licencia de Unitree RL Lab para `unitree-v0`) | Publico en Hugging Face, 0 descargas |
| Politica oficial Unitree RL Lab (`unitree-v0`) | No disponible | No aplica | Referencia oficial de despliegue | Licencia de Unitree RL Lab (en `licenses/Unitree-RL-Lab.txt`) | Repositorio GitHub de Unitree RL Lab, revision 4960b84 |
| Otras politicas de locomocion para Unitree G1 | No disponible | No aplica | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente a la politica oficial de Unitree RL Lab, de la que `unitree-v0` es una copia directa. No se identifican en la informacion proporcionada otros modelos comparables de terceros.

## Limitaciones y advertencias

- Rendimiento en robot real no medido: el propio autor declara que la marcha en hardware aun no se ha evaluado; los resultados disponibles son de simulacion (MuJoCo e Isaac Lab).
- Requisito de integracion manual para la variante con par: `torque-on-28000` necesita leer `tau_est` del SDK de Unitree en el orden articular de entrenamiento, con limite de ±200 N·m, escala 0.02 e historial de 5 pasos; hay que anadir y verificar esa conexion en el controlador de despliegue de Unitree RL Lab antes de usarla.
- Licencia no declarada en los metadatos del repositorio: solo se referencia la licencia original de Unitree RL Lab para la politica `unitree-v0`; el regimen de uso comercial de las variantes experimentales no esta claro.
- Artefacto experimental sin traccion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Dependencia de hardware especifico: las politicas estan disenadas para el Unitree G1 EDU Plus de 29 DoF; no se garantiza su portabilidad a otras configuraciones del robot.
- Integridad verificable pero sin auditoria externa: el autor indica que los ficheros se contrastaron por SHA-256 con los usados en evaluaciones MuJoCo previas, pero no hay verificacion independiente.
- Sin informacion sobre sesgos, alucinacion o cobertura idiomatica: no aplica a un modelo de control motor, pero tampoco se documentan limites de generalizacion fuera de los entornos de entrenamiento descritos.

## Enlaces

- Hugging Face: https://huggingface.co/beshy3752/g1-29dof-locomotion-trial-20261118
- Politica oficial de referencia Unitree RL Lab (revision 4960b84): https://github.com/unitreerobotics/unitree_rl_lab/tree/4960b84732b0c2ec593dccbfe963fda1bcd7b1e3/deploy/robots/g1_29dof/config/policy/velocity/v0
- Carpeta de politicas de carrera: https://huggingface.co/beshy3752/g1-29dof-locomotion-trial-20261118/tree/main/running
- Carpeta de politica de transporte de caja: `carry/torque-on-flat-box-carry-0p5kg-45750` dentro del mismo repositorio
- Ficheros de referencia citados en la model card: `manifest.json`, `licenses/Unitree-RL-Lab.txt`, `exported/policy.onnx`, `params/deploy.yaml`
