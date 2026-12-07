# myx160/pi05-plug-charger-dagger-rtc12

## Resumen

π0.5 Charger insertion DAgger RTC12 es una política robótica de manipulación entrenada mediante fine-tuning del modelo base π0.5 de Physical Intelligence. El modelo resuelve una tarea concreta: insertar un cargador en una regleta de alimentación. Lo desarrolla el usuario myx160 y se distribuye a través de Hugging Face con la librería openpi, el framework de JAX asociado a los modelos π de Physical Intelligence.

La política emplea una ventana de acción de 12 pasos con 5 comandos absolutos comprometidos y 7 comandos predichos (real-time chunking, RTC12). El entrenamiento parte del modelo base π0.5 y se ejecuta sobre 199 episodios con paralelismo de datos en dos GPU y batch global de 96, guardando checkpoints cada 2.000 pasos hasta 20.000.

El conjunto de datos combina 101 episodios de demostración y 98 episodios de corrección humana obtenidos mediante DAgger, muestreados uniformemente por frame. Es un artefacto de investigación muy específico: el repositorio pesa 0,0 GB en el momento de la consulta, no tiene descargas ni likes, y la model card indica que los pesos verificados se publican como tags `step-NNNNNN` separados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (modelo base de Physical Intelligence, fine-tuning robótico); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (política robótica, no modelo de lenguaje) |
| Licencia | no disponible en la ficha de Hugging Face; el snapshot incluye `runtime/OPENPI_LICENSE` |
| Formato de pesos | `params/` (checkpoint JAX/openpi), `config.json`, tokenizer y estadísticas en `assets/` |

## Arquitectura y entrenamiento

El modelo se construye sobre π0.5, el modelo base de robótica de Physical Intelligence, y se ejecuta en JAX mediante la librería openpi. La innovación operativa destacada es el real-time chunking con ventana de 12 acciones: 5 comandos absolutos se comprometen y 7 se predicen, lo que permite ejecutar acciones mientras se recalculan predicciones en tiempo real. El loader consume `params/`, `config.json`, el tokenizer y las estadísticas del checkpoint almacenadas en `assets/`.

El entrenamiento parte del modelo base π0.5 y se ejecuta sobre los 199 episodios del dataset `myx160/plug_charger_into_power_strip_dagger_step15000_merged`, con paralelismo de datos en dos GPU y batch global de 96. El dataset combina 101 episodios de demostración y 98 de corrección humana por DAgger, muestreados uniformemente por frame. Se guardan checkpoints cada 2.000 pasos hasta 20.000. No se especifican el número de tokens, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Ejecución de una tarea robótica concreta: inserción de un cargador en una regleta de alimentación.
- Generación de acciones motoras en ventanas de 12 pasos con real-time chunking (5 comandos comprometidos, 7 predichos).
- Inferencia servida mediante `runtime/serve.py` con cliente de ejemplo (`runtime/client_example.py`) sobre HTTP local.
- Verificación de preprocesamiento reproducible (`runtime/verify_preprocessing.py`) y smoke test de inferencia (`runtime/smoke_infer.py`).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en imitación robótica: reproducir el pipeline completo de fine-tuning de π0.5 sobre una tarea de inserción, usando los checkpoints `step-NNNNNN` y las estadísticas incluidas para comparar curvas de entrenamiento.
- Estudio de DAgger en manipulación fina: el dataset mezcla 101 demostraciones y 98 correcciones humanas, lo que permite analizar cómo las correcciones afectan a la política final en una tarea de contacto preciso.
- Evaluación de real-time chunking: la configuración RTC12 (5 comandos comprometidos, 7 predichos) sirve para medir latencia y estabilidad de ejecución frente a políticas que recalculan la acción completa en cada paso.
- Despliegue de referencia en laboratorio: el servidor `serve.py` con cliente de ejemplo permite montar una inferencia local en Linux x86_64 con Python 3.11 y CUDA 12 para probar la política en un banco de pruebas físico.
- Validación de reproducibilidad: `runtime/provenance.json` y `runtime/validation.json` registran hashes de código y entorno, útil para auditar que una inferencia concreta corresponde a unos pesos y versiones determinados.
- Base para transferencia a tareas similares: al partir de π0.5, el checkpoint puede servir como inicialización para otras tareas de inserción o ensamblaje con correcciones DAgger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio figura como 0,0 GB y no se detallan parámetros).
- GPU recomendadas: no disponible; el entrenamiento usó dos GPU con paralelismo de datos, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Entorno de ejecución: Linux x86_64, Python 3.11, paquetes CUDA 12 bloqueados (`uv sync --project runtime --python 3.11 --locked --no-dev`).
- Opciones de despliegue: servidor propio de openpi (`runtime/serve.py`) y cliente de ejemplo; también es posible ejecutar el smoke test en CPU con `JAX_PLATFORMS=cpu`.
- Latencia y throughput: no disponibles; la model card advierte que cambios de GPU o compilador pueden alterar los valores predichos.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Charger insertion DAgger RTC12 (este) | π0.5 | Inserción de cargador en regleta | Ventana de 12 acciones (5+7) | no disponible (incluye `runtime/OPENPI_LICENSE`) | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | — | Política robótica generalista | no disponible | no disponible | Referenciado como base, sin ficha comparativa en la información |
| Otras políticas openpi | π0.5 | Tareas específicas | no disponible | no disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para insertar un cargador en una regleta; no es un modelo de propósito general.
- Repositorio de 0,0 GB en el momento de la consulta y sin descargas ni likes: los pesos verificados se publican como tags `step-NNNNNN` separados, por lo que la snapshot principal puede no contener los parámetros completos.
- Licencia no declarada en la ficha de Hugging Face; antes de uso comercial debe revisarse `runtime/OPENPI_LICENSE` incluido en el snapshot.
- Entorno frágil: requiere Linux x86_64, Python 3.11 y paquetes CUDA 12 bloqueados; cambios de GPU o compilador pueden modificar los valores predichos, según advierte la propia model card.
- Riesgo de sobreajuste al dataset de 199 episodios y a la configuración física concreta de la tarea.
- No se documentan sesgos, idiomas ni riesgos de alucinación al no ser un modelo de lenguaje.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en la tarea fuera del conjunto de validación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myx160/pi05-plug-charger-dagger-rtc12
- Tags de checkpoints: https://huggingface.co/myx160/pi05-plug-charger-dagger-rtc12/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/myx160/plug_charger_into_power_strip_dagger_step15000_merged
- Interfaz de entrada y salida: `INTERFACE.md` dentro del repositorio del modelo
- Framework openpi: no disponible en la información proporcionada
