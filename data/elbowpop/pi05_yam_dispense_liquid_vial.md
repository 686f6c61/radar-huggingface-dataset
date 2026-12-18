# ElbowPop/pi05_yam_dispense_liquid_vial

## Resumen

`pi05_yam_dispense_liquid_vial` es un checkpoint de política robótica publicado por el usuario ElbowPop, derivado de `pi05_base` (la familia pi0.5 de Physical Intelligence) mediante fine-tuning sobre demostraciones de teleoperación. Está entrenado para una única tarea: verter líquido de un vial a una taza con un robot bimanual I2RT YAM, usando tres cámaras (escena y dos muñecas, a 224 px) y acciones en espacio articular con pinza continua.

El modelo se distribuye como pesos en formato JAX/orbax (unos 12 GB en el repositorio, sin `train_state`), acompañado de las estadísticas de normalización en `assets/local/<dataset>/`. No es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales y estado articular a acciones motoras, pensada para ejecutarse dentro del ecosistema openpi.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un fine-tuning de pi0.5 para una tarea de manipulación bimanual, y requiere aplicar un parche (`openpi_yam_215abfb.patch`) sobre openpi en el commit 215abfb para cargar la configuración `pi05_yam_dispense_liquid_vial`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica pi0.5 (openpi, JAX); detalles internos no disponibles |
| Parametros totales | No disponible (repositorio de 12,4 GB con parámetros y assets) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política de imitación; ventana de observación no especificada) |
| Tipos de cuantizacion | No disponible (pesos en JAX/orbax, sin cuantización documentada) |
| Idiomas soportados | No aplica; prompt de texto en inglés: "Pour the liquid from the vial into the cup." |
| Licencia | No disponible |
| Formato de pesos | JAX / orbax (checkpoint openpi, parámetros y assets) |

## Arquitectura y entrenamiento

El checkpoint parte de `pi05_base` y se ha afinado sobre demostraciones de teleoperación recogidas en un rig bimanual I2RT YAM. La entrada consiste en tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) a 224 px, y el estado y la acción se representan como `[l_joint(6), l_gripper, r_joint(6), r_gripper]` en las unidades propias del YAM, con apertura de pinza continua en el rango 0-1 (1 = abierta). No se documenta en la información disponible la arquitectura interna (tipo de transformer, mecanismos de atención, etc.) más allá de la referencia a pi0.5.

El conjunto de entrenamiento para la tarea "Dispense liquid" consta de 49 episodios y 18.740 fotogramas, con 7.000 pasos de entrenamiento a batch 32. El repositorio contiene el paso final de entrenamiento (parámetros y assets, sin `train_state`) y las estadísticas de normalización usadas durante el entrenamiento en `assets/local/<dataset>/`. No se indica si hubo RL, DPO u otras fases posteriores al aprendizaje por imitación.

## Capacidades

- Ejecución de una tarea de manipulación bimanual concreta: verter líquido de un vial a una taza.
- Política de imitación condicionada por prompt de texto (debe usarse exactamente el prompt de entrenamiento).
- Procesamiento de tres flujos visuales simultáneos (cámara de escena y dos cámaras de muñeca) a 224 px.
- Salida de acciones en espacio articular para dos brazos de 6 grados de libertad más pinza continua.
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`).
- No se documentan capacidades de razonamiento general, generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Automatización de laboratorio: el modelo puede controlar un robot bimanual YAM para transferir líquidos entre recipientes en tareas repetitivas de dosificación, siempre que el entorno y la disposición de los objetos coincidan con las demostraciones de entrenamiento.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de fine-tuning de pi0.5 sobre un rig YAM concreto, útil para comparar metodologías de recogida de datos y normalización.
- Punto de partida para fine-tuning adicional: al incluir el parche de configuración y las estadísticas de normalización, puede reentrenarse para tareas similares de vertido o manipulación de líquidos.
- Evaluación de políticas bimanuales en simulación o banco de pruebas: el checkpoint permite medir tasas de éxito de una política entrenada con 49 episodios en una tarea de precisión.
- Demostración de despliegue openpi: el flujo de `serve_policy.py` con `--policy.config=pi05_yam_dispense_liquid_vial` sirve para validar infraestructura de servicio de políticas en JAX.
- Docencia y formación en robótica: ejemplo completo de pipeline (teleoperación, dataset, entrenamiento, checkpoint, servidor) para explicar el ciclo de vida de una política de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos en JAX/orbax, más el overhead de ejecución.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del checkpoint, se requiere una GPU con al menos 16 GB de memoria, y previsiblemente GPUs de datacenter (A100, H100) para un servicio cómodo.
- Cabe en GPU de consumo: no confirmado; el tamaño de 12,4 GB sugiere que podría cargar en GPUs de 16 GB o más, pero no hay datos de consumo real.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py`) sobre JAX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_yam_dispense_liquid_vial` | Política robótica pi0.5 fine-tuned | No disponible (repo 12,4 GB) | No aplica | No disponible | Hugging Face, requiere parche openpi |
| `pi05_base` (openpi) | Política robótica base pi0.5 | No disponible | No aplica | No disponible en la información | Repositorio openpi de Physical Intelligence |
| Otras políticas YAM de openpi | Políticas fine-tuned para rig YAM | No disponible | No aplica | No disponible | Configuraciones incluidas en el parche del repositorio |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único rig (I2RT YAM bimanual); no generaliza a otras tareas, robots o disposiciones de cámara sin reentrenamiento.
- Requiere usar exactamente el prompt de entrenamiento ("Pour the liquid from the vial into the cup."); otros prompts pueden degradar el comportamiento.
- Depende de un parche específico (`openpi_yam_215abfb.patch`) y del commit 215abfb de openpi; versiones distintas pueden no cargar la configuración.
- Solo se publica el paso final de entrenamiento, sin `train_state`, lo que impide reanudar el entrenamiento desde este checkpoint.
- Con 49 episodios y 18.740 fotogramas, el dataset es pequeño; cabe esperar sensibilidad a cambios de iluminación, posición de objetos y condiciones no vistas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas o inseguras en entornos físicos; se recomienda supervisión y límites de seguridad en el robot.
- No se documentan sesgos, idiomas ni métricas de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/ElbowPop/pi05_yam_dispense_liquid_vial
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Parche de configuración: `openpi_yam_215abfb.patch` incluido en el repositorio de Hugging Face
