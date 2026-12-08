# learner1119/gr00t-n1.7-posco-tray-isaac-dr-v3-50k

## Resumen

gr00t-n1.7-posco-tray-isaac-dr-v3-50k es un ajuste fino del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una tarea industrial concreta de manipulacion bimanual: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda, dentro de un flujo de trabajo denominado POSCO tray (FFW SH5). Se trata, por tanto, de una politica visomotora entrenada para controlar dos brazos y dos manos roboticas con 54 articulaciones en total.

El entrenamiento parte del backbone GR00T N1.7-3B, un modelo vision-language-action (VLA) que combina un modelo de lenguaje y vision con un cabezal de acciones. El ajuste se realizo sobre 100 episodios de 10 fps generados en Isaac Sim con randomizacion de dominio (pantallas, colores de objetos y bandejas, iluminacion) y fisica PhysX, con 50.000 pasos de entrenamiento en una unica GPU NVIDIA B200. La version v2.1 (etiqueta del 2026-12-08) modifica el final de los episodios (terminan tras el retroceso con la palma hacia arriba) y refuerza el cierre de la mano izquierda sobre el cilindro.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de un VLA open source para una celda de manipulacion bimanual concreta, con configuracion de modalidad y dataset publicados. No es un modelo de proposito general ni un modelo de lenguaje: es un artefacto de robotica ligado a un embodiment y a una tarea especificos, con cero descargas y sin licencia declarada en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7; backbone Cosmos-Reason2-2B segun config.json |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B); parametros del ajuste no desglosados |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints solo de modelo, sin estado del optimizador) |
| Tamano del repositorio | 12,6 GB |
| Entrada | Estado de 54 articulaciones (ambos brazos y manos, absolutas) + 3 camaras (cam_head, cam_wrist_left, cam_wrist_right) |
| Salida | Acciones de 54 articulaciones con horizonte de accion 30 |
| Epocas/pasos | 50.000 pasos, checkpoint cada 10.000 (seed 42) |
| Hiperparametros | lr 1e-4, warmup 0.05, weight decay 1e-5, batch global 32 |
| Entrenamiento | VLM y codificador visual congelados; etiqueta de embodiment NEW_EMBODIMENT |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GR00T N1.7, un VLA que acopla un backbone vision-language (en este caso Cosmos-Reason2-2B, referenciado por ruta de servidor en config.json y processor_config.json) con un cabezal generador de acciones. En este ajuste fino se congelan tanto el VLM como el codificador visual, de modo que el entrenamiento se concentra en el modulo de accion y en la adaptacion al nuevo embodiment, etiquetado como NEW_EMBODIMENT. La politica consume el estado absoluto de 54 articulaciones (dos brazos y dos manos) y tres flujos de imagen (camara de cabeza y dos camaras de muneca) y emite acciones con horizonte de 30 pasos.

Los datos de entrenamiento proceden del dataset learner1119/posco_square_cylinder_tray_mp_isaac_dr: 100 episodios a 10 fps con imagenes renderizadas en Isaac Sim y fisica PhysX, aplicando randomizacion de dominio sobre pantallas, colores de objetos y bandejas e iluminacion. Las trayectorias corresponden a movimientos MP planos ejecutados en simulacion. El ajuste se realizo durante 50.000 pasos con seed 42 en una B200, usando el codigo de la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T y los mismos ajustes que ejecuciones previas en H100. La version v2.1 introduce dos cambios de comportamiento: los episodios terminan tras el retroceso con la palma hacia arriba (sin volver a la pose inicial) y la mano izquierda cierra con mas fuerza sobre el cilindro para emular el comando que lo sujeta en el robot real.

## Capacidades

