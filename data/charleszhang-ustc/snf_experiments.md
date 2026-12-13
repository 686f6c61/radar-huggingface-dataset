# CharlesZhang-USTC/snf_experiments

## Resumen

`snf_experiments` no es un modelo de lenguaje, sino un paquete de experimentación reproducible publicado en Hugging Face por CharlesZhang-USTC. Contiene el código, los scripts de orquestación y las recetas de entorno necesarias para ejecutar un protocolo comparativo sobre cinco modelos generativos distintos: Meissonic, Self Forcing, MoMask, SD3.5 Medium y la versión original de Show-o. El objetivo es estudiar el comportamiento de mecanismos de control y ordenación de commits en modelos de difusión enmascarada y de generación de vídeo causal, dentro de un marco experimental unificado.

El paquete se distribuye como contexto de construcción de una imagen Docker basada en CUDA 12.8.1, Ubuntu 22.04, Python 3.10 y PyTorch 2.7.1/cu128, pensada para ejecutarse en Linux x86_64 con cuatro GPU RTX PRO 6000 de 96 GB. Los pesos de los modelos no se incluyen: se descargan en tiempo de ejecución desde Hugging Face (o Google Drive, en el caso de MoMask) y se montan en el contenedor mediante volúmenes. La licencia declarada del repositorio es CC-BY-4.0.

Es relevante ahora porque documenta de forma explícita el estado de validación: el autor indica que solo se han ejecutado comprobaciones de CPU e integridad de código fuente, y que la construcción de la imagen y la aceptación con inferencia real en GPU están pendientes. El repositorio funciona, por tanto, como material metodológico y de infraestructura reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de experimentación); agrupa Meissonic, Self Forcing, MoMask, SD3.5 Medium y Show-o |
| Parametros totales | No disponible (depende de cada modelo incluido) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 (repositorio); los modelos vendorizados conservan sus licencias originales |
| Formato de pesos | Pesos descargados en tiempo de ejecución (Hugging Face y Google Drive); no se incluyen en el repositorio |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su función es empaquetar cuatro proyectos oficiales de código fuente en `vendor/`, con sus licencias, y una implementación de SD3.5 Medium que se instala mediante Diffusers 0.31.0 fijado. El fichero `sources.lock.json` registra los commits upstream y `sources.manifest.json` verifica 397 ficheros de origen. La capa base comparte CUDA y PyTorch entre modelos, mientras que Show-o utiliza un entorno virtual separado con versiones antiguas de Transformers y Diffusers para aislar procesos.

El diseño experimental incluye un planificador de tareas, control de semillas, ejecución con reanudación, calibración isotónica en conjuntos held-out y diagnósticos de calidad (CLIP, LPIPS y métricas de velocidad, aceleración y jerk para movimiento). El escalado previsto es de 27.000 generaciones en el experimento principal, con barridos adicionales en el perfil completo. La orquestación distribuye tareas independientes entre las cuatro GPU, con un worker por GPU y sin paralelismo tensorial dentro de un mismo modelo. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, porque el paquete no entrena modelos.

## Capacidades

- Ejecución reproducible de cinco pipelines generativos: imagen (Meissonic, SD3.5 Medium, Show-o), vídeo causal (Self Forcing) y movimiento humano (MoMask).
- Comparación controlada de órdenes de commit en modelos de difusión enmascarada: confianza primero, aleatorio, objetivo primero y objetivo al final, con la misma semilla y el mismo presupuesto de llamadas.
- Estudio de inyección de prefijos y guiado en Self Forcing, incluyendo la variante de prefijo completo y el guiado débil.
- Comparación de inyección de estado síncrona frente a guiado predictivo en SD3.5, como control sin commits permanentes.
- Barridos de pasos de denoising (8, 18, 32 y 64) y entradas de sesgo logit discreto para modelos enmascarados.
- Reintento de ruido de referencia con semilla de generación fija y comparación de liberación blanda y dura.
- Remuestreo de candidatos completos (2, 4 y 8 veces) con selección por distancia a la región de referencia y registro del total de llamadas.
- Reversión limitada de bloques en Self Forcing (1, 2 y 4 bloques) con reinicio mediante la interfaz oficial `initial_latent` y registro de refrescos de caché.
- Calibración isotónica en conjunto de desarrollo y evaluación en conjunto de test con beta solicitado, sin truncar objetivos inalcanzables.
- Diagnósticos de calidad: CLIP, LPIPS de imagen y métricas cinemáticas de movimiento.
- Renderizado de vídeo de movimiento mediante proyección ortogonal de articulaciones XYZ reales, sin depender del exportador BVH antiguo.
- Sondas de acoplamiento KL con estado fijado para modelos enmascarados de imagen, movimiento y Show-o.
- Reanudación de ejecuciones, parada controlada mediante fichero `STOP` y rechazo de mezcla de resultados cuando cambia la identidad del run.

## Casos de uso

