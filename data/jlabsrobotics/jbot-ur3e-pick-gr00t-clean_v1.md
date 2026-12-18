# jLabsRobotics/jbot-ur3e-pick-gr00t-clean_v1

## Resumen

jbot-ur3e-pick-gr00t-clean_v1 es una política vision-language-action (VLA) para robótica desarrollada por jLabsRobotics, obtenida mediante fine-tuning de NVIDIA GR00T N1.7-3B sobre 93 demostraciones teleoperadas. Resuelve una tarea concreta de pick-and-place: un brazo Universal Robots UR3e con pinza de vacío OnRobot VGC10 recoge un cartón de una mesa y lo deposita en una caja, todo en simulación con NVIDIA Isaac Sim 6.2.

El modelo tiene 3.000 millones de parámetros (heredados del base GR00T N1.7-3B), procesa dos cámaras RGB de 640x480 a 30 fps (una cenital y otra en la muñeca) más el estado articular de 6 ejes y una instrucción en lenguaje natural, y devuelve 40 pasos de acción a 30 Hz (objetivos de posición articular y señal de vacío on/off). Es relevante como ejemplo reproducible de fine-tuning de un VLA sobre hardware accesible (Jetson AGX Thor) y por su evaluación en bucle cerrado con objetos no vistos en entrenamiento (88 % de éxito, IC 95 %: 74-95 %).

