# mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Abliterated-GGUF es la version cuantizada en formato GGUF de Aion-1.0-Instruct-2.3B-Abliterated, un modelo de lenguaje de 2.288 millones de parametros (~2,3B) afinado para instrucciones y conversacion. La cuantizacion la realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, a partir del modelo base publicado por OpenIntelligenceNet. La variante "Abliterated" indica que se ha aplicado una tecnica de "abliteration" para eliminar o reducir los mecanismos de rechazo del modelo, dando lugar a un modelo "uncensored".

El modelo esta disenado para generacion de texto y conversacion en ingles, con un enfoque en despliegue ligero y ejecucion en CPU (la etiqueta "cpu-friendly" aparece en la model card). Su tamano reducido (~2,3B parametros) y las cuantizaciones disponibles desde Q2_K (1,1 GB) hasta f16 (4,7 GB) lo hacen adecuado para entornos con recursos limitados, incluyendo portatiles y servidores sin GPU dedicada. La licencia MIT facilita su uso comercial y modificacion.

Es relevante ahora porque representa una opcion practica para desarrolladores que necesitan un modelo conversacional pequeno, sin filtros de contenido, ejecutable localmente y con multiples niveles de cuantizacion para ajustar el equilibrio entre calidad y consumo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; no disponible) |
| Parametros totales | 2.288.831.488 (~2,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer de ~2,3B parametros. No se especifican el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), ni la composicion del dataset de entrenamiento. Tampoco se documentan el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento.

La innovacion destacable de esta variante es la "abliteration", una tecnica que identifica y elimina las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, produciendo un modelo que responde a practicamente cualquier peticion sin filtrar contenido. Esta tecnica se aplica sobre el modelo Instruct original de OpenIntelligenceNet. La cuantizacion GGUF la realiza mradermacher empleando su pipeline estandar (quantize_version 2, con cuantizaciones estaticas y versiones i1/imatrix disponibles en un repositorio separado).

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (etiqueta "conversational").
- Seguimiento de instrucciones (variante Instruct).
- Modo "uncensored" gracias a la abliteration: responde a peticiones que modelos alineados rechazarian.
- Ejecucion en CPU y entornos de bajos recursos (etiqueta "cpu-friendly").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con la libreria transformers.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: solo ingles segun los metadatos disponibles.

## Casos de uso

- Generacion de texto en local sin GPU: el modelo puede ejecutarse con llama.cpp u Ollama en portatiles o servidores sin GPU usando cuantizaciones Q4_K_M (1,6 GB) o Q5_K_M (1,8 GB), ofreciendo un asistente conversacional offline.
- Prototipado rapido de chatbots: al ser un modelo pequeno con licencia MIT, permite iterar sobre prompts y flujos conversacionales en entornos de desarrollo con recursos limitados antes de escalar a modelos mayores.
- Investigacion sobre alineamiento y censura: la variante abliterated sirve como caso de estudio para comparar el comportamiento de un modelo con y sin mecanismos de rechazo, analizando que cambia en las respuestas.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos donde se requiere libertad creativa sin las restricciones tipicas de modelos comerciales.
- Educacion y demostraciones de IA local: por su tamano y licencia permisiva, es adecuado para talleres, cursos y demos de inferencia local en CPU con llama.cpp.
- Integracion en pipelines de texto por lotes: procesamiento de grandes volumenes de texto (resumenes, reformulaciones) en servidores CPU donde el coste de GPU no esta justificado.
- Base para fine-tuning ligero: al ser pequeno y con licencia MIT, puede ajustarse con LoRA en una unica GPU consumer para tareas especificas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~1,1 GB en Q2_K hasta ~4,7 GB en f16, mas overhead de contexto y KV cache (variable segun longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4090) puede ejecutar las cuantizaciones Q4/Q5 con holgura. En A100/H100 el modelo es sobredimensionado para la GPU pero funciona sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU (etiqueta "cpu-friendly").
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y compatibilidad con endpoints (etiqueta "endpoints_compatible"). Para el modelo base en transformers: vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Abliterated-GGUF | ~2,3B | No disponible | MIT | GGUF en HF (mradermacher) | Variante uncensored, cuantizaciones multiples |
| Llama 3.2 3B Instruct | ~3,2B | 128K | Llama 3.2 Community License | GGUF, safetensors | Modelo alineado, multilingue, mayor contexto |
| Qwen2.5 3B Instruct | ~3,1B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo y matematicas |
| Phi-3.5-mini Instruct | ~3,8B | 128K | MIT | GGUF, safetensors | Buen razonamiento, licencia permisiva |

Nota: los datos de contexto y rendimiento de los modelos comparables son orientativos y no provienen de la informacion proporcionada en esta ficha; se incluyen como referencia de categoria. No hay benchmarks publicados del modelo Aion en la informacion disponible para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo pequeno entrenado en ingles y sin alineamiento (abliterated), es probable que presente sesgos de genero, raza y culturales, y que reproduzca contenido problematico.
- Riesgo de alucinacion: alto, como en modelos de este tamano; no hay datos de evaluacion de factualidad.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion sin restricciones significativas, pero la ausencia de filtros de seguridad traslada al desarrollador toda la responsabilidad sobre el contenido generado.
- Caveat para produccion: el modelo es "uncensored" por diseno (abliteration); en aplicaciones orientadas al publico sera necesario aplicar filtros propios de entrada y salida para cumplir con politicas de contenido y requisitos regulatorios. Ademas, al ser un modelo de ~2,3B, su calidad en tareas complejas (razonamiento, codigo, matematicas) sera inferior a la de modelos mayores; no se han publicado benchmarks que lo confirmen.
- La model card no documenta la longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Aion-1.0-Instruct-2.3B-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos a mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