- Control visomotor bimanual: genera acciones absolutas para 54 articulaciones (dos brazos y dos manos) a partir de tres camaras y del estado articular.
- Ejecucion de tareas de pick-and-place especificas: colocar un saggar cuadrado en la bandeja derecha y un cilindro gris en la bandeja izquierda.
- Prediccion de acciones con horizonte de 30 pasos, adecuada para control por chunks en lazo cerrado.
- Generalizacion limitada a variaciones visuales gracias a la randomizacion de dominio del entrenamiento (colores, iluminacion, pantallas).
- Cierre reforzado de la mano izquierda sobre el cilindro, calibrado para el comando del robot real.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision como entrada; sin modo thinking ni audio documentados.

## Casos de uso

- Manipulacion bimanual en celda industrial: el modelo puede pilotar dos brazos con dos manos en una tarea de colocacion de piezas en bandejas, aprovechando el estado absoluto de 54 articulaciones y las tres camaras para coordinar ambas manos.
- Simulacion y validacion previa al despliegue: al haberse entrenado con imagenes de Isaac Sim y fisica PhysX, es adecuado para probar politicas en simulacion antes de transferirlas al robot real, reduciendo riesgo y coste.
- Transferencia sim-a-real con randomizacion de dominio: las variaciones de color, iluminacion y pantallas del dataset permiten evaluar la robustez visual de la politica ante cambios de apariencia en el entorno real.
- Investigacion en VLA y ajuste fino: sirve como referencia reproducible de como adaptar GR00T N1.7-3B a un embodiment nuevo con VLM y codificador visual congelados y un dataset pequeno (100 episodios).
- Benchmark de configuraciones de entrenamiento: los checkpoints cada 10.000 pasos permiten comparar el efecto del numero de pasos en el exito de la tarea sin reentrenar desde cero.
- Prototipado de pipelines de control por chunks: el horizonte de accion de 30 facilita integrar la politica en bucles de control que ejecutan bloques de acciones y replanifican con nuevas observaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors. Un modelo de 3B en precision completa requiere del orden de 6-12 GB solo para pesos, mas memoria para activaciones y las tres camaras; en cuantizacion de 8 o 4 bits el peso baja aproximadamente a 3-6 GB, aunque no se documentan cuantizaciones probadas.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se puede usar una GPU de datacenter (A100, H100, B200) o, con cuantizacion, una GPU de consumo con suficiente VRAM.
- Cabe en GPU de consumo: no confirmado; probablemente si en RTX 4090 (24 GB) o superiores en precision reducida, pero no hay datos publicados.
- Opciones de despliegue: el codigo de referencia es Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-isaac-dr-v3-50k | 3B (base) | no disponible | Manipulacion bimanual POSCO tray | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA fundacional general | no disponible en la informacion | Hugging Face (modelo base) |
| Otros VLA open source (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | Manipulacion robotica general | no disponible en la informacion | no disponible |

La comparacion cuantitativa con alternativas no es posible con la informacion proporcionada: no hay benchmarks publicados para este ajuste ni datos de rendimiento del modelo base en la informacion disponible.

## Limitaciones y advertencias

- Especializacion extrema: la politica esta entrenada para una unica tarea (saggar cuadrado en bandeja derecha, cilindro gris en bandeja izquierda) y un unico embodiment de 54 articulaciones; no generaliza a otras tareas ni a otras morfologias sin reentrenamiento.
- Dataset pequeno y sintetico: 100 episodios a 10 fps generados en Isaac Sim; la brecha sim-a-real puede ser significativa pese a la randomizacion de dominio.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial no esta autorizado de forma explicita y requiere consulta con el autor.
- Dependencia de rutas de servidor: config.json y processor_config.json referencian el backbone por una ruta de servidor; es necesario cambiarla a nvidia/Cosmos-Reason2-2B o a una copia local antes de usar el modelo.
- Sin estado del optimizador: los checkpoints son solo de modelo, lo que impide reanudar el entrenamiento exactamente desde un checkpoint.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado; al ser una politica robotica, el fallo se manifiesta como acciones incorrectas o inseguras, no como texto erroneo.
- Idiomas y contexto: no aplicables o no disponibles; el modelo no es conversacional.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-isaac-dr-v3-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_isaac_dr
- Repositorio de codigo (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
