# DecentVLA/droidfull8_pi05_cent

## Resumen

droidfull8 π0.5 centralised control es un punto de control de robótica basado en el modelo π0.5 de Physical Intelligence, publicado por el colectivo DecentVLA dentro de una serie de experimentos de aprendizaje federado sobre el conjunto de datos DROID. Este checkpoint concreto representa el control centralizado de referencia: un ajuste fino completo de `pi05_base` sobre todos los datos de DROID, con la receta oficial publicada por openpi, y sirve como línea base frente a las variantes federadas de la misma serie (FedAvg y ACCORD-C).

El modelo está pensado para el control de robots manipuladores mediante políticas visomotoras: recibe observaciones visuales y el estado del robot y genera acciones de posición articular en bloques de 16 pasos. Se entrena sobre 78.864 episodios exitosos de DROID (22,13 millones de fotogramas) usando el pipeline RLDS de openpi, con acciones en posición articular y normalización derivada de `pi05_droid_jointpos`.

Su relevancia es metodológica: al compartir ruta de datos, estadísticas de normalización, optimizador, EMA y formato de checkpoint con las variantes federadas, permite aislar el efecto de la agregación federada frente al entrenamiento centralizado. El repositorio ocupa 42,6 GB e incluye checkpoints intermedios en los pasos 50k y 80k, además del estado completo del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 de openpi (implementación JAX), política visomotora para robótica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint openpi JAX (`params/` con pesos EMA, `assets/droid/norm_stats.json`); checkpoint decent-vla `.pt` con pesos y sombra EMA |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y se ajusta de forma completa con la receta oficial de openpi para DROID. Genera acciones de posición articular en bloques de 16 pasos. El entrenamiento usa el release RLDS `droid/1.0.1`, filtrando únicamente episodios exitosos y aplicando el filtro de fotogramas inactivos de openpi, lo que resulta en 78.864 episodios y 22,13 millones de fotogramas leídos mediante el pipeline RLDS con un búfer de mezcla de 250.000 fotogramas.

El optimizador es AdamW con tasa de aprendizaje 5e-5 (1.000 pasos de calentamiento y después constante), recorte de gradiente 1.0 y EMA de 0.99. Se entrenan 100.000 pasos con lote de 256, lo que suma 25,6 millones de muestras, en paralelismo de datos sobre 8 GPU. Las estadísticas de normalización son las de posición articular de `pi05_droid_jointpos`, reproducibles desde los datos públicos con un error aproximado del 1 %. El checkpoint oficial π0.5-DROID de posición articular se usa solo como referencia, ya que su receta de entrenamiento no está publicada.

## Capacidades

- Control robótico visomotor: genera acciones de posición articular en bloques de 16 pasos a partir de observaciones visuales y del estado del robot.
- Ejecución de tareas de manipulación del benchmark DROID en robots reales y en simulación mediante RoboLab.
- Compatible con el servidor de políticas de openpi (`scripts/serve_policy.py`) para inferencia remota.
- Punto de referencia centralizado para comparaciones de aprendizaje federado en robótica.
- Checkpoints intermedios en los pasos 50k y 80k para análisis de curvas de entrenamiento.
- No se documentan capacidades de lenguaje, tool calling, agentes ni multilingüismo; es un modelo de acción, no un modelo conversacional.

## Casos de uso

