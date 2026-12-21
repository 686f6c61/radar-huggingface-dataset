# cagataydev/microduck-043-simon-says

## Resumen

microduck-043-simon-says es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo simulado tipo pato, denominado "microduck". Lo desarrolla el autor cagataydev como parte de una colección de 100 políticas experimentales publicadas en Hugging Face. El modelo resuelve un problema concreto de control motor: ejecutar giros precisos de cabeza y postura ante instrucciones de texto válidas ("SIMON SAYS LEFT" y "SIMON SAYS RIGHT") y permanecer inmóvil ante señuelos (instrucciones incompletas, con palabras extra o la palabra "STOP").

La política se exporta en formato ONNX y requiere un host de simulación que genera las secuencias de comandos a 50 Hz. No incorpora reconocimiento de voz ni comprensión del lenguaje: el host reconoce las dos cadenas de texto exactas y transmite la intención y el tiempo al actor neuronal. El entrenamiento parte de una red congelada (VelStand) que aporta los objetivos articulares originales, sobre la que se entrena una red pequeña de correcciones motoras acotadas.

El modelo es relevante como ejemplo reproducible de entrenamiento de control motor con RL en simulación (mjlab), con evaluación rigurosa de límites articulares, contacto con el suelo y seguimiento de consigna. Su alcance es estrictamente experimental y de simulación: no está pensado para despliegue en hardware real ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red congelada VelStand (control de robot simulado); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el host reconoce dos comandos de texto exactos) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | en (solo las cadenas "SIMON SAYS LEFT" y "SIMON SAYS RIGHT") |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es un actor neuronal pequeño que produce correcciones motoras acotadas sobre los objetivos articulares que genera una red VelStand congelada. El entrenamiento se realizó con PPO en el entorno de simulación mjlab, con un generador de comandos a 50 Hz que aporta la temporada y la intención de cada ronda. El experimento no incluye reconocimiento de voz ni comprensión del lenguaje aprendida: el host identifica las dos cadenas de texto exactas y las traduce en señales de control.

La evaluación se realiza con un evaluador CAD completo que comprueba límites articulares y contacto con el suelo cada 5 ms. Se considera aprobada una ronda si, ante una instrucción válida, la mediana del yaw de cabeza firmado entre el 41 % y el 69 % de la ronda alcanza 0.53 radianes multiplicados por la intensidad de la señal; ante un señuelo, el yaw absoluto debe permanecer por debajo de 0.18 radianes entre el 23 % y el 91 % de la ronda. Un contacto no podálico con el suelo, una inclinación máxima superior a 20° o una violación de límite articular hacen fallar el ensayo. En rutinas estacionarias se exige además un desplazamiento planar no superior a 40 mm respecto a la posición asentada.

Los ensayos frescos abarcan tensiones de 6.50–8.19 V, dos lados de arranque, tres multiplicadores de fricción y distintos retardos de actuador. Una prueba de estrés separada de 32 casos combina un retardo motor fijo de 35 ms con multiplicadores de fricción de 0.71 y 1.29.

## Capacidades

