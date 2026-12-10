# myx160/pi05-plug-charger-dagger-rtc12

## Resumen

π0.5 Charger insertion DAgger RTC12 es una política robótica de tipo vision-language-action (VLA) publicada por el usuario myx160 en Hugging Face, derivada del modelo base π0.5 (pi05) de Physical Intelligence. El modelo resuelve una tarea concreta de manipulación: insertar un cargador en una regleta de alimentación. Se ha afinado mediante aprendizaje por imitación combinado con DAgger (Dataset Aggregation), partiendo de 101 episodios de demostración y 98 episodios de corrección humana, sobre un total de 199 episodios.

La relevancia técnica del artefacto está en su configuración de despliegue: emplea una ventana de 12 acciones con 5 comandos absolutos comprometidos y 7 comandos predichos, e incorpora RTC (real-time chunking) para la ejecución en bucle cerrado. El entrenamiento se realizó en JAX con paralelismo de datos sobre dos GPU y un batch global de 96, con guardado cada 2.000 pasos hasta los 20.000.

El checkpoint publicado corresponde al paso 20.000 y es de solo inferencia: la escritura final se interrumpió durante el guardado del estado de Adam, por lo que los pesos se recuperaron de los ficheros de parámetros y se validaron contra el esquema del modelo, pero no es posible continuar el entrenamiento exacto desde este punto. El último checkpoint local completo es el paso 18.000. El repositorio ocupa 124,4 GB y acumula 72 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, implementada en JAX (librería openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de acción de 12 pasos: 5 comprometidos + 7 predichos) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo JAX dentro de `params/`) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto general) |
| Licencia | no disponible en los metadatos; el repositorio incluye `runtime/OPENPI_LICENSE` con la licencia del código fuente |
| Formato de pesos | JAX (directorio `params/`, `config.json`, tokenizer y estadísticas en `assets/`) |

## Arquitectura y entrenamiento

El modelo parte de la base π0.5, una política VLA que combina un backbone de visión-lenguaje con una cabeza de acciones, y se ha especializado mediante fine-tuning sobre el dataset `myx160/plug_charger_into_power_strip_dagger_step15000_merged`. El entrenamiento usa dos GPU con paralelismo de datos y batch global de 96, con muestreo uniforme por fotograma sobre los 199 episodios (101 demostraciones y 98 correcciones humanas de DAgger). Se guardan checkpoints cada 2.000 pasos hasta el 20.000.