La ficha refleja únicamente la información publicada en la model card; el modelo está en fase inicial (0 descargas, 0 likes) y no se ha probado en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en NVIDIA GR00T N1.7-3B |
| Parámetros totales | 3B (heredados del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | no disponible (repo de 0,0 GB; librería `gr00t`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA GR00T N1.7-3B, un VLA que combina percepción visual (dos cámaras RGB), estado propioceptivo (6 ángulos articulares en radianes más un bit de pinza) y una instrucción textual para predecir una secuencia de acciones. La salida son 40 pasos a 30 Hz (1,33 s de horizonte): objetivos de posición articular (40x6) y señal de vacío (40x1). La acción del brazo se entrena como relativa al estado actual y `Gr00tPolicy` la devuelve como objetivos absolutos; la acción de succión es absoluta. Se usa la etiqueta de embodiment `new_embodiment`.

El entrenamiento se realizó sobre el dataset `jklingman/UR3e-pick-n-place-sim-v2` en formato LeRobot v2.1: 93 demostraciones exitosas, 19 minutos a 30 fps, grabadas el 17 de diciembre de 2026 mediante teleoperación con J-bot, un brazo líder impreso en 3D con la geometría articular del UR3e y un gatillo para el vacío. Los cartones son productos de supermercado inventados con tamaños y masas realistas; en cada layout cambian la superficie de la mesa, el color de la caja, la iluminación y la pose de las cámaras (±3 mm y ±1° respecto a la nominal). No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de pick-and-place en simulación (Isaac Sim 6.2) para UR3e con pinza de vacío OnRobot VGC10.
- Control de pinza de vacío modelado: la ventosa solo agarra cuando su labio está plano sobre una cara del cartón, el vacío se acumula en una fracción de segundo y la fuerza de sujeción depende del vacío, área de la ventosa, masa del cartón y descentrado.
- Percepción visual con dos cámaras RGB (sin profundidad): cenital (modelo RealSense D435, FOV horizontal 69,4°) y de muñeca (modelo RealSense D405, FOV 87°, montada a 78 mm del eje de la herramienta e inclinada 10° hacia la ventosa).
- Seguimiento de instrucciones en lenguaje natural en inglés ("pick up the box and place it in the tote on the robot's right").
- Generalización a cartones no vistos en entrenamiento y a variaciones de mesa, iluminación y pose de cámara.
- No dispone de tool calling, capacidades de agente multi-paso, visión general fuera del dominio robótico ni soporte multilingüe más allá del inglés.

## Casos de uso

- Automatización de pick-and-place en células simuladas: el modelo ejecuta el ciclo completo (acercarse al cartón, activar vacío, elevar, transportar y soltar) en 9-19 s por intento, adecuado para validar layouts de célula antes de invertir en hardware real.
- Generación de datos sintéticos y aumento de datasets: al generalizar sobre cartones no vistos y perturbaciones de cámara, puede servir como política de referencia para comparar o filtrar nuevas demostraciones teleoperadas.
- Benchmark de fine-tuning de VLAs: con 93 demostraciones y 19 minutos de datos se obtiene un 88 % de éxito en bucle cerrado, lo que lo convierte en una línea base reproducible para estudiar cuántos datos necesita un VLA en una tarea estrecha.
- Investigación en control de pinzas de vacío: el modelo incorpora la dinámica del vacío (tiempo de formación de sello, histéresis de liberación) y puede usarse para estudiar estrategias de agarre con ventosa en simulación.
- Integración en pipelines de robótica con Jetson: la inferencia corre en un Jetson AGX Thor a ~117 ms por llamada en PyTorch sin TensorRT, lo que permite prototipar en hardware embebido.
- Validación de robustez a calibración: al entrenarse con perturbaciones de ±3 mm y ±1° en las cámaras, es útil para evaluar cuánta tolerancia de montaje admite una política VLA antes de fallar.
- Evaluación de despliegue con cross-fading: el esquema de ejecutar 16 de los 40 pasos y mezclar planes durante 5 pasos sirve como referencia para implementar control en tiempo real con políticas de horizonte largo.

## Benchmarks y rendimiento

| Evaluación | Resultado | Rango probable (95 %) |
|---|---|---|
| Bucle cerrado en Isaac Sim, cartones no vistos en entrenamiento | 35 / 40 (88 %) | 74 – 95 % |

No se han publicado otros resultados de benchmarks en la información disponible. La evaluación es exclusivamente en simulación; el modelo no se ha ejecutado en un robot real.

## Requisitos de hardware

- Inferencia medida en un Jetson AGX Thor: ~117 ms por llamada, PyTorch, sin TensorRT.
- VRAM estimada para inferencia: no disponible en la información proporcionada (modelo base de 3B; el repo del fine-tune ocupa 0,0 GB).
- GPU recomendadas: no disponible; el autor solo documenta ejecución en Jetson AGX Thor con `device="cuda"`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `gr00t` con `Gr00tPolicy` (commit `83485ee` de Isaac-GR00T), en Isaac Sim 6.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Esquema de ejecución: cada llamada devuelve 40 pasos; se descartan los pasos ya pasados, se ejecutan los 16 siguientes y se lanza la siguiente llamada antes de agotarlos, con cross-fading de 5 pasos entre planes. Velocidad articular limitada a 3 rad/s; el vacío permanece activo al menos 1,2 s y solo se libera tras 0,5 s de "off" estable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jbot-ur3e-pick-gr00t-clean_v1 | 3B (base GR00T N1.7-3B) | no disponible | 88 % (35/40) en pick-and-place simulado | nvidia-open-model-license | Hugging Face, repo de 0,0 GB |
| NVIDIA GR00T N1.7-3B (modelo base) | 3B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real; el éxito del 88 % corresponde a Isaac Sim 6.2 con el modelo de vacío simplificado.
- La pinza de vacío es un modelo simplificado (sello solo con labio plano, fuerza dependiente de masa y descentrado); el comportamiento en hardware real puede diferir.
- Las cámaras son RGB sin profundidad; la política depende de dos vistas concretas (cenital y muñeca) con FOV y montajes específicos.
- Requiere la versión exacta de Isaac-GR00T (commit `83485ee`); checkouts más antiguos pueden rechazar los ajustes del procesador guardados con el modelo.
- La convención articular es la del brazo líder J-bot, no el cero del UR3e: UR3e = J-bot + [0, −90°, 0, −90°, 0, 0]. Un error de conversión invalida las acciones.
- El vacío necesita lógica externa (mínimo 1,2 s activo, liberación tras 0,5 s de "off" estable); sin ella el vacío parpadea y se pierden la mayoría de agarres.
- Idioma único: inglés; la instrucción debe ser la frase de entrenamiento o muy similar.
- Licencia NVIDIA Open Model License: revisar sus términos antes de uso comercial.
- Sesgos y riesgo de alucinación: no documentados; al ser una política de acción, el fallo se manifiesta como agarres fallidos o trayectorias incorrectas, no como texto inventado.
- Repo de 0,0 GB y 0 descargas: los pesos pueden no estar publicados o estar en otro formato; verificar antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jLabsRobotics/jbot-ur3e-pick-gr00t-clean_v1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jklingman/UR3e-pick-n-place-sim-v2
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper referenciado (arXiv:2503.14734): https://arxiv.org/abs/2503.14734
