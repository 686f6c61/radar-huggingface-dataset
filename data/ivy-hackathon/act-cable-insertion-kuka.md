# IVY-Hackathon/act-cable-insertion-kuka

## Resumen

ACT (Action Chunking Transformer) es una política de robótica entrenada para la tarea de inserción de cable (cable insertion) sobre un brazo KUKA LBR iisy en simulación. La publica el equipo IVY-Hackathon como resultado del Forgis x NVIDIA Physical AI Hackathon celebrado en Schlieren del 11 al 13 de diciembre de 2026. El modelo resuelve el problema de generar comandos de control de bajo nivel (ángulos articulares absolutos y apertura de pinza) a partir de observaciones visuales de dos cámaras y una instrucción de tarea codificada como one-hot de cuatro pasos.

Se trata de un checkpoint intermedio (paso 60.000 de los 100.000 planificados) con 51,6 millones de parámetros, empaquetado en formato LeRobot 0.7.1 y pesos safetensors. Su relevancia es acotada: es un artefacto de hackathon con resultados parciales y un fallo documentado en la fase final de la tarea, útil como referencia de implementación de ACT sobre datos simulados de Isaac Sim más que como política lista para producción.

No es un modelo de lenguaje ni un modelo multimodal general: no procesa texto libre ni mantiene conversación. La "instrucción" es un vector one-hot de cuatro componentes que indica el paso de la secuencia de ensamblaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer): backbone visual ResNet-18 + transformer de ancho 512 |
| Parametros totales | 51.623.559 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de acción en chunks de 50 pasos a 20 Hz |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (repo de 0,2 GB, librería LeRobot 0.7.1) |

## Arquitectura y entrenamiento

ACT combina un codificador visual ResNet-18 que procesa dos cámaras (muñeca y lateral, a 320x240) con un transformer de ancho 512 que predice chunks de 50 acciones. Las acciones son ángulos articulares absolutos de 6 grados de libertad más el estado de la pinza, emitidos a 20 Hz. La instrucción de tarea entra como one-hot de cuatro pasos, lo que permite condicionar la política a la fase del ensamblaje sin un codificador de lenguaje.

El entrenamiento usó el dataset `all_2143` (2.143 episodios expertos simulados, convertidos a LeRobot), con batch 32, tasa de aprendizaje 1e-5 y semilla 1000. Se detuvo a los 73.443 pasos de los 100.000 planificados, y el checkpoint publicado corresponde al paso 60.000. No se documentan fases de RLHF, DPO ni ajuste fino por refuerzo; es aprendizaje por imitación supervisado sobre demostraciones.

## Capacidades

- Control robótico de manipulación: predice trayectorias de articulaciones y pinza para inserción de cable.
- Percepción visual desde dos cámaras simultáneas (muñeca y lateral) a 320x240.
- Condicionamiento por instrucción de tarea mediante one-hot de cuatro pasos de la secuencia de ensamblaje.
- Generación de chunks de acción de 50 pasos, lo que reduce el error de compounding típico del control paso a paso.
- Ejecución en bucle cerrado dentro del simulador Isaac Sim mediante servidor socket compatible con el protocolo del servidor GR00T.
- No soporta tool calling, agentes, razonamiento multi-paso simbólico, ni capacidades multilingües.

## Casos de uso

- Referencia de implementación de ACT en LeRobot: sirve para replicar el pipeline de entrenamiento y despliegue de una política ACT sobre datos propios, dado que el repo incluye pesos cargables con `ACTPolicy.from_pretrained`.
- Punto de partida para fine-tuning en inserción de conectores: el checkpoint puede reentrenarse con más episodios o más pasos para corregir la fase de enchufado del módulo SFP.
- Evaluación de pipelines de simulación a real: útil para probar el protocolo socket (puerto 5630) y la integración con el servidor GR00T antes de sustituir la política por una más madura.
- Generación de datos sintéticos y aumento de dataset: las políticas ACT entrenadas en Isaac Sim pueden usarse para etiquetar o filtrar episodios nuevos en la misma tarea.
- Docencia y prototipado en robótica de manipulación: ejemplo completo de conversión de dataset, entrenamiento por imitación y evaluación en escenas no vistas con semilla fija.
- Pruebas de robustez ante variación de escena: el modelo se evaluó con escenas no vistas (semilla 5000), lo que permite usarlo como línea base de generalización en el simulador.
- Integración en bancos de pruebas de ensamblaje de cableado de fibra óptica (conector SFP): sirve para medir tiempos de ciclo y modos de fallo en la fase de inserción, aunque hoy no completa la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta una evaluación cualitativa en la celda simulada con escenas no vistas y semilla 5000: en los dos episodios que terminaron, la política extrae el extremo SFP de su soporte de forma autónoma pero falla al enchufar el módulo, tras 45 s y 47 s respectivamente. No se probó más allá.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que el cuello de botella es el renderizado de Isaac Sim, no el modelo.
- GPU recomendadas: no especificadas por el autor; para el simulador se requiere una GPU con soporte de ray tracing (gama RTX o superior).
- Cabe en GPU de consumo: sí, los pesos caben en cualquier GPU con al menos 1 GB de VRAM libre; la simulación exige más recursos.
- Opciones de despliegue: `tools/act_server.py` de `cable_sim` con `--model <carpeta> --port 5630`, o carga directa con `ACTPolicy.from_pretrained` de LeRobot.
- Latencia y throughput: no disponibles; la política emite chunks de 50 acciones a 20 Hz, es decir, un chunk cada 2,5 s de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT cable insertion KUKA (este) | 51,6 M | chunks de 50 pasos a 20 Hz | Inserción de cable, simulación | other | Hugging Face, 0 descargas |
| Políticas ACT de referencia de LeRobot | no disponible | configurable | Manipulación genérica | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas GR00T (NVIDIA) | no disponible | no disponible | Manipulación generalista | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint incompleto: paso 60.000 de 100.000 planificados, con el entrenamiento detenido a los 73.443 pasos.
- Fallo documentado: no completa la tarea; extrae el SFP pero no lo enchufa, con fallo tras 45 s y 47 s en los dos episodios evaluados.
- Evaluación muy limitada: solo dos episodios terminados, sin métricas de éxito agregadas ni repeticiones.
- Entrenado exclusivamente en simulación (Isaac Sim); no hay evidencia de transferencia a un KUKA LBR iisy real.
- Licencia "other" sin texto adicional en la model card: es necesario contactar con el autor antes de cualquier uso comercial.
- Sin capacidades de lenguaje, tool calling ni agentes; la "instrucción" es un one-hot de cuatro pasos, no texto libre.
- Riesgo de sobreajuste al dataset `all_2143` y a las condiciones de iluminación y cámara del simulador.
- Repo con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual; el riesgo equivalente es la ejecución de trayectorias erróneas en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IVY-Hackathon/act-cable-insertion-kuka
- Dataset de entrenamiento: https://huggingface.co/datasets/IVY-Hackathon/kuka-cable-insertion-sim
- Documentación de ACT en LeRobot: https://huggingface.co/docs/lerobot/act
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Forgis x NVIDIA Physical AI Hackathon (Schlieren, 11-13 dic 2026): no disponible enlace oficial en la información proporcionada.