- Control motor simulado de un robot bípedo tipo pato: giros de cabeza y ajustes de postura con seguimiento preciso de consigna.
- Reconocimiento de dos comandos de texto exactos en el host ("SIMON SAYS LEFT" y "SIMON SAYS RIGHT"); el modelo no procesa texto por sí mismo.
- Rechazo de señuelos: instrucciones incompletas, con palabras extra o "STOP" no provocan movimiento.
- Ejecución de rutinas de 20 rondas con temporización a 50 Hz.
- Corrección de dinámica bajo variaciones de tensión, fricción y retardo de actuador.
- Exportación en ONNX para integración con un host de simulación.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de control motor en simulación: el modelo sirve como referencia reproducible para comparar algoritmos de RL (PPO y variantes) en tareas de seguimiento de consigna con criterios de aprobado medibles (yaw de cabeza, inclinación, margen articular).
- Estudio de robustez ante incertidumbre física: los ensayos con tensiones de 6.50–8.19 V, tres multiplicadores de fricción y retardos de actuador permiten analizar la sensibilidad de una política ante condiciones de simulación variables.
- Docencia e investigación en robótica: el experimento ilustra de forma acotada la separación entre el host que interpreta comandos y la política que ejecuta el control motor, útil para enseñar arquitecturas de control por capas.
- Desarrollo de entornos mjlab: la política y sus ficheros de ensayo (simon.json, evidence/*.json) pueden reutilizarse como caso de prueba para validar generadores de comandos y evaluadores CAD.
- Análisis de señuelos y rechazo de instrucciones: el diseño de veinte rondas con diez trampas permite estudiar el comportamiento de una política ante comandos mal formados sin necesidad de procesamiento de lenguaje.
- Reproducción de experimentos de RL: la model card documenta método, número de mundos, actualizaciones PPO, tamaño de rollout y semilla, lo que facilita la reproducción del entrenamiento.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a ensayos de control motor en simulación, no a benchmarks de lenguaje.

| Metrica | Base walker | Entrenado (PPO) |
|---|---|---|
| Ensayos completos | 96/96 | 96/96 |
| Comprobaciones individuales | 2016/2016 | 2016/2016 |
| Error de cabeza (mediana) | 6.68° | 6.33° |
| Inclinación alta o contacto no podálico | 0 | 0 |
| Giros válidos | 960/960 | 960/960 |
| Señuelos rechazados | 960/960 | 960/960 |

| Metrica adicional | Valor |
|---|---|
| Rondas correctas (mediana sobre ensayos frescos) | 20.0 / 20 |
| Inclinación máxima | 2.3° |
| Margen articular mínimo | 15.79° |
| Prueba de estrés (32 casos, retardo 35 ms, fricción 0.71 y 1.29) | 32/32 entrenado, 32/32 base |
| Reducción de error de cabeza por ensayo (mediana) | -0.35° en 96/96 casos emparejados |

La model card indica explícitamente que, sobre los mismos 96 casos, el entrenamiento no ganó ni perdió aprobados respecto al controlador base, y que una sola semilla no permite establecer una ventaja repetible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y la política es una red pequeña exportada en ONNX, por lo que la inferencia es muy ligera.
- GPU recomendadas: no disponible; al tratarse de una política de control a 50 Hz, la inferencia puede ejecutarse en CPU o en GPU de gama baja.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) junto con el host de simulación proporcionado (play_host.py); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el bucle de comandos opera a 50 Hz y el evaluador CAD comprueba el estado cada 5 ms.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La colección microduck incluye otras políticas del mismo autor (por ejemplo, 042 Statue Garden y 044 Shell Game), pero no se han publicado métricas comparativas entre ellas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-043-simon-says | no disponible | no disponible | 96/96 ensayos completos; 20.0/20 rondas | no disponible | Hugging Face (26 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance estrictamente de simulación: la model card indica "Simulation only"; no hay evidencia de transferencia a hardware real.
- Sin comprensión del lenguaje: el host reconoce solo dos cadenas de texto exactas; no hay reconocimiento de voz ni procesamiento de lenguaje natural.
- Dependencia del host: el ONNX exportado necesita el host acompañante y la secuencia de comandos para reproducir la rutina; una entrada constante de panel no reproduce la película completa.
- Evidencia limitada de mejora: con una sola semilla, el entrenamiento no mostró ventaja repetible frente al controlador base (0 aprobados ganados y 0 perdidos en 96 casos).
- Licencia no disponible: no se especifican términos de uso comercial; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Sesgos y alucinaciones: no aplican en el sentido habitual de modelos de lenguaje, pero el comportamiento está acotado a las condiciones de simulación evaluadas (tensiones, fricción y retardos concretos).
- Idioma: solo inglés, y únicamente en las dos cadenas de comando exactas.
- Madurez: etiquetado como experimental, con 26 descargas y 0 likes; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-043-simon-says
- Colección de las 100 políticas microduck: https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (042 Statue Garden): https://huggingface.co/cagataydev/microduck-042-statue-garden
- Política siguiente (044 Shell Game): https://huggingface.co/cagataydev/microduck-044-shell-game
- Vídeo de la simulación: https://huggingface.co/cagataydev/microduck-043-simon-says/resolve/main/simon.mp4
- Vídeo comparativo base vs. entrenado: https://huggingface.co/cagataydev/microduck-043-simon-says/resolve/main/paired.mp4
- Secuencia de comandos del host: https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/play_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/simon.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/evidence/fresh-simon-159.json
- Evidencia de prueba de estrés (base): https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/evidence/stress-raw.json
- Evidencia de prueba de estrés (entrenado): https://huggingface.co/cagataydev/microduck-043-simon-says/blob/main/evidence/stress-simon-159.json
