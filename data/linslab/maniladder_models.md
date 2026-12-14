# Linslab/ManiLadder_Models

## Resumen

ManiLadder Models es un repositorio de políticas de referencia (baseline policies) para las 112 tareas de manipulación robótica del benchmark ManiLadder, desarrollado por el grupo Linslab. No se trata de un modelo de lenguaje único, sino de una colección de tres familias de políticas entrenadas para control robótico: una política pequeña de Flow Matching con backbone RADIO congelado, un ajuste fino con LoRA de PI0.5 y un conjunto de políticas- script congeladas generadas por un agente de codificación (Astra, Agent-D20-E20).

El repositorio es relevante porque ofrece puntos de comparación reproducibles para investigación en manipulación robótica de múltiples niveles de dificultad, incluyendo experimentos de transferencia entre niveles y suites, y curvas de escalado de datos (20, 50, 100 y 200 demostraciones por tarea). Su tamaño es notable: 677,5 GB en Hugging Face, con el conjunto completo en torno a 744 GB, dominado por los pesos LoRA de PI0.5 (431 GB) y las demostraciones empaquetadas en los bundles de Astra (269 GB).

La licencia es MIT y el repositorio se creó en octubre de 2026 y se actualizó en noviembre de 2026, fusionando el antiguo `ManiLadder_PI05_Models`. La model card no proporciona arquitectura detallada, número de parámetros, longitud de contexto ni idiomas, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres familias: Flow Matching con backbone RADIO congelado; PI0.5 con LoRA; políticas- script congeladas generadas por agente (Astra) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints) y JSON de estadísticas de normalización; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La carpeta `small_flow_matching_policy/` contiene una política de una sola tarea compuesta por un backbone RADIO congelado y una cabeza transformer de Flow Matching. Se incluye un checkpoint seleccionado y sus estadísticas de normalización por tarea, con 111 tareas cubiertas (PressFitSoftPeg-v1 no tiene checkpoint). La carpeta `pi05/` contiene ajustes finos con LoRA de PI0.5 organizados por alcance de entrenamiento: una sola tarea (112 tareas, más 62 ejecuciones previas conservadas), por nivel de dificultad (niveles 1 a 4), por suite de nivel 2 (6 suites), transferencia entre niveles y suites, escalado de datos en la suite rígida de nivel 2 (20, 50, 100 y 200 demostraciones por tarea) y una política única para las 112 tareas.

La carpeta `astra/` contiene políticas- script congeladas escritas por un agente de codificación GPT-6 Astra (Agent-D20-E20) para las 112 tareas, junto con datos de referencia y archivos de protocolo compartidos. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esas ejecuciones se apoyan en las demostraciones enlazadas (raw y preprocesadas) más que en un corpus de texto. La fusión de noviembre de 2026 reorganizó rutas sin modificar el contenido de los archivos.

## Capacidades

- Control robótico de manipulación en 112 tareas del benchmark ManiLadder, con políticas específicas por tarea y políticas multi-tarea.
- Políticas por nivel de dificultad (niveles 1 a 4) y por suite de nivel 2 (6 suites), útiles para evaluar generalización.
- Experimentos de transferencia entre niveles (`level<B>_from_level<A>`) y entre suites (`level2_<x>_from_<y>`).
- Curvas de escalado de datos en la suite rígida de nivel 2 con 20, 50, 100 y 200 demostraciones por tarea.
- Política única para las 112 tareas (`pi05/all_tasks/all112/`), que permite evaluar un solo modelo frente a especialistas.
- Políticas- script congeladas generadas por agente (Astra) que sirven como referencia de comportamiento programático.
- No se documentan capacidades de generación de texto, tool calling, agentes conversacionales, visión general ni multilingüismo.

## Casos de uso

