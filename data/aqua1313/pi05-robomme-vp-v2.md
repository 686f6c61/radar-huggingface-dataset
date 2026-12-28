# Aqua1313/pi05-robomme-vp-v2

## Resumen

pi05-robomme-vp-v2 es un checkpoint de politica robótica visual-lenguaje-acción (VLA) derivado del modelo base `pi05_base` (la familia pi 0.5 de Physical Intelligence) y post-entrenado por el usuario Aqua1313 sobre el benchmark RoboMME. El modelo toma como entrada observaciones visuales y lenguaje y predice acciones de control para manipulación robótica, incorporando un esquema de prompts visuales de cuatro vistas denominado VP-v2 (`mme_vla_vp_v2_4view_green_direct`, con los modos `insert_peg_mode=2b` y `vp_language_mode=green_direct`).

El entrenamiento cubre las 14 tareas del benchmark RoboMME con 394.478 muestras de ejecución a lo largo de 79.999 pasos con tamaño de lote 64. En evaluación publicada por el autor (semilla 0, 50 episodios por tarea) alcanza una tasa de éxito del 91,3 % en el conjunto ID y entre el 84,5 % y el 90,0 % en los conjuntos OOD, lo que lo convierte en una referencia concreta para investigadores que trabajan en generalización de políticas VLA a tareas y condiciones fuera de distribución.

El repositorio se publica en Hugging Face bajo licencia Apache 2.0 el 27 de diciembre de 2026. El tamaño del repositorio es de 11,5 GB y los pesos se distribuyen en formato Orbax OCDBT (no en safetensors ni GGUF), por lo que la carga requiere el ecosistema JAX/Orbax del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo VLA basado en `pi05_base`; detalles no publicados en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiqueta de idiomas vacia en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax OCDBT (`79999/params/`, `79999/assets/robomme_vp_v2/norm_stats.json`, `_CHECKPOINT_METADATA`) |

Datos adicionales del checkpoint: configuracion `mme_vla_vp_v2_4view_green_direct` (`symbolic-vp-v2-4view-green-direct.yaml`), experimento `pi05_vp_v2_4view_green_direct_ip2b`, 79.999 pasos de entrenamiento, tamaño de lote 64, 394.478 muestras de ejecución, 14 tareas RoboMME.

## Arquitectura y entrenamiento

El modelo se describe como una politica VLA `pi0.5` post-entrenada a partir de `pi05_base`, con un esquema de prompts visuales de cuatro vistas (VP-v2) que enmascara o anota las vistas con la variante `green_direct` y el modo `insert_peg_mode=2b`. No se detalla en la informacion disponible la arquitectura interna (tipos de codificador visual, decodificador de acciones, mecanismo de atencion) ni el numero de parametros.

El entrenamiento se realizó por ajuste de la politica base sobre el benchmark RoboMME: 14 tareas, 394.478 muestras de ejecución y 79.999 pasos con tamaño de lote 64. No se indica en la model card si hubo fase de RLHF/DPO, cuantos tokens de datos adicionales se consumieron en el post-entrenamiento ni la composicion exacta del dataset; el archivo `vp_dataset_meta.json` esta incluido en el repositorio para consulta. El checkpoint incluye las estadisticas de normalizacion (`norm_stats.json`) y un `history_config.txt` con la referencia de configuracion.

## Capacidades

