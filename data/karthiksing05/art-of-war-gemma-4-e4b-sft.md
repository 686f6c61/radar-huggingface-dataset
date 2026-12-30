# karthiksing05/art-of-war-gemma-4-e4b-sft

## Resumen

art-of-war-gemma-4-e4b-sft es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario karthiksing05. Su proposito es responder a preguntas cotidianas sobre decisiones personales devolviendo pasajes literales de la traduccion al ingles de Lionel Giles (1910) de "El arte de la guerra" de Sun Tzu. El adaptador se entreno con 2.239 preguntas distintas y selecciona la epoca 2 del SFT por validacion.

El proyecto forma parte de "Syn Tzu", una aplicacion que combina busqueda documental con el adaptador para garantizar que las respuestas sean extractos verificados del corpus, no generaciones libres. Esta restriccion es parte de la aplicacion, no del adaptador en si, y la model card advierte de que llamar a una API de generacion sin restricciones puede producir citas inventadas.

El modelo es relevante como ejemplo de ajuste fino pequeno y especializado (2.850.816 parametros entrenables) sobre un modelo de la familia Gemma 4, con un enfoque de evaluacion centrado en la fidelidad textual de los extractos. El repositorio no tiene descargas ni likes en el momento de la consulta y su licencia no aparece declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 4 E4B IT) |
| Parametros totales | 2.850.816 parametros entrenables en el adaptador (rango 16, alpha 32); parametros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenado en 4-bit NF4; cuantizaciones de inferencia publicadas: no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (la model card indica que el modelo base se publica bajo Apache 2.0) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de query y output de las ultimas 18 capas de texto del modelo Gemma 4 E4B IT. El entrenamiento se realizo en dos epocas de ajuste supervisado con 2.239 preguntas distintas; cada respuesta de entrenamiento es un extracto exacto del corpus de versos de la traduccion de Giles. Se emplearon tres formatos de prompt: pregunta directa, instruccion breve y una lista de ocho opciones.

La generacion de datos de entrenamiento utilizo Gemma 4 26B A4B IT como generador y Gemma 4 31B IT como evaluador, ambos de la misma familia que el modelo base. El conjunto de validacion consta de 687 casos y la seleccion de la epoca se hace por aciertos de referencia entre los ocho resultados de busqueda tras reranking, con desempate por aciertos sin ayuda y por numero de extractos exactos. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto en ingles orientada a recomendar pasajes concretos de "El arte de la guerra" ante preguntas cotidianas.
- Respuesta en forma de extracto literal verificado contra el corpus cuando se usa dentro de la aplicacion restringida incluida en el proyecto.
- Acepta tres formatos de entrada: pregunta directa, instruccion corta y lista de ocho opciones.
- Capacidades del modelo base (razonamiento, codigo, tool calling, multimodalidad, agentes): no documentadas para este adaptador en la informacion disponible.
- Soporte multilingue: no; solo ingles.
- Capacidad especial: emision de citas textuales con constraint de pasaje en el pipeline de la demo; fuera de el, no hay garantia de extraccion.

## Casos de uso

- Reflexion personal guiada: el usuario plantea una decision cotidiana (por ejemplo, responder a una ofensa) y el sistema devuelve un verso verificado del corpus para interpretarlo; el adaptador proporciona el mapeo pregunta-verso y la demo impone la verificacion.
- Busqueda semantica sobre literatura clasica: integrado en un pipeline de recuperacion con reranking, el adaptador puede reordenar o seleccionar pasajes relevantes de un corpus cerrado de 2.239 ejemplos de entrenamiento y 687 de validacion.
- Generacion de contenidos educativos: para fichas o articulos sobre Sun Tzu que requieran citas exactas y trazables de la traduccion de Giles, el adaptador evita parafrasis no verificadas siempre que se use con el constraint de pasaje.
- Chatbots tematicos con respaldo documental: en una aplicacion conversacional de nicho (filosofia, estrategia) donde las respuestas deban ser extractos comprobables y no texto libre, el adaptador reduce el riesgo de citas inventadas respecto a llamadas no restringidas al modelo base.
- Prototipos de evaluacion de tecnicas SFT con PEFT: el repositorio incluye codigo de entrenamiento, dataset y notebook de Colab, por lo que sirve como referencia reproducible para estudiar LoRA de bajo rango sobre modelos Gemma 4 con corpus cerrado.
- Investigacion sobre atribucion y grounding: el esquema de validacion (aciertos de referencia, extractos exactos, flags de enmarcado) es un punto de partida para medir fidelidad textual de modelos pequenos en tareas de citacion.

