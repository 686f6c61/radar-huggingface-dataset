# GeMri98/hvac-twin-grpo-v8

## Resumen

hvac-twin-grpo-v8 es un adaptador (adapter) de ajuste fino publicado por el usuario GeMri98 en Hugging Face, orientado al control de climatización (HVAC) mediante un gemelo digital y un planificador basado en un modelo de lenguaje. El repositorio contiene únicamente pesos en formato safetensors con un tamaño aproximado de 0,2 GB, lo que sugiere un adaptador LoRA o similar sobre un modelo base no declarado en la información disponible. El modelo propone horarios de consigna (setpoints) que después se validan contra un gemelo digital en bucle cerrado.

La relevancia del proyecto radica en su enfoque metodológico: no se limita a generar consignas con el modelo, sino que evalúa la propuesta frente a un gemelo digital perturbado (±25 % en parámetros) y con errores de previsión, comparándola con un termostato fijo, una regla de setback, una búsqueda aleatoria sin LLM y un oráculo planificador. Los resultados reportados en la model card (gap capturado del 80 % para el LLM greedy y del 94 % con best-of-6) sitúan al modelo por encima de la búsqueda aleatoria verificada, lo que respalda el valor añadido del ajuste fino.

No obstante, se trata de un artefacto de investigación con información muy limitada: no se declara modelo base, licencia, idiomas, arquitectura ni pipeline. La evaluación es exclusivamente en simulación y el propio autor reconoce que no se ha ejecutado BOPTEST ni se ha validado en un edificio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador sobre modelo base no declarado; el nombre sugiere GRPO) |
| Parametros totales | no disponible (tamaño de repo 0,2 GB, compatible con adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base ni el proceso de entrenamiento completo. El identificador del repositorio incluye el sufijo "grpo", lo que apunta a un ajuste fino con Group Relative Policy Optimization, una variante de optimización por refuerzo. La model card describe que la versión v8 es un adaptador de SFT (supervised fine-tuning) que propone horarios de consigna, mientras que la versión v9 añade una capa de verificación y guardas en bucle cerrado sobre un gemelo digital.

El entrenamiento y la evaluación se realizan en un entorno simulado: 60 días de bucle cerrado con decisiones horarias entre las 05:00 y las 21:00, sobre una planta que difiere del gemelo del planificador en ±25 % de parámetros y con errores de previsión. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales. Tampoco se indica qué modelo base se utilizó ni el rango o configuración del adaptador.

## Capacidades

- Generación de horarios de consigna (setpoints) de climatización en formato estructurado, presumiblemente como decisiones horarias.
- Razonamiento sobre planificación multi-paso: el modelo propone secuencias de decisiones a lo largo de un día de operación.
- Integración en un bucle cerrado con verificación externa: las propuestas se validan contra un gemelo digital y se aplican mecanismos de fallback.
- Generación de múltiples candidatos (best-of-6) para seleccionar la mejor propuesta según una función de recompensa.
- Composición en ensemble robusto para mejorar la estabilidad de las decisiones.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible de forma explícita, aunque el diseño implica interacción con un simulador externo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Control de climatización en edificios terciarios: el modelo propone horarios de consigna horarios que un gemelo digital valida antes de aplicarlos, reduciendo el consumo frente a un termostato fijo (13,06 de coste/día) hasta valores cercanos a 8,5 con best-of-6.
- Gestión de demanda con tarifas variables: al generar y verificar múltiples candidatos, el modelo puede adaptar las consignas a precios horarios de electricidad, un escenario habitual en instalaciones con tarifa por horas.
- Operación durante olas de calor: la model card reporta resultados específicos para días de ola de calor (n=14), con un gap capturado del 88 % en best-of-6 y del 92 % en ensemble robusto, lo que lo hace adecuado para estrategias de precarga térmica en episodios extremos.
- Investigación en control con LLM: sirve como referencia reproducible para comparar propuestas de LLM verificadas frente a búsqueda aleatoria sin LLM, con trazas completas en `v9/v9_trace.jsonl`.
- Prototipado de planificadores sobre gemelos digitales: el adaptador puede integrarse en pipelines de simulación (por ejemplo, con EnergyPlus o similares) para generar y evaluar políticas de control antes de desplegarlas.
- Evaluación de robustez ante incertidumbre: el diseño con planta perturbada ±25 % y errores de previsión permite usar el modelo para estudiar la sensibilidad de políticas de control a incertidumbres de modelo y predicción.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden a una evaluación en simulación de 60 días en bucle cerrado (05:00-21:00, decisiones horarias), sobre una planta perturbada ±25 % respecto al gemelo del planificador, con errores de previsión. El gap capturado se mide como porcentaje de la mejora entre el termostato y el oráculo planificador, con intervalo de confianza bootstrap del 95 % sobre días.

| Controlador | Gap capturado | Coste/día | Violación |
|---|---|---|---|
| Termostato 24C | 0 % | 13,06 | 18,93 |
| Regla de setback | 16 % [10, 23] | 9,72 | 20,44 |
| LLM greedy | 80 % [70, 89] | 10,06 | 4,16 |
| + verificación y fallback | 83 % [75, 91] | 9,18 | 4,76 |
| + best-of-6 | 94 % [89, 98] | 8,52 | 3,22 |
| + ensemble robusto | 96 % [91, 99] | 8,46 | 2,79 |
| Búsqueda aleatoria + verificación (sin LLM) | 72 % [66, 79] | 8,69 | 8,26 |
| Oráculo planificador (techo) | 100 % | 7,63 | 3,12 |

El best-of-6 supera a la búsqueda sin LLM en +3,19 [2,39, 4,08] de recompensa por día, mientras que el ensemble robusto sobre best-of-6 no resulta significativo (+0,32 [-0,76, +1,28]). En días de ola de calor (n=14), best-of-6 alcanza el 88 % y el ensemble robusto el 92 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (0,2 GB) sugiere un adaptador que se carga junto con un modelo base no declarado, por lo que el requisito real depende de dicho modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dependerá del modelo base sobre el que se aplique el adaptador.
- Opciones de despliegue: no disponible de forma explícita; al tratarse de safetensors, sería compatible con frameworks que carguen adaptadores (por ejemplo, PEFT o vLLM si el modelo base lo permite), pero no se confirma en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (control HVAC con LLM o adaptadores de planificación sobre gemelos digitales). La comparación interna de la model card se realiza contra controladores no-LLM (termostato, setback, búsqueda aleatoria) y un oráculo planificador, no contra otros modelos de lenguaje.

## Limitaciones y advertencias

- Evaluación exclusivamente en simulación: un gemelo perturbado no equivale a un edificio real; no se ha ejecutado BOPTEST ni validación física.
- La temperatura de losa se asume medida, lo que puede no cumplirse en instalaciones reales.
- El oráculo planificador se calcula sobre la previsión con ruido, no con información perfecta, por lo que el "techo" del 100 % no es un óptimo absoluto.
- El ensemble robusto sobre best-of-6 no muestra mejora estadísticamente significativa, por lo que su uso en producción no está justificado por los datos.
- Licencia no declarada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Idiomas y contexto no declarados: no hay garantía de comportamiento multilingüe ni de ventana de contexto adecuada para otras tareas.
- Riesgo de alucinación en las propuestas de consigna: el diseño mitiga este riesgo mediante verificación y fallback, pero el LLM greedy sin verificación presenta un coste/día superior (10,06) y más violaciones (4,16) que las variantes verificadas.
- Artefacto de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- Sin información sobre sesgos, datos de entrenamiento ni procedencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/GeMri98/hvac-twin-grpo-v8
- Traza completa de evaluación (referenciada en la model card): `v9/v9_trace.jsonl` (ruta interna del repositorio, no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
