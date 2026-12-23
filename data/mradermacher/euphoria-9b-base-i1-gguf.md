# mradermacher/Euphoria-9B-Base-i1-GGUF

## Resumen

Euphoria-9B-Base-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo base ProjectEuphoria/Euphoria-9B-Base, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) orientado a escritura creativa y ajustado mediante continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M. La cuantizacion la publica mradermacher, un autor conocido en el ecosistema de Hugging Face por distribuir versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo resuelve el problema de ejecutar un LLM de ~9B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con ficheros que van desde 3,0 GB (IQ1_S) hasta 7,5 GB (Q6_K). Al tratarse de una variante "i1" (weighted/imatrix quants), las cuantizaciones de baja precision se benefician de una matriz de importancia calculada sobre el propio modelo, lo que reduce la perdida de calidad respecto a cuantizaciones estaticas del mismo tamano.

Es relevante ahora porque permite desplegar un modelo especializado en generacion creativa en ingles en GPU consumer (por ejemplo, una RTX 4090 o incluso GPUs de 8 GB con cuantizaciones Q4) usando llama.cpp, Ollama o servidores compatibles con la API de OpenAI, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; modelo base de 8.953.803.264 parametros) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors segun metadatos del Hub |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de GQA, etc.); solo se confirma que es un modelo de 8.953.803.264 parametros y que el repositorio usa la libreria transformers. El modelo base ProjectEuphoria/Euphoria-9B-Base fue sometido a continued pretraining sobre ProjectEuphoria/Euphoria-Writing-Corpus-70M, un corpus de 70 millones de tokens orientado a escritura creativa, segun los metadatos de la model card.

El repositorio que nos ocupa no entrena el modelo, sino que publica cuantizaciones GGUF generadas con el metodo imatrix (weighted quants) de mradermacher. La model card indica que es un modelo de vision y que los posibles ficheros mmproj se encuentran en el repositorio estatico hermano (Euphoria-9B-Base-GGUF), aunque no se confirma que existan tales ficheros para este modelo. No se dispone de informacion sobre datos de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto en ingles, con especializacion declarada en escritura creativa (creative-writing) y continued pretraining sobre un corpus literario.
- Modo conversacional: la etiqueta "conversational" aparece en los metadatos del Hub.
- Compatibilidad con endpoints (endpoints_compatible), lo que permite servir el modelo con APIs compatibles con OpenAI.
- Capacidad de vision: la model card afirma que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio y no se confirma su disponibilidad.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- Multilingue: limitado a ingles segun el campo language.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo ha recibido continued pretraining sobre un corpus de escritura creativa de 70M de tokens, por lo que es adecuado para continuar textos, redactar relatos y generar dialogos en ingles con un estilo consistente.
- Asistente de escritura local en equipos sin GPU dedicada: las cuantizaciones IQ3/IQ4 (4,1 a 5,8 GB) permiten ejecutar el modelo en CPU con llama.cpp o en GPUs de 6-8 GB, ofreciendo generacion de texto sin conexion y sin coste de API.
- Prototipado de chatbots conversacionales en ingles: la etiqueta conversational y la compatibilidad con endpoints permiten desplegarlo tras una API compatible con OpenAI para pruebas de concepto.
- Generacion de guiones y copy creativo en pipelines de contenido: se puede integrar en un servidor llama.cpp y llamar por HTTP para producir borradores de articulos, descripciones o guiones a partir de prompts.
- Experimentacion academica con cuantizaciones imatrix: el repositorio incluye el fichero imatrix (0,1 GB) y 24 variantes de cuantizacion, lo que permite estudiar la relacion entre bits por peso y calidad de generacion en un modelo de ~9B.
- Evaluacion de modelos de escritura creativa en entornos aislados: al ser GGUF y ejecutable en local, encaja en laboratorios con requisitos de privacidad donde no se pueden enviar prompts a servicios externos.
- Fine-tuning posterior sobre el modelo base: aunque este repositorio solo contiene GGUF, el modelo base ProjectEuphoria/Euphoria-9B-Base puede usarse en transformers para ajuste con LoRA y luego cuantizarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,0 GB (IQ1_S) y 7,5 GB (Q6_K) solo para los pesos; hay que sumar el espacio de la cache KV, que depende de la longitud de contexto (no disponible) y del numero de capas.
- Cuantizaciones recomendadas por el autor: Q4_K_M (5,8 GB, "fast, recommended") y Q4_K_S (5,5 GB, "optimal size/speed/quality"); Q6_K (7,5 GB) se describe como "practically like static Q6_K".
- GPU recomendadas: RTX 4090 (24 GB) ejecuta sin problemas cualquier cuantizacion con contexto amplio; RTX 3090/4080 (16-24 GB) tambien; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) pueden ejecutar Q4_K_M o Q5_K_M con contexto moderado; GPUs de 6 GB solo admiten cuantizaciones IQ3 o Q3.
- En consumer GPU: si, el modelo cabe en GPUs de 8 GB o superiores con cuantizaciones de 4-5 bits; las cuantizaciones IQ1/IQ2 (3,0-4,0 GB) permiten incluso GPUs de 4 GB, con la perdida de calidad que el propio autor advierte ("for the desperate", "very low quality").
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con la API de OpenAI (por la etiqueta endpoints_compatible), y en general cualquier runtime que soporte GGUF. No se indica soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se compara con otros modelos de ~9B en formato GGUF, pero sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-9B-Base-i1-GGUF | ~8,95B | no disponible | no disponible | GGUF (imatrix) | Especializado en escritura creativa, solo ingles |
| Modelos GGUF de ~8-9B de la familia Llama/Mistral/Qwen | ~7-9B | 8K-128K segun modelo | varian (Llama, Apache 2.0, etc.) | GGUF | Alternativas generalistas; no disponibles en la informacion de esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado principalmente en ingles y sobre un corpus de escritura creativa, es probable que refleje los sesgos de dicho corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo base sin alineamiento documentado (no se menciona RLHF/DPO), el riesgo de generar contenido factual incorrecto es relevante en usos no creativos.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; no debe asumirse uso comercial permitido sin verificar la licencia del modelo base ProjectEuphoria/Euphoria-9B-Base.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 tienen calidad degradada segun el propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. La afirmacion de que es un modelo de vision no esta respaldada por ficheros mmproj en este repositorio. El repo ocupa 112,0 GB por incluir todas las variantes, por lo que conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-9B-Base-i1-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-9B-Base-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Euphoria-9B-Base-i1-GGUF
- Dataset de entrenamiento: ProjectEuphoria/Euphoria-Writing-Corpus-70M (referenciado en metadatos; URL no proporcionada)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