## Benchmarks y rendimiento

Resultados de validacion del propio proyecto (687 casos; la metrica principal es aciertos de referencia entre los ocho resultados de busqueda tras reranking):

| Fase | Verso exacto sin ayuda | Acierto de referencia sin ayuda | Busqueda sola | Acierto de referencia tras reranking | Flags de enmarcado |
|---|---:|---:|---:|---:|---:|
| base | 20 | 0 | 139 | 81 | 2 |
| sft1 | 568 | 10 | 139 | 163 | 0 |
| sft2 | 583 | 15 | 139 | 177 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte de que las etiquetas de referencia pueden omitir respuestas alternativas validas y que las descripciones de busqueda se escribieron tras ver el benchmark, por lo que la prueba con recuperacion es diagnostica.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El procedimiento de la model card descarga dependencias de entrenamiento en 4-bit y los pesos del base; en la practica se recomienda una GPU de Colab.
- GPU recomendadas: no especificadas. La model card indica "Use a Colab GPU" para la demo, sin identificar modelo concreto.
- GPU de consumo: no disponible; al no declararse el tamano total del modelo base E4B ultraefico ni la cuantizacion de inferencia publicada, no puede confirmarse.
- Opciones de despliegue: libreria peft sobre el modelo base google/gemma-4-E4B-it; el proyecto incluye requirements.txt, demo.ipynb y codigo de entrenamiento en el dataset karthiksing05/art-of-war-giles. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| art-of-war-gemma-4-e4b-sft (adaptador) | 2.850.816 entrenables sobre Gemma 4 E4B IT | no disponible | 583 versos exactos y 177 aciertos de referencia tras reranking en 687 casos (sft2) | no disponible (base Apache 2.0) | Hugging Face, demo en Colab, Space Syn Tzu |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 20 versos exactos y 81 aciertos de referencia tras reranking en 687 casos | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de citas literarias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de la misma tematica en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que una API de generacion sin restricciones puede producir citas fabricadas, pasajes irrelevantes o comentario libre. La garantia de extracto verificado depende del constraint de la aplicacion, no del adaptador.
- Ambito cerrado: el modelo esta ajustado para responder con pasajes del corpus de Giles (1910); fuera de ese dominio no hay evidencia de calidad.
- Idioma: solo ingles.
- Sesgos y tono: las imagenes militares del texto pueden resultar duras; la model card desaconseja su uso en emergencias o como consejo profesional.
- Metricas de referencia incompletas: las etiquetas de validacion pueden omitir respuestas alternativas validas; el benchmark de recuperacion se diseno tras ver los datos.
- Rendimiento en secciones no vistas limitado por la recuperacion, segun la model card.
- Licencia del adaptador no declarada; cualquier uso comercial requiere verificar los terminos del modelo base (Apache 2.0) y la atribucion y licencia propia del dataset de preguntas de la comunidad.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, sin revision externa documentada.
- Tamano del repositorio 0.0 GB: los pesos del adaptador son muy pequenos y requieren descargar el modelo base para su uso.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/karthiksing05/art-of-war-giles
- Dataset de persona y resultados: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Space Syn Tzu: https://huggingface.co/spaces/karthiksing05/syn-tzu
- Proyecto Syn Tzu en Hugging Face: https://huggingface.co/karthiksing05/syn-tzu
- Repositorio GitHub: https://github.com/karthiksing05/syn-tzu
- Notebook de demo: demo.ipynb (referenciado en la model card)
- Atribucion de preguntas: ATTRIBUTION.md (referenciado en la model card)
