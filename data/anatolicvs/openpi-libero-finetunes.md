# anatolicvs/openpi-libero-finetunes

## Resumen

Repositorio de pesos afinados (*fine-tunes*) del modelo de visión-lenguaje-acción (VLA) pi0-FAST de Physical Intelligence, entrenado sobre el conjunto de demostraciones robóticas LIBERO. Lo publica el usuario anatolicvs con el objetivo de reproducir de forma independiente la receta de ajuste fino del proyecto openpi y comparar el resultado con el checkpoint oficial publicado por Physical Intelligence bajo el mismo protocolo de evaluación (2.000 episodios en simulador, 50 por cada una de las 40 tareas).

El repositorio contiene, por ahora, únicamente la carpeta `pi0_fast_libero/` (4,6 GB en bfloat16, formato Orbax), con los pesos, las estadísticas de normalización de estados y acciones, un `results.json` con curvas de entrenamiento y resultados, y sumas SHA-256. Los ajustes finos de pi0 y pi0.5 están anunciados pero aún no publicados en el momento de redactar esta ficha.

Su relevancia es práctica: el fine-tune alcanza un 93,5 % de éxito agregado en las 40 tareas de LIBERO frente al 85,9 % del checkpoint oficial evaluado con el mismo protocolo, con una mejora especialmente marcada en LIBERO-10 (85,6 % frente a 61,6 %). Es, por tanto, una referencia útil para quien necesite una política VLA lista para servir en openpi sobre tareas de manipulación tipo LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0-FAST: backbone de visión-lenguaje basado en PaliGemma con decodificación de acciones como tokens mediante el tokenizador FAST |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16; el entrenador guarda en 32 bits y el servidor de políticas de openpi convierte a bfloat16 al cargar) |
| Idiomas soportados | no disponible (modelo orientado a robótica; no se documentan capacidades lingüísticas) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma a través de PaliGemma); código openpi bajo Apache-2.0 |
| Formato de pesos | Orbax (formato nativo de openpi), bfloat16, sin estado del optimizador |

## Arquitectura y entrenamiento

pi0-FAST es un modelo de visión-lenguaje-acción que representa las acciones del robot como tokens discretos generados con el tokenizador FAST y las predice de forma autorregresiva, a diferencia de pi0, que predice un bloque de acciones mediante *flow matching*. El backbone de visión-lenguaje procede de PaliGemma y se ajusta sobre demostraciones de manipulación del simulador LIBERO.

El entrenamiento parte de los pesos base `pi0_fast_base` de openpi y ejecuta la configuración `pi0_fast_libero` durante 30.000 pasos, con 4 GPU NVIDIA H200 y una duración de 4,0 horas. La pérdida de entrenamiento baja de 15,051 a 0,5601 (media de los últimos 1.000 pasos). Un detalle técnico importante: este ajuste se entrena sin la transformación delta adicional sobre las acciones de LIBERO, porque las acciones de LIBERO ya son cambios de pose y la transformación restaría la pose dos veces (issue 1047 de openpi). Por tanto, los pesos deben servirse con esa transformación desactivada y junto a las estadísticas de normalización de `assets/`.

## Capacidades