- Investigación en aprendizaje federado para robótica: sirve como línea base centralizada contra la que medir FedAvg y ACCORD-C con idénticos datos, optimizador y formato, aislando el efecto de la agregación.
- Evaluación de políticas en RoboLab: se despliega con el servidor openpi incluido y se ejecuta el runner `policies/pi0_family/run.py` para medir éxito en tareas simuladas del benchmark DROID.
- Despliegue en robot DROID real: el checkpoint en formato openpi se sirve con `serve_policy.py` y se conecta al robot para ejecutar políticas de manipulación entrenadas con datos reales.
- Reproducción de experimentos: las estadísticas de normalización y la ruta de datos documentadas permiten reproducir el entrenamiento con desviaciones de aproximadamente el 1 % en las estadísticas.
- Análisis de convergencia: los checkpoints en 50k y 80k pasos permiten estudiar la evolución del rendimiento a lo largo del entrenamiento sin reentrenar.
- Base para ajuste fino posterior: al ser un ajuste completo sobre `pi05_base` con receta publicada, sirve como inicialización para dominios robóticos específicos.
- Docencia y divulgación: ejemplo reproducible de pipeline RLDS, EMA y formato de checkpoint openpi aplicado a un dataset público de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (42,6 GB) incluye pesos, EMA, estado del optimizador y checkpoints intermedios, por lo que no equivale al peso de inferencia.
- GPU recomendadas: el entrenamiento se realizó en paralelismo de datos sobre 8 GPU; para inferencia se documenta el servidor openpi con JAX y `XLA_PYTHON_CLIENT_MEM_FRACTION=0.5`, lo que sugiere que la política cabe en una GPU de datacenter con memoria suficiente, aunque no se especifica el modelo exacto.
- GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py`) con configuración `pi05_droid_jointpos`; RoboLab con el fork `xuningy/openpi`; el checkpoint decent-vla `.pt` requiere el código de decent-vla (tag `droidfull8-v4`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| droidfull8 π0.5 centralised (este) | no disponible | no disponible | Ajuste completo sobre DROID, 25,6 M muestras, 8 GPU | apache-2.0 | Hugging Face, 42,6 GB |
| droidfull8 π0.5 FedAvg | no disponible | no disponible | Mismos datos y optimizador, agregación federada | apache-2.0 | Hugging Face (DecentVLA/droidfull8_pi05_fedavg) |
| droidfull8 π0.5 ACCORD-C | no disponible | no disponible | Mismos datos, co-entrenamiento ACCORD con peso 0.10 | apache-2.0 | Hugging Face (DecentVLA/droidfull8_pi05_accord_cotrain_w010_expert) |
| π0.5-DROID joint-position oficial | no disponible | no disponible | Receta no publicada | no disponible | Referencia en `gs://openpi-assets-simeval/pi05_droid_jointpos` |

## Limitaciones y advertencias

- Es un modelo de acción robótica, no un modelo de lenguaje: no genera texto ni responde a prompts conversacionales.
- Entrenado exclusivamente con episodios exitosos de DROID; puede degradarse ante distribuciones de tareas, objetos o entornos distintos de los del dataset.
- El filtro de fotogramas inactivos y el filtrado de episodios exitosos introducen sesgo hacia trayectorias limpias y pueden reducir la robustez ante fallos o recuperaciones.
- Las estadísticas de normalización dependen de `pi05_droid_jointpos`; un desajuste en la normalización afecta directamente a la calidad de las acciones.
- No se documentan sesgos demográficos ni de otro tipo, pero al tratarse de datos de robots reales puede heredar sesgos de escena, iluminación y configuración de hardware del dataset DROID.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de acciones incorrectas o inseguras en entornos reales; requiere supervisión y límites de seguridad en el robot.
- La licencia apache-2.0 permite uso comercial, pero el checkpoint depende de openpi y de las condiciones de uso de los datos DROID, que conviene verificar por separado.
- Los archivos llegan como pull request desde el entrenamiento; hasta su fusión, la descarga puede requerir revisar la sección de pull requests del repositorio.
- No se publican benchmarks, latencias ni requisitos exactos de VRAM, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/DecentVLA/droidfull8_pi05_cent
- Variante FedAvg: https://huggingface.co/DecentVLA/droidfull8_pi05_fedavg
- Variante ACCORD-C: https://huggingface.co/DecentVLA/droidfull8_pi05_accord_cotrain_w010_expert
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- RoboLab: https://github.com/NVLabs/RoboLab
- Fork de openpi usado por RoboLab: https://github.com/xuningy/openpi
- Dataset DROID (RLDS `droid/1.0.1`): https://droid-dataset.github.io
