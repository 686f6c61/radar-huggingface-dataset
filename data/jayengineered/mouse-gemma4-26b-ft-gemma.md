# jayEngineered/mouse-gemma4-26b-ft-gemma

## Resumen

Mouse Gemma-4-26B-A4B es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario jayEngineered en el contexto de la competicion White Circle Halo, en su pista ft-gemma. El modelo parte de una arquitectura Mixture of Experts (MoE) de aproximadamente 25.800 millones de parametros totales y una ventana de contexto propia de la familia Gemma 4, y se distribuye con licencia Apache 2.0. Su proposito declarado es incorporar una personalidad concreta (denominada "Boons") y mejorar la fiabilidad en tareas programaticas de evaluacion, especialmente en el uso de llamadas a herramientas (tool calls).

El ajuste se realizo mediante un LoRA de rango 64 y alpha 128, aplicado unicamente a las capas de atencion, durante 64 pasos sobre un conjunto de 8.258 filas, y posteriormente fusionado (merged) en los pesos del modelo base. El entrenamiento se ejecuto en Modal con 8 GPU H100. El autor reporta una mejora en la evaluacion programatica: de 3/12 a 6/12 en el conjunto "fresh" de 12 tareas y de 2/9 a 5-6/9 en el conjunto reservado de 9 tareas, con la salvedad de que la mejora en el conjunto fresh proviene integramente de las llamadas a herramientas.

Es un modelo de nicho, con muy poca traccion en el ecosistema (12 descargas y 0 likes en el momento de la consulta) y sin datos publicados de benchmarks estandar. Su interes practico es limitado fuera de la competicion para la que fue creado, pero resulta util como ejemplo de pipeline de ajuste LoRA sobre un modelo MoE multimodal de gran tamano y como referencia para quien quiera reproducir el flujo de entrenamiento y fusion de adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture of Experts (MoE), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.933.872 (aprox. 25,8 mil millones) |
| Parametros activos | no disponible (el identificador A4B sugiere aproximadamente 4 mil millones activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio contiene pesos en safetensors en precision completa o de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26B-A4B-it, un transformer multimodal de tipo Mixture of Experts disenado para entrada imagen-texto y salida de texto (pipeline image-text-to-text). El identificador A4B indica una configuracion MoE con aproximadamente 4 mil millones de parametros activos por token sobre un total de unos 25,8 mil millones, aunque la model card no detalla la configuracion exacta de expertos ni el numero de capas o cabezas de atencion.

El ajuste consistio en un LoRA de rango 64 y alpha 128 restringido a las capas de atencion, entrenado durante 64 pasos sobre un conjunto de 8.258 filas del dataset jayEngineered/mouse-distill-narrow-noimg, y posteriormente fusionado en los pesos base. El entrenamiento se ejecuto en Modal con 8 GPU H100. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que se realizo una prueba de humo sensible a actualizaciones con 624 generaciones, pero que la evaluacion ciega esta pendiente y no se extraen conclusiones de esa prueba.

## Capacidades

- Generacion de texto conversacional en formato multiturno, heredada del modelo base.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), aunque el dataset de ajuste se denomina "noimg" y el autor no confirma el estado de las capacidades visuales tras el ajuste.
- Llamadas a herramientas (tool calls): el autor reporta que la mejora en el conjunto de evaluacion fresh se debe integramente a esta capacidad.
- Razonamiento programatico en tareas acotadas, con mejoras medidas en los conjuntos de evaluacion del autor.
- Personalidad ajustada ("Boons") orientada al contexto de la competicion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio, modo thinking explicito ni agentes de multiples pasos mas alla del uso de herramientas.

## Casos de uso