- Generación de políticas de acción para manipulación robótica en el simulador LIBERO (4 suites: Spatial, Object, Goal y Long/LIBERO-10).
- Predicción de acciones como secuencia de tokens mediante el tokenizador FAST.
- Condicionamiento multimodal: el modelo consume vistas de cámara y el estado del robot según el diseño de openpi.
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`) y con el cliente LIBERO de `examples/libero/`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo está especializado en control robótico.

## Casos de uso

- Evaluación reproducible de políticas VLA en LIBERO: servir los pesos con openpi y ejecutar el cliente de `examples/libero/` para comparar el rendimiento con el checkpoint oficial bajo el mismo protocolo (50 estados iniciales fijos por tarea, semilla 7, 5 pasos de replanificación).
- Investigación en ajuste fino de VLA: usar este repositorio como referencia de una receta completa (estadísticas, entrenamiento, evaluación y generación de informe) ejecutada con el script de Slurm del autor.
- Benchmarking de tareas de horizonte largo: la mejora en LIBERO-10 (85,6 % frente al 61,6 % del checkpoint oficial) lo hace adecuado para estudiar el rendimiento en tareas de múltiples subtareas encadenadas.
- Desarrollo de pipelines de simulación a realidad: partir de estos pesos como inicialización antes de un nuevo ajuste fino con datos de un robot real, dado que la política requiere las mismas vistas de cámara, disposición de estado y normalización que LIBERO.
- Validación de infraestructura de despliegue: probar servidores de políticas (el lanzador del autor escucha solo en loopback, a diferencia del servidor de openpi que escucha en todas las interfaces) y flujos de descarga desde Hugging Face.
- Docencia y divulgación sobre VLA: ilustrar la diferencia entre predicción autorregresiva de acciones (pi0-FAST) y flow matching (pi0) con pesos y métricas verificables.

## Benchmarks y rendimiento

Evaluación en el simulador LIBERO: 50 ensayos por cada una de las 40 tareas (2.000 en total), intervalos de Wilson al 95 %.

| Suite | Este fine-tune | Checkpoint oficial, mismo protocolo |
|---|---|---|
| Spatial | 95,6 % [93,4; 97,1] | 96,0 % [93,9; 97,4] |
| Object | 98,4 % [96,9; 99,2] | 98,4 % [96,9; 99,2] |
| Goal | 94,4 % [92,0; 96,1] | 87,6 % [84,4; 90,2] |
| Long (LIBERO-10) | 85,6 % [82,2; 88,4] | 61,6 % [57,3; 65,8] |
| Todas las 40 tareas | 93,5 % [92,3; 94,5] | 85,9 % [84,3; 87,4] |

Ambos checkpoints vieron los mismos 2.000 estados iniciales: solo este fine-tune resolvió 226 de ellos y solo el checkpoint publicado resolvió 74 (test de signos bilateral, p < 0,0001). El checkpoint oficial `pi0_fast_libero` se evaluó con normalización z-score, tal como se entrenó; con la normalización por cuantiles por defecto del código actual de openpi falla la mayoría de los ensayos (issue 849).

## Requisitos de hardware

- Entrenamiento: 4 GPU NVIDIA H200. `nvidia-smi` mostró 130 GiB en uso por GPU, correspondiente al pool de memoria que JAX reserva por adelantado (`XLA_PYTHON_CLIENT_MEM_FRACTION=0.92`), no al consumo real del modelo.
- VRAM para inferencia: no disponible de forma explícita; el repositorio ocupa 4,6 GB en bfloat16, lo que da una cota inferior del tamaño de los pesos.
- GPU recomendadas: no disponibles; no se documenta si cabe en GPU de consumo.
- Despliegue: servidor de políticas de openpi (`uv run scripts/serve_policy.py policy:checkpoint --policy.config=pi0_fast_libero ...`), con el cliente LIBERO de `examples/libero/`; el autor ofrece además un lanzador alternativo `vla/tools/libero_policy_server.py` que escucha solo en loopback y permite desactivar la transformación delta adicional (`--extra-delta off`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en LIBERO (40 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0-FAST fine-tune LIBERO (este repo) | no disponible | no disponible | 93,5 % | Gemma Terms of Use | Pesos en Orbax, 4,6 GB |
| pi0-FAST LIBERO oficial (openpi) | no disponible | no disponible | 85,9 % (protocolo del autor) | Gemma Terms of Use | Pesos publicados por Physical Intelligence |
| pi0 fine-tune LIBERO (openpi) | no disponible | no disponible | no disponible (evaluación pendiente en este repo) | Gemma Terms of Use | Pesos publicados por Physical Intelligence |
| pi0.5 fine-tune LIBERO (openpi) | no disponible | no disponible | no disponible (evaluación pendiente en este repo) | Gemma Terms of Use | Pesos publicados por Physical Intelligence |

## Limitaciones y advertencias

- Todos los resultados proceden del simulador LIBERO; no se ha ejecutado ningún robot real.
- Solo se realizó una ejecución de entrenamiento por modelo; otra semilla puede dar resultados algo mejores o peores, y los intervalos de confianza cubren únicamente el ruido de evaluación entre ensayos.
- La política exige las mismas vistas de cámara, disposición de estado y normalización que LIBERO; para otro robot es necesario un nuevo ajuste fino.
- Los pesos deben servirse con la transformación delta adicional desactivada; de lo contrario las acciones se corrompen. Las estadísticas de `assets/` deben mantenerse junto a los pesos.
- El checkpoint oficial se evaluó con normalización z-score; con la normalización por cuantiles por defecto del código actual de openpi falla la mayoría de los ensayos (issue 849).
- Licencia Gemma Terms of Use con política de usos prohibidos: es un modelo derivado de Gemma y el uso comercial está sujeto a esas condiciones.
- El servidor de openpi escucha en todas las interfaces de red; para entornos controlados conviene usar el lanzador del autor, que escucha solo en loopback.
- No se documentan sesgos, riesgo de alucinación ni capacidades multilingües; el modelo está especializado en control robótico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/openpi-libero-finetunes
- Proyecto openpi: https://github.com/Physical-Intelligence/openpi
- Lanzador del servidor de políticas: https://github.com/anatolicvs/intelligentmachinevision/blob/main/vla/tools/libero_policy_server.py
- Script de Slurm de ajuste fino: https://github.com/anatolicvs/intelligentmachinevision/blob/main/slurms/openpi_finetune.sh
- Generador del informe de resultados: https://github.com/anatolicvs/intelligentmachinevision/blob/main/integrations/openpi/finetune_report.py
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
