# myx160/pi05-cable-tie-rtc12

## Resumen

π0.5 Cable tie threading RTC12 es una política robótica (policy) derivada del modelo base π0.5, publicada por el usuario myx160 en Hugging Face bajo la librería openpi. No se trata de un modelo de lenguaje generalista, sino de un checkpoint de control motor entrenado para una tarea concreta de manipulación: enhebrar una brida de cable (cable tie) a través de la cabeza de bloqueo. El modelo se distribuye como pesos JAX acompañados de un runtime propio y scripts de verificación e inferencia.

La relevancia técnica del checkpoint reside en su esquema de control RTC (real-time chunking) con una ventana de 12 acciones: 5 comandos absolutos comprometidos y 7 comandos predichos. Este diseño permite ejecutar acciones de forma inmediata mientras el modelo sigue prediciendo el resto del horizonte, reduciendo la latencia efectiva en bucles de control robótico. El entrenamiento parte de π0.5 y se realiza sobre 100 episodios del dataset myx160/thread_cable_tie_through_locking_head, con paralelismo de datos en dos GPU y batch global de 96.

El repositorio es de tamaño mínimo (0.0 GB según Hugging Face) y no registra descargas ni likes en el momento de la consulta. Se publican tres checkpoints intermedios (step-014000, step-016000 y step-018000) tras superar validación. La información disponible sobre arquitectura interna, licencia e idiomas es escasa, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del modelo base π0.5; pesos en JAX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible en la model card; el runtime incluye `runtime/OPENPI_LICENSE` |
| Formato de pesos | pesos JAX en `params/` junto con `config.json`, tokenizer y estadísticas en `assets/` |
| Ventana de acciones | 12 acciones (5 comprometidas absolutas + 7 predichas) |
| Checkpoints publicados | step-014000, step-016000, step-018000 |
| Framework | openpi (JAX) |
| Entorno de ejecucion | Linux x86_64, Python 3.11, CUDA 12 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, que se hereda del base π0.5. El checkpoint se entrena mediante ajuste fino sobre 100 episodios del dataset myx160/thread_cable_tie_through_locking_head, una tarea de manipulación fina consistente en pasar una brida de cable por la cabeza de bloqueo. El entrenamiento emplea paralelismo de datos en dos GPU con un batch global de 96 y guarda checkpoints cada 2.000 pasos hasta el paso 18.000.

La innovación destacable es el esquema RTC12: el modelo emite una ventana de 12 acciones en la que las 5 primeras son comandos absolutos comprometidos (se ejecutan sin revisión) y las 7 restantes son predicciones que se recalculan en el siguiente ciclo. Cada etiqueta de pesos incluye un `checkpoint_info.json` con el paso y el linaje del checkpoint, y un `INTERFACE.md` que documenta las unidades de entrada y salida. El runtime incorpora `provenance.json` con hashes de las fuentes y `validation.json` con el registro de la validación y el entorno empleado. No se especifican en la información disponible detalles sobre composición del dataset, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación fina: ejecución de la tarea de enhebrar una brida de cable a través de la cabeza de bloqueo.
- Generación de secuencias de acciones con ventana RTC de 12 pasos (5 comprometidos, 7 predichos).
- Inferencia en GPU mediante el runtime propio (`runtime/serve.py`) con cliente de ejemplo (`runtime/client_example.py`).
- Verificación de preprocesamiento en CPU (`runtime/verify_preprocessing.py`) y prueba de humo en GPU (`runtime/smoke_infer.py`).
- Conservación de prefijo de acciones entre ciclos de control, según el criterio de validación documentado.
- No se documentan capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Automatización de ensamblaje con bridas: el modelo ejecuta la secuencia de agarre, orientación y enhebrado de la brida en una celda robotizada, aprovechando la ventana RTC para mantener el control en tiempo real mientras predice las acciones siguientes.
- Investigación en políticas visomotoras: sirve como checkpoint de referencia para estudiar el efecto del chunking RTC12 frente a horizontes de acción más largos o cortos en tareas de manipulación fina.
- Reproducción de experimentos: los scripts de verificación y la salida CPU sembrada incluida en cada etiqueta de pesos permiten comprobar la reproducibilidad del pipeline antes de desplegar en GPU.
- Integración en bucles de control con servidor local: el runtime expone `serve.py` en un host y puerto configurables, lo que facilita conectarlo a un entorno de simulación o a un brazo real mediante el cliente de ejemplo.
- Evaluación de ajuste fino desde π0.5: al partir del modelo base y publicar checkpoints intermedios validados, permite comparar el rendimiento entre los pasos 14.000, 16.000 y 18.000 en la misma tarea.
- Docencia y prototipado en robótica con JAX: el stack completo (Linux x86_64, Python 3.11, CUDA 12 bloqueado) ofrece un entorno reproducible para formar a nuevos investigadores en políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que los checkpoints step-014000, step-016000 y step-018000 se publican tras superar validación, sin cifras de éxito, recompensa media ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de los pesos no se refleja en el repositorio, que figura como 0.0 GB).
- GPU recomendadas: no disponibles de forma explícita; el entrenamiento se realizó con dos GPU en paralelo de datos y la inferencia requiere una GPU con driver compatible con los paquetes CUDA 12 bloqueados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime propio de openpi con `runtime/serve.py` (servidor HTTP local) y `runtime/client_example.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el esquema RTC12 está diseñado para reducir la latencia efectiva al comprometer 5 acciones por ciclo, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Cable tie threading RTC12 (este) | no disponible | 12 acciones (5+7) | Enhebrado de brida | no disponible (OPENPI_LICENSE en runtime) | Hugging Face, 3 checkpoints |
| π0.5 base | no disponible | no disponible | Política generalista | no disponible | Referenciado como base |
| Otros checkpoints openpi | no disponible | no disponible | Tareas de manipulación diversas | no disponible | Ecosistema openpi |

No se dispone de datos cuantitativos para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en una única tarea: no generaliza a otras manipulaciones sin reentrenamiento.
- Sesgos conocidos: no documentados; al entrenarse con 100 episodios de una tarea concreta, puede sobreajustarse a las condiciones de ese dataset (iluminación, posiciones, objeto).
- Riesgo de fallo en ejecución: los cambios de GPU o de compilador pueden alterar los valores predichos, según advierte la propia model card.
- Licencia: no declarada en la model card; el uso comercial debe verificarse contra `runtime/OPENPI_LICENSE` antes de cualquier despliegue en producción.
- Contexto e idioma: no aplican en el sentido de un LLM; no hay soporte multilingüe ni de texto general.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia externa de validación independiente.
- Dependencia estricta de entorno: Linux x86_64, Python 3.11 y CUDA 12 bloqueado limitan la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myx160/pi05-cable-tie-rtc12
- Etiquetas de checkpoints: https://huggingface.co/myx160/pi05-cable-tie-rtc12/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/myx160/thread_cable_tie_through_locking_head
- Documentación de interfaz incluida en el repo: `INTERFACE.md` (dentro del snapshot)
- Licencia del runtime: `runtime/OPENPI_LICENSE` (dentro del snapshot)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