- Evaluacion de pipelines de ajuste LoRA sobre modelos MoE multimodales: sirve como referencia reproducible para probar la fusion de adaptadores de atencion en un modelo de 25,8 mil millones de parametros y comparar el comportamiento antes y despues del ajuste.
- Investigacion sobre personalidad y estilo en asistentes conversacionales: el ajuste incorpora una personalidad concreta y permite estudiar como un LoRA de 64 pasos afecta al tono y a la coherencia en conversaciones multiturno.
- Pruebas de fiabilidad en tool calling: dado que la mejora medida proviene de las llamadas a herramientas, el modelo puede usarse para validar esquemas de function calling en entornos controlados y comparar tasas de exito frente al base.
- Experimentos de competicion y benchmarking interno: util para participantes en la White Circle Halo o en retos similares que necesiten una linea base ajustada sobre Gemma 4 con metricas programaticas.
- Prototipado de asistentes con entrada de imagen y texto: al conservar el pipeline image-text-to-text del base, puede emplearse en demos de descripcion de imagenes o respuesta a consultas visuales, siempre verificando que el ajuste no haya degradado esa capacidad.
- Docencia y formacion en ajuste fino: el flujo completo (dataset de 8.258 filas, LoRA r64/alpha128, 64 pasos, fusion y evaluacion con semillas greedy) es un caso practico compacto para explicar el ciclo de vida de un fine-tuning.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card. Las semillas son repeticiones greedy, no ejemplos independientes, y las bromas (5 fresh y 4 held-out) quedaron sin puntuar a la espera de evaluacion humana ciega.

| Evaluacion | Base | Ajustado |
|---|---|---|
| Fresh 12 programatico | 3/12 en todas las semillas | 6/12 en todas las semillas |
| Held-out 9 programatico | 2/9 en todas las semillas | 5/9, 6/9, 6/9 |
| Bed (subconjunto) | 0/3 | 0/3 |
| Sunday (subconjunto) | 0/3 | 0/3 |
| Bromas fresh (5) | sin puntuar | sin puntuar |
| Bromas held-out (4) | sin puntuar | sin puntuar |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 52 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se necesitan 60-80 GB o mas segun la longitud de contexto.
- Cuantizacion a 8 bits: alrededor de 26 GB de pesos, viable en una GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada).
- Cuantizacion a 4 bits: alrededor de 13-15 GB de pesos, lo que permite ejecucion en GPU de consumo como RTX 4090 (24 GB) o RTX 3090, con margen limitado para contexto largo.
- GPU recomendadas para servicio en produccion: H100 80GB, A100 80GB o multiples GPU con tensor parallelism.
- El repositorio ocupa 51,6 GB, coherente con pesos en safetensors de precision de entrenamiento.
- Opciones de despliegue: al ser un modelo MoE multimodal, las opciones mas realistas son vLLM o TGI con soporte para Gemma 4; llama.cpp y Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mouse Gemma-4-26B-A4B (este) | 25,8 mil millones (MoE) | no disponible | Apache 2.0 | Ajuste LoRA fusionado, personalidad "Boons", 12 descargas |
| google/gemma-4-26B-A4B-it | 25,8 mil millones (MoE) | no disponible | Apache 2.0 | Modelo base oficial, sin ajuste de personalidad, mayor adopcion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de nicho con muy poca validacion externa: 12 descargas, 0 likes y evaluaciones realizadas unicamente por el autor.
- Las metricas reportadas usan semillas greedy repetidas, no ejemplos independientes, por lo que la mejora estadistica es debil y no debe extrapolarse.
- La mejora en el conjunto fresh se atribuye integramente a las llamadas a herramientas; en los subconjuntos Bed y Sunday no hay mejora (0/3 a 0/3).
- Las bromas quedaron sin puntuar y la evaluacion ciega esta pendiente; no hay conclusiones validas sobre calidad conversacional o humor.
- El ajuste se aplico solo a capas de atencion con 64 pasos, lo que limita la profundidad del cambio y puede degradar capacidades no evaluadas del base.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta ficha.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; se desconoce el comportamiento multilingue tras el ajuste.
- Capacidades visuales: el dataset de ajuste se denomina "noimg", pero no se confirma si la entrada de imagen sigue funcionando correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio de destino antes de produccion.
- No se documentan requisitos de contexto, formato de prompt ni plantilla de chat especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/mouse-gemma4-26b-ft-gemma
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de ajuste: https://huggingface.co/datasets/jayEngineered/mouse-distill-narrow-noimg
- Competicion White Circle Halo: no disponible
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
