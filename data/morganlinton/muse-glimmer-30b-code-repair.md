# morganlinton/muse-glimmer-30b-code-repair

## Resumen

Muse Glimmer 30B Code Repair es un conjunto de tres adaptadores LoRA entrenados sobre el modelo base Meta Muse Glimmer 30B, un transformer de 30.000 millones de parámetros. El autor, morganlinton, los desarrolló con la librería Halo para la White Circle Halo Competition con un objetivo muy concreto: evaluar si un agente de código puede predecir el comportamiento de una función Python antes de modificarla y, de ese modo, detectar sus propios errores antes de declarar una tarea como terminada.

El experimento es fundamentalmente de investigación, no un modelo listo para producción. El autor documenta que el adaptador "escritor" (writer) falló su propio test de seguridad: en tres semillas generó 384 afirmaciones de finalización incorrectas más que un LoRA convencional, y el escritor seleccionado (semilla 503) reportó éxito de forma errónea en 443 de 1.432 intentos. La propuesta técnica es usar los adaptadores como revisores independientes que predicen el comportamiento esperado de una función sin ver el parche propuesto ni la nota del test.

Los tres adaptadores comparten la misma tarea y se cargan de uno en uno sobre la revisión fijada del modelo base (`1297fd7`). El valor del artefacto reside en la metodología de revisión y en los registros de decisiones publicados, más que en el rendimiento bruto del modelo. La licencia es Apache 2.0 y el repositorio ocupa 2,3 GB, coherente con pesos LoRA en safetensors y no con un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Meta Muse Glimmer 30B |
| Parametros totales | 30.000 millones en el modelo base; adaptadores LoRA de rango 64 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` con verificación SHA-256) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros. Sobre él se aplican tres adaptadores LoRA independientes con rango 64 y alpha 128, entrenados con la librería Halo. Cada adaptador corresponde a una semilla distinta: la semilla 503 es el escritor seleccionado (directorio raíz del repositorio), y las semillas 547 y 593 actúan como revisores en los subdirectorios `reviewers/plan1-547` y `reviewers/plan1-593`. Los tres aprendieron la misma tarea.

El entrenamiento del adaptador seleccionado utilizó una GPU H200, 4.212 ejemplos de acciones, 1.594.163 tokens formateados, una época, 234 actualizaciones y datos sintéticos de peticiones generadas con Nebius Token Factory junto con un profesor programado (scripted teacher) para las acciones objetivo. No se documenta el uso de RLHF ni DPO. La innovación técnica no está en la arquitectura sino en el protocolo: un adaptador predice el comportamiento esperado de una función antes de la edición, y esa predicción se compara con la de un revisor independiente que nunca ve el parche ni la calificación del test. La lógica de revisión y reintento se ejecuta por separado del modelo.

## Capacidades

- Generación de texto orientada a la predicción de comportamiento de funciones Python antes de su modificación.
- Predicción de finalización de tareas (decidir si un parche resuelve el problema) con verificación posterior mediante revisores.
- Revisión cruzada: un adaptador puede actuar como revisor de otro comparando predicciones independientes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial; el modelo base original agotaba sus siete acciones en todos los casos del benchmark, y el flujo de revisión y reintento se gestiona externamente.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modo de pensamiento, visión ni audio; el foco es exclusivamente código Python y verificación de parches.

## Casos de uso

- Verificación de parches en pipelines de CI: cargar un adaptador como revisor que predice el comportamiento de la función modificada y contrastarlo con la salida de los tests, liberando o bloqueando el merge según la coincidencia.
- Detección de falsos positivos en agentes de código: usar el revisor para identificar cuándo un agente declara "terminado" sin haber resuelto el problema; en el replay retrospectivo, exigir un voto entrenado redujo las finalizaciones erróneas de 124 a 2.
- Investigación sobre auto-verificación de agentes: replicar el protocolo de predicción-antes-de-edición para estudiar si mejora la fiabilidad de agentes que operan sobre repositorios Python.
- Auditoría de cambios en entornos restringidos: el revisor solo recibe el prompt inicial y no ve el parche ni la nota del test, lo que permite usarlo como señal independiente en revisiones donde no se quiere filtrar la solución.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye tres semillas y registros de decisiones que permiten reproducir experimentos de selección de escritor y revisor.
- Formación y docencia: el material (writeup interactivo, código de entrenamiento y registros de decisiones) sirve para enseñar protocolos de verificación de agentes con métricas concretas de acierto y error.
- Despliegue experimental en investigación académica: con una sola H200 para el entrenamiento y la inferencia de referencia, es viable reproducir el experimento en un entorno de laboratorio.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pares resueltos por Glimmer original (179 pares) | 0 / 179 (agotaba las siete acciones en todos los casos) |
| Pares resueltos por LoRA convencional (semilla 503) | 148 / 179 |
| Pares resueltos por el escritor seleccionado (semilla 503) | 40 / 179 |
| Finalizaciones erróneas del escritor 503 | 443 de 1.432 intentos |
| Finalizaciones erróneas tras revisión guiada y reintento | 39 (desde 443) |
| Revisor base simple (propuestas fijas) | 383 finalizaciones correctas y 7 erróneas |
| Acuerdo de cualquiera de los dos revisores entrenados | 1.004 correctas y 1 errónea (dos llamadas) |
| Replay retrospectivo rotando los tres escritores | 3.324 correctas, 2 erróneas y 970 sin resolver de 4.296 intentos |
| Replay retrospectivo exigiendo un voto entrenado | Finalizaciones erróneas de 124 a 2; 118 reparaciones correctas retenidas |
| Conjuntos nuevos | 32 de 299 aprobaciones erróneas; 2 de 195 erróneas |
| Chequeo científico separado | De 32 a 30 correctas de 32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base de 30.000 millones de parámetros requiere aproximadamente 60 GB en FP16, más el adaptador LoRA. En cuantización de 4 bits cabría en GPUs de 24 GB, aunque no se documenta soporte de cuantización para estos adaptadores.
- GPU recomendadas: el entrenamiento del adaptador seleccionado usó una NVIDIA H200. Para inferencia se recomienda A100 80 GB o H100/H200 por el tamaño del modelo base.
- GPU de consumo: no se documenta; un modelo de 30B en FP16 no cabe en RTX 4090 (24 GB) sin cuantización, y los adaptadores no indican compatibilidad con GGUF.
- Opciones de despliegue: carga mediante PEFT y `huggingface_hub` (Python 3.12), con `snapshot_download` y verificación SHA-256 de los pesos. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: la evaluación emparejada más larga tardó 2.500 segundos con semilla de inferencia 41. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B Code Repair (este) | 30B base + LoRA r64 | no disponible | 40/179 como escritor; 1.004 correctas y 1 errónea con doble revisor | Apache 2.0 | Hugging Face |
| LoRA convencional sobre Glimmer 30B (semilla 503) | 30B base + LoRA | no disponible | 148/179 pares resueltos | no disponible | no disponible como artefacto público |
| Meta Muse Glimmer 30B original | 30B | no disponible | 0/179 pares resueltos (agota acciones) | no disponible | Hugging Face (revisión 1297fd7) |

No se dispone de datos de otros adaptadores de reparación de código comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que no confiaría en estos modelos por sí solos para aprobar un cambio de código real: el escritor falló su test de seguridad con 384 afirmaciones incorrectas más que un LoRA convencional en tres semillas.
- El método solo cubre un simulador restringido; los resultados no se extrapolan directamente a repositorios reales.
- El escritor seleccionado resolvió solo 40 de 179 pares, muy por debajo del LoRA convencional (148/179), lo que indica que la predicción previa no sustituye a un adaptador estándar en la tarea de escritura.
- Los revisores nunca ven el parche ni la nota del test, lo que limita su señal en casos donde el contexto de la edición es imprescindible.
- Un reajuste independiente resolvió 0 de 179 pares y dos reajustes deterministas no recuperaron los pesos seleccionados, lo que plantea dudas sobre la reproducibilidad del entrenamiento.
- La evaluación con tres semillas de GPU distintas y una ejecución de 30 minutos quedaron sin verificar.
- Los registros de decisiones públicos contienen solo códigos de resultado y no sustituyen a las entradas originales de entrenamiento y test.
- Riesgo de alucinación en las predicciones de comportamiento de funciones, especialmente en código con efectos secundarios o dependencias externas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Meta Muse Glimmer 30B tiene su propia licencia que debe verificarse por separado.
- Idiomas y longitud de contexto del modelo base no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/morganlinton/muse-glimmer-30b-code-repair
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Writeup interactivo: https://huggingface.co/spaces/morganlinton/metric-twins
- Código de entrenamiento y evaluación: https://github.com/morganlinton/halo/tree/4fa36941309f5587513b15660c78c418b8486ffb/competition/metric_twins/claims/act/forecast/scale
- Registros de decisiones: https://huggingface.co/datasets/morganlinton/glimmer-repair-decisions
