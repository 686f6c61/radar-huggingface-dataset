# mradermacher/MiniAI-Quata2-9b-i1-GGUF

## Resumen

MiniAI-Quata2-9b-i1-GGUF es la version cuantizada en formato GGUF del modelo MiniAI-Quata2-9b, un modelo de lenguaje de 9.197.093.888 parametros (~9,2 B) desarrollado por M1n1A1 y cuantizado por mradermacher. El modelo original esta orientado a razonamiento, tool calling y uso en agentes, y su nombre y etiquetas lo vinculan a la familia Qwen 3.5, con entrenamiento mediante GRPO (Group Relative Policy Optimization) y aprendizaje por refuerzo. La model card lo describe como un modelo con capacidad de vision, si bien los ficheros mmproj no se incluyen en este repositorio sino en el repositorio de cuantizaciones estaticas.

La relevancia de esta publicacion reside en que ofrece una bateria muy amplia de cuantizaciones GGUF con calibracion imatrix (desde IQ1_S de 3,1 GB hasta Q6_K de 7,7 GB), lo que permite ejecutar un modelo de ~9 B en hardware de consumo con distintos compromisos de calidad y velocidad. El modelo cubre cuatro idiomas: ingles, serbio, croata y bosnio, lo que lo hace especialmente interesante para aplicaciones en el ambito serbocroata. La licencia es Apache 2.0, lo que facilita el uso comercial.

El repositorio acumula 3.394 descargas y un total de 114,7 GB de artefactos, coherente con la cantidad de variantes publicadas (mas de 25 ficheros GGUF). No se dispone de informacion sobre la longitud de contexto, el numero de tokens de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun etiquetas); detalles no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en), serbio (sr), croata (hr), bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors no se distribuye en este repositorio |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es M1n1A1/MiniAI-Quata2-9b, con etiquetas que lo asocian a Qwen 3.5, razonamiento, tool calling y agentes. El pipeline declarado en el Hub es "reinforcement-learning" y las etiquetas incluyen "grpo" y "reinforcement-learning", lo que sugiere que el ajuste final se realizo mediante GRPO, una variante de optimizacion de politica que estima ventajas relativas dentro de grupos de respuestas generadas, habitual en el entrenamiento de modelos de razonamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

La model card del repositorio cuantizado no describe la arquitectura interna del modelo original; solo indica que es un modelo con capacidad de vision ("This is a vision model") y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas (mradermacher/MiniAI-Quata2-9b-GGUF). Las cuantizaciones i1 se generan con calibracion imatrix, un metodo que pondera la importancia de cada tensor durante la cuantizacion para reducir la perdida de calidad en bitrates bajos. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, serbio, croata y bosnio.
- Razonamiento explicito, segun las etiquetas "reasoning" del modelo (la model card no detalla si emplea etiquetas think).
- Tool calling / function calling, segun las etiquetas "tool-calling".
- Soporte para agentes y razonamiento multi-paso, segun las etiquetas "agents".
- Capacidad de vision declarada por el cuantizador, condicionada a usar los ficheros mmproj del repositorio de cuantizaciones estaticas.
- Ajuste mediante aprendizaje por refuerzo (GRPO), orientado a mejorar el razonamiento y el seguimiento de instrucciones.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (en, sr, hr, bs); no se declara soporte de espanol.

## Casos de uso

- Atencion al cliente en serbocroata: el modelo cubre serbio, croata y bosnio, por lo que puede gestionar conversaciones multi-turno en estos idiomas en mercados de los Balcanes occidentales, con la ventaja de una licencia Apache 2.0 que permite despliegue comercial sin restricciones de atribucion adicionales.
- Agentes con tool calling: las etiquetas "tool-calling" y "agents" indican que el modelo esta preparado para invocar funciones externas; puede integrarse en pipelines que consulten APIs, bases de datos o servicios internos mediante esquemas JSON.
- Razonamiento asistido en entornos con recursos limitados: al disponer de cuantizaciones desde 3,1 GB (IQ1_S) hasta 7,7 GB (Q6_K), es posible desplegar el modelo en estaciones de trabajo sin GPU dedicada o en GPUs de consumo, sacrificando calidad en las variantes mas pequenas.
- Generacion de codigo y tareas tecnicas en ingles: aunque no se publican benchmarks, el modelo esta etiquetado para razonamiento y tool calling, lo que lo hace candidato para asistentes de programacion en ingles dentro de un flujo con verificacion humana.
- Procesamiento de documentos con vision: si se emplean los ficheros mmproj del repositorio estatico, el modelo puede abordar tareas de comprension de imagenes y documentos escaneados, util en digitalizacion de formularios o extraccion de informacion.
- Despliegue local con Ollama o llama.cpp: el formato GGUF y la disponibilidad de imatrix permiten ejecutar el modelo en portatiles y equipos de sobremesa mediante llama.cpp, Ollama o LM Studio, con la variante Q4_K_M (5,9 GB) como opcion equilibrada recomendada por el cuantizador.
- Evaluacion de modelos de razonamiento en investigacion: el pipeline de reinforcement learning y las etiquetas GRPO lo convierten en un candidato para experimentos academicos sobre tecnicas de RL aplicadas a modelos de ~9 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1-3,9 GB para cuantizaciones IQ1/IQ2; 4,5-5,3 GB para Q3/IQ3; 5,5-6,1 GB para Q4/IQ4; 6,6-7,7 GB para Q5/Q6. Hay que sumar el espacio del contexto KV cache, que depende de la longitud de contexto (no disponible) y del backend.
- GPU recomendadas: para las cuantizaciones Q4_K_M o superiores, una GPU con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) es suficiente; para Q6_K se recomienda 10-12 GB (RTX 3080, RTX 4070 Ti). En entornos de servidor, A100, H100 o L40S ofrecen margen sobrado y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; las variantes IQ1/IQ2 pueden ejecutarse incluso en GPUs de 4-6 GB o en modo CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI serian opciones, pero no se distribuyen en este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de ~9 B con soporte de tool calling y agentes, donde habitualmente compiten modelos como Qwen 3 (8 B), Llama 3.1 (8 B) o Gemma 2 (9 B), pero no se han encontrado datos que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniAI-Quata2-9b-i1-GGUF | ~9,2 B | No disponible | Apache 2.0 | GGUF (este repo) |
| Alternativas de ~8-9 B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo; al estar entrenado principalmente en ingles y lenguas serbocroatas, es previsible un sesgo cultural hacia esos idiomas y una cobertura limitada del espanol.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en tareas de razonamiento y tool calling conviene validar las salidas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte multilingue se limita a en, sr, hr y bs.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no hay clausulas de uso aceptable adicionales en la informacion disponible.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio cuantizador las etiqueta como "for the desperate" o "very low quality".
- La capacidad de vision requiere ficheros mmproj que no estan en este repositorio, sino en el de cuantizaciones estaticas; sin ellos, el modelo funciona solo como modelo de texto.
- El repositorio no incluye el modelo base en safetensors; para usar transformers con pesos completos hay que acudir a M1n1A1/MiniAI-Quata2-9b.
- No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion, lo que dificulta evaluar riesgos de seguridad y sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniAI-Quata2-9b-i1-GGUF
- Modelo base: https://huggingface.co/M1n1A1/MiniAI-Quata2-9b
- Cuantizaciones estaticas (incluye mmproj si existen): https://huggingface.co/mradermacher/MiniAI-Quata2-9b-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#MiniAI-Quata2-9b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
