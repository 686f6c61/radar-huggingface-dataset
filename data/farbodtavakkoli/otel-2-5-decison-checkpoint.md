# farbodtavakkoli/OTel-2.5-Decison-Checkpoint

## Resumen

OTel-2.5-Decison-Checkpoint es un modelo de clasificación de texto especializado en el dominio de las telecomunicaciones, desarrollado por el usuario farbodtavakkoli y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) del modelo StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611, que a su vez se construye sobre la familia Gemma 4 con una arquitectura de mezcla de expertos (MoE). El modelo está diseñado como un motor de decisiones tipadas ("typed decisions") para el ecosistema Open Telco AI, orientado a la clasificación y resolución de casos dentro de flujos de trabajo de telecomunicaciones.

La propuesta del modelo es actuar como un "decider" o motor de decisión de sistema uno: recibe una entrada textual y emite una decisión clasificada y estructurada, en lugar de generar texto libre. Esta orientación lo diferencia de los modelos generativos convencionales y lo posiciona para tareas de enrutamiento, triaje y clasificación dentro de pipelines de operaciones de red y atención al cliente.

Con aproximadamente 25.800 millones de parámetros totales y un tamaño de repositorio de 105,8 GB, el modelo emplea pesos en formato safetensors y está etiquetado con la librería strands-decider. Su acceso está restringido (gated) en Hugging Face, por lo que requiere aceptar las condiciones de uso antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre la familia Gemma 4, con ajuste LoRA (según tags del modelo) |
| Parametros totales | 25.805.936.206 (≈25,8 mil millones) |
| Parametros activos | 4 mil millones (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611, un modelo de la familia Gemma 4 con arquitectura de mezcla de expertos y aproximadamente 26 mil millones de parámetros totales, de los cuales se activan alrededor de 4 mil millones por token (según la convención A4B del nombre). Sobre esta base se ha aplicado un ajuste fino orientado a clasificación de texto y decisiones tipadas, con etiquetas que mencionan LoRA y el framework strands-decider. El modelo está asociado a un dataset propio, farbodtavakkoli/OTel-2.5-Decision, y a una referencia arXiv (2610.07766).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. La orientación declarada es la de un motor de decisión de "sistema uno", es decir, respuestas rápidas y clasificatorias en lugar de razonamiento extendido. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE heredada del modelo base.

## Capacidades

- Clasificación de texto en el dominio de telecomunicaciones, con salida de decisiones tipadas.
- Motor de decisión ("decision engine") para triaje y enrutamiento de casos.
- Ajuste específico para el ecosistema Open Telco AI.
- Soporte de decisiones estructuradas orientadas a pipelines de sistema uno.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de incidencias de red: el modelo clasifica descripciones textuales de fallos y emite una categoría de decisión tipada que puede enrutar el ticket al equipo correspondiente.
- Enrutamiento de tickets de atención al cliente: dado un texto de reclamación, el modelo asigna una decisión estructurada que determina el flujo de resolución adecuado.
- Clasificación de alarmas y eventos de red: procesa mensajes de monitorización y los etiqueta con decisiones operativas para su explotación automatizada.
- Motor de decisión en pipelines de operaciones: integrado como componente de clasificación dentro de flujos automatizados de Open Telco AI, sustituye reglas heurísticas por un clasificador entrenado.
- Categorización de documentación técnica de telecomunicaciones: clasifica manuales, notas de incidencia o registros en categorías predefinidas para su indexación.
- Filtrado y priorización de casos en centros de operaciones: asigna una decisión de prioridad o tipo a cada entrada textual para ordenar la cola de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 25,8 mil millones de parámetros totales, en precisión de 16 bits los pesos ocuparían aproximadamente 51,6 GB, y en 8 bits alrededor de 25,8 GB, sin contar overhead de activaciones.
- GPU recomendadas: para precisión completa o 16 bits se requerirían GPU de clase A100 o H100 con 80 GB; para cuantizaciones de 8 bits podrían bastar GPU de 40-48 GB.
- ¿Cabe en GPU de consumo? No se dispone de cuantizaciones publicadas; en principio no cabría en GPU de consumo de 24 GB sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es strands-decider.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OTel-2.5-Decison-Checkpoint | ≈25,8 mil millones (MoE, 4B activos) | no disponible | Apache 2.0 | Gated en Hugging Face |
| StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611 (modelo base) | ≈26 mil millones (MoE, 4B activos) | no disponible | no disponible | no disponible |
| Modelos de clasificación de telecomunicaciones de propósito general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- Al ser un modelo de clasificación y decisión, no está diseñado para generación de texto libre ni razonamiento conversacional.
- Riesgo de alucinación o de clasificación errónea en entradas fuera de la distribución del dataset de telecomunicaciones.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de gran escala puede heredar sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No se dispone de información sobre cuantizaciones, contexto máximo ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/farbodtavakkoli/OTel-2.5-Decison-Checkpoint
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611
- Dataset: https://huggingface.co/datasets/farbodtavakkoli/OTel-2.5-Decision
- Paper (referencia arXiv): https://arxiv.org/abs/2610.07766