- Manipulación robótica visual-lenguaje-acción sobre 14 tareas del benchmark RoboMME.
- Condicionamiento por prompt visual de cuatro vistas (VP-v2, `green_direct`) y modo de insercion `2b`, ajustado para la tarea de insertar clavija y tareas relacionadas.
- Generalización evaluada fuera de distribución en tareas de conteo (OOD Direct y Composed) y de trayectoria (Trajectory-OOD).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión genérica ni tool calling; es un modelo de control, no un asistente conversacional.
- No se documentan capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Evaluación y reproducción de resultados en RoboMME: carga del checkpoint `79999/` y ejecución con 50 episodios por tarea y semilla 0 para reproducir las tasas de éxito publicadas (91,3 % ID, 84,5 % Count-OOD Direct, 85,5 % Count-OOD Composed, 90,0 % Trajectory-OOD).
- Referencia para investigación en generalización VLA: el checkpoint permite analizar por qué el prompt visual de cuatro vistas mejora el rendimiento OOD en tareas de conteo y trayectoria, comparando con políticas pi 0.5 sin VP.
- Punto de partida para post-entrenamiento propio: como el formato es Orbax OCDBT con estadísticas de normalización y metadatos del dataset, sirve de inicialización para ajustar la política a nuevas tareas de manipulación de banco.
- Benchmarking de sistemas de simulación robótica: usar este modelo como agente de evaluación en entornos RoboMME para medir la calidad de nuevos simuladores, controladores o esquemas de observación.
- Estudio de la variante `insert_peg_mode=2b`: aislar el efecto del modo de inserción en las tareas de inserción de clavija del benchmark usando la configuración `symbolic-vp-v2-4view-green-direct.yaml`.
- Base para transferencia a tareas industriales de precisión: las tareas de inserción y trayectoria son análogas a operaciones de ensamblaje de alta precisión, por lo que el checkpoint puede servir como referencia antes de reentrenar con datos propios.

## Benchmarks y rendimiento

| Benchmark | Episodios | Tasa de exito |
|---|---|---|
| RoboMME ID (14 tareas) | 700 | 91,3 % (639/700) |
| Count-OOD Direct (4 tareas) | 200 | 84,5 % (169/200) |
| Count-OOD Composed (4 tareas) | 200 | 85,5 % (171/200) |
| Trajectory-OOD (2 tareas) | 100 | 90,0 % (90/100) |

Evaluación publicada por el autor con semilla 0 y 50 episodios por tarea. No se publican comparativas frente a otros modelos ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada; el repositorio ocupa 11,5 GB en disco, lo que da una cota inferior del espacio necesario para cargar el checkpoint.
- GPU recomendadas: no disponible. El formato Orbax OCDBT implica un stack JAX, por lo que se usan normalmente aceleradores NVIDIA con soporte CUDA para JAX.
- ¿Cabe en GPU de consumo? No se puede confirmar con los datos disponibles; habría que medir el footprint real en memoria tras cargar el checkpoint.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el formato Orbax requiere el entorno JAX/Orbax empleado en el entrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en RoboMME | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robomme-vp-v2 | No disponible | No disponible | Apache 2.0 | 91,3 % ID; 84,5-90,0 % OOD | Hugging Face (`Aqua1313/pi05-robomme-vp-v2`) |
| `pi05_base` | No disponible | No disponible | No disponible | No disponible | Referenciado como modelo base |
| Políticas VLA sin prompt visual (VP) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han podido construir comparativas cuantitativas con alternativas en la informacion proporcionada: no se publican parametros, contexto ni tasas de éxito de modelos similares.

## Limitaciones y advertencias

- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente de los resultados publicados.
- Los resultados de evaluación son autoinformados por el autor (semilla 0, 50 episodios por tarea); no se documenta repeticion con multiples semillas ni intervalos de confianza.
- Especializacion al benchmark RoboMME: el modelo esta ajustado a 14 tareas concretas y al esquema de prompts visuales VP-v2; su comportamiento en otras tareas o distribuciones no esta caracterizado.
- Dependencia fuerte del preprocesado: los resultados dependen de la variante de prompt visual (`green_direct`, cuatro vistas, `insert_peg_mode=2b`) y de las estadisticas de normalizacion `norm_stats.json`; un cambio en el esquema de entrada invalida las garantias de rendimiento.
- Formato de pesos Orbax OCDBT: no es directamente compatible con herramientas de inferencia estándar para safetensors o GGUF, lo que limita la portabilidad.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingüe de forma especifica; al ser un modelo de control robótico, el riesgo relevante es que una accion erronea cause danos fisicos, por lo que no deberia desplegarse en entornos reales sin validacion adicional y mecanismos de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni mantenimiento documentado.
- Parametros, contexto y requisitos de hardware no estan disponibles, lo que impide planificar el despliegue en produccion con los datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aqua1313/pi05-robomme-vp-v2
- Modelo base referenciado (`pi05_base`): enlace no disponible
- Paper de pi 0.5 / RoboMME: enlace no disponible
- Repositorio de codigo o demo: enlace no disponible
