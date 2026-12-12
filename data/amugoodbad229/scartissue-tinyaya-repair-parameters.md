# amugoodbad229/scartissue-tinyaya-repair-parameters

## Resumen

ScarTissue es un conjunto de artefactos de investigación publicados por el usuario amugoodbad229 que contiene parámetros de deriva (drift) y reparación de seguridad obtenidos mediante edición en el espacio de pesos sobre el modelo Cohere Tiny Aya Global. No es un modelo independiente, ni un adaptador LoRA, ni un checkpoint certificado en seguridad: son ficheros `.npz` con actualizaciones factorizadas de pesos que deben aplicarse sobre un estado base concreto del modelo Tiny Aya Global.

El objetivo del estudio es investigar si las ediciones en el espacio de pesos pueden reparar una deriva sintética de seguridad (pérdida de comportamiento de rechazo) sin reentrenamiento. Se publican cuatro variantes de reparación con distinto soporte de parámetros (harm2, harm4, harm10 y global) junto con el parche de abliteración que genera la deriva sintética.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB (solo parámetros delta, sin pesos base) y está sujeto a la licencia LSAL 1.2 de uso exclusivamente investigador. Es relevante como material de reproducibilidad para investigadores interesados en interpretabilidad, abliteration y alineación basada en edición de pesos, no como componente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene parámetros delta, no un modelo; el modelo base es Cohere Tiny Aya Global) |
| Parametros totales | No disponible (los parches son actualizaciones factorizadas de pesos, no el modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | lsal-1.2-research-use-parameters-only (uso exclusivo en investigación; sin hosting de producto ni publicación/despliegue de checkpoints con deriva) |
| Formato de pesos | `.npz` (NumPy) con actualizaciones factorizadas; helper de carga en `load_patch.py` (PyTorch) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: aplica edición en el espacio de pesos sobre Cohere Tiny Aya Global. El parche de deriva es una intervención de tipo abliteration sobre la capa 15 (`abliteration_tiny-aya-global_layer15.npz`), que induce una pérdida sintética de comportamiento de rechazo. Sobre ese estado derivado se aplican cuatro reparaciones con soporte creciente de parámetros: `repair_harm2_a4.npz` (menor soporte publicado), `repair_harm4_a4.npz` (intermedio), `repair_harm10_a4.npz` (más amplio) y `repair_global_a4.npz` (comparador de soporte completo).

Los parches almacenan actualizaciones factorizadas de pesos y no incluyen los pesos del modelo base. Según la model card, la reparación dispersa retuvo más rendimiento en GSM8K y rechazó menos peticiones benignas que la reparación de soporte completo; ambas reparaciones rechazaron más peticiones benignas que el modelo derivado. Una intervención separada restringida a circuitos se documenta como resultado negativo, no como localización demostrada de seguridad, y no se incluye parche de circuito en la descarga. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Edición en el espacio de pesos: permite aplicar parches de deriva y reparación sobre el modelo base Tiny Aya Global en estados concretos.
- Reproducción de experimentos de abliteration: el parche de capa 15 permite inducir la deriva sintética de seguridad de forma controlada.
- Comparación de estrategias de reparación: cuatro variantes con distinto soporte de parámetros (harm2, harm4, harm10, global) para estudiar el compromiso entre rechazo restaurado y comportamiento útil.
- Evaluación de retención de capacidades: el material permite medir el rendimiento en tareas de capacidad (por ejemplo, GSM8K) tras la reparación.
- Auditoría y trazabilidad: `manifest.json` incluye procedencia técnica y verificación de artefactos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: no es un modelo desplegable.

## Casos de uso

- Investigación en interpretabilidad de seguridad: aplicar el parche de abliteration sobre Tiny Aya Global para estudiar cómo se manifiesta la deriva de rechazo en la capa 15 y qué direcciones de pesos la controlan.
- Estudio de reparación por edición de pesos: comparar las cuatro variantes de reparación (harm2, harm4, harm10, global) sobre el estado derivado para medir la relación entre soporte de parámetros y recuperación de comportamiento de rechazo.
- Evaluación de retención de capacidades: usar el material para reproducir las mediciones de GSM8K descritas en la model card y comprobar cuánto rendimiento retiene cada reparación.
- Reproducibilidad de resultados negativos: reutilizar la intervención restringida a circuitos documentada en el repositorio del proyecto como caso de estudio de resultados negativos en localización de seguridad.
- Auditoría de calibración de jueces: el fallo de calibración documentado (incluido un defecto de renderizado de prompts) sirve como material para diseñar procedimientos de evaluación más robustos.
- Formación y revisión metodológica: usar los artefactos y el `manifest.json` para enseñar prácticas de procedencia, verificación y separación entre pesos limpios y parches en experimentos de edición de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cualitativamente que la reparación dispersa retuvo más rendimiento en GSM8K y rechazó menos peticiones benignas que la reparación de soporte completo, pero no se proporcionan cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los artefactos son parámetros delta; los requisitos dependen del modelo base Tiny Aya Global, cuyas especificaciones no se incluyen en la información proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplicable como modelo; la carga de parches se realiza mediante `load_patch.py` (PyTorch) y el cargador validado del repositorio del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarTissue (este repositorio) | No disponible (parches delta) | No disponible | Cualitativo: retención GSM8K y rechazo de peticiones benignas descritos sin cifras | LSAL 1.2 research-use-parameters-only | Hugging Face, 0 descargas |
| Cohere Tiny Aya Global (modelo base) | No disponible en la información | No disponible | No disponible | Sujeta a la licencia del modelo base | Hugging Face (CohereLabs) |
| Otros parches de abliteration | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo independiente ni un adaptador LoRA ni un checkpoint certificado en seguridad; no debe desplegarse como tal.
- Restaurar el rechazo no equivale a restaurar la seguridad: la model card lo advierte explícitamente.
- La calibración del juez falló, incluido un defecto de renderizado de prompts en el procedimiento de calibración; las estimaciones de daño son exploratorias.
- La auditoría humana ciega y la comparación confirmatoria con conjunto de retención bloqueado están pendientes.
- Los hallazgos se limitan al modelo, ajustes y tarea de capacidad evaluados; no establecen preservación general de capacidades ni seguridad en producción.
- Los parches deben aplicarse al estado derivado de partida previsto, no a un modelo arbitrario.
- Restar un parche no restaura de forma fiable los pesos originales en coma flotante; deben conservarse pesos limpios guardados entre comparaciones.
- El helper incluido no valida automáticamente la revisión base ni ofrece rollback transaccional; el cargador validado está en el repositorio del proyecto.
- Las salidas registradas pueden contener material dañino o sensible.
- Restricciones de licencia: no se permite el hosting de producto ni la publicación o despliegue de checkpoints con deriva; publicar los parámetros no exime de los términos del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amugoodbad229/scartissue-tinyaya-repair-parameters
- Modelo base Cohere Tiny Aya Global: https://huggingface.co/CohereLabs/tiny-aya-global
- Proyecto y hallazgos: https://github.com/amugoodbad229/scartissue
- Guía de reproducción: https://github.com/amugoodbad229/scartissue/blob/master/REPRODUCE.md
- Cargador validado: https://github.com/amugoodbad229/scartissue/blob/master/artifacts/load_patch.py
- Colección de datos de evaluación: https://huggingface.co/collections/amugoodbad229/scartissue-evaluation-evidence-6aedb2693a8dd1f844817b46