La configuración de acción es una ventana de 12 pasos con 5 comandos absolutos comprometidos y 7 predichos, lo que corresponde a un esquema de ejecución por trozos (action chunking) con RTC. El pipeline de inferencia se distribuye como servidor (`runtime/serve.py`) y cliente de ejemplo (`runtime/client_example.py`), con verificación de preprocesado y una prueba de humo (`smoke_infer.py`) que compara formas, valores finitos y preservación del prefijo. El entorno está fijado a Linux x86_64, Python 3.11 y paquetes CUDA 12 bloqueados.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para insertar un cargador en una regleta de alimentación.
- Política condicionada por observación visual: consume imágenes del entorno y produce acciones de forma autorregresiva por chunks.
- Ejecución en bucle cerrado con RTC: ventana de 12 acciones con 5 comandos comprometidos y 7 predichos, adecuada para corrección en tiempo real.
- Aprendizaje por imitación con DAgger: incorpora correcciones humanas para corregir derivas de la política base.
- Inferencia servida por red: expone un servidor local (`serve.py`) con cliente de ejemplo.
- Verificación reproducible: incluye `runtime/validation.json`, `runtime/provenance.json` y una salida de referencia sembrada en CPU.
- No se documentan capacidades de texto general, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Automatización de inserción de conectores en línea de montaje: la política ejecuta la secuencia de aproximación e inserción del cargador en la regleta usando la ventana de 12 acciones con RTC para corregir desviaciones en tiempo real.
- Banco de pruebas de políticas VLA: sirve como referencia reproducible para comparar configuraciones de chunking (5 comprometidas / 7 predichas) y su efecto en la tasa de éxito.
- Investigación en DAgger aplicado a robótica: el dataset mixto de 101 demostraciones y 98 correcciones permite estudiar la contribución de las correcciones humanas frente al aprendizaje por imitación puro.
- Despliegue en laboratorio con servidor local: el par `serve.py`/`client_example.py` permite integrar la política en un stack de control existente mediante peticiones a un endpoint local.
- Validación de pipelines de preprocesado: `verify_preprocessing.py` y la salida sembrada en CPU permiten comprobar que un entorno nuevo reproduce el preprocesado de entrenamiento antes de gastar GPU.
- Reproducción de resultados con checkpoints intermedios: las etiquetas `step-NNNNNN` permiten evaluar el efecto del número de pasos de entrenamiento sobre el rendimiento de la tarea.
- Formación y transferencia: como punto de partida para afinar la misma tarea en hardware distinto o con variaciones de la regleta y el cargador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de inserción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 124,4 GB, lo que incluye pesos y artefactos auxiliares; el tamaño exacto de los parámetros no se detalla.
- GPU recomendadas: no disponibles de forma explícita. El entrenamiento se realizó con dos GPU en paralelo de datos y el pipeline de inferencia fija paquetes CUDA 12, por lo que se requiere una GPU compatible con CUDA 12.
- GPU de consumo: no confirmado. Dado el tamaño del repositorio, es probable que no quepa en GPU de consumo de gama alta sin cuantización, pero no hay datos publicados.
- Opciones de despliegue: servidor propio del repositorio (`runtime/serve.py`) con cliente de ejemplo; verificación en CPU con `JAX_PLATFORMS=cpu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: Linux x86_64, Python 3.11, `uv sync --project runtime --python 3.11 --locked --no-dev`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Charger insertion DAgger RTC12 (este) | no disponible | ventana de 12 acciones | inserción de cargador | no disponible | Hugging Face, 72 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | referenciado como base de este modelo |
| Otras políticas VLA open source (p. ej. OpenVLA, RT-2) | no disponible | no disponible | manipulación general | no disponible | no verificadas en la información proporcionada |

No se dispone de datos cuantitativos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Checkpoint de solo inferencia: el estado del optimizador está incompleto porque la escritura se interrumpió en el paso 20.000; no se puede reanudar el entrenamiento exacto desde este snapshot. El último checkpoint completo es el paso 18.000.
- Especialización estrecha: la política está entrenada únicamente para insertar un cargador en una regleta; no se garantiza su generalización a otras geometrías, objetos o entornos.
- Licencia no declarada en los metadatos: antes de un uso comercial debe revisarse `runtime/OPENPI_LICENSE` y la licencia del modelo base π0.5.
- Riesgo de alucinación y deriva de política: como toda política de imitación, puede producir acciones fuera de distribución ante cambios de iluminación, posición de cámara u oclusión.
- Sensibilidad al entorno de ejecución: la model card advierte que cambios de GPU o de compilador pueden alterar los valores predichos; la reproducibilidad exacta no está garantizada.
- Idiomas y texto general: no aplica; no se documentan capacidades lingüísticas.
- Sesgos: no documentados; el dataset procede de un único montaje experimental.
- Tamaño del repositorio: 124,4 GB, lo que condiciona el almacenamiento y la transferencia en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myx160/pi05-plug-charger-dagger-rtc12
- Etiquetas de checkpoints: https://huggingface.co/myx160/pi05-plug-charger-dagger-rtc12/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/myx160/plug_charger_into_power_strip_dagger_step15000_merged
- Documentación de interfaz del repositorio: `INTERFACE.md` (incluido en el snapshot)
- Metadatos de checkpoint: `checkpoint_info.json` (incluido en el snapshot)
