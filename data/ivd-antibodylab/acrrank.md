# IVD-AntibodyLab/acrrank

## Resumen

ACRRank es el componente de ranking de candidatos condicionado por antígeno del sistema AbGROLoop, desarrollado por IVD-AntibodyLab. Se trata de un modelo de ranking de proteínas orientado al diseño de anticuerpos: recibe un conjunto de candidatos y devuelve un orden relativo de los mismos dentro de un grupo específico para un antígeno dado, donde el rango 1 corresponde al candidato con mayor predicción de fuerza de unión dentro de ese grupo.

El modelo no es un generador ni un estimador de afinidad absoluta; su función es exclusivamente ordenar candidatos dentro de un mismo grupo antigénico. El repositorio contiene un único checkpoint de solo inferencia (`AbGROLoop_ACRRank_ranker.pt`) y exige dependencias externas fijadas por versión: el checkpoint oficial ESMC 600M de diciembre de 2024 y capturas fijas (snapshots) de los modelos PALM antibody RoFormer Heavy y Light, verificadas en tiempo de ejecución mediante un fichero de bloqueo (lock) del repositorio GitHub de AbGROLoop.

Es relevante porque expone de forma aislada una etapa concreta de un pipeline de diseño de anticuerpos basado en modelos de lenguaje de proteínas, con verificación estricta de dependencias y sin pesos base de terceros incluidos en el checkpoint. La información pública disponible es muy limitada: el repositorio tiene 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ranking de proteínas; depende de ESMC 600M y PALM antibody RoFormer Heavy/Light como encoders) |
| Parametros totales | no disponible (el repositorio solo contiene el checkpoint `AbGROLoop_ACRRank_ranker.pt`; el tamaño del ranker no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteínas, no de texto) |
| Licencia | abgroloop-use-only-1.0 (AbGROLoop Use-Only License 1.0) |
| Formato de pesos | PyTorch (`.pt`), checkpoint de solo inferencia |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del ranker. Se sabe que ACRRank es la etapa de ranking de candidatos condicionada por antígeno dentro del flujo AbGROLoop y que requiere, para operar, el checkpoint oficial ESMC 600M de diciembre de 2024 y los snapshots fijados de PALM antibody RoFormer Heavy y Light. El runtime verifica todos los ficheros requeridos antes de cargarlos, lo que implica una dependencia estricta de versiones concretas de esos modelos base.

No se publican datos sobre el conjunto de entrenamiento, número de tokens o ejemplos, composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. El checkpoint no contiene ejemplos de entrenamiento, estado del optimizador, rutas locales ni pesos base de terceros. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Ranking de candidatos de anticuerpos condicionado por antígeno dentro de un mismo grupo antigénico.
- Asignación de rangos relativos: el rango 1 indica el candidato con mayor predicción de fuerza de unión dentro del grupo.
- Verificación en tiempo de ejecución de los ficheros de dependencia requeridos (ESMC 600M y PALM antibody RoFormer Heavy/Light).
- Inferencia únicamente; el repositorio no incluye capacidad de entrenamiento ni ajuste.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Priorización de candidatos en pipelines de diseño de anticuerpos: tras generar un conjunto de candidatos para un antígeno concreto, ACRRank se utiliza para ordenarlos y seleccionar los de rango superior antes de validación experimental.
- Reducción del espacio de búsqueda en cribados in silico: al ordenar candidatos dentro de un grupo antigénico, permite concentrar los ensayos de laboratorio en un subconjunto pequeño de candidatos mejor puntuados.
- Integración en el flujo completo AbGROLoop: ACRRank actúa como etapa de ranking dentro del pipeline, recibiendo candidatos ya generados por las etapas anteriores y devolviendo el orden relativo.
- Evaluación comparativa de variantes de anticuerpos frente a un mismo antígeno: el modelo puede ordenar bibliotecas de variantes de Heavy y Light para un antígeno fijo y facilitar la selección de las más prometedoras.
- Análisis retrospectivo de bibliotecas de candidatos: permite reordenar conjuntos de candidatos existentes para un antígeno y contrastar el orden predicho con resultados experimentales previos.
- Control de calidad en workflows reproducibles: al exigir la verificación de ficheros y el lock de versiones del repositorio AbGROLoop, el modelo puede emplearse en entornos donde se requiere trazabilidad estricta de dependencias en cada ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifica VRAM estimada para inferencia en la información disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información disponible.
- No se indica si el modelo cabe en GPU de consumo; el dato no está disponible.
- Opciones de despliegue: el repositorio solo documenta carga del checkpoint `.pt` con verificación de dependencias; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput estimados: no disponibles.
- Dependencias de ejecución: checkpoint oficial ESMC 600M (diciembre de 2024) y snapshots fijados de PALM antibody RoFormer Heavy y Light, verificados antes de la carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACRRank (IVD-AntibodyLab) | Ranker de candidatos de anticuerpos condicionado por antígeno | no disponible | no disponible | abgroloop-use-only-1.0 | Hugging Face (repo de 0,0 GB, solo checkpoint de inferencia) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los rangos son relativos dentro de un mismo grupo antigénico: el rango 1 solo significa "predicho como el más fuerte dentro de ese grupo".
- Las puntuaciones internas no son afinidades calibradas y no deben compararse entre grupos de antígenos distintos.
- Las predicciones constituyen evidencia computacional únicamente y requieren validación independiente.
- El modelo está pensado para usarse dentro del flujo completo AbGROLoop y conservando la revisión del lock de versiones con los resultados reportados.
- La licencia Use-Only 1.0 permite el uso sin modificar, pero prohíbe la modificación y la redistribución.
- Dependencia estricta de versiones concretas de ESMC 600M (diciembre de 2024) y de los snapshots de PALM antibody RoFormer Heavy y Light; cualquier cambio de versión puede impedir la carga.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de contexto ni idioma, ni datos de producción; estos aspectos no están disponibles.
- El repositorio no incluye ejemplos de entrenamiento, estado del optimizador ni pesos base de terceros, lo que limita la inspección del modelo más allá de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/IVD-AntibodyLab/acrrank
- Repositorio GitHub de AbGROLoop: https://github.com/IVD-AntibodyLab/AbGROLoop
- Licencia (AbGROLoop Use-Only License 1.0): https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
