# leafiy/mia2-evidence

## Resumen

Mia2-Evidence es un ajuste fino (finetune) de Qwen/Qwen3.5-2B orientado a la explicabilidad del analisis de sentimiento en chino. Su tarea no es solo clasificar la actitud global de una resena, sino extraer del texto original los fragmentos concretos ("evidencia") que justifican esa actitud, identificando el patron retorico (ironia, elogio o critica directa), el hablante y la contribucion de cada cita al sentimiento global. El modelo lo desarrolla el usuario leafiy y se publica bajo licencia Apache 2.0.

El caso de uso distintivo es la deteccion de sarcasmo: ante una frase como "esta tienda entrega rapidisimo, el desayuno llego cuando ya estaba comiendo", el modelo reconoce que "rapidisimo" es ironia y que la segunda clausula es la pista real que delata la queja. Segun la model card, el modelo acerto 79 de 80 frases en un conjunto de evaluacion de 40 resenas chinas (98,75%) y las 163 citas extraidas aparecian literalmente en el texto de origen.

Con 2.213.241.664 parametros y un repositorio de 4,4 GB, es un modelo pequeno que puede ejecutarse en local con GPUs NVIDIA compatibles con BF16. Su relevancia practica es que permite auditar las predicciones de sentimiento en un producto (TaStats) mostrando al analista humano la evidencia textual de cada explicacion, en lugar de ofrecer una etiqueta opaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-2B (finetune); detalles de capas no disponibles |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; otras cuantizaciones no documentadas) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos ya fusionados, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se distribuye como un finetune de 2,21 mil millones de parametros con los pesos ya fusionados. La model card no documenta la arquitectura interna detallada (numero de capas, dimensiones, mecanismo de atención ni datos de entrenamiento); unicamente indica que deriva del modelo base mencionado y que la inferencia se realiza en BF16 sobre GPUs NVIDIA.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otro metodo de alineamiento. La unica evidencia experimental descrita es un conjunto de 40 resenas chinas (80 frases) y el resultado de 79/80 aciertos, junto con 163 citas verificadas literalmente contra el texto original.

## Capacidades

- Analisis de sentimiento en chino con explicacion basada en evidencia textual.
- Deteccion de ironia (positivo literal con sentimiento negativo) y de elogio ironico (negativo literal con sentimiento positivo).
- Extraccion de citas literales del texto original con campos de hablante, tendencia literal y contribucion al sentimiento global.
- Clasificacion de patron: critica directa, elogio directo, sarcasmo, etc.
- Generacion de explicaciones en lenguaje natural para cada prediccion.
- Entrada multimodal de texto: la API `predict()` recibe pares (texto chino, etiqueta de actitud global) y devuelve la evidencia discriminada.
- Integracion con TaStats para marcar "依据词" (palabras de evidencia) y "多维情绪" (emocion multidimensional).
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: limitado al chino (el ingles se delega a la version inglesa del proyecto).

## Casos de uso

- Analisis de resenas de comercios electronicos en chino: el modelo lee la resena y devuelve las frases que sustentan la etiqueta positiva o negativa, permitiendo al analista verificar la clasificacion sin leer cada resena completa.
- Deteccion automatica de sarcasmo en resenas de servicio: por ejemplo, "entrega rapidisimo" vinculado a "el desayuno llegue a la hora de comer" permite marcar la resena como queja pese al literal positivo.
- Sistemas de moderacion y auditoria de sentimiento: dado que las predicciones vienen acompanadas de citas literales verificables, se pueden registrar en un log de auditoria con trazabilidad completa.
- Paneles de reputacion en tiempo real: en TaStats, marcar "依据词" y "多维情绪" para que los equipos de operaciones revisen directamente las frases problemáticas sin pasar por el texto completo.
- Investigacion linguistica sobre ironia y sarcasmo en chino: el formato de salida (hablante, patron, tendencia literal, contribucion) es util para construir anotaciones comparativas y analizar fenomenos retoricos.
- Extraccion de quejas concretas a partir de resenas: los spans identificados pueden alimentar un pipeline de mineria de feedback (envio tardio, precio, calidad), usando la cita como prueba.
- Validacion de resenas procedentes de terceros: la verificacion literal de las citas descarta que el modelo se haya inventado evidencia, un requisito frecuente en flujos de compliance.

## Benchmarks y rendimiento

| Prueba | Tamano | Resultado |
|---|---|---|
| Clasificacion de actitud y patron (conjunto propio de 40 resenas, 80 frases) | 80 frases | 79/80 (98,75%) |
| Verificacion literal de citas extraidas | 163 citas | 163/163 |
| MMLU, HumanEval, GSM8K y similares | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: alrededor de 4,5-5 GB para inferencia en BF16 (a partir de 2,21 mil millones de parametros y del tamano del repositorio de 4,4 GB); cuantizacion disponible no documentada.
- GPU recomendadas: NVIDIA con soporte BF16 (A100, H100, RTX 4090, RTX 3090, L40S). No se especifica en la model card una GPU concreta.
- Puede ejecutarse en GPUs de consumo (RTX 4090, 3090 y similares de 24 GB o mas); tambien es teoricamente posible en GPUs de 8-12 GB si se aplica cuantizacion, aunque esta no se documenta.
- Despliegues soportados: la model card muestra un script Python propio (`mia2_evidence.Mia2Evidence`) que carga el modelo localmente; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia2-Evidence (leafiy) | 2,21 B | no disponible | Sentimiento y explicabilidad en chino con citas literales | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-2B (Qwen) | ~2 B | no disponible en los datos | Modelo base generico multilingue | Qwen (segun el modelo base, no confirmada) | Hugging Face |
| Mia Evidence (version en ingles) | no disponible | no disponible | Misma funcionalidad en ingles | no disponible | no disponible en los datos aportados |

Las alternativas especializadas y comparables en "sentiment analysis con explicabilidad" no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo esta ajustado para chino; el ingles se gestiona con la version Mia Evidence inglesa.
- No hay informacion sobre sesgos, datos de entrenamiento ni dominios cubiertos, por lo que el comportamiento fuera de resenas cortas de comercios no esta garantizado.
- Riesgo de alucinacion: aunque la model card afirma que las 163 citas de la evaluacion fueron literales, no hay estudios de robustez para textos largos, ruidosos o con errores tipograficos.
- La evaluacion se basa en un conjunto propio de 80 frases; no hay resultados en benchmarks publicos, por lo que la comparabilidad con otros modelos es limitada.
- La API de inferencia espera una etiqueta de actitud global previamente asignada (positivo/negativo/neutro); el flujo real requiere un paso previo de clasificacion.
- Longitud de contexto no documentada; textos largos pueden truncarse.
- Licencia Apache 2.0: uso comercial permitido, con obligacion de mantener avisos de licencia y patentes.
- No se documentan cuantizaciones, por lo que el rendimiento en placas con poca VRAM no se puede estimar con precision.
- El repositorio se creo el 30 de diciembre de 2026 y cuenta con 0 descargas y 0 likes, sin senales de madurez ni de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia2-evidence
- ModelScope: https://modelscope.cn/models/leafiy2/mia2-evidence
- Informe tecnico (referenciado en la model card): ./TECHNICAL_REPORT.md
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (referenciado como base_model)
- Demos y papers adicionales: no disponible
