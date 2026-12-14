# kdcyberdude/dejaweb-inkling-2-mini-grpo-ep2

## Resumen

DéjàWeb Inkling 2 Mini GRPO epoch 2 es un adaptador LoRA de atención publicado por el usuario kdcyberdude sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un conjunto de pesos PEFT de 15.433.728 parámetros FP32 distribuidos en 120 módulos de atención, entrenado con la herramienta Halo para la competición White Circle Halo en la pista ft-inkling. Su propósito es convertir al modelo base en un agente de navegador para tareas web en inglés sobre sitios simulados, con capacidad de usar Playwright e inspeccionar su propio tráfico de sesión mediante la herramienta Browser Recall.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) offline con LoRA de rango 32 y alpha 64, sin dropout, tasa de aprendizaje constante de 0,00002 y coeficiente KL de 0,02. La release corresponde al paso 56 de 84, tras dos pasadas sobre 1.010 segmentos. El adaptador se evaluó con herramientas de texto y razonamiento desactivado, y requiere fusionarse con los pesos base para reproducir el modelo evaluado.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con resultados exploratorios, sin benchmarks públicos de propósito general y con un intervalo de confianza amplio que cruza el cero. Resulta útil como referencia técnica de entrenamiento de agentes de navegador con GRPO y LoRA, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Inkling-2-Mini; 120 módulos de atención |
| Parametros totales | 15.433.728 parámetros del adaptador (FP32); parámetros del modelo base no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en FP32; cuantización del base no especificada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT (LoRA); el modelo base en formato no especificado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 32 y alpha 64, sin dropout, aplicado sobre 120 módulos de atención del modelo base Inkling-2-Mini. El entrenamiento utilizó el cargador de expertos congelado de Halo y una pérdida de política offline dentro de un entrenador personalizado con paralelismo de datos. Se emplearon tres RTX 5090 y cuatro RTX 4090, procesando dos grupos de flujos de trabajo por actualización. La configuración incluye coeficiente KL de 0,02, tasa de aprendizaje constante de 0,00002 y semilla 2042. La release publicada es el paso 56 de 84, tras dos pasadas sobre 1.010 segmentos.

El dataset de entrenamiento incluye 11 victorias con una intervención de formato final. La función de recompensa favorece episodios exitosos con completaciones más cortas, menos llamadas a herramientas y menos turnos; ningún término de recompensa exigió el uso de Browser Recall. El adaptador se evaluó con las herramientas de texto y el razonamiento desactivados, y debe fusionarse con los pesos base (revisión ed40e7d) mediante el script fold.py del repositorio de la competición para reproducir el modelo evaluado.

## Capacidades

- Navegación web automatizada en inglés sobre sitios simulados, con uso de Playwright como herramienta de control del navegador.
- Inspección del propio tráfico de sesión mediante la herramienta Browser Recall.
- Ejecución de flujos de trabajo multi-paso orientados a objetivos dentro de un entorno de navegador.
- Toma de decisiones secuenciales con recompensas que penalizan llamadas y turnos excesivos.
- Soporte de tool calling a través de las herramientas de texto del entorno de evaluación.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito; de hecho, la evaluación se realizó con el razonamiento desactivado.

## Casos de uso

- Automatización de pruebas de regresión web: el adaptador puede ejecutar flujos de navegación sobre sitios de prueba aislados y verificar el estado de la aplicación mediante Playwright, aprovechando su entrenamiento específico en tareas de navegador.
- Rellenado de formularios en entornos de staging: el agente puede completar formularios multi-paso en sitios simulados, con la advertencia de exigir confirmación en acciones sensibles.
- Extracción de datos de sitios simulados: combinando la navegación con Browser Recall, el agente puede inspeccionar el tráfico de sesión para localizar respuestas de API y extraer datos estructurados.
- Investigación sobre agentes de navegador: sirve como referencia reproducible para estudiar el efecto de GRPO offline con LoRA sobre un modelo base concreto, dado que el autor publica configuración, semilla y script de fusión.
- Validación de pipelines de herramientas: el adaptador permite probar la integración de Playwright y Browser Recall en un bucle de agente antes de desplegar otros modelos.
- Evaluación comparativa interna: puede usarse como línea base en RecallBench v3.1 transfer para medir mejoras de futuros adaptadores sobre el mismo modelo base.
- Demostraciones controladas de agentes web: en entornos aislados y con supervisión, para mostrar la mecánica de un agente que navega, actúa y verifica resultados.

