# CSC2626/cvc

## Resumen

CSC2626/cvc es un repositorio de puntos de control (checkpoints) de modelos denominados CountVonCount (CVC), publicados por el usuario CSC2626 en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de una coleccion de modelos entrenados para tareas de conteo, apilado, ordenacion y limpieza sobre datos de episodios (`cvc_v2` y `cvc_v3`). El repositorio contiene 12 checkpoints de mejor validacion (dos semillas por cada una de las seis tareas: button, bowl, pepper, stack, sort y cleanup), ademas de conjuntos de ablacion.

Los modelos emplean una receta denominada recipe-v2 que combina un nucleo `ntp` (next-token prediction) con una memoria de evolucion de estado de 33 ranuras. El entrenamiento aplica dropout de contexto e historial de 0,15/0,15, recorte de gradiente y seleccion del mejor checkpoint por validacion. El tamano total del repositorio es de 0,1 GB, lo que indica modelos de escala muy reducida.

La relevancia actual del repositorio es experimental y de investigacion: documenta ablaciones controladas (sin dropout y por componente de memoria) y resultados comparativos frente a lineas base NTP publicadas en un repositorio separado (`CSC2626/ntp`). No dispone de model card con licencia, idiomas ni pipeline declarados, por lo que su uso en produccion no esta respaldado por informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo `ntp` (next-token prediction) con memoria de evolucion de estado de 33 ranuras |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB en total, incluidos 12 checkpoints y conjuntos de ablacion) |
| Parametros activos | No aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | No disponible como ventana de tokens; los checkpoints almacenan un parametro `lag` de 25 (button/bowl/pepper) o 15 (stack/sort/cleanup) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura descrita combina un nucleo de prediccion de siguiente token (`ntp`) con un mecanismo de memoria de evolucion de estado compuesto por 33 ranuras, organizadas en tres grupos: estados, deltas e historial. El autor publica una ablacion de componentes (`latest/memory_component_ablation/`) con 12 modelos que mantienen activo un unico grupo de ranuras y anulan los otros dos, lo que permite aislar la contribucion de cada componente. Los checkpoints guardan en el campo `extra` el lag, la memoria, el dropout y la mejor epoca, y `ntp.rollout` lee automaticamente lag y memoria desde ese campo.

El entrenamiento sigue la receta recipe-v2 con dropout de contexto e historial de 0,15/0,15, recorte de gradiente y guardado del mejor checkpoint por validacion, con dos semillas por tarea. Las tareas de conteo (button, bowl, pepper) usan 200 episodios de datos `cvc_v3` con lag 25; las de apilado, ordenacion y limpieza usan datos `cvc_v2` con lag 15. Se incluye una ablacion A/B de dropout con 10 checkpoints de control sin dropout (`context_dropout = 0`) y checkpoints archivados de la primera ola (wave-1, pre-recipe-v2) bajo `checkpoints/history/401c484/`. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conteo de episodios en las tareas button, bowl y pepper con lag 25.
- Apilado (stack), ordenacion (sort) y limpieza (cleanup) con lag 15.
- Memoria de evolucion de estado de 33 ranuras con grupos diferenciados de estados, deltas e historial.
- Rollout autoregresivo mediante `ntp.rollout`, que configura lag y memoria automaticamente desde los metadatos del checkpoint.
- Capacidad de evaluacion comparativa frente a lineas base NTP y frente a variantes de ablacion (sin dropout, por componente de memoria).
- No se documentan capacidades de generacion de texto abierto, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Investigacion sobre mecanismos de memoria en modelos secuenciales: los 12 checkpoints de ablacion por componente permiten medir el impacto aislado de estados, deltas e historial sobre el rendimiento en tareas de conteo y manipulacion.
- Estudio de regularizacion con dropout: los 10 checkpoints de control sin dropout (`context_dropout = 0`) permiten comparar directamente el efecto del dropout 0,15/0,15 frente a su ausencia.
- Reproduccion de experimentos: al publicarse dos semillas por tarea y los resultados en `results/latest_results.md`, es posible replicar y verificar la varianza entre semillas.
- Evaluacion de estrategias de seleccion de checkpoint: el uso de best-validation checkpointing con metadatos de mejor epoca permite analizar la relacion entre epoca seleccionada y rendimiento final.
- Analisis de sensibilidad al lag: comparar las tareas con lag 25 (conteo) frente a las de lag 15 (stack/sort/cleanup) sirve para estudiar como afecta la profundidad temporal requerida.
- Docencia y experimentacion en entornos de recursos limitados: el repositorio completo ocupa 0,1 GB y los checkpoints son ficheros `.pt`, lo que facilita su carga y analisis en maquinas sin GPU de gran capacidad.
- Comparacion frente a lineas base NTP: los resultados publicados en el repositorio `CSC2626/ntp` permiten contrastar si la memoria de 33 ranuras aporta ventajas sobre un modelo sin memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `results/latest_results.md` en el repositorio de GitHub del equipo y a `results/latest/` en el repositorio de dataset, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano total del repositorio es de 0,1 GB, por lo que cada checkpoint individual es previsiblemente muy pequeno.
- GPU recomendadas: no disponibles; por el tamano del repositorio, la inferencia parece viable en CPU o en GPU consumer, aunque no se confirma.
- Compatibilidad con GPU consumer: probable dado el tamano, pero no documentada.
- Opciones de despliegue: no se documentan; los pesos estan en formato `.pt` de PyTorch y el autor menciona la utilidad `ntp.rollout` para leer lag y memoria del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / lag | Licencia | Disponibilidad |
|---|---|---|---|---|
| CSC2626/cvc | No disponible (repo de 0,1 GB) | Lag 25 o 15 segun tarea | No disponible | Hugging Face y GitHub |
| CSC2626/ntp (lineas base) | No disponible | No disponible | No disponible | Hugging Face |
| CSC2626/cvc `latest/ablation_nodrop` | No disponible | Lag de la tarea correspondiente | No disponible | Hugging Face |
| CSC2626/cvc `latest/memory_component_ablation` | No disponible | Lag de la tarea correspondiente | No disponible | Hugging Face |

No se identifican en la informacion proporcionada modelos externos comparables de la misma categoria.

## Limitaciones y advertencias

- La model card no declara licencia, idioma ni pipeline, por lo que no se puede determinar si el uso comercial esta permitido.
- Los modelos estan entrenados para tareas especificas (conteo, stack, sort, cleanup) y no se documentan capacidades generales de lenguaje.
- No se publican cifras de benchmarks en la informacion disponible; cualquier evaluacion debe ejecutarse localmente o consultarse en el repositorio de GitHub.
- El repo depende de artefactos externos (dataset `CSC2626/cvc` y resultados en GitHub) para interpretar los checkpoints y replicar las evaluaciones.
- Los metadatos del checkpoint (`extra`) son necesarios para configurar lag y memoria; usarlos sin esa configuracion puede producir un rollout incorrecto.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no disponibles por la naturaleza de las tareas, sin evaluacion publicada en la informacion proporcionada.
- No se documentan pasos de alineacion (RLHF, DPO) ni pruebas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/CSC2626/cvc
- Repositorio de dataset: `CSC2626/cvc` en Hugging Face
- Repositorio de lineas base NTP: `CSC2626/ntp` en Hugging Face
- Resultados: `results/latest_results.md` y `results/latest/memory_component_ablation/` en el repositorio de GitHub del equipo (URL exacta no disponible en la informacion proporcionada)
- Checkpoints archivados wave-1: `checkpoints/history/401c484/` (incluidos en el repositorio de Hugging Face)
