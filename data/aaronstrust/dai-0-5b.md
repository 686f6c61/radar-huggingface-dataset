# AaronsTrust/DAI-0.5B

## Resumen

DAI-0.5B es un modelo de generacion de texto afinado por AaronsTrust a partir de Qwen/Qwen2.5-0.5B-Instruct, distribuido unicamente en formato GGUF y orientado a ejecucion local sin salida de datos (zero-egress) en entornos con 48 GB de RAM. Con 494.032.768 parametros y un peso de repositorio de 0,9 GB, se posiciona como la variante "sub-1 GB" de la familia DAI, pensada para pruebas gratuitas y despliegues en hardware modesto.

El modelo se promociona para dominios de salud, legal y generacion con citas (citation grounding) sobre pipelines RAG, con etiquetas que mencionan compatibilidad con endpoints y uso conversacional. Su relevancia actual es limitada pero concreta: ofrece una alternativa de muy bajo consumo para prototipar flujos offline y air-gapped antes de escalar a las variantes mayores de la misma familia (DAI-4B, DAI-8B, DAI-14B, DAI-32B y DAI-70B).

La informacion publicada es escasa: no hay datos de entrenamiento, benchmarks propios ni detalles de cuantizacion mas alla de la referencia a Q4 en la tabla comparativa del autor. La licencia es una licencia personalizada denominada `damnit-trial-1.0`, cuyos terminos no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); detalles de capas y atencion no disponibles |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4 (398 MB segun la model card); no se detallan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | damnit-trial-1.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros con atencion causal estandar. No se ha publicado informacion sobre el proceso de ajuste realizado por AaronsTrust: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas propias como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

La unica informacion operativa disponible es la orientacion al despliegue local: el modelo se distribuye en GGUF para llama.cpp, con enfasis en ejecucion sin conexion (zero-egress) y verificacion de integridad mediante SHA-256. La model card menciona etiquetas de citation y RAG, lo que sugiere un ajuste orientado a respuestas con referencias, pero no se aportan evidencias cuantitativas de ese ajuste para esta variante de 0,5B.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Orientacion declarada a dominios medico y legal mediante etiquetas de la model card.
- Soporte declarado de flujos RAG y generacion con citas (citation grounding), sin metricas publicadas para esta variante.
- Ejecucion offline y zero-egress: el modelo no requiere conexion a servicios externos.
- Compatibilidad con endpoints declarada en las etiquetas, sin especificar el protocolo.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes medicos offline: el modelo puede generar respuestas preliminares en ingles sobre consultas de salud en entornos sin conexion, sirviendo como banco de pruebas antes de migrar a DAI-14B-v1c, que la model card asocia a un 91,1 % de tasa de citas.
- Revision documental legal en estaciones aisladas: con 398 MB en Q4, cabe en portatiles y equipos de bajo consumo para tareas de resumen y extraccion sobre textos legales en ingles, siempre con revision humana.
- Pipelines RAG con verificacion de citas: el modelo puede integrarse como generador final en un sistema RAG local que recupere fragmentos de una base documental y exija referencias, aprovechando su ejecucion sin salida de red.
- Asistencia en atencion al cliente en ingles: conversaciones multi-turno de baja complejidad en centros con requisitos de privacidad, donde no se permite enviar datos a APIs externas.
- Evaluacion comparativa de la familia DAI: al ser la variante gratuita de prueba, permite medir latencia, calidad y consumo antes de decidir el salto a DAI-4B-v1 (2,11 GB Q4) o DAI-8B-v1 (4,30 GB Q4).
- Despliegue en entornos air-gapped con 48 GB de RAM: ejecucion mediante llama.cpp u Ollama (`ollama run aaronunruh/dai-0.5b`) para tareas de generacion de texto y clasificacion simple sin dependencias externas.
- Generacion de borradores y plantillas en ingles: redaccion de correos, resumenes y esquemas en aplicaciones de escritorio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para DAI-0.5B. La model card incluye una tabla comparativa de la familia DAI con puntuaciones verificadas para las variantes mayores, pero no asigna ninguna metrica a la variante 0.5B:

| Modelo | Huella | Benchmark verificado |
|---|---|---|
| DAI-70B-v1 | 22,7 GB ternary / 40,9 GB Q4 | 97,6 % (976/1000), 100 % JSON schema |
| DAI-14B-v1c | 9,0 GB Q4 / 3,3 GB ternary | 92,2 % (922/1000), 91,1 % citation rate |
| DAI-32B-v1 | 19,76 GB Q4 / 7,27 GB ternary | 91,0 % (910/1000), 17,5 tok/s en C++ nativo |
| DAI-8B-v1 | 4,30 GB Q4 / 1,91 GB ternary | 89,4 % (894/1000) |
| DAI-4B-v1 | 2,11 GB Q4 / 0,94 GB ternary | 84,0 % (840/1000), 0,79 s de arranque |
| DAI-0.5B | 398 MB Q4 | no disponible |

No se especifica que benchmark corresponde a esas puntuaciones ni como se verificaron.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion Q4 (398 MB de pesos); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Compatibilidad con GPU consumer: si, en practicamente todas las GPU actuales (RTX 3060, RTX 4090, integradas con memoria compartida).
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama (`ollama run aaronunruh/dai-0.5b`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles para esta variante; la model card solo reporta 17,5 tok/s para DAI-32B-v1 en C++ nativo y 0,79 s de arranque para DAI-4B-v1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DAI-0.5B | 494M | no disponible | damnit-trial-1.0 | GGUF | Base Qwen2.5-0.5B-Instruct, solo ingles |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base original, multilingue |
| DAI-4B-v1 | no disponible | no disponible | no disponible | GGUF | 2,11 GB Q4, 84,0 % en el benchmark del autor |
| DAI-8B-v1 | no disponible | no disponible | licencia comercial fija segun la model card | GGUF | 4,30 GB Q4, 89,4 % en el benchmark del autor |

La comparativa mas directa es con Qwen2.5-0.5B-Instruct: mismo numero de parametros, pero el original ofrece licencia Apache 2.0 y soporte multilingue documentado, frente a la licencia personalizada y el ingles unico de DAI-0.5B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: alto por el tamano reducido (0,5B parametros); las etiquetas de citation y RAG no van acompanadas de metricas que las respalden en esta variante.
- Limitacion de idioma: solo ingles; no hay soporte declarado de castellano.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste.
- Licencia: `damnit-trial-1.0` es una licencia personalizada de tipo prueba; no se detallan los terminos de uso comercial, por lo que debe revisarse en damnit-ai.com antes de cualquier despliegue productivo.
- Caveat de produccion: la model card no documenta datos de entrenamiento, evaluacion independiente ni proceso de verificacion de las puntuaciones de la familia; las cifras de la tabla comparativa son afirmaciones del autor.
- El modelo se distribuye solo en GGUF, lo que limita el reentrenamiento y el ajuste fino con frameworks que requieren safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/AaronsTrust/DAI-0.5B
- Portal del autor (licencias comerciales y recibos SHA-256): https://damnit-ai.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