## Benchmarks y rendimiento

| Evaluación | Modelo base | Adaptador epoch 2 | Diferencia |
|---|---|---|---|
| Cuatro ejecuciones pareadas con vLLM a temperatura 1 | 58/124 | 71/124 | +10,5 puntos porcentuales de media (IC 95% pareado entre semillas: −4,8 a +25,8) |
| RecallBench v3.1 transfer, una ejecución pareada a temperatura 0 | 9/31 | 14/31 | +5 casos; 9 mejoran y 4 empeoran, incluida deduplicación de candidatos |

El autor señala que el adaptador quedó por detrás en una de las ejecuciones, que el plan de repeticiones se cambió tras ver resultados previos, que 21 pares usaron configuraciones de hardware distintas y que los hallazgos son exploratorios. La comparación de RecallBench cubre 12 flujos de trabajo retenidos y enfatiza deliberadamente fallos históricos del base; no establece una mejora poblacional ni la preservación de capacidades generales.

## Requisitos de hardware

- El adaptador en sí ocupa unos 61,7 MB en FP32 (15,4 M de parámetros), pero requiere cargar el modelo base completo Inkling-2-Mini, cuyo tamaño no está disponible en la información proporcionada.
- El entrenamiento se realizó con tres RTX 5090 y cuatro RTX 4090, lo que indica que el flujo completo cabe en GPUs de consumo de gama alta, aunque el adaptador se entrenó con paralelismo de datos y no se detalla la VRAM por dispositivo.
- VRAM de inferencia estimada: no disponible, al desconocerse el tamaño del modelo base.
- GPUs recomendadas: no disponible; el autor no publica requisitos de inferencia.
- Opciones de despliegue: vLLM se usó en la evaluación (cuatro ejecuciones pareadas a temperatura 1 y una a temperatura 0); el adaptador debe fusionarse previamente con los pesos base mediante fold.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DéjàWeb Inkling 2 Mini GRPO epoch 2 | LoRA sobre Inkling-2-Mini | 15,4 M (adaptador) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | Modelo completo | no disponible | no disponible | no disponible | Hugging Face |
| Otros adaptadores de la pista ft-inkling | LoRA | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores comparables de la misma competición ni de modelos de agente de navegador con especificaciones públicas en la información proporcionada.

## Limitaciones y advertencias

- Resultados exploratorios: el intervalo de confianza del 95% pareado (−4,8 a +25,8 puntos) cruza el cero, por lo que no se puede afirmar una mejora robusta.
- El adaptador quedó por detrás del base en una de las cuatro ejecuciones pareadas a temperatura 1.
- El plan de repeticiones se modificó tras observar resultados previos, lo que introduce riesgo de sesgo de selección.
- 21 de los pares evaluados usaron configuraciones de hardware distintas, lo que añade variabilidad no controlada.
- La evaluación de RecallBench se diseñó enfatizando fallos históricos del base, por lo que no representa el rendimiento general.
- No se establece preservación de capacidades generales del modelo base tras el entrenamiento con GRPO.
- Solo soporta inglés y tareas de navegador sobre sitios simulados; no se documentan capacidades fuera de ese dominio.
- Riesgo de acciones erróneas: el autor advierte que una acción incorrecta puede modificar registros no relacionados; deben usarse sitios de prueba aislados.
- Se requiere confirmación explícita para acciones sensibles, incluso cuando el modelo reporta éxito.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas en la información disponible.
- Riesgo de alucinación y sesgos: no documentados por el autor; no disponible.
- El adaptador no incluye las herramientas de navegador; Playwright y Browser Recall son componentes separados que deben integrarse aparte.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kdcyberdude/dejaweb-inkling-2-mini-grpo-ep2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión de pesos base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
- Repositorio de la competición (script fold.py): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible
