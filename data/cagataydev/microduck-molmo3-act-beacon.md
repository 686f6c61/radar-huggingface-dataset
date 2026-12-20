# cagataydev/microduck-molmo3-act-beacon

## Resumen

MicroDuck Molmo3 + ACT Beacon es un controlador modular para robótica que combina un modelo de visión-lenguaje (Molmo3-4B de AllenAI) con una política de imitación ACT entrenada para el robot bípedo MicroDuck en simulación MuJoCo. El sistema resuelve una tarea concreta: dado un punto de referencia concreto (un poste de color rojo o azul) y una instrucción en inglés, el VLM señala en la imagen de cámara el objetivo solicitado, un adaptador determinista valida la elección y la política ACT ejecuta la marcha hacia ese objetivo.

El repositorio no entrena ni redistribuye pesos de Molmo3; ambos modelos permanecen congelados y el adaptador de enrutamiento es código propio bajo licencia MIT. La relevancia radica en que demuestra un patrón de integración VLM + política de control en robótica con métricas de evaluación reproducibles: 229/256 aproximaciones correctas, 109/128 pares completos y una mediana de 2,18 s para la selección del objetivo en una A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular: VLM Molmo3-4B (selección de punto) + adaptador de enrutamiento determinista + política ACT (LeRobot) |
| Parametros totales | No disponible (Molmo3-4B: 4B; ACT: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (instrucciones de texto); no se especifican otros idiomas |
| Licencia | MIT para el código de enrutamiento original; componentes con licencias separadas |
| Formato de pesos | No disponible (los pesos de Molmo3 y ACT se descargan de sus repositorios publicados; el repo tiene 0,0 GB) |

## Arquitectura y entrenamiento

El sistema es un controlador modular con tres etapas encadenadas. Primero, Molmo3-4B recibe una única vista sintética de cámara y una instrucción en inglés, y genera un punto una sola vez antes de iniciar la marcha. Segundo, un adaptador fijo comprueba si hay un píxel rojo o azul dominante en un radio de seis píxeles alrededor del punto; si el punto falta, es múltiple, ambiguo o está demasiado lejos, el adaptador emite un comando cero para el ensayo y nunca proporciona un objetivo de reserva. Tercero, la política ACT recibe el color seleccionado, fotogramas RGB en vivo y ángulos de las articulaciones, y predice ocho comandos a 10 Hz (aplica dos y vuelve a observar).

La política ACT se entrenó con el dataset `cagataydev/microduck-beacon-demonstrations` y se publica en el repositorio `cagataydev/microduck-act-beacon`. El adaptador fija la velocidad lateral a cero, limita la velocidad frontal a 0,36 m/s y la tasa de giro a ±1,52 rad/s, y detiene el robot por debajo de 0,067 m/s. La marcha VelStand se ejecuta a 50 Hz. No se indica el número de tokens de entrenamiento del VLM ni detalles de RLHF/DPO; ambos modelos se usan congelados.

## Capacidades

- Selección de objetivo visual: localiza un poste de color (rojo o azul) en una imagen de cámara a partir de una instrucción en inglés.
- Comprensión de instrucciones variadas: funciona con peticiones directas, paráfrasis, referencias espaciales ("izquierda" o "derecha") y exclusiones ("evita el otro color").
- Enrutamiento determinista: valida la predicción del VLM y descarta selecciones ambiguas sin objetivo de reserva.
- Control de locomoción: la política ACT genera comandos de marcha a 10 Hz para aproximarse al poste seleccionado.
- Ejecución en simulación MuJoCo con cámara sintética estabilizada y marcadores virtuales.
- No dispone de tool calling, capacidades de agente multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de integración VLM + control robótico: el repositorio sirve como referencia reproducible para medir si la selección de objetivo del VLM conduce a una aproximación exitosa, con métricas separadas por tipo de instrucción (familiar, paráfrasis, espacial, exclusión).
- Investigación en grounding visual para robótica: permite estudiar la precisión de Molmo3-4B señalando objetivos en imágenes de cámara antes de ejecutar una política de control, con predicciones de punto y tiempos registrados en `grounding.json`.
- Desarrollo de adaptadores de seguridad: el adaptador determinista que descarta puntos ambiguos o lejanos y emite comando cero puede reutilizarse como capa de validación en otros pipelines VLM + actuador.
- Prototipado de políticas de imitación ACT: el código y la simulación permiten reentrenar o sustituir la política ACT manteniendo el mismo contrato de entrada (color seleccionado, RGB, ángulos de articulación).
- Benchmarking de instrucciones en lenguaje natural: la tabla de evaluación por grupos (64/64 en color familiar, 49/64 en paráfrasis, 52/64 en espacial, 64/64 en exclusión) sirve para comparar variantes de prompting o de modelo base.
- Docencia y demostraciones de robótica simulada: el repositorio incluye un vídeo de repetición, el simulador con geometría de Pollen Robotics y scripts para reproducir las rutas con `beacon_route.py`.

## Benchmarks y rendimiento

| Instrucción | Color correcto seleccionado | Sin selección | Aprobados | Ambos colores |
|---|---:|---:|---:|---:|
| Color familiar | 64/64 | 0 | 64/64 | 32/32 |
| Paráfrasis no vista | 49/64 | 0 | 49/64 | 24/32 |
| Izquierda o derecha | 52/64 | 0 | 52/64 | 21/32 |
| Evitar el otro color | 64/64 | 0 | 64/64 | 32/32 |

Agregado: 229/256 aproximaciones y 109/128 pares completos sobre 32 layouts independientes reutilizados en los cuatro grupos. Mediana de 2,18 s para la selección del objetivo en una A100, adicional a los 3,8 s de aproximación. Criterio de aprobación: el robot debe terminar a 14–30 cm del poste solicitado, con menos de 0,42 rad de error de rumbo, menos de 3,5 cm de deriva en el último medio segundo, tronco erguido y al menos 11,5 cm de distancia a ambos postes.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El componente VLM es Molmo3-4B y la política ACT es de tamaño no especificado.
- GPU recomendadas: A100 (usada para medir la latencia de 2,18 s en la selección del objetivo).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante los scripts del repositorio (`beacon_route.py` para rutas cacheadas y `beacon_molmo.py` para generar nuevos puntos con el entorno de requisitos del VLM); simulación MuJoCo; política ACT en formato LeRobot.
- Latencia y throughput: mediana de 2,18 s por petición individual al VLM tras la carga, en A100; la marcha VelStand se ejecuta a 50 Hz y la política ACT predice a 10 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck Molmo3 + ACT Beacon | Pipeline VLM + política ACT para MicroDuck | Molmo3-4B + ACT (no disponible) | No disponible | 229/256 aproximaciones; 109/128 pares | MIT (código); componentes con licencias propias | Hugging Face |
| MicroDuck ACT Beacon | Política ACT sola | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Molmo3-4B | VLM | 4B | No disponible | No disponible | Términos propios de AllenAI | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son de simulación con cámara sintética estabilizada y marcadores virtuales; no demuestran evitación de obstáculos, transferencia a cámara real ni operación segura en hardware físico.
- El adaptador nunca proporciona un objetivo de reserva: si Molmo3 falla o produce un punto ambiguo, el ensayo termina con comando cero.
- El rendimiento cae en paráfrasis (49/64) y referencias espaciales (52/64) frente a color familiar y exclusión (64/64).
- Solo se admiten instrucciones en inglés y colores rojo y azul con un radio de seis píxeles alrededor del punto.
- La licencia MIT cubre únicamente el código de enrutamiento original; los pesos de Molmo3 tienen términos propios y no se redistribuyen.
- El simulador incluye geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, con restricción no comercial, lo que afecta a usos comerciales del paquete completo.
- La marcha VelStand es una dependencia separada y el cargador de políticas de articulaciones del panel usa una interfaz distinta.
- Riesgo de alucinación del VLM en la selección de punto no cuantificado más allá de los casos "sin selección" (0 en todas las categorías) y de los fallos de color incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon
- Modelo base ACT: https://huggingface.co/cagataydev/microduck-act-beacon
- Molmo3-4B: https://huggingface.co/allenai/Molmo3-4B
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Políticas MicroDuck (VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio MicroDuck RL: https://github.com/pollen-robotics/microduck_rl
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/resolve/main/replay.mp4
- Predicciones de punto: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/blob/main/grounding.json
- Resumen de enrutamiento: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/blob/main/routing.json
- Evaluaciones por grupo: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/tree/main/familiar (y carpetas `paraphrase`, `spatial`, `exclude`)
- Archivo fuente: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/blob/main/source.tar.gz
- Sumas de comprobación: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/blob/main/SHA256SUMS
- Créditos del simulador: https://huggingface.co/cagataydev/microduck-molmo3-act-beacon/blob/main/licenses/README.md
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
