# HorizonRobotics/HWM-0-RoboLab

## Resumen

HWM-0 RoboLab es una política de manipulación robótica de un solo brazo desarrollada por Horizon Robotics (Beijing Horizon Information Technology Co., Ltd.) y publicada bajo licencia Apache 2.0. El modelo combina un codificador visión-lenguaje con un modelo de predicción de vídeo ("world model") para generar secuencias de acciones robóticas a partir de instrucciones en lenguaje natural y vistas de cámara.

El checkpoint está entrenado específicamente para el entorno NVIDIA RoboLab y consume tres vistas de cámara (hombro izquierdo, hombro derecho y muñeca) más el estado del robot para predecir siete deltas articulares y la apertura de la pinza, relativos a las posiciones articulares al inicio de la ventana de predicción. Con 5.034.874.395 parámetros y un repositorio de 27,4 GB en formato safetensors, se distribuye con la librería `hwm` y el pipeline `robotics` de Hugging Face.

Su relevancia radica en el enfoque de "world modeling" unificado: aprende de vídeos humanos, demostraciones robóticas e interacciones simuladas, y reutiliza las características del modelo de predicción de vídeo para la generación de acciones. El informe técnico asociado (arXiv:2612.24933) describe el escalado del aprendizaje robótico mediante esta arquitectura unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo (video prediction) + codificador vision-lenguaje + cabecera de acciones; detalles internos no disponibles |
| Parametros totales | 5.034.874.395 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de predicción definida como "prediction window", sin valor numérico) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (codificador vision-lenguaje; instrucciones en lenguaje natural sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `hwm`, requiere el directorio completo `HWM0Pipeline`) |

## Arquitectura y entrenamiento

HWM-0 sigue un esquema de world model para visión-lenguaje-acción: un codificador visión-lenguaje interpreta la instrucción y las vistas de cámara, mientras que el modelo de predicción de vídeo aporta las características que alimentan el modelo de acciones. Este último genera una secuencia de acciones robóticas (siete deltas articulares más apertura de pinza) relativas a las posiciones articulares al comienzo de la ventana de predicción.

El entrenamiento combina tres fuentes de datos: vídeos humanos, demostraciones robóticas e interacciones simuladas. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el uso compartido de representaciones del modelo de predicción de vídeo para la política de acción, lo que permite explotar datos de vídeo no etiquetados junto con demostraciones de robot.

## Capacidades

- Política de manipulación robótica de un solo brazo en el simulador NVIDIA RoboLab.
- Predicción de siete deltas articulares y apertura de pinza a partir de tres vistas de cámara (hombro izquierdo, hombro derecho y muñeca) y estado del robot.
- Condicionamiento por instrucciones en lenguaje natural mediante un codificador visión-lenguaje.
- Predicción de secuencias de acciones (no solo una acción puntual): genera una secuencia sobre la ventana de predicción.
- Capacidad de world model: predicción de vídeo como componente interno del pipeline.
- Aprendizaje a partir de vídeos humanos, demostraciones robóticas y simulación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de políticas en RoboLab: ejecutar los scripts de evaluación oficiales con `--model` apuntando al directorio `HWM0Pipeline` para medir la tasa de éxito de manipulación en tareas del benchmark, verificando la integridad del checkpoint con `SHA256SUMS`.
- Investigación en world models para robótica: reutilizar el componente de predicción de vídeo para estudiar cómo las representaciones visuales aprendidas mejoran la generación de acciones en manipulación.
- Aprendizaje a partir de vídeo humano: emplear el modelo como base para experimentos de transferencia de vídeos humanos a políticas robóticas, aprovechando que el entrenamiento mezcla vídeos, demostraciones y simulación.
- Generación de datos sintéticos en simulación: integrar la política en RoboLab para producir trayectorias etiquetadas que alimenten el entrenamiento de otros modelos de control.
- Control de brazo robótico con múltiples cámaras: usar las tres vistas (hombros y muñeca) más el estado articular como entrada para tareas de recogida y colocación en el simulador.
- Baseline para comparativas académicas: servir como referencia reproducible (pesos abiertos en Apache 2.0 y evaluación pública) frente a otras políticas visión-lenguaje-acción.
- Prototipado de percepción-acción conjunta: validar pipelines que combinan un codificador visión-lenguaje con un modelo de mundo antes de portar la política a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 5.034.874.395 parámetros en bfloat16 requiere aproximadamente 10 GB solo para pesos, más memoria para el codificador visión-lenguaje y los búferes del pipeline de predicción de vídeo; el repositorio ocupa 27,4 GB, por lo que conviene prever espacio en disco y VRAM adicionales.
- GPU recomendadas: no especificadas por el autor; el entorno objetivo es NVIDIA RoboLab, basado en Isaac Sim, lo que implica GPUs NVIDIA con soporte de RTX/RTX Pro o datacenter (A100, H100) según la escena de simulación.
- ¿Cabe en GPU de consumo?: no confirmado; el tamaño de pesos es compatible con GPUs de consumo de 24 GB o más, pero la simulación Isaac Sim y el pipeline de vídeo pueden exceder ese presupuesto.
- Opciones de despliegue: librería `hwm` con el directorio `HWM0Pipeline` y los scripts de evaluación de HorizonRobotics/HWM; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 RoboLab | 5.034.874.395 | no disponible | no disponible | Apache 2.0 | Hugging Face (HorizonRobotics/HWM-0-RoboLab) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en el entorno NVIDIA RoboLab y en manipulación de un solo brazo; su uso fuera de ese simulador no está validado.
- Las salidas son deltas articulares relativos a las posiciones al inicio de la ventana de predicción: cualquier integración debe respetar esa convención para evitar errores de control.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; al ser una política de acción, los fallos se manifiestan como trayectorias incorrectas más que como texto inventado.
- Idiomas soportados: no disponibles; el codificador visión-lenguaje no documenta cobertura lingüística.
- Licencia: los pesos son Apache 2.0, pero algunos assets de RoboLab tienen términos no comerciales y la licencia de Isaac Sim se aplica por separado; revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Al redistribuir pesos o derivados hay que incluir la licencia, marcar archivos modificados y conservar los avisos de copyright y atribución de `NOTICE.md` (sección 4 de Apache 2.0).
- El layout de evaluación cambió: para el formato anterior hay que usar el checkpoint original en un directorio separado (revisión `d0e3dd97188ac065a4832c2b5dcd7ecf9dd228e2`).
- No se documentan cuantizaciones oficiales; convertir los pesos a otros formatos no está soportado por el autor.
- Popularidad muy baja en el Hub (86 descargas, 0 likes) a fecha de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboLab
- Informe técnico: https://arxiv.org/abs/2612.24933
- Página del proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Scripts de evaluación: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- Checkpoint original (layout anterior): https://huggingface.co/HorizonRobotics/HWM-0-RoboLab/tree/d0e3dd97188ac065a4832c2b5dcd7ecf9dd228e2
- NVIDIA RoboLab: https://github.com/NVlabs/RoboLab
- Avisos de terceros de RoboLab: https://github.com/NVlabs/RoboLab/blob/ad45d4f974725d020f82c2b0d77d78533aeba2b3/THIRD_PARTY_NOTICES.md#bundled-assets
- Licencia de Isaac Sim: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/install_python.html
