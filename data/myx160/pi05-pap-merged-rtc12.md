# myx160/pi05-pap-merged-rtc12

## Resumen

π0.5 PAP merged RTC12 es una política robótica (visión-lenguaje-acción, VLA) derivada del modelo base π0.5 de Physical Intelligence, publicada por el usuario myx160 en Hugging Face. No es un modelo de lenguaje general, sino un checkpoint de control para brazos robóticos que recibe observaciones visuales y de estado y emite comandos de acción absolutos. Se ha entrenado por ajuste fino sobre un dataset propio de 403 episodios (myx160/pap_1112_1116_merged) partiendo de los pesos de π0.5.

La innovación principal de esta variante es el esquema de ventana de acción "RTC12": en cada paso el modelo emite un bloque de 12 acciones, de las cuales 5 son comandos absolutos ya comprometidos y 7 son predicciones nuevas. Este diseño de real-time chunking reduce la latencia efectiva de control al reutilizar parte del bloque anterior. El entrenamiento se realizó con FSDP en cuatro tarjetas y batch global de 128.

El repositorio ocupa 139,2 GB, lo que refleja que contiene pesos completos en formato JAX (params/) junto con tokenizer, configuración y estadísticas de normalización. Está pensado para ejecutarse con la librería openpi sobre Linux x86_64 y Python 3.11, con soporte de inferencia en GPU mediante paquetes CUDA 12 bloqueados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) π0.5, implementación en JAX (openpi) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ventana de acción de 12 comandos) |
| Tipos de cuantización | no disponible (pesos completos en `params/`; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (las instrucciones en lenguaje natural dependen del modelo base π0.5) |
| Licencia | no disponible en la model card; el runtime incluye `runtime/OPENPI_LICENSE` |
| Formato de pesos | JAX/Flax (directorio `params/`, `config.json`, tokenizer y estadísticas en `assets/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π0.5 de Physical Intelligence, un modelo visión-lenguaje-acción que combina un backbone de lenguaje e imagen con una cabeza de acciones para control robótico de extremo a extremo. Esta variante se ha ajustado por fine-tuning sobre el dataset myx160/pap_1112_1116_merged, compuesto por 403 episodios, usando FSDP con cuatro tarjetas y un batch global de 128. El checkpoint registra el paso y el linaje en `checkpoint_info.json`.

La particularidad técnica es el esquema de real-time chunking con ventana de 12 acciones: 5 comandos absolutos comprometidos y 7 comandos predichos por bloque. Este patrón permite solapar la ejecución del bloque anterior con la inferencia del siguiente, amortiguando la latencia del modelo. El repositorio incluye utilidades de verificación de preprocesado (`verify_preprocessing.py`), una inferencia de humo (`smoke_infer.py`) y un servidor de inferencia (`serve.py`) con cliente de ejemplo. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de extremo a extremo a partir de observaciones visuales y de estado.
- Emisión de comandos de acción absolutos en unidades documentadas en `INTERFACE.md`.
- Generación de bloques de acción con ventana de 12 pasos (5 comprometidos y 7 predichos).
- Interpretación de instrucciones en lenguaje natural heredada del modelo base π0.5 (no verificada en esta ficha).
- Inferencia en GPU mediante servidor HTTP (`runtime/serve.py`) y cliente de ejemplo.
- Verificación reproducible de preprocesado y salidas en CPU con semilla fija.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo puede ejecutar políticas de agarre y colocación entrenadas sobre los 403 episodios del dataset PAP, adecuado porque el checkpoint está ajustado específicamente a esa distribución de tareas.
- Control de brazo en tiempo real: el esquema RTC12 permite solapar inferencia y ejecución, lo que resulta adecuado para entornos donde la latencia de un bloque completo de acciones sería excesiva.
- Investigación en aprendizaje por imitación: sirve como punto de partida para fine-tuning sobre nuevos datasets, ya que parte de π0.5 y documenta el pipeline de entrenamiento con FSDP.
- Evaluación reproducible de políticas: los scripts `verify_preprocessing.py` y `smoke_infer.py` permiten validar que un entorno reproduce las salidas esperadas antes de desplegar.
- Despliegue en banco de pruebas con servidor local: `serve.py` expone la política por HTTP en 127.0.0.1:8000, útil para integrarla con un cliente de control externo.
- Réplica de experimentos: la inclusión de `provenance.json` con hashes de origen y `validation.json` con el entorno facilita auditar resultados y comparar cambios de compilador o de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio de 139,2 GB sugiere pesos completos que no caben en GPU de consumo sin estrategias de particionado o carga selectiva.
- GPU recomendadas: no disponible; el entrenamiento se realizó con cuatro tarjetas mediante FSDP, lo que indica un requisito multi-GPU para el ajuste.
- GPU de consumo: no confirmado; la model card no documenta que quepa en RTX 4090 u otras tarjetas consumer.
- Despliegue: runtime propio de openpi con Python 3.11, `uv sync` sobre `runtime/`, y servidor `serve.py`; requiere Linux x86_64 y drivers compatibles con CUDA 12.
- Inferencia en CPU: soportada para verificación (`JAX_PLATFORMS=cpu`), no para control en tiempo real.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 PAP merged RTC12 | no disponible | no disponible (ventana de 12 acciones) | sin benchmarks publicados | no disponible | Hugging Face, 134 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en esta ficha | no disponible | referencia del fine-tuning |
| Otras políticas VLA openpi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de política robótica específico para el dataset PAP; no es un modelo de propósito general ni un chatbot.
- La licencia no está indicada en la model card; antes de uso comercial debe revisarse `runtime/OPENPI_LICENSE` y la licencia del modelo base π0.5.
- Los valores predichos pueden variar con cambios de GPU o de compilador, según advierte la propia model card.
- Requiere Linux x86_64 y Python 3.11; no se documenta soporte en otras plataformas.
- El tamaño del repositorio (139,2 GB) dificulta su descarga y almacenamiento en entornos con recursos limitados.
- Riesgo de alucinación y sesgos: no evaluado ni documentado para esta variante.
- Sin benchmarks ni métricas de éxito en tareas publicadas; el rendimiento real en el robot no está verificado en la información disponible.
- El dataset de entrenamiento es privado del autor (403 episodios), lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myx160/pi05-pap-merged-rtc12
- Etiquetas de checkpoints: https://huggingface.co/myx160/pi05-pap-merged-rtc12/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/myx160/pap_1112_1116_merged
- Documentación de interfaz incluida en el repo: `INTERFACE.md`
- Licencia del runtime: `runtime/OPENPI_LICENSE`
