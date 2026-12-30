# iMaxxgx/widowx-processor-install-models

## Resumen

Repositorio publicado por el usuario iMaxxgx que agrupa tres políticas de manipulación robótica para un brazo Trossen WidowX AI equipado con una placa base impresa y un procesador sobredimensionado. Las tareas entrenadas son "Install the processor in the socket and close the load plate." y "Open the load plate and put the processor back in the tray.", y todos los modelos se entrenaron exclusivamente con demostraciones simuladas, sin validación sobre hardware real.

El paquete incluye dos arquitecturas distintas: ACT (Action Chunking Transformer) en dos variantes (`1_act_new` y `3_act_fallback`) y una versión ajustada de pi0.5 (`2_pi05_new`), derivada de `lerobot/pi05_base`. Los pesos se distribuyen en el formato nativo que escribe Physical AI Studio, con exportaciones a OpenVINO para los tres modelos y a PyTorch adicionalmente para los modelos ACT. El repositorio ocupa 7,2 GB.

Es relevante para equipos de robótica que quieran reproducir un flujo de control basado en imitación con dos cámaras RealSense D405 y un brazo de 6 ejes, pero debe tratarse como material experimental: la propia model card advierte de que ninguno de los modelos se ha probado todavía en un brazo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y pi0.5 ajustado (variante derivada de `lerobot/pi05_base`, que contiene PaliGemma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de política robótica con horizonte de acción de 8 pasos) |
| Tipos de cuantizacion | no disponible; exportaciones a OpenVINO y, en los ACT, también a PyTorch |
| Idiomas soportados | no disponible (las instrucciones de tarea se dan literalmente en inglés) |
| Licencia | other / `see-below`; `2_pi05_new` sujeto a Gemma Terms of Use por contener PaliGemma |
| Formato de pesos | exportaciones `exports/<backend>/manifest.json` + pesos, en formato Physical AI Studio; OpenVINO para los tres, PyTorch para los ACT |

## Arquitectura y entrenamiento

Los tres modelos son políticas viso-motoras entrenadas por imitación sobre demostraciones simuladas. `1_act_new` es un ACT (transformer con chunking de acciones) con 50.000 pasos adicionales sobre 1.300 demostraciones nuevas; `2_pi05_new` es un ajuste fino de pi0.5 con 8.000 pasos extra sobre las mismas demostraciones; y `3_act_fallback` es un ACT anterior entrenado con una vista de muñeca más estrecha. Las entradas son dos cámaras RealSense D405 (`wrist` y `overview`, 640x480 a 30 fps) y el estado articular (6 articulaciones en grados más gripper en metros, tal como las entrega el driver WidowX AI de Physical AI Studio).

Los modelos se evalúan con un horizonte de ejecución de 8 pasos por arranque. La geometría es fija y estrecha: la cámara `overview` debe situarse a 0,31 m delante de la base del brazo, 0,50 m a la derecha y 0,42 m de altura, con tolerancia de unos 1 cm y 1 grado; la placa debe estar centrada a 30 cm delante de la base y 6,5 cm a la derecha. No se informa de número total de pasos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Ejecución de dos tareas de manipulación concretas, una de instalación del procesador y cierre del zócalo, y otra de apertura del zócalo y devolución del procesador a la bandeja.
- Control viso-motor a partir de dos cámaras (`wrist` y `overview`) y del estado articular del brazo WidowX AI.
- Ejecución de secuencias de 8 pasos por inferencia con política de chunking (ACT), lo que permite replanificación periódica.
- Exportación a OpenVINO para inferencia optimizada en los tres modelos; exportación a PyTorch para los dos ACT.
- No consta soporte de tool calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.

## Casos de uso

