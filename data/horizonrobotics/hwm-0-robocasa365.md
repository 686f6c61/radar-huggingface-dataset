# HorizonRobotics/HWM-0-Robocasa365

## Resumen

HWM-0 (RoboCasa365) es una política de robótica —modelo de acción visión-lenguaje (VLA)— publicada por Horizon Robotics (Beijing Horizon Information Technology Co., Ltd.) para ejecutar tareas de cocina en el simulador RoboCasa365. El modelo recibe una instrucción en lenguaje natural y vistas de cámara, y predice una secuencia de comandos de robot: movimiento del efector final, apertura/cierre del gripper, movimiento de la base y modo de control.

Su rasgo diferencial es que integra un modelo de mundo de vídeo en el bucle de acción: un codificador visión-lenguaje interpreta la instrucción y las cámaras, y un modelo de acción reutiliza las características del modelo de predicción de vídeo para generar las acciones. El entrenamiento combina vídeos humanos, demostraciones de robots e interacciones simuladas, un enfoque de aprendizaje unificado que el informe técnico asocia a la escalabilidad del aprendizaje robótico.

El checkpoint evaluado cubre 50 tareas repartidas en grupos atómicos, vistos y no vistos. Se distribuye bajo Apache 2.0, con un repositorio de 37,5 GB en formato safetensors y la librería `hwm`. Es relevante para investigadores en manipulación robótica que necesiten una política de referencia reproducible en RoboCasa365 con pesos abiertos y permitidos para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con modelo de mundo de vídeo (encoder visión-lenguaje + modelo de predicción de vídeo + modelo de acción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada: instrucción en lenguaje natural y vistas de cámara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 37,5 GB, librería `hwm`, pipeline `robotics`) |

## Arquitectura y entrenamiento

HWM-0 es un modelo de acción visión-lenguaje acoplado a un modelo de mundo de vídeo. La entrada se compone de la instrucción de la tarea y las vistas de cámara; un codificador visión-lenguaje procesa ambos y el modelo de acción consume las características producidas por el modelo de predicción de vídeo para emitir una secuencia de comandos compuesta por movimiento del efector final, comandos de gripper, movimiento de la base y modo de control. La salida es, por tanto, una trayectoria de control de bajo nivel y no texto libre.

El entrenamiento se apoya en tres fuentes: vídeos humanos, demostraciones de robots e interacciones simuladas, según describe la model card. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, ni si se emplearon etapas de RLHF o DPO; el informe técnico (arXiv:2612.24933) es la referencia para esos detalles. El checkpoint publicado está orientado y evaluado específicamente sobre RoboCasa365, con 50 tareas en grupos atómicos, vistos y no vistos.

## Capacidades

- Generación de acciones de robot a partir de instrucciones en lenguaje natural y observaciones de cámara: efector final, gripper, base y modo de control.
- Modelo de mundo de vídeo: predicción de fotogramas futuros como representación intermedia para la política de acción.
- Ejecución de tareas de manipulación en cocina en RoboCasa365 (grupos atómico, visto y no visto; 50 tareas evaluadas).
- Condicionamiento multimodal: combinación de instrucción textual y múltiples vistas de cámara.
- Aprendizaje a partir de fuentes heterogéneas: vídeo humano, demostraciones de robot y simulación.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso en texto, visión generalista fuera del dominio robótico, audio ni modo de "pensamiento" explícito.

## Casos de uso

- Evaluación reproducible de políticas robóticas en RoboCasa365: el checkpoint se carga con los scripts de evaluación oficiales (`--model`) y permite comparar resultados en las 50 tareas atómicas, vistas y no vistas frente a otras políticas.
- Investigación en modelos de mundo para control: al reutilizar las características del modelo de predicción de vídeo para generar acciones, sirve de base para estudiar cómo la predicción de fotogramas mejora la generalización a tareas no vistas.
- Desarrollo de pipelines de manipulación en cocina en simulación: planificación y ejecución de secuencias como abrir cajones, manipular objetos o mover la base, con comandos de efector final y gripper generados directamente por el modelo.
- Aprendizaje por imitación a partir de vídeo humano: el modelo está entrenado con vídeos humanos, lo que lo hace adecuado como punto de partida para experimentos que combinen datos de vídeo sin etiquetar con demostraciones robóticas.
- Transferencia sim-a-real como línea de trabajo: aunque la evaluación publicada es en simulación, la predicción de movimiento de base y efector final en espacio de control lo convierte en candidato para estudiar el traslado a plataformas reales mediante ajuste fino.
- Banco de pruebas de agentes corporizados: la salida estructurada en movimiento, gripper, base y modo de control facilita integrarlo como componente de acción dentro de arquitecturas de agente con planificación de alto nivel.
- Referencia docente en robótica con IA: licencia Apache 2.0 y scripts públicos permiten usarlo en cursos y talleres de visión-lenguaje-acción y modelos de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la evaluación cubre 50 tareas de RoboCasa365 repartidas en los grupos atómicos, vistos y no vistos, sin cifras de éxito ni comparaciones numéricas en el texto disponible.