- Evaluación de referencia en manipulación robótica: usar los checkpoints por tarea de `small_flow_matching_policy/` como baseline ligero frente a métodos propios, con estadísticas de normalización incluidas para reproducir la inferencia.
- Estudio de escalado de datos: comparar las políticas de `pi05/suite_data_scaling/level2_rigid_n<N>/` con 20, 50, 100 y 200 demostraciones por tarea para estimar el retorno marginal de anotar más demostraciones.
- Análisis de transferencia entre dificultades: entrenar o evaluar con `pi05/level_transfer/level<B>_from_level<A>/` para medir cuánto se transfiere una política de un nivel a otro.
- Comparación especialista frente a generalista: contrastar `pi05/single_task/<task>/` con `pi05/all_tasks/all112/` en las mismas tareas para cuantificar la pérdida por compartir un único modelo.
- Referencia programática: emplear las políticas- script de `astra/<task>/` como control determinista y auditable frente a políticas neuronales en las mismas condiciones de evaluación.
- Reproducción de experimentos con PI0.5: descargar selectivamente un checkpoint LoRA con `snapshot_download` y `allow_patterns` para reproducir un resultado concreto sin bajar los 677,5 GB completos.
- Docencia e investigación en robótica: disponer de un conjunto amplio de políticas y demostraciones bajo licencia MIT para prácticas de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas de resultados de cada subcarpeta (`small_flow_matching_policy/README.md`, `pi05/README.md`, `astra/README.md`) y a `pi05/multi_task_results.csv`, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (677,5 GB, con PI0.5 en 431 GB) corresponde a muchos checkpoints y bundles de demostraciones, no a un único modelo cargado en memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del checkpoint concreto y de si se carga una política de una sola tarea o una multi-tarea.
- Despliegue: los pesos son `.pt` de PyTorch; el código de referencia está en `https://github.com/HeegerGao/maniladder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de control robótico.
- Latencia y throughput: no disponibles.
- Descarga selectiva: usar `snapshot_download` con `allow_patterns` (por ejemplo, `pi05/single_task/StackBlock-v1/*`) para evitar descargar el repositorio completo.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ManiLadder Models (small flow matching) | Flow Matching con backbone RADIO congelado | 111 de 112 | MIT | Hugging Face |
| ManiLadder Models (PI0.5 + LoRA) | Ajuste fino LoRA de PI0.5 | 112, más variantes multi-tarea | MIT | Hugging Face |
| ManiLadder Models (Astra) | Políticas- script congeladas por agente | 112 | MIT | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de alternativas externas en la información proporcionada para establecer una comparación cuantitativa; se indica "no disponible".

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento verbal ni soporte multilingüe.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones de contexto; al tratarse de políticas de control, el riesgo relevante es el fallo de la política en tareas o condiciones fuera de distribución.
- PressFitSoftPeg-v1 no tiene checkpoint en `small_flow_matching_policy/`, lo que rompe la cobertura completa de 112 tareas en esa familia.
- Las notas y metadatos escritos antes de la fusión de noviembre de 2026 pueden citar rutas antiguas (`raw/<task>`, `preprocessed/<task>`) que ya no coinciden con la estructura actual.
- El tamaño del repositorio (677,5 GB) exige descarga selectiva; bajar el conjunto completo es costoso en almacenamiento y ancho de banda.
- Aunque la licencia es MIT, conviene verificar las licencias de los componentes base (RADIO, PI0.5) y de los datasets enlazados antes de uso comercial.
- No hay información sobre cuantizaciones ni sobre requisitos de hardware, por lo que el despliegue en producción requiere validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Linslab/ManiLadder_Models
- Dataset de demostraciones raw: https://huggingface.co/datasets/Linslab/ManiLadder_Dataset
- Dataset preprocesado: https://huggingface.co/datasets/ChongkaiGao/ManiLadder_preprocessed_dataset
- Código: https://github.com/HeegerGao/maniladder
- README de la política small flow matching: https://huggingface.co/Linslab/ManiLadder_Models/tree/main/small_flow_matching_policy
- README de PI0.5: https://huggingface.co/Linslab/ManiLadder_Models/tree/main/pi05
- README de Astra: https://huggingface.co/Linslab/ManiLadder_Models/tree/main/astra