- Validación en simulación de una tarea de ensamblaje de CPU: los modelos `1_act_new` y `2_pi05_new` completaron 100 de 100 arranques individuales en simulación, por lo que sirven para repetir la tarea en entornos simulados antes de tocar hardware.
- Pruebas de encadenamiento de 8 pasos: `1_act_new` alcanzó 12/12 ejecuciones de 8 pasos y `2_pi05_new` 9/12, lo que permite caracterizar la robustez a largo plazo en bucle cerrado.
- Banco de pruebas con OpenVINO: las tres políticas tienen exportación OpenVINO, lo que permite medir latencia y throughput en CPU o GPU antes de integrar un controlador real.
- Investigación sobre ACT frente a pi0.5 en la misma tarea: el repositorio ofrece ambos modelos entrenados sobre el mismo conjunto de demostraciones, lo que facilita comparaciones controladas de arquitectura.
- Fallback con vistas recortadas: `3_act_fallback` está entrenado con una vista `wrist` recortada (1280x720 recortado a 58 grados y escalado a 640x480) y logra 93/100 arranques con ese recorte, útil cuando la cámara disponible no puede capturar el campo completo.
- Integración con Physical AI Studio: los pesos siguen el formato de manifiesto de esa herramienta, de modo que pueden cargarse sin conversión en pipelines de la misma.
- Reproducción de un entorno de laboratorio de bajo coste: la configuración de cámaras RealSense D405 y posiciones de cámara y placa documentadas permite montar el setup físico sin ingeniería inversa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son evaluaciones cualitativas y de tasa de éxito en simulación:

| Modelo | Arranque individual (simulacion) | Ejecuciones de 8 pasos (simulacion) |
|---|---|---|
| `1_act_new` | 100 de 100 | 12 de 12 |
| `2_pi05_new` | 100 de 100 | 9 de 12 |
| `3_act_fallback` | 93 de 100 con vista de muñeca recortada | No probado con ese recorte |

## Requisitos de hardware

- No se publican requisitos de VRAM ni latencias oficiales; el tamaño total del repositorio es de 7,2 GB, repartido entre tres modelos y encuadres de exportación OpenVINO y PyTorch.
- Las exportaciones a OpenVINO permiten ejecutar inferencia en CPU con aceleración multimedia o en GPU integrada, adecuado para estaciones de laboratorio.
- Para los ACT en PyTorch se requiere presumiblemente GPU de gama media para tasas de vídeo (640x480 a 30 fps en dos cámaras), pero no hay cifras verificadas.
- No hay datos para determinar si cabe en GPU de consumo como RTX 4090; dada la naturaleza de la tarea (dos cámaras a 640x480 y un brazo de 6 ejes) es plausible, pero no está confirmado.
- Opciones de despliegue documentadas: Physical AI Studio con manifiestos y backends OpenVINO y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Rendimiento en sim. | Licencia |
|---|---|---|---|---|
| `1_act_new` | ACT | Instalar/retirar CPU | 100/100 arranques; 12/12 de 8 pasos | other (`see-below`) |
| `2_pi05_new` | pi0.5 ajustado | Instalar/retirar CPU | 100/100 arranques; 9/12 de 8 pasos | other (`see-below`), sujeto a Gemma Terms of Use |
| `3_act_fallback` | ACT con vista más estrecha | Instalar/retirar CPU | 93/100 con recorte | other (`see-below`) |
| `lerobot/pi05_base` | pi0.5 base | Política robótica general | No comparable | Gemma Terms of Use |

No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Todos los modelos se entrenaron exclusivamente sobre demostraciones simuladas y ninguno se ha probado en un brazo real. La model card recomienda mantener una mano sobre la parada de emergencia.
- La geometría es muy restrictiva: la cámara `overview` solo tolera desviaciones de aproximadamente 1 cm y 1 grado respecto a la posición documentada, y la placa debe situarse en un punto concreto (30 cm delante de la base, 6,5 cm a la derecha).
- Los modelos solo comprenden cambios pequeños en el entorno; no generalizan a otras posiciones de cámara o del objeto.
- La variante `3_act_fallback` no se ha probado con el recorte de imagen sugerido para ejecuciones de 8 pasos.
- El arranque desde todas las articulaciones a cero solo se validó para `3_act_fallback` (39 de 40 arranques); no se probó de forma independiente para `1_act_new` y `2_pi05_new`.
- Riesgo de alucinación de trayectorias y fallos de agarre no cuantificados: no hay evaluación de ámbito, ni pruebas adversarias, ni límites de fuerza.
- Licencia restrictiva: `2_pi05_new` contiene PaliGemma y queda sujeto a las Gemma Terms of Use, lo que condiciona el uso comercial; el resto de modelos se publica como `other` con `see-below`, sin condiciones detalladas.
- No hay información sobre idiomas soportados; las instrucciones de tarea se especifican literalmente en inglés y el modelo no es un modelo de lenguaje conversacional.

## Enlaces

- Repositorio: https://huggingface.co/iMaxxgx/widowx-processor-install-models
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
