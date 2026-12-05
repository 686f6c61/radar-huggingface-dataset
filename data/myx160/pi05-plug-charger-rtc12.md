# myx160/pi05-plug-charger-rtc12

## Resumen

π0.5 Charger insertion RTC12 es una política robótica (policy) derivada del modelo base π0.5 de Physical Intelligence, publicada por el usuario myx160 en Hugging Face bajo la librería openpi. No se trata de un modelo de lenguaje general, sino de un checkpoint de control motor entrenado específicamente para la tarea de insertar un cargador en una regleta de alimentación (charger insertion). El modelo parte de los pesos de π0.5 y se afina sobre un conjunto de 101 episodios de demostración de esa tarea concreta.

La innovación principal de esta variante es el uso de una ventana de acción de 12 pasos con 5 comandos absolutos comprometidos y 7 comandos predichos, un esquema de real-time chunking (RTC) que permite ejecutar acciones de forma continua mientras el modelo sigue prediciendo el resto del chunk. El entrenamiento se realizó con FSDP en cuatro tarjetas y un batch global de 128, guardando checkpoints cada 1.500 pasos hasta 15.000.

Es relevante para investigadores en robótica de manipulación que quieran reproducir o extender políticas de tipo flow-matching sobre tareas de inserción precisa, y como ejemplo de despliegue de openpi con verificación de preprocesado y servidor de inferencia incluidos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos aún no se han subido o no están contabilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en π0.5 (openpi), con ventana de acción RTC de 12 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de acción de 12 pasos: 5 comprometidos + 7 predichos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible en metadatos; el repo incluye `runtime/OPENPI_LICENSE` |
| Formato de pesos | no disponible explícitamente; el loader usa `params/`, `config.json`, tokenizer y estadísticas en `assets/` |

## Arquitectura y entrenamiento

El modelo se basa en π0.5, la política de robótica de Physical Intelligence implementada en la librería openpi y ejecutada sobre JAX. Esta variante concreta aplica real-time chunking (RTC) con una ventana de 12 acciones: 5 comandos absolutos se comprometen y ejecutan, mientras que los 7 restantes se predicen y se refrescan en la siguiente inferencia, lo que permite un control continuo sin esperar al chunk completo.

El afinamiento parte de los pesos base de π0.5 y se entrena sobre los 101 episodios del dataset `myx160/plug_charger_into_power_strip`, con FSDP en cuatro tarjetas y batch global de 128. Los checkpoints se guardan cada 1.500 pasos hasta 15.000, y las etiquetas de pesos (`step-NNNNNN`) aparecen tras la subida y verificación. El repo incluye `checkpoint_info.json` con el paso y el linaje, `INTERFACE.md` con las unidades de entrada y salida, y artefactos de verificación (`runtime/validation.json`, `runtime/provenance.json`, `runtime/examples/` con una petición sintética y una salida CPU con semilla).

## Capacidades

- Control robótico de manipulación para la tarea de inserción de cargador en regleta.
- Ejecución de políticas con real-time chunking: ventana de 12 acciones con 5 comandos comprometidos y 7 predichos.
- Inferencia servida mediante `runtime/serve.py` con cliente de ejemplo (`runtime/client_example.py`).
- Verificación de preprocesado (`runtime/verify_preprocessing.py`) y smoke test de inferencia (`runtime/smoke_infer.py`).
- Ejecución en CPU para verificación determinista con semilla y en GPU con CUDA 12.
- No se documentan capacidades de texto, código, visión general, tool calling ni agentes; es una política específica de robótica.

## Casos de uso

- Reproducción de la tarea de inserción de cargador: desplegar el checkpoint con `runtime/serve.py` y validar la política sobre el entorno físico o simulado correspondiente al dataset de entrenamiento.
- Investigación en real-time chunking: comparar el esquema de 5 comandos comprometidos y 7 predichos frente a otras configuraciones de ventana para medir latencia y estabilidad de la inserción.
- Base para afinamiento en tareas de inserción similares: partir de este checkpoint y entrenar sobre nuevos datasets de ensamblaje preciso con la misma receta FSDP y batch 128.
- Validación de pipelines openpi: usar `verify_preprocessing.py` y `smoke_infer.py` para comprobar que el entorno (Linux x86_64, Python 3.11, CUDA 12) produce salidas finitas y preserva el prefijo esperado.
- Integración en un bucle de control con servidor HTTP: levantar `serve.py` en `127.0.0.1:8000` y conectar el cliente de ejemplo para probar la política en un lazo cerrado.
- Docencia y benchmarking de políticas robóticas: emplear la salida CPU con semilla incluida en `runtime/examples/` como referencia reproducible para comparar cambios de compilador o de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: cuatro tarjetas GPU con FSDP y batch global 128 (modelo de GPU no especificado).
- Inferencia en GPU: requiere driver compatible con los paquetes CUDA 12 fijados en el entorno; se documenta el uso de `CUDA_VISIBLE_DEVICES=0`.
- Inferencia en CPU: soportada para verificación (`JAX_PLATFORMS=cpu`), no pensada para control en tiempo real.
- VRAM estimada: no disponible.
- GPU consumer compatibles: no disponible.
- Despliegue: servidor propio de openpi (`runtime/serve.py`) y cliente de ejemplo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Sistema operativo y runtime: Linux x86_64, Python 3.11, `uv sync --project runtime --python 3.11 --locked --no-dev`.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana de acción | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Charger insertion RTC12 (este) | Política robótica π0.5 con RTC | 12 (5 comprometidos + 7 predichos) | 101 episodios, FSDP 4 tarjetas, batch 128 | no disponible (OPENPI_LICENSE en runtime) | Hugging Face, 0 descargas |
| π0.5 base (openpi) | Política robótica base | no disponible | no disponible | openpi (ver licencia del proyecto) | Público vía openpi |
| Otras políticas de inserción afinadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado solo para inserción de cargador en regleta; no generaliza a otras tareas sin nuevo afinamiento.
- Sin métricas publicadas de éxito, robustez ni generalización; no hay benchmarks que permitan evaluar su calidad.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o no verificados en el momento de la consulta.
- Licencia no declarada en los metadatos; el uso comercial depende de `runtime/OPENPI_LICENSE`, que debe revisarse antes de producción.
- Cambios de GPU o de compilador pueden alterar los valores predichos, según advierte la propia model card.
- Requiere entorno muy concreto (Linux x86_64, Python 3.11, CUDA 12 fijado), lo que limita la portabilidad.
- No se documentan sesgos, alucinación ni capacidades multilingües por tratarse de un modelo de control motor, no de lenguaje.
- El esquema RTC con 5 comandos comprometidos introduce un compromiso entre reactividad y suavidad que no está cuantificado públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/myx160/pi05-plug-charger-rtc12
- Etiquetas de checkpoints: https://huggingface.co/myx160/pi05-plug-charger-rtc12/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/myx160/plug_charger_into_power_strip
- Documentación de interfaz: `INTERFACE.md` dentro del repositorio
- Información de checkpoint: `checkpoint_info.json` dentro del repositorio
- Licencia del código fuente: `runtime/OPENPI_LICENSE` dentro del repositorio
