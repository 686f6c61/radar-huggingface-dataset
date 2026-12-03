# devilloots/xero-story-10m-base

## Resumen

xero-story-10m-base es un modelo de lenguaje de muy pequeno tamano (5,24 millones de parametros, 10 MB en FP16) especializado en generacion de narrativa y razonamiento sobre historias, desarrollado por el usuario devilloots bajo el paraguas del proyecto xero-r1. Se presenta como un modelo base, no afinado por instrucciones, entrenado sobre 20 millones de tokens limpios con una mezcla de TinyStories (50%), Cosmopedia en su subconjunto de historias (25%) y FineWeb-Edu (25%). Su relevancia no reside en competir con modelos de gran escala, sino en servir como pieza de investigacion reproducible para estudiar aprendizaje narrativo en regimen de datos y parametros muy reducidos.

El modelo esta etiquetado con los tags storytelling, reasoning y xero-r1, y su model card es minima: no documenta arquitectura, contexto, tokenizador ni proceso de alineacion. El repositorio ocupa 0,0 GB segun Hugging Face, lo que es coherente con un unico fichero de pesos de 10 MB. Con 36 descargas y cero likes en el momento de la consulta, se trata de un artefacto de publicacion reciente (creado el 1 de diciembre de 2026) y de alcance practico limitado.

Por su escala, encaja en la categoria de modelos juguete o de laboratorio: util para experimentar con pipelines de entrenamiento, decodificacion y evaluacion de coherencia narrativa en CPU, pero no apto para tareas de produccion que requieran conocimiento factual amplio, multilingueismo o razonamiento complejo. La licencia Apache 2.0 facilita su reutilizacion y modificacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, segun la denominacion "base model"; no se detalla en la model card) |
| Parametros totales | 5,24 M (5.240.000 aproximadamente) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; no se especifica safetensors, GGUF ni bin) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: no indica si es un transformer decoder-only clasico, el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el tokenizador empleado. Dado el tamano (5,24 M de parametros), es plausible que se trate de una red decoder-only muy pequena, pero esta afirmacion no puede confirmarse con la informacion proporcionada y debe tratarse como no disponible.

En cuanto a los datos, el autor especifica 20 millones de tokens limpios con la siguiente composicion: 50% TinyStories (corpus sintetico de cuentos simples para modelos pequenos), 25% Cosmopedia en su subconjunto de historias y 25% FineWeb-Edu (corpus educativo filtrado de web). No se documenta si hubo fases de RLHF, DPO, SFT ni instruccion, y el sufijo "base" sugiere que no se aplico alineacion por preferencias. Tampoco se detallan hiperparametros de entrenamiento, duracion, hardware ni estrategia de tokenizacion, por lo que no es posible reproducir el entrenamiento a partir de la informacion publicada.

## Capacidades

- Generacion de texto narrativo en ingles: cuentos cortos, continuaciones y estructuras de historia simples, coherente con el dominio TinyStories.
- Razonamiento narrativo basico: el tag "reasoning" sugiere entrenamiento orientado a mantener causalidad y coherencia dentro de una narracion, aunque no se aportan detalles ni evaluaciones.
- Modelo base sin instrucciones: no se espera que siga ordenes complejas, mantenga formato de chat ni responda a system prompts sin un ajuste posterior.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la escala del modelo hace inviable un comportamiento agentico fiable.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje narrativo a pequena escala: entrenar y evaluar variantes sobre TinyStories para estudiar como emerge la coherencia en modelos de pocos millones de parametros, usando este checkpoint como linea base.
- Generacion de cuentos sinteticos para aumento de datos: producir narraciones cortas en ingles que sirvan como corpus auxiliar para entrenar o evaluar otros modelos pequenos de storytelling.
- Pruebas de pipelines de inferencia en CPU: al ocupar 10 MB en FP16, permite validar integraciones con llama.cpp, transformers o servidores ligeros sin consumo de GPU.
- Educacion y divulgacion: demostrar de forma tangible como un modelo diminuto genera texto a partir de una mezcla de datos curada, util en cursos de introduccion a NLP.
- Experimentos de destilacion o inicializacion: usar los pesos como punto de partida para fine-tuning en dominios narrativos especificos con presupuesto computacional minimo.
- Evaluacion de tecnicas de decodificacion: comparar muestreo, temperatura y beam search sobre un modelo cuyo comportamiento es rapido de inspeccionar y barato de ejecutar en lote.
- Prototipado de juguetes o demos offline: integrar el modelo en aplicaciones de escritorio o web que generen microcuentos sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (10 MB de pesos mas overhead de activaciones y cache KV, que depende de la longitud de contexto no documentada); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU sin aceleracion dedicada.
- Cabe en GPU consumer: si, en todas las generaciones recientes (GTX 1050 en adelante) e incluso en iGPU y dispositivos embebidos.
- Opciones de despliegue: transformers en Python, llama.cpp u Ollama si se convierte a GGUF (no se publican pesos GGUF), y servidores ligeros tipo FastAPI con el runtime de PyTorch.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera generacion en tiempo real o superior en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xero-story-10m-base | 5,24 M | no disponible | Apache 2.0 | Hugging Face (36 descargas) |
| TinyStories-1M (variantes de la comunidad) | ~1 M | no disponible | variable (MIT/Apache en la mayoria) | Hugging Face |
| TinyStories-33M (variantes de la comunidad) | ~33 M | no disponible | variable | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens (segun model card publica) | Apache 2.0 | Hugging Face |

La comparacion se limita a la escala y al dominio: xero-story-10m-base se situa entre las variantes pequenas y medianas de TinyStories, con la diferencia de que incorpora FineWeb-Edu y Cosmopedia en la mezcla, lo que podria aportar vocabulario algo mas amplio, aunque no hay evaluaciones que lo confirmen. Frente a SmolLM-135M, el modelo de devilloots es dos ordenes de magnitud menor y no compite en capacidades generales.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas.
- Conocimiento factual muy limitado: 5,24 M de parametros y 20 M de tokens de entrenamiento implican una cobertura minima de hechos, entidades y vocabulario especializado.
- Riesgo alto de alucinacion: cualquier afirmacion factual generada debe tratarse como no verificada.
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto desconocido: al no documentarse la ventana de contexto, no se puede garantizar el comportamiento en prompts largos; se recomienda asumir ventanas cortas.
- Sesgos: la mezcla incluye FineWeb-Edu y Cosmopedia, corpus filtrados pero no auditados para este modelo; no se han publicado analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, la ausencia de documentacion tecnica complica la trazabilidad para entornos regulados.
- Idoneidad en produccion: no recomendado para tareas de atencion al cliente, generacion de codigo, agentes ni aplicaciones que requieran exactitud; su uso razonable es experimental y educativo.
- Repositorio de 0,0 GB y sin pipeline declarado: conviene verificar la integridad de los ficheros de pesos antes de integrarlo en cualquier flujo automatizado.

## Enlaces

- Hugging Face: https://huggingface.co/devilloots/xero-story-10m-base
- TinyStories (paper y dataset de referencia): https://huggingface.co/datasets/roneneldan/TinyStories
- Cosmopedia (dataset de referencia): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- FineWeb-Edu (dataset de referencia): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
