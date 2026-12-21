# cagataydev/microduck-103-the-decoy

## Resumen

Microduck-103-the-decoy es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo simulado tipo pato, denominado "Duck the Mini". Lo desarrolla el usuario cagataydev y se publica como un artefacto experimental de simulación, no como un modelo de lenguaje: su pipeline es `robotics` y su propósito es generar comandos motores que produzcan una maniobra lateral (desplazamiento a un lado con giro de cabeza en sentido contrario) sobre una red de marcha congelada.

El artefacto se distribuye en formato ONNX (`policy.onnx`) y se ejecuta en el simulador mjlab/MuJoCo con 65 observaciones a 50 Hz y 15 salidas a escala de acción 1.0, manteniendo estado recurrente (`h_in`, `c_in`). La relevancia es acotada: sirve como ejemplo reproducible de un flujo completo de entrenamiento RL en simulación (64 mundos de prueba de humo, 128 actualizaciones PPO sobre 1.024 mundos) con evaluación controlada frente a una línea base sin corrección aprendida.

El modelo declara 200/200 aprobados en el conjunto de test held-out, pero el propio autor advierte de que esos resultados caracterizan un entorno de simulación muy estrecho y no permiten establecer ninguna ventaja en hardware real. No se ha probado con entrada Bluetooth ni en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente (observaciones de 65 dimensiones, estado `h_in`/`c_in` de 1x1x1 float32, 15 salidas); red de marcha congelada más corrección PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de control de 4 segundos a 50 Hz (32 decisiones por rollout) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | en (etiqueta de la model card; no es un modelo de lenguaje) |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se construye sobre una red de marcha congelada y añade una corrección aprendida mediante PPO que ajusta movimiento lateral, corrección de deriva, rumbo (heading) y mirada (gaze). Durante el entrenamiento se muestrearon ambas direcciones (derecha e izquierda). En los casos de desarrollo se acortó la ventana fija de impulso lateral del tick 90 al tick 72 y se ajustó el impulso lateral nominal de −0,54 a −0,59; la misma temporización e impulso nominal se aplican al control sin corrección.

El entrenamiento se ejecutó en un job de Hugging Face: primero una prueba de humo de 64 mundos y después 128 actualizaciones PPO en mjlab sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint desplegado (`p127`) se fijó sobre 16 semillas de desarrollo y una revisión en el dashboard antes de abrir el conjunto de test nuevo. La inferencia requiere inicializar `h_in` y `c_in` a ceros float32 de forma 1x1x1 y realimentar las salidas de estado en cada paso; el runtime controla la boca.

La evaluación se realizó sobre el modelo CAD completo en MuJoCo, con retrasos de motor simulados, alimentación de 6,8–8,1 V y fricción del suelo variada hasta un 12%. Cada ejecución comprueba postura erguida, contactos al suelo que no sean pies, límites articulares muestreados (excluida la boca), apoyo de ambos pies al finalizar y menos de 6 mm de movimiento en el último medio segundo.

## Capacidades

- Control motor simulado de un robot bípedo tipo pato: desplazamiento lateral con corrección de deriva y control de rumbo.
- Giro de cabeza en sentido contrario al desplazamiento (al menos 30°) durante el trayecto.
- Expresión de estilo: dos zancadas del pie líder, caída de pico de al menos 12 mm y mirada de retorno de 8° hacia los pies.
- Ejecución bidireccional: el comando `[0.10, 0, 0]` selecciona desplazamiento a la derecha con mirada a la izquierda; `[-0.10, 0, 0]` invierte el sentido.
- Mantenimiento de postura erguida y estabilidad final (ambos pies apoyados, deriva final inferior a 6 mm).
- Estado recurrente explícito (`h_in`, `c_in`) para control dependiente de la historia a 50 Hz.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Replicación de experimentos de RL en simulación: el repositorio incluye el código fuente del actor, las recompensas de tarea y la evaluación, de modo que un investigador puede relanzar el entrenamiento PPO con `nextgen_task.py 103 1024 128` y comparar curvas frente al checkpoint publicado.
- Estudio de métodos de control residual: la corrección PPO se aplica sobre una red de marcha congelada, lo que permite analizar cuánto aporta una capa aprendida frente a una rutina fija con los mismos estímulos y temporización.
- Validación de pipelines de exportación a ONNX para robótica: el artefacto `policy.onnx` con 65 entradas, 15 salidas y estado recurrente sirve para probar integraciones de inferencia en runtime antes de llevar políticas a hardware.
- Docencia y demostración de evaluación controlada: el par de conjuntos de datos (`fresh-p127.json` y `fresh-base.json`) ejemplifica cómo separar el efecto de la corrección aprendida del de la línea base en un diseño con 100 ensayos por dirección.
- Pruebas de robustez a perturbaciones de simulación: el protocolo varía alimentación (6,8–8,1 V), fricción del suelo (hasta 12%) y retrasos de motor, lo que permite reutilizar el arnés para medir sensibilidad a esas variables.
- Reconstrucción de la maniobra en el dashboard de "Duck the Mini": el manifiesto (`manifest.json`) y el ensayo de ejemplo (`clip.json`) permiten reproducir la secuencia de vídeo con las mismas señales de mando (4 segundos a velocidad normal, comando por defecto `[0.10, 0, 0]`).

