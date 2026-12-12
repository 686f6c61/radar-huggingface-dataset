# ananypratap007/DARPAN2026

## Resumen

DARPAN (Drift-Aware Residual Policy Adapter Network) es un método de adaptación online para controladores físicos preentrenados, presentado por Anany Pratap Gupta, Ye Zhou y Qi Li (University of Oklahoma) en NeurIPS 2026. No es un modelo de lenguaje, sino un sistema de control que combina un Decision Transformer congelado con adaptadores residuales ligeros y un filtro de controlabilidad entrenado en simulación. El repositorio de Hugging Face asociado tiene un tamaño de 0,0 GB y no contiene pesos publicados.

El problema que aborda es la degradación de políticas de control preentrenadas cuando las condiciones de despliegue difieren de los datos de entrenamiento: desgaste de actuadores, deriva de sensores, cambios de ocupación o variación meteorológica en sistemas HVAC, procesos térmicos y activos de red eléctrica. La innovación clave es distinguir, dentro del error de predicción, qué parte es sensible a la acción del controlador (y por tanto corregible) y qué parte es ruido exógeno no corregible, evitando que los adaptadores persigan perturbaciones externas.

En el entorno de control de edificios (BuildingEnv) de SustainGym, DARPAN reduce la pérdida de rendimiento inducida por deriva en un 31,7 ± 1,1 % y utiliza un 63 % menos de parámetros online que Online-head DT. La información disponible no incluye detalles sobre arquitectura del transformer base, número de parámetros ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decision Transformer congelado + adaptadores residuales MLP + predictor de corto horizonte + filtro de controlabilidad |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de historial de estados, acciones y resultados; valor concreto no especificado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo código fuente en Python) |

## Arquitectura y entrenamiento

DARPAN se compone de tres módulos entrenados offline y posteriormente congelados: una política base Decision Transformer, un predictor de corto horizonte y un filtro de controlabilidad. El filtro se entrena a partir de contrafactuales del simulador: las dimensiones del residual que cambian cuando cambia la acción se etiquetan como relacionadas con la acción, mientras que las que varían principalmente con condiciones externas (meteorología, ocupación) se tratan como exógenas. En despliegue, el Decision Transformer propone una acción base, el adaptador seleccionado añade una corrección pequeña y el resultado se proyecta al rango válido de acciones.

La adaptación online se realiza únicamente mediante adaptadores residuales ligeros: solo se entrena el adaptador seleccionado, con una pérdida de predicción restringida a las dimensiones relacionadas con la acción más una penalización que mantiene pequeña la corrección Δa_t. Tras cada paso, el residual filtrado actualiza una firma de deriva (media sobre las últimas H muestras filtradas); se crea un adaptador nuevo solo cuando la firma permanece disímil respecto a todas las almacenadas durante varios pasos consecutivos. El repositorio incluye scripts para generar datos offline, preentrenar el Decision Transformer, entrenar el predictor y calibrar el filtro. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Control de sistemas físicos con dinámicas retardadas: razona sobre historiales de estados, acciones y resultados.
- Adaptación online a deriva de sensores, fallos de actuadores, retardos y perturbaciones externas.
- Filtrado de controlabilidad para separar error corregible de error exógeno.
- Selección y creación dinámica de adaptadores mediante firmas de deriva.
- Aprendizaje con pocos parámetros online (63 % menos que Online-head DT).
- Aprendizaje offline a partir de trayectorias de políticas de comportamiento.
- No soporta tool calling, function calling, agentes de propósito general ni capacidades multilingües: es un sistema de control, no un modelo de lenguaje.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Control HVAC en edificios: el modelo ajusta consignas de calefacción y refrigeración adaptándose a cambios estacionales y de ocupación sin reentrenar la política base, gracias al filtro que descarta el error atribuible al clima.
- Gestión de activos de red eléctrica: adaptación a variaciones de carga y perturbaciones externas manteniendo congelada la política preentrenada, lo que reduce el coste de interacción online.
- Procesos térmicos industriales: corrección de la política ante desgaste de actuadores mediante adaptadores residuales que solo aprenden la parte accionable del error.
- Detección y recuperación ante fallos de sensores: la firma de deriva permite identificar patrones persistentes y activar un adaptador específico para la condición degradada.
- Despliegue en entornos con datos online escasos: al entrenar solo adaptadores ligeros y no la política completa, encaja en sistemas con presupuesto limitado de interacción real.
- Investigación en aprendizaje por refuerzo offline: el repositorio ofrece un pipeline completo (generación de datos, preentrenamiento, calibración de filtro, rollouts cerrados y métricas) reutilizable para experimentos con Decision Transformers en SustainGym.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre SustainGym (BuildingEnv):

| Métrica | Resultado |
|---|---|
| Reducción de pérdida de rendimiento por deriva | 31,7 ± 1,1 % |
| Parámetros online frente a Online-head DT | 63 % menos |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no tratarse de un modelo de lenguaje. Tampoco se detallan resultados por escenario (fallos de actuador, deriva de sensor, retardos, perturbaciones) más allá del agregado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del Decision Transformer y del predictor no se especifica.
- GPU recomendadas: no disponibles; al ser un controlador de tamaño presumiblemente reducido, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el repositorio proporciona un bucle de despliegue en Python (`darpan/controller.py`) y scripts de pipeline; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque de adaptación | Parámetros online | Licencia | Disponibilidad |
|---|---|---|---|---|
| DARPAN | Adaptadores residuales + filtro de controlabilidad | 63 % menos que Online-head DT | MIT | Código en Hugging Face, sin pesos |
| Online-head DT | Reentrenamiento de cabeza online sobre Decision Transformer | Referencia base | no disponible | no disponible |
| Decision Transformer (base) | Sin adaptación online | 0 (congelado) | no disponible | Ampliamente disponible en la literatura |

No se dispone de datos de rendimiento de otros métodos comparables en la información proporcionada, salvo la referencia relativa a Online-head DT.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y no contiene pesos entrenados; solo código y documentación, por lo que no es directamente desplegable sin ejecutar el pipeline de entrenamiento.
- El filtro de controlabilidad se entrena en simulación; su transferencia a sistemas físicos reales con dinámicas no modeladas no está validada en la información disponible.
- Los resultados se limitan a SustainGym (BuildingEnv); no hay evidencia de generalización a otros dominios de control.
- Requiere un predictor de corto horizonte y un simulador para generar contrafactuales, lo que añade dependencias de infraestructura.
- La creación de nuevos adaptadores ante deriva persistente puede acumular adaptadores si las firmas no se agrupan bien; el umbral de similitud y la ventana H son hiperparámetros críticos no detallados.
- Licencia MIT permite uso comercial, pero la ausencia de pesos y de validación fuera de simulación limita su uso en producción.
- Riesgo de alucinación no aplica; el riesgo equivalente es la adaptación a señal espuria si el filtro clasifica mal una dimensión como accionable.
- No hay información sobre sesgos, idiomas ni limitaciones de contexto al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ananypratap007/DARPAN2026
- Imagen del diagrama principal: https://huggingface.co/ananypratap007/DARPAN2026/resolve/main/Main_diagram.png
- Imagen del diagrama de método: https://huggingface.co/ananypratap007/DARPAN2026/resolve/main/method_diagram.png
- SustainGym (entorno de benchmark): no disponible en la información proporcionada
- Paper en NeurIPS 2026: no disponible enlace directo en la información proporcionada