- Reproducción de experimentos académicos sobre ordenación de commits: el paquete implementa de forma explícita los cuatro órdenes de commit con la misma semilla y presupuesto, lo que permite replicar comparativas entre modelos de difusión enmascarada sin reescribir la lógica de control.
- Evaluación comparativa de modelos generativos de imagen: Meissonic, SD3.5 Medium y Show-o comparten el mismo formato de tareas y las mismas métricas de diagnóstico, lo que facilita tablas comparativas homogéneas.
- Investigación en generación de vídeo causal: Self Forcing se ejecuta con orden causal nativo y permite medir el efecto de la inyección de prefijos y de la reversión de bloques con contabilidad exacta de llamadas al denoiser.
- Estudio de generación de movimiento humano: MoMask se integra con referencias en el formato original de HumanML3D (`[196,263]`), con validación estricta de dimensiones y sin reescalado silencioso.
- Calibración de mecanismos de control: el flujo `held-out isotonic` permite fijar la intensidad de guiado en desarrollo y medir el error en test, útil para estudiar la transferibilidad de parámetros de control.
- Infraestructura reproducible en clúster: los scripts `build.sh`, `start.sh`, `run_all.sh` y `validate_gpu.sh` permiten desplegar el conjunto en servidores de alquiler con cuatro GPU y reanudar ejecuciones interrumpidas.
- Auditoría de integridad de dependencias: `sources.manifest.json` y los commits fijados permiten verificar que el código vendorizado coincide con las versiones upstream declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye puntuaciones de MMLU, HumanEval, GSM8K, FID, FVD ni métricas oficiales de HumanML3D; el propio autor indica que la evaluación FID/FVD y la suite oficial de recuperación de HumanML3D aún no están implementadas. El conjunto `tasks.curated.jsonl` (60 tareas de imagen, 60 temporales y 8 de desarrollo) es una colección propia del autor y no debe presentarse como resultado de benchmark público.

## Requisitos de hardware

- GPU: cuatro RTX PRO 6000 de 96 GB como configuración objetivo declarada. El paquete no documenta requisitos para configuraciones menores.
- VRAM estimada: no disponible por modelo; el autor no publica cifras de memoria por pipeline. El resultado de cada tarea registra el consumo de VRAM observado en `result.json`.
- Compatibilidad con GPU de consumo: no verificada. El entorno se ha diseñado para CUDA 12.8 y el autor no confirma funcionamiento en RTX 4090 u otras GPU de consumo.
- Almacenamiento: se recomienda reservar entre 0,5 y 2 TB para resultados del barrido completo, según extrapolación del pilot.
- Despliegue: imagen Docker con CUDA 12.8.1, Ubuntu 22.04, Python 3.10 y PyTorch 2.7.1/cu128; requiere Docker y NVIDIA Container Toolkit en el host, con un driver compatible con CUDA 12.8.
- Paralelismo: un worker por GPU, sin paralelismo tensorial intra-modelo; las tareas independientes se reparten entre GPUs.
- Latencia y throughput: no disponibles. El paquete registra el número de llamadas al denoiser (`control_loop_model_evaluations`) y el tiempo de reloj por tarea, pero no publica cifras agregadas.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no existe una categoría directa de comparación. Como referencia de los componentes que agrupa:

| Componente | Tipo | Funcion en el paquete | Licencia |
|---|---|---|---|
| Meissonic | Difusión enmascarada de imagen | Modelo sujeto a barridos de orden de commit | No disponible en la informacion |
| Self Forcing | Generación de vídeo causal | Estudio de inyección de prefijos y reversión de bloques | No disponible en la informacion |
| MoMask | Generación de movimiento humano | Barridos de orden y diagnóstico cinemático | No disponible en la informacion |
| SD3.5 Medium | Difusión de imagen | Control sin commits permanentes | No disponible en la informacion |
| Show-o (original) | Modelo multimodal | Rama de generación de imagen | No disponible en la informacion |

## Limitaciones y advertencias

- Estado de validación incompleto: el autor declara que no se ha construido la imagen distribuible ni se ha completado la aceptación con inferencia real en GPU; el entorno es una configuración candidata, no verificada.
- No es un modelo utilizable directamente: no contiene pesos ni una API de inferencia; requiere descargar pesos y montar volúmenes.
- Dependencia de acceso externo: SD3.5 y otros modelos requieren un `HF_TOKEN` válido; MoMask depende de un paquete alojado en Google Drive.
- El conjunto de tareas es de elaboración propia y transparentemente marcado como tal; no constituye un benchmark público ni permite comparaciones con la literatura.
- Las métricas L1 internas son diagnósticas y no sustituyen la calidad perceptiva ni las puntuaciones oficiales.
- Evaluaciones pendientes: FID/FVD, suite oficial de HumanML3D y validación predictiva de las sondas de acoplamiento no lineal.
- La rama de comprensión y generación intercalada de Show-o no está implementada; las conclusiones solo cubren su rama de generación de imagen.
- La reversión de bloques y los tamaños de bloque no nativos (1 y 7 fotogramas frente a 3) suponen un cambio de distribución y así se etiquetan.
- El vídeo se guarda con compresión; los diagnósticos CLIP se calculan sobre el MP4 decodificado, lo que introduce pérdida respecto al píxel original.
- El renderizado de movimiento no muestra apariencia, solo esqueleto proyectado; la naturalidad de las acciones requiere revisión humana.
- Licencia CC-BY-4.0 para el repositorio, pero cada modelo vendorizado conserva su licencia original; es necesario revisarlas por separado antes de un uso comercial.
- Riesgo de sesgo y alucinación: no evaluado en este paquete; no se publican análisis de sesgo de los modelos subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CharlesZhang-USTC/snf_experiments
- Meissonic (proyecto upstream referenciado en `vendor/`): no disponible en la informacion
- Self Forcing (proyecto upstream referenciado en `vendor/`): no disponible en la informacion
- MoMask (proyecto upstream referenciado en `vendor/`): no disponible en la informacion
- SD3.5 Medium (vía Diffusers 0.31.0): no disponible en la informacion
- Show-o original (proyecto upstream referenciado en `vendor/`): no disponible en la informacion
