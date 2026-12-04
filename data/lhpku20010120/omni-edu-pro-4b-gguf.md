# lhpku20010120/Omni-Edu-Pro-4B-GGUF

## Resumen

Omni-Edu-Pro-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Omni-Edu-Pro-4B, publicado por el usuario lhpku20010120. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a tareas educativas y con capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text). La version GGUF esta pensada para su ejecucion local mediante llama.cpp, lo que permite desplegarlo en hardware de consumo sin necesidad de GPU de datacenter.

El modelo base es Omni-Edu-Pro-4B, del mismo autor, y esta conversion incluye cuatro niveles de cuantizacion (BF16, Q8_0, Q6_K y Q4_K_M) junto con un proyector multimodal independiente en F16 que da soporte a la entrada de imagenes. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos derivados.

Su relevancia actual radica en que ofrece capacidades multimodales en un tamano contenido (2,52 GiB en Q4_K_M) ejecutable en CPU o en GPUs de gama media, lo que lo hace atractivo para prototipos educativos, tutoria automatizada y procesamiento de material didactico con imagenes. La informacion publica sobre arquitectura interna, datos de entrenamiento y benchmarks es, sin embargo, muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal segun pipeline image-text-to-text) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | BF16 (7,85 GiB), Q8_0 (4,17 GiB), Q6_K (3,23 GiB), Q4_K_M (2,52 GiB); proyector multimodal F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Omni-Edu-Pro-4B. Por el pipeline declarado (image-text-to-text) y la presencia de un fichero de proyector multimodal (`mmproj-OmniEdu-Pro-4B-F16.gguf`), se trata de un modelo de lenguaje con un adaptador de vision que proyecta representaciones de imagen al espacio del modelo de texto, siguiendo el esquema habitual en llama.cpp para modelos multimodales. El tamano de 4,2 mil millones de parametros sugiere un transformer denso de escala pequena-media.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La unica informacion de entrenamiento implicita es la orientacion educativa del modelo, reflejada en la etiqueta `education`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de entradas de imagen y texto combinados (image-text-to-text), con soporte para preguntas sobre imagenes.
- Enfoque declarado en aplicaciones educativas (tag `education`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en clientes que hablan el protocolo `/v1`.
- Ejecucion local mediante llama.cpp y llama-server.
- Soporte de modo razonamiento configurable (la orden de ejemplo incluye `--reasoning off`, lo que implica que el modelo puede tener un modo de razonamiento activable).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Tutoria educativa automatizada: el modelo puede mantener conversaciones de apoyo al estudiante y responder preguntas sobre contenidos, con la ventaja de ejecutarse localmente en Q4_K_M (2,52 GiB) sin depender de servicios en la nube, lo que facilita el cumplimiento de privacidad en entornos escolares.
- Analisis de material didactico con imagenes: gracias al proyector multimodal, puede recibir fotografias de ejercicios, diagramas o pizarras y generar explicaciones o resolver problemas a partir de la imagen.
- Asistente de estudio en dispositivos de gama media: al caber en CPU y en GPUs de consumo, permite desplegar un asistente multimodal en portatiles o mini-PC para estudiantes sin acceso a hardware especializado.
- Prototipado rapido de aplicaciones educativas: la compatibilidad con endpoints OpenAI y llama-server permite conectarlo a clientes como Cherry Studio o integrarlo en backends propios con cambios minimos de codigo.
- Generacion de preguntas y material de evaluacion: el modelo puede redactar cuestionarios, resumenes y explicaciones a partir de apuntes o imagenes de libros de texto.
- Despliegue en entornos con restricciones de red: al ser un modelo local con licencia Apache 2.0, puede instalarse en aulas o laboratorios sin conexion a internet y sin costes por token.
- Experimentacion e investigacion en multimodalidad de bajo coste: sirve como base para fine-tuning o para comparar el comportamiento de modelos multimodales pequenos en tareas educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5-3 GiB con Q4_K_M, 3,2-3,7 GiB con Q6_K, 4,2-4,7 GiB con Q8_0 y 7,9-8,5 GiB con BF16, sumando el proyector multimodal F16 y el contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M (por ejemplo, RTX 3050, RTX 4060, GTX 1660). Para BF16 se recomienda una GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones de 4-6 bits; en CPU funciona en Q4_K_M con RAM suficiente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), y cualquier frontend compatible con la API OpenAI. No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas conocidas de tamano y categoria similares, marcando los datos no verificados.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Omni-Edu-Pro-4B-GGUF | 4,2 B | no disponible | Si (image-text-to-text) | Apache 2.0 | Si |
| Qwen2.5-VL-3B | 3 B aprox. | 32k aprox. (no verificado) | Si | Apache 2.0 (variantes) | Si |
| Phi-3.5-vision | 4,2 B | 128k aprox. (no verificado) | Si | MIT (no verificado) | Parcial |
| Llama 3.2 3B | 3,2 B | 128k | No (solo texto) | Llama Community License | Si |

Los datos de los modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus fichas oficiales antes de usarse en produccion.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al ser un modelo pequeno y de autoria individual, no hay garantias de evaluacion de sesgos.
- Riesgo de alucinacion elevado en un modelo de 4,2 B, especialmente en tareas de razonamiento complejo o matematicas; no se han publicado benchmarks que lo cuantifiquen.
- Idiomas soportados no declarados; no hay garantia de calidad en castellano ni en otros idiomas distintos del que se uso en el entrenamiento.
- Longitud de contexto no documentada; el ejemplo de ejecucion usa 8192 tokens, pero no se confirma el maximo real del modelo.
- La model card no documenta el proceso de entrenamiento ni la procedencia de los datos, lo que dificulta evaluar su calidad y posibles problemas de derechos de autor en el dataset.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el fichero NOTICE incluido en el repositorio.
- El repositorio tiene 0 likes y una unica autoria; no hay evidencia de validacion por parte de la comunidad ni de terceros independientes.
- Para usar la entrada de imagen es imprescindible descargar y cargar el fichero `mmproj-OmniEdu-Pro-4B-F16.gguf`; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/lhpku20010120/Omni-Edu-Pro-4B-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-4B
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Cherry Studio (cliente compatible): https://cherry-ai.com