## Benchmarks y rendimiento

| Prueba held-out | Aprobados primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 200/200 | 200/200 | 6,8° | 2,06° |
| Misma rutina sin corrección aprendida (control) | 200/200 | 200/200 | 6,8° | 2,04° |

Datos adicionales del autor: 100 ensayos por dirección (derecha 100/100 PPO y 100/100 control; izquierda 100/100 PPO y 100/100 control). Objetivo por dirección: al menos 90 éxitos, finalizar al menos 12 cm hacia el lado elegido, deriva frontal máxima inferior a 4 cm y giro de cabeza de al menos 30° en sentido contrario. En la revisión física del dashboard, la inclinación máxima fue de 6,8° con el comando por defecto y la prueba con comando nulo se mantuvo a menos de 1,3 mm del punto de partida.

El autor señala que los totales de aprobados empatan y que solo la versión PPO superó 0 ensayos emparejados, mientras que solo el control superó 0; estas ejecuciones caracterizan un entorno de simulación estrecho y no pueden establecer un beneficio en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros, por lo que la política es presumiblemente muy pequeña y cabe en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se ejecutó en un job de Hugging Face con dispositivo CUDA y 1.024 mundos simulados en paralelo.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el formato ONNX y el tamaño del artefacto, la inferencia no debería requerir GPU dedicada.
- Opciones de despliegue: runtime propio del proyecto "Duck the Mini" y ONNX Runtime; el entrenamiento y la evaluación usan mjlab y MuJoCo, con entorno gestionado por `uv` (Python 3.12).
- Latencia y throughput: no disponible; la única cifra temporal publicada es la frecuencia de control de 50 Hz y la ventana de 4 segundos por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-103-the-decoy | no disponible | 4 s a 50 Hz | 200/200 primarios; 200/200 con estilo | Apache 2.0 (código y política) | Hugging Face, ONNX |
| Control sin corrección aprendida (misma rutina) | no disponible | 4 s a 50 Hz | 200/200 primarios; 200/200 con estilo | Apache 2.0 | Incluido en el mismo repositorio |
| Otras políticas de locomoción RL para robots bípedos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables externos en la información proporcionada; la única comparación documentada es interna, frente a la línea base sin corrección aprendida.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no se realizó ninguna prueba en hardware ni se usó entrada Bluetooth; el autor advierte explícitamente de que los resultados no establecen beneficio en un robot físico.
- Entorno de evaluación estrecho: los 200/200 corresponden a un conjunto de test acotado (100 ensayos por dirección) con condiciones de alimentación, fricción y retrasos de motor dentro de rangos fijos.
- Empate con la línea base en aprobados primarios y de estilo: la corrección PPO no mejora el recuento total, solo cambia qué ensayos emparejados supera cada variante; no debe interpretarse como una mejora de rendimiento.
- Sin datos de parámetros, cuantización ni latencia: no es posible estimar coste de inferencia ni comparar eficiencia con otras políticas.
- Reproducibilidad limitada: el propio autor indica que los resultados pueden variar entre ejecuciones de entrenamiento.
- Restricción de licencia en medios: el código y la política son Apache 2.0, pero los medios renderizados (vídeo, imágenes) están bajo CC BY-NC-SA 4.0, lo que impide su uso comercial.
- Dependencia de componentes de terceros: la geometría 3D procede del modelo de Pollen Robotics y los componentes upstream conservan sus propios términos, según `NOTICE.md`.
- Sin soporte multilingüe ni de texto: la etiqueta de idioma `en` no implica capacidades lingüísticas; el artefacto no genera ni comprende texto.
- Estado recurrente obligatorio: omitir la realimentación de `h_in` y `c_in` en cada paso invalida el comportamiento esperado de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-103-the-decoy
- Política ONNX: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/policy.onnx
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/media/preview.mp4
- Ensayo de ejemplo: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/clip.json
- Manifiesto del dashboard: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/manifest.json
- Datos de la prueba held-out (PPO): https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/evidence/fresh-p127.json
- Datos de la prueba held-out (control): https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/evidence/fresh-base.json
- Registro de selección de checkpoint: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/evidence/selection.json
- Código fuente de entrenamiento: https://huggingface.co/cagataydev/microduck-103-the-decoy/tree/main/evidence/source
- Créditos y atribuciones: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/NOTICE.md
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-103-the-decoy/blob/main/LICENSE-APACHE-2.0.txt
- Licencia de medios CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
