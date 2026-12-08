# mradermacher/RollMind-v2-4b-i1-GGUF

## Resumen

RollMind-v2-4b es un modelo de lenguaje fine-tuneado a partir de una base Gemma (etiquetada como "gemma4" en los metadatos) y especializado en dominios de rol de mesa: Dungeons & Dragons (D&D), D&D 2024 y juegos de tablero en general. Lo desarrolla el usuario ostamand, y la version aqui descrita es una cuantizacion GGUF con imatrix publicada por mradermacher, un conocido cuantizador de la comunidad. El modelo resuelve el problema de disponer de un asistente conversacional afinado para narrativa de partidas, generacion de encuentros, reglas y contenido de rol, en lugar de un LLM generico.

La relevancia de esta ficha radica en que empaqueta un modelo de aproximadamente 7,46 mil millones de parametros reales (segun el recuento de safetensors) en una amplia gama de cuantizaciones GGUF, desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB, lo que permite ejecutarlo en hardware de consumo. La model card original esta muy escasamente documentada: no detalla contexto, datos de entrenamiento ni benchmarks, por lo que buena parte de las especificaciones tecnicas quedan como "no disponible".

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar las condiciones de la base Gemma subyacente. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma, etiquetada "gemma4" en metadatos); detalles no disponibles |
| Parametros totales | 7.463.013.674 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix); tambien existen quants estaticos en el repo hermano |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer derivado de una base Gemma (el tag "gemma4" sugiere una generacion de Gemma, si bien no se especifica la version exacta). El modelo base es ostamand/RollMind-v2-4b, un fine-tune orientado a dominios de rol de mesa (D&D, D&D 2024, RPG, tabletop). No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La contribucion tecnica de esta publicacion concreta es la cuantizacion con imatrix (importance matrix) realizada por mradermacher, que genera una matriz de importancia a partir de datos de calibracion para mejorar la calidad de las cuantizaciones de baja precision. La model card indica que se trata de un modelo de vision, de modo que los ficheros mmproj (proyector multimodal), si existen, se alojan en el repositorio estatico hermano y no en este. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional orientada a narrativa de rol de mesa (D&D, D&D 2024, RPG).
- Asistencia en reglas de juego, creacion de personajes, encuentros y tramas.
- Capacidad multimodal potencial (la model card lo etiqueta como modelo de vision; los ficheros mmproj, si los hay, estan en el repositorio estatico).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial (thinking mode, audio): no disponible.

## Casos de uso

- Asistente de mesa para partidas de D&D: el modelo puede generar descripciones de escenas, dialogos de PNJ y respuestas a acciones de los jugadores, gracias a su fine-tune especifico en dominios de rol.
- Generacion de encuentros y contenido de campaña: util para crear tablas de encuentros, objetos magicos y tramas coherentes con las reglas de D&D 2024.
- Herramienta de apoyo al dungeon master: consulta de reglas y aclaraciones mecanicas en conversaciones multi-turno durante la partida.
- Creacion de personajes y trasfondos: generacion de hojas de personaje, historias y motivaciones adaptadas al sistema de juego.
- Prototipado de videojuegos o aplicaciones de rol: integracion via GGUF en motores o backends locales para generar contenido dinamico sin dependencia de la nube.
- Despliegue local en hardware de consumo: al caber en cuantizaciones de 4-5 GB, permite ejecutar el asistente en un portatil o en una GPU de gama media para uso offline durante las partidas.
- Educacion y ocio interactivo: narracion de historias ramificadas o tutoria ludica de reglas para nuevos jugadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4-4,5 GB para cuantizaciones IQ1/IQ2, 4,6-5,5 GB para IQ3/IQ4, y 5,7-6,3 GB para Q5/Q6 (mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM para las cuantizaciones medias; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 o superiores; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y backends compatibles con GGUF; el modelo base soporta vLLM y transformers (segun tags), aunque para GGUF el camino natural es llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia cualitativa, se trata de un fine-tune de ~7,5 mil millones de parametros sobre base Gemma, especializado en rol de mesa; los modelos genericos de tamano similar (por ejemplo, Gemma o Mistral de ~7B) no estan afinados para este dominio, pero no se dispone de cifras para comparar parametros de rendimiento, contexto o benchmarks.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| RollMind-v2-4b (este) | ~7,46 B | no disponible | Apache 2.0 | Rol de mesa (D&D) |
| Alternativas genericas ~7B | no disponible | no disponible | variable | Proposito general |

## Limitaciones y advertencias

- La model card es muy escasa: no documenta contexto, datos de entrenamiento ni evaluacion, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion en reglas concretas de D&D o en mecanicas de juego; conviene verificar las respuestas con los manuales oficiales.
- Idioma limitado al ingles declarado; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; se recomienda IQ4_XS o superior para uso real.
- Aunque la licencia es Apache 2.0, la base Gemma puede tener condiciones adicionales; verificar los terminos de la licencia de Gemma antes de un uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre el comportamiento del modelo fuera del dominio de rol de mesa.
- El tag de "modelo de vision" no esta confirmado por ficheros mmproj en este repositorio; comprobar el repositorio estatico si se necesita multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RollMind-v2-4b-i1-GGUF
- Modelo base: https://huggingface.co/ostamand/RollMind-v2-4b
- Quants estaticos: https://huggingface.co/mradermacher/RollMind-v2-4b-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#RollMind-v2-4b-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
