# joebos/Second-1.1-4B-GGUF

## Resumen

Second-1.1-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 B) especializado en ajedrez. Lo desarrolla el autor independiente joebos y esta pensado para el analisis posterior a partidas (post-game review) y el estudio, no para jugar en tiempo real. El modelo resuelve la necesidad de disponer de un asistente de ajedrez que funcione en local, sin depender de servicios en la nube, mediante una cuantizacion Q4_K_M de unos 2,5 GB que cabe en equipos de sobremesa convencionales.

La relevancia de esta publicacion radica en su enfoque de despliegue: se distribuye como GGUF compatible con llama.cpp, Ollama y LM Studio, ademas de entornos de navegador con RAM alta, e incluye shards de menos de 500 MB. El modelo base en safetensors y LoRA esta disponible por separado, y el autor publica una demo estatica en un Space de Hugging Face y una extension de Chrome con codigo fuente en GitHub.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a una comunidad reducida de ajedrecistas y desarrolladores interesados en motores de revision de partidas basados en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio incluye shards de menos de 500 MB |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Second-1.1-4B: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos ni variantes hibridas. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico confirmado es el tamano de 4.205.751.296 parametros y la existencia de una version base en safetensors junto con adaptadores LoRA.

El aspecto tecnico mejor documentado es el proceso de evaluacion: el autor publica los resultados sobre un conjunto congelado denominado testset-1.1, compuesto por 320 elementos y evaluado con una recompensa de version 3 (Reward v3), ademas de una rubrica "debiased" puntuada por gemini-3.8-flash. Esta combinacion sugiere un entrenamiento orientado a producir respuestas de revision de partidas con formato controlado (longitud dentro de una banda objetivo y veredictos de jugadas), aunque los detalles del pipeline de entrenamiento no se hacen publicos en la model card.

## Capacidades

- Generacion de texto orientada al analisis de partidas de ajedrez: revision posterior, comentario de jugadas y veredictos sobre la calidad de las mismas.
- Emision de veredictos con alta precision declarada (99,44 % de verdict accuracy en el testset del autor).
- Control de longitud de respuesta: el 100 % de las salidas evaluadas caen dentro de la banda de longitud objetivo.
- Capacidad conversacional (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servirlo mediante APIs compatibles.
- Despliegue local en llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Revision de partidas propias tras una partida online: el modelo recibe la secuencia de jugadas y genera comentarios y veredictos sobre los errores, aprovechando su entrenamiento especifico en evaluacion de posiciones y su alta verdict accuracy declarada.
- Estudio guiado de aperturas y finales: el usuario plantea posiciones concretas y el modelo explica las ideas estrategicas en ingles, con respuestas de longitud acotada que facilitan la lectura.
- Extension de navegador para analisis en webs de ajedrez: el autor publica una extension de Chrome en su repositorio de GitHub que puede conectarse al modelo servido localmente mediante una API compatible con endpoints.
- Demo interactiva sin instalacion: el Space estatico joebos/second-chess-demo permite probar el modelo en el navegador, util para evaluar su comportamiento antes de descargar los pesos.
- Asistente de entrenamiento para jugadores de club: integrado en Ollama o LM Studio, el modelo funciona sin conexion y sin coste por token, adecuado para sesiones de estudio diarias en un portatil con 8-16 GB de RAM.
- Generacion de material didactico de ajedrez: el modelo puede producir comentarios estructurados y veredictos que sirvan como borrador para articulos, newsletters o guiones de clases, con posterior revision humana.
- Evaluacion comparativa de modelos de ajedrez: el conjunto testset-1.1 y la rubrica Reward v3 publicados permiten reproducir la evaluacion y comparar variantes del propio modelo (por ejemplo, frente a Second-1.1-2B).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el testset-1.1 congelado (320 elementos, Reward v3):

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 3,75 % (12 / 320) |
| Mean Reward | 0,9418 |
| Verdict Accuracy | 99,44 % |
| Length in Target Band | 100,0 % |
| Debiased Rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-head vs Second-1.1-2B | 155W-88L-77T (60,49 % LC-WR) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB para la cuantizacion Q4_K_M; el repositorio completo ocupa 5,5 GB, por lo que conviene disponer de al menos 4-6 GB libres durante la carga.
- El autor indica shards de menos de 500 MB, pensados para entornos de navegador con RAM alta y para runners de escritorio.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs de consumo con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en Q4_K_M, y en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y entornos de navegador; el tag endpoints_compatible sugiere servidores de inferencia con API compatible con OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B-GGUF | 4,2 B | no disponible | Ajedrez (revision post-partida) | Apache 2.0 | GGUF en HF; base en safetensors |
| Second-1.1-2B | no disponible | no disponible | Ajedrez (revision post-partida) | no disponible | Referenciado en la model card; comparado head-to-head con el 4B |
| Modelos generalistas de ~4 B (por ejemplo, variantes pequenas de Llama o Qwen) | ~3-4 B | variable | Proposito general | variable | Amplia |

La comparativa con modelos generalistas no puede cuantificarse porque no hay benchmarks estandar publicados para Second-1.1-4B. El unico contraste directo documentado es frente a Second-1.1-2B, con un resultado de 155 victorias, 88 derrotas y 77 tablas (60,49 % de win rate ajustado por longitud) a favor del 4B.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta disenado exclusivamente para revision y estudio de ajedrez; su uso como asistente general no esta respaldado por ninguna evaluacion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual fuera del testset propio; en posiciones de ajedrez poco comunes o ilegales el modelo podria generar veredictos incorrectos.
- Sesgos: no disponible; el autor no documenta analisis de sesgos.
- Longitud de contexto: no disponible, lo que impide garantizar el analisis de partidas completas en una sola pasada.
- Benchmarks autoevaluados: las metricas del testset-1.1 y la rubrica con gemini-3.8-flash proceden del propio autor y no han sido verificadas de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe explicitamente el proposito a revision y estudio post-partida; conviene revisar las condiciones del repositorio antes de integrarlo en un producto.
- Madurez: cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Formato: al ser una cuantizacion Q4_K_M, existe una perdida de precision respecto al modelo base en safetensors; para maxima calidad conviene usar la version sin cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo base en safetensors y LoRA: https://huggingface.co/joebos/Second-1.1-4B
- Demo estatica en Spaces: https://huggingface.co/spaces/joebos/second-chess-demo
- Codigo fuente y extension de Chrome: https://github.com/kleinebossie/second
