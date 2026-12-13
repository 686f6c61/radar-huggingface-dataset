# jgk948/inkling-2-mini-loop-cartography-p2-v6

## Resumen

`jgk948/inkling-2-mini-loop-cartography-p2-v6` es un checkpoint de interpretabilidad publicado por el usuario jgk948 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo de lenguaje completo, sino de un adaptador que proporciona la "lectura de texto" (text readout) para la segunda fase del NDIF Looped Lens Challenge, un reto de investigación centrado en el análisis de lentes sobre modelos con capas recurrentes (looped).

El artefacto implementa un mapa residual que opera sobre estados ocultos centrados y normalizados por RMS en las visitas 27, 29, 44 y 45 del modelo base. Combina dos ajustes de rango 32 en un único producto de rango 64, con factores en int8 que deben multiplicarse por sus escalas correspondientes en media precisión antes de su uso. El mapa se entrenó sobre tareas sintéticas intermedias y sobre las propias predicciones de Inkling.

Su relevancia es acotada pero específica: sirve como herramienta de análisis para investigadores que estudian la dinámica interna de modelos con arquitecturas de bucle, no como modelo generativo desplegable. El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes en el momento de la consulta, y se distribuye bajo licencia MIT, mientras que el modelo base se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de interpretabilidad (mapa residual de rango 64) sobre modelo base looped |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | Factores en int8 con escalas en media precision |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); modelo base distribuido por separado |
| Formato de pesos | no disponible (factores int8 y escalas half-precision) |

## Arquitectura y entrenamiento

El checkpoint no es un transformer generativo, sino un mapa residual que actúa como lente de lectura sobre los estados ocultos del modelo base `thinkingmachines/Inkling-2-Mini`. La lente toma estados ocultos centrados y normalizados por RMS en cuatro visitas concretas (27, 29, 44 y 45), lo que sugiere que el modelo base procesa información en múltiples pasadas sobre las mismas capas (arquitectura looped). El mapa promedia dos ajustes de rango 32 y los combina en un producto de rango 64, y utiliza el normalizador y la cabeza de modelado de lenguaje del modelo base.

El entrenamiento se realizó sobre tareas sintéticas intermedias y sobre las predicciones del propio Inkling, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card advierte explícitamente que la precisión varía según la tarea y el formato del prompt.

## Capacidades

- Lectura de estados ocultos del modelo base en las visitas 27, 29, 44 y 45 mediante un mapa residual de rango 64.
- Soporte para análisis de interpretabilidad mecanicista sobre arquitecturas con capas recurrentes.
- Integración con el normalizador y la cabeza de modelado de lenguaje del modelo base.
- No soporta generación de texto autónoma, tool calling, agentes ni capacidades multilingües por sí mismo.
- No dispone de modo de razonamiento, visión ni audio propios.
- Uso previsto como componente de análisis dentro del NDIF Looped Lens Challenge.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el mapa permite proyectar estados ocultos intermedios a un espacio de lectura textual para analizar qué información codifica el modelo base en cada visita del bucle.
- Análisis de dinámica de capas recurrentes: al cubrir las visitas 27, 29, 44 y 45, facilita estudiar cómo evoluciona la representación a lo largo de las pasadas del modelo.
- Reproducción de experimentos del NDIF Looped Lens Challenge: sirve como checkpoint de referencia para la segunda fase del reto y para comparar resultados con otras lentes.
- Diagnóstico de sesgos representacionales: la lectura de estados ocultos permite inspeccionar qué conceptos activa el modelo en capas profundas ante distintos prompts.
- Validación de técnicas de ajuste de rango: la combinación de dos ajustes de rango 32 en un producto de rango 64 puede evaluarse como método de compresión de lentes.
- Docencia y formación: útil en cursos de interpretabilidad para ilustrar cómo se construye y evalúa una lente sobre un modelo looped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la precisión del mapa varía según la tarea y el formato del prompt, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el checkpoint es un adaptador de análisis, no un modelo servible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros adaptadores de interpretabilidad comparables sobre el mismo modelo base ni sobre arquitecturas looped equivalentes.

## Limitaciones y advertencias

- La precisión del mapa varía según la tarea y el formato del prompt, según advierte la model card.
- No es un modelo generativo: no puede usarse para texto, código, razonamiento ni tareas de agente de forma autónoma.
- Requiere el modelo base `thinkingmachines/Inkling-2-Mini`, distribuido por separado, para funcionar.
- Los factores int8 deben multiplicarse por sus escalas en media precisión antes de su uso; omitir este paso produce resultados incorrectos.
- El repositorio no contiene pesos visibles (tamaño de 0.0 GB), lo que puede indicar que los artefactos no están subidos o que el checkpoint está incompleto.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al depender de las predicciones del modelo base hereda sus limitaciones.
- La licencia MIT cubre solo el adaptador; el uso comercial del modelo base está sujeto a sus propios términos.
- Sin descargas ni likes registrados, no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jgk948/inkling-2-mini-loop-cartography-p2-v6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