## Requisitos de hardware

- Tamaño del repositorio: 37,5 GB, lo que da una cota inferior del espacio en disco y de la memoria necesaria para cargar los pesos en su precisión publicada.
- VRAM estimada para inferencia: no disponible; no se especifica el número de parámetros ni la precisión de los pesos. Como referencia, un repositorio de este tamaño en peso de 16 bits implicaría decenas de miles de millones de parámetros y, por tanto, más de una GPU de gama alta; sin la cifra de parámetros no puede confirmarse.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, el despliegue completo en precisión nativa queda fuera de GPUs de consumo como RTX 4090 (24 GB) salvo que se publiquen versiones cuantizadas.
- Compatibilidad con GPU de consumo: no confirmada para el checkpoint publicado; no se ofrecen cuantizaciones GGUF ni versiones reducidas en la información disponible.
- Opciones de despliegue: los scripts de evaluación oficiales del repositorio de código (`examples/benchmarks`) mediante el argumento `--model`, junto con la librería `hwm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje de propósito general.
- Latencia y throughput: no disponible. La inferencia implica un modelo de predicción de vídeo y un modelo de acción, así que el coste será mayor que el de una política puramente de clasificación de acciones, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Dominio evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HWM-0 RoboCasa365 | VLA con modelo de mundo de vídeo | no disponible | no disponible | RoboCasa365, 50 tareas | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos alternativos de la misma categoría (políticas VLA con modelo de mundo para RoboCasa365), por lo que no puede construirse una comparativa numérica fiable.

## Limitaciones y advertencias

- Dominio restringido: el checkpoint está entrenado y evaluado para tareas de cocina en RoboCasa365; no hay evidencia de generalización a otros entornos, morfologías de robot o tareas fuera del simulador.
- Sin cifras de rendimiento publicadas en la información disponible: no puede estimarse la tasa de éxito esperada en tareas vistas ni no vistas.
- Riesgo de alucinación de acciones: al ser una política que emite comandos motores, los errores se traducen en trayectorias inválidas o colisiones en simulación, no en texto detectable por el usuario.
- Sesgos: no se documenta la composición demográfica ni la distribución de los vídeos humanos empleados en el entrenamiento, lo que impide evaluar sesgos de escena, objetos o instrucciones.
- Idiomas: no disponibles. No puede asumirse soporte multilingüe en las instrucciones.
- Licencia: los pesos se liberan bajo Apache 2.0, que permite uso comercial, pero exige incluir la licencia, marcar ficheros modificados y conservar avisos de copyright y atribución (incluido NOTICE.md), según la sección 4. Los activos y datasets de RoboCasa365 tienen licencia separada CC BY 4.0 y deben acreditarse a sus creadores al compartirlos.
- Reproducibilidad: la model card advierte de que el layout de evaluación cambió; para el layout anterior debe usarse el checkpoint original en un directorio separado. Además, se recomienda verificar la integridad con `sha256sum --check SHA256SUMS` tras la descarga.
- Requisitos de integración: es necesario descargar el directorio completo `HWM0Pipeline` y usar los scripts de evaluación del repositorio; no es un modelo conectable a un servidor de inferencia de texto estándar.
- Adopción temprana: el modelo se publicó en diciembre de 2026, con 50 descargas y 1 like en el momento de la consulta, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Robocasa365
- Informe técnico: https://arxiv.org/abs/2612.24933
- Página del proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Scripts de evaluación: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- Checkpoint original (layout de evaluación anterior): https://huggingface.co/HorizonRobotics/HWM-0-Robocasa365/tree/d5f26cd1c79af9a8116c51f7105b8d64e960fb6c
- RoboCasa365: https://github.com/robocasa/robocasa
- Licencia de activos de RoboCasa365: https://github.com/robocasa/robocasa/blob/b4684e6ee37d377cc392e98302a6b916d588b415/README.md#license
