# Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_full

## Resumen

DexJoCo-X_OPFA_space_combined_right_full es un artefacto de robotic learning publicado por Dexverse-CSI que representa la parte correspondiente a la mano derecha de una política combinada entrenada para el benchmark DexJoCo-X, orientado a manipulación diestra (dexterous manipulation) y transferencia entre morfologías (cross-embodiment). El artefacto opera en el espacio latente de la mano OPFA, concretamente en sus 32 coordenadas principales derivadas de un latente de 1024 dimensiones.

Según la model card, la política combinada se entrena con tareas de brazo único y bimanuales, y este repositorio cubre 42 celdas de entrenamiento sin celdas reservadas para validación (held-out). Es relevante porque muestra un enfoque de política compartida entre morfologías que desacopla el espacio de acción de la mano en coordenadas latentes, permitiendo reutilizar una misma política entre distintas manos.

El repositorio ocupa aproximadamente 0,1 GB y se publica bajo el pipeline de robotics de Hugging Face. No se dispone de información sobre arquitectura de red, número de parámetros ni licencia en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política para manipulación diestra; red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; incluye `settings.json`) |
| Espacio de acción | latente de la mano OPFA (1024-D) en sus 32 coordenadas principales |
| Cobertura | mano derecha de la política combinada DexJoCo-X |
| Benchmark | DexJoCo-X (política única para tareas de brazo único y bimanuales) |
| Celdas de entrenamiento | 42 |
| Celdas held-out | ninguna |

## Arquitectura y entrenamiento

La documentación disponible no detalla la arquitectura de red de la política (tipo de backbone, número de capas, dimensiones internas o mecanismo de atención). Lo que sí se especifica es que el control de la mano se realiza en un espacio latente OPFA de 1024 dimensiones proyectado a 32 coordenadas principales, lo que constituye un espacio de acción de baja dimensión sobre el cual la política genera comandos para la mano derecha.

El entrenamiento se organiza en 42 celdas correspondientes a tareas de manipulación en el benchmark DexJoCo-X, que incluye tareas de brazo único y bimanuales con una única política compartida. No se mencionan datos sobre número de tokens, composición del dataset, técnicas de RLHF/DPO ni innovaciones de decodificación. La configuración de entrenamiento se encuentra en el archivo `settings.json` del repositorio, no reproducida en la model card. No hay celdas held-out declaradas, por lo que no existe una partición de evaluación separada explícita dentro de este artefacto.

## Capacidades

- Generación de acciones de control para la mano derecha en el espacio latente OPFA (32 coordenadas principales).
- Soporte de tareas de manipulación diestra con un brazo (single-arm).
- Soporte de tareas bimanuales en combinación con el artefacto de la mano izquierda (`DexJoCo-X_OPFA_space_combined_left_full`).
- Política única compartida entre tareas y morfologías (cross-embodiment) del benchmark DexJoCo-X.
- Integración con el espacio latente OPFA como interfaz de acción de baja dimensión.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo, por tratarse de un artefacto de robótica.

## Casos de uso

- Control de mano diestra en simulación: usar el artefacto como política de referencia para la mano derecha en entornos de simulación de manipulación, cargando los pesos y `settings.json` junto con el artefacto izquierdo para evaluación bimanual.
- Evaluación de transferencia cross-embodiment: emplear el espacio latente OPFA de 32 coordenadas para comparar el rendimiento de la política entre distintas morfologías de mano sin reentrenar el espacio de acción.
- Investigación en representaciones latentes de manos: servir como punto de partida para analizar cómo se estructura el espacio de acción de 1024-D en sus 32 componentes principales en tareas de manipulación.
- Replicación de resultados del benchmark DexJoCo-X: reproducir las 42 celdas de entrenamiento declaradas para validar políticas de brazo único y bimanuales.
- Base para fine-tuning en robots con mano derecha de morfología similar: reutilizar la política preentrenada como inicialización y ajustar en un subconjunto de tareas específicas del laboratorio.
- Componente de un pipeline de política combinada: integrar ambos artefactos (izquierda y derecha) en un bucle de control simulado para tareas bimanuales coordinadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni formato de pesos; el repositorio ocupa 0,1 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un artefacto de robótica, el despliegue dependería del framework de simulación o control que consuma los pesos y `settings.json`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Espacio de acción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_OPFA_space_combined_right_full | Política de manipulación diestra (mano derecha) | 42 celdas, sin held-out | OPFA 32 coords (de 1024-D) | no disponible | Hugging Face (0 descargas) |
| DexJoCo-X_OPFA_space_combined_left_full | Política de manipulación diestra (mano izquierda) | no disponible en la información | OPFA 32 coords (de 1024-D) | no disponible | Hugging Face |
| Otros modelos de manipulación diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- El artefacto cubre únicamente la mano derecha; para una política bimanual completa es obligatorio combinarlo con el artefacto de la mano izquierda.
- No hay celdas held-out declaradas, por lo que no existe una métrica de generalización separada dentro del propio artefacto.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial o redistribución; conviene contactar con el autor antes de usarlo en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- La ausencia de detalles de arquitectura y de formato de pesos dificulta la reproducibilidad y la integración en frameworks de inferencia estándar.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de validación por terceros.
- El artefacto está orientado a simulación y al benchmark DexJoCo-X; no hay información sobre transferencia a hardware físico.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_full
- Artefacto de la mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_full
