# danny2507/ai-thuc-chien-2026-gemma4-31b-moe5

## Resumen

Gemma 4 31B MoE5 es un checkpoint derivado de google/gemma-4-31B-it publicado por el usuario danny2507. No se trata de un modelo entrenado desde cero, sino de una combinacion de los pesos originales de Gemma 4 31B con cinco adaptadores LoRA (r=32) mas una compuerta de enrutamiento por token, empaquetados conjuntamente en un unico repositorio de aproximadamente 65 GB. El conjunto suma 32.497.415.538 parametros segun los safetensors reales del repo.

La innovacion que propone el autor es una arquitectura denominada `Gemma4MoLoRAForConditionalGeneration`, registrada en vLLM mediante `vllm.general_plugins` sin parchear el codigo de vLLM. Las capas 0 a 5 son Gemma original; a partir de la capa 6, una compuerta decide para cada token si pasa por el modelo base o por uno de los cinco expertos M1-M5, cada uno asociado a un conjunto de tareas identificadas por codigos numericos.

El modelo esta orientado a vietnamita (idioma `vi`) y su relevancia es principalmente experimental: demuestra un patron de mezcla de expertos sobre LoRA con enrutamiento por token sobre un modelo denso ya entrenado. El propio autor reconoce que la compuerta acierta el modulo en el 83,5% de los tokens medidos y que los tokens generados por M5 solo son correctos en torno al 52%, y que no se han realizado mediciones en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con 5 expertos LoRA r=32 y compuerta de enrutamiento por token desde la capa 6 |
| Parametros totales | 32.497.415.538 |
| Parametros activos | no disponible (no se especifica cuantos expertos se activan por token) |
| Longitud de contexto | 12.288 tokens (segun el ejemplo de configuracion de vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye `model-0000*.safetensors` y `model-experts.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de google/gemma-4-31B-it, un transformer denso. Sobre el se anaden cinco adaptadores LoRA de rango 32 mas una compuerta que, a partir de la capa 6, selecciona por token uno de los cinco expertos o el camino base. Cada experto esta asociado a un conjunto de tareas codificadas numericamente: M1 cubre 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.3 y 3.4; M2 cubre 5.3, 6.2, 6.3 y 6.4; M3 cubre 1.3, 1.4, 1.5, 1.6, 3.5, 4.2 y 6.1; M4 cubre 1.7, 3.2 y 4.1; M5 cubre 1.1, 5.1 y 7; y el camino base se reserva para 5.2.

La compuerta se entrena sobre los estados ocultos de Gemma original, segun indica el autor, y alcanza un 83,5% de acierto en la seleccion del modulo sobre el conjunto de evaluacion (`gate_report.txt`). No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La integracion con vLLM se realiza mediante un plugin instalable (`plugin/`) que registra la arquitectura sin modificar el codigo de vLLM. El autor indica que `enforce_eager=True` es obligatorio y que no es necesario pasar LoRA en el momento de la generacion.

## Capacidades

- Generacion de texto condicionada por tareas: el enrutamiento por token asocia cada experto a un conjunto de tareas numericas, de modo que el comportamiento varia segun el codigo de tarea activo.
- Procesamiento multimodal de imagenes: la configuracion de vLLM incluye `limit_mm_per_prompt={"image": 7}` y `mm_processor_kwargs={"max_soft_tokens": 1120}`, lo que indica soporte de entrada de imagenes heredado de Gemma 4.
- Control del numero de tokens de imagen por peticion: 560 para tareas de M3, 1120 para tareas de M4 y 280 para el resto.
- Modo thinking: el autor indica que debe activarse para las tareas de M1, M2 y 5.1, con etiquetas think gestionadas por el codigo llamante.
- Idioma: vietnamita como idioma declarado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Clasificacion y enrutamiento de tareas en vietnamita: dado que la compuerta selecciona experto por token segun codigos de tarea, el modelo puede emplearse para experimentar con enrutamiento dinamico sobre un modelo denso ya entrenado, midiendo el acierto de la compuerta frente al camino base.
- Investigacion sobre MoE aplicado a LoRA: sirve como banco de pruebas para estudiar si el enrutamiento por token sobre adaptadores de bajo rango aporta ventajas frente a un modelo denso, con un coste de almacenamiento de unos 65 GB.
- Procesamiento de documentos con imagenes en vietnamita: la configuracion admite hasta 7 imagenes por peticion y un presupuesto de tokens visuales ajustable, adecuado para extraccion de informacion de capturas o formularios.
- Generacion de texto con control de esfuerzo: el modo thinking activable por tarea permite alternar entre respuestas rapidas y razonamiento extendido segun el codigo de tarea, util para prototipos de asistentes.
- Despliegue experimental en vLLM: el plugin permite cargar el modelo en un servidor vLLM existente sin parchear la libreria, lo que facilita integrarlo en infraestructura ya basada en vLLM para pruebas internas.
- Evaluacion comparativa de variantes: al conservar los pesos base junto con los expertos en el mismo checkpoint, permite comparar el comportamiento del camino base frente a cada experto sobre las mismas entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha medido en GPU y que solo se ha verificado en CPU que el indice contiene todas las claves y que los expertos leidos del checkpoint coinciden con los adaptadores originales. Los unicos datos numericos publicados son el acierto de la compuerta (83,5% de tokens con modulo correcto) y la tasa de tokens correctos de M5 (aproximadamente 52%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 32.500 millones de parametros en safetensors sin cuantizar, el peso completo ronda los 65 GB, por lo que en precision completa se necesita al menos una GPU de 80 GB.
- GPU recomendadas: no disponible. Por tamano, una A100 80 GB o H100 80 GB serian el minimo razonable en precision completa; no se documenta soporte de cuantizacion que permita reducir el requisito.
- GPU de consumo: no disponible. El repo no incluye pesos GGUF ni cuantizaciones, y el autor no reporta ejecucion en GPU de consumo.
- Opciones de despliegue: vLLM con el plugin del autor (`pip install ./moe5/plugin`), con `enforce_eager=True`, `enable_prefix_caching=False`, `max_model_len=12288` y `limit_mm_per_prompt={"image": 7}`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor senala que no ha medido velocidad ni el arranque mediante `vllm serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B MoE5 (este) | 32,5 B | 12.288 | apache-2.0 | Hugging Face, 0 descargas | 5 expertos LoRA con compuerta por token; solo vietnamita |
| google/gemma-4-31B-it | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | modelo base referenciado | Modelo denso original sobre el que se construye este checkpoint |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El acierto de la compuerta es del 83,5% de tokens, por lo que aproximadamente uno de cada seis tokens se enruta a un experto distinto del previsto.
- La tasa de tokens correctos de M5 es de aproximadamente el 52%, lo que indica un rendimiento bajo en las tareas asignadas a ese experto.
- No se ha medido en GPU: no hay datos de latencia, throughput ni estabilidad bajo carga, y el arranque mediante `vllm serve` no esta verificado.
- La carga desde Hugging Face y la ejecucion posterior no han sido probadas por el autor.
- El modelo solo declara vietnamita; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Requiere `enforce_eager=True` y desactivar el cache de prefijos, lo que limita el rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al derivar de Gemma 4, hereda los sesgos del modelo base, que no se detallan.
- La licencia apache-2.0 se declara en el repo, pero conviene verificar las condiciones del modelo base google/gemma-4-31B-it antes de un uso comercial.
- El significado de los codigos de tarea (1.1, 2.1, etc.) no se describe en la model card, lo que dificulta su uso sin documentacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-moe5
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Resultado de busqueda web no relacionado con el modelo: https://www.ofzenandcomputing.com/fix-nintendo-switch-joy-con-drift/
