# myaRyonosiku/Llama-Synapse-English-3D-v2

## Resumen

Llama-Synapse-English-3D-v2 es un modelo de investigacion de muy pequeno tamano (915.936 parametros en los metadatos del Hub; 845.740 parametros reales segun la model card, excluyendo la sonda y los buffers fijos) publicado por el usuario myaRyonosiku. No es un modelo de lenguaje de proposito general: combina un backbone GRU con una capa de memoria espacial de 1.000 sitios en forma de cubo, disenada para probar si una red pequena puede mantener el seguimiento de una eleccion cuando se intercambia el orden de dos opciones en una pregunta (por ejemplo, "cafe o te" frente a "te o cafe").

El modelo se distribuye como checkpoint de PyTorch en formato safetensors, con arquitectura personalizada y enrutamiento dinamico, y funciona en CPU con inferencia offline. Su relevancia es exclusivamente academica y experimental: sirve como banco de pruebas para estudiar memoria espacial, enrutamiento de senales y tareas de seleccion contextual en redes pequenas, no como sustituto de un LLM.

La ficha se basa unicamente en la informacion disponible en el Hub y en la model card; muchos datos tipicos de una ficha de modelo (contexto, cuantizaciones, benchmarks estandar) no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red personalizada: backbone GRU + capa de memoria espacial ("recall layer") con 1.000 sitios en cubo y enrutamiento dinamico |
| Parametros totales | 915.936 (metadatos del Hub); 845.740 segun la model card, excluyendo sonda y buffers fijos |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (tokenizador BPE a nivel de byte de 2.048 tokens; no se indica ventana de contexto del modelo) |
| Tipos de cuantizacion | No disponible (solo se distribuye checkpoint en punto flotante PyTorch/safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | No especificada para el codigo ni los pesos originales; la model card remite a los terminos de Llama 3.1 por la procedencia del tokenizador |
| Formato de pesos | safetensors (PyTorch); archivo de unos 3,74 MB incluyendo la sonda |

## Arquitectura y entrenamiento

El modelo combina un backbone recurrente GRU con una capa de memoria espacial denominada recall layer. Esta capa dispone de 1.000 sitios organizados en un cubo: 400 sitios "lentos" cercanos a las entradas y 600 sitios "mas rapidos". Cada sitio dirige una senal en funcion de la actividad entrante y de su propio estado, con siete enlaces locales y un enlace entre las dos regiones. La direccion de las senales cambia en tiempo de inferencia, y el checkpoint almacena un layout fijo seleccionado mediante experimentos de geometria en los que los sitios se movian por pares. Quedan excluidas las "camaras experimentales" y los "amplificadores de paso" de versiones posteriores. La version anterior usaba 100 sitios espaciales; esta v2 amplia a 1.000 y anade una capa de recall con un layout de 12 picos sobre los mismos identificadores de sitio.

El entrenamiento es muy reducido: dialogos cortos con 733 prompts creados por el autor, 80 prompts de desarrollo y 160 frases de respuesta; para el entrenamiento contextual, 72 pares de temas (16 de desarrollo y 32 de test). El tokenizador BPE a nivel de byte de 2.048 tokens proviene de un proyecto original que uso el dataset HuggingFaceTB Everyday Conversations (llama3.1-2k) y se construyo con Llama a partir de datos sinteticos de profesor; el nombre "Llama" del proyecto reconoce esa procedencia, pero no se incluyen pesos de Meta Llama. No hay informacion sobre RLHF, DPO ni otros metodos de alineacion. El entrenamiento se ejecuto en CPU local (cuatro hilos en un Intel Core i5-1334U con 16 GB de RAM); la etapa de backbone dinamico con semilla 713 tardo unos 85 segundos en diez epocas, sin contar entrenamiento inicial, entrenamiento de recall, busqueda de geometria y evaluacion. El computo total no se midio.

## Capacidades

- Clasificacion de temas en prompts individuales: 80 temas evaluados, con 72/80 (90,0 %) de acierto en el checkpoint distribuido y 88,1 % de media en dos ejecuciones (semillas 713 y 714).
- Seleccion contextual de tema: 244/256 (95,3 %) en el checkpoint distribuido y 93,6 % de media en dos ejecuciones.
- Seguimiento del orden de opciones: acierto del 90,6 % (116/128) cuando se evaluan ambas ordenaciones de un par de opciones; 87,1 % de media en dos ejecuciones.
- Generacion de respuestas: el 85,2 % (218/256) de las respuestas generadas coincide con una frase aceptada del tema previsto; 86,5 % de media en dos ejecuciones.
- Sonda de memoria de color: tras 24 mensajes intermedios, 45,2 % (conjunto A) y 38,1 % (conjunto B) de acierto en identificar el primer color; el azar es del 12,5 %. Se trata de una sonda lineal separada sobre el estado final de memoria, no de una capacidad demostrada del generador de dialogo.
- Inferencia en CPU y modo offline mediante un script PyTorch propio (`synapse_v2.py`), con rutas separadas para prompt unico (solo backbone) y para contexto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking". No hay etiquetas think mencionadas.

## Casos de uso

- Investigacion academica sobre memoria espacial: el modelo sirve para reproducir y extender experimentos de layout de sitios (cubo de 1.000 sitios, 400 lentos y 600 rapidos) y medir su efecto en tareas de seleccion contextual con el comando `--evaluate`.
- Estudio de enrutamiento dinamico en redes pequenas: permite analizar como cambian las direcciones de senal en inferencia y como se selecciona un tema u opcion segun el contexto, con un coste de computo trivial en CPU.
- Banco de pruebas para tareas de "primer elemento recordado": la sonda de color tras 24 mensajes intermedios es un protocolo acotado y reproducible para comparar arquitecturas de memoria en una tarea con azar conocido (12,5 %).
- Experimentos de tokenizacion BPE a nivel de byte en ingles: el tokenizador de 2.048 tokens procedente de Everyday Conversations permite estudiar el efecto de un vocabulario minimo en dialogos cortos.
- Docencia y prototipado en CPU: con unos 3,74 MB de checkpoint y ejecucion en un Intel Core i5-1334U, es util para demostrar pipelines de inferencia PyTorch offline, sin GPU y sin dependencias de servicios en la nube.
- Reproduccion de resultados con control de semillas: el checkpoint usa la semilla 713 y la model card documenta la media con la semilla 714, lo que permite reproducir discrepancias entre ejecuciones en tareas de clasificacion y seleccion de opcion.

## Benchmarks y rendimiento

Resultados publicados en la model card (tareas plantilladas y estrechas):

| Tarea | Checkpoint incluido (semilla 713) | Media de dos ejecuciones |
|---|---:|---:|
| Prompt unico, clasificacion de 80 temas | 72/80 (90,0 %) | 88,1 % |
| Seleccion contextual de tema | 244/256 (95,3 %) | 93,6 % |
| Ambas ordenaciones de opciones correctas | 116/128 (90,6 %) | 87,1 % |
| Respuesta generada coincide con frase aceptada | 218/256 (85,2 %) | 86,5 % |
| Primer color tras 24 mensajes intermedios, conjunto A | 45,2 % | 44,2 % |
| Primer color tras 24 mensajes intermedios, conjunto B | 38,1 % | 36,9 % |

Notas de metodologia: la evaluacion de prompt unico promedia tres variantes de texto; los tests de contexto cubren 32 pares de temas reservados en ambos ordenes, con dos plantillas de respuesta y dos elecciones; el match exacto acepta cualquiera de dos respuestas escritas para el tema previsto. La tarea de color es una sonda lineal separada sobre el estado final de memoria, con 24 flujos de 64 pares de color por conjunto y azar del 12,5 %; el color mas reciente obtuvo el 100 % en ambos conjuntos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como requisito de GPU; el modelo esta disenado y probado para ejecutarse en CPU. El checkpoint ocupa unos 3,74 MB en safetensors.
- Entorno de referencia: Intel Core i5-1334U con 16 GB de RAM y cuatro hilos en CPU. El entrenamiento de la etapa de backbone dinamico (diez epocas, semilla 713) tardo unos 85 segundos en ese equipo.
- GPU recomendadas: no se especifican; por el tamano (millones de parametros no alcanzados) cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en iGPU, aunque no se han publicado mediciones.
- Opciones de despliegue: script propio `synapse_v2.py` con PyTorch y `requirements.txt`, ejecutado con Python 3.13 en CPU y modo offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos safetensors con arquitectura personalizada no indica compatibilidad con esos servidores.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de una etapa de entrenamiento, no de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El propio autor indica que los resultados "no establecen capacidad conversacional general ni rendimiento de nivel 8B", y no se ofrecen alternativas comparables. A efectos orientativos, el modelo no es comparable con LLM estandar de 8B como Llama 3.1 8B (Meta), Qwen2.5 7B (Alibaba) o Mistral 7B (Mistral AI): esos modelos tienen miles de millones de parametros, contextos de decenas de miles de tokens y licencias publicadas, mientras que este checkpoint tiene menos de un millon de parametros, contexto no especificado y una licencia no definida.

| Aspecto | Llama-Synapse-English-3D-v2 | Llama 3.1 8B | Qwen2.5 7B |
|---|---:|---:|---:|
| Parametros | 915.936 (Hub) / 845.740 (model card) | 8.000 millones | 7.620 millones |
| Contexto | No disponible | 131.072 tokens | 131.072 tokens |
| Licencia | No especificada | Llama 3.1 terms | Apache 2.0 / Qwen license |
| Proposito | Investigacion de memoria y enrutamiento | LLM generalista | LLM generalista |
| Uso en produccion | No recomendado | Si | Si |

## Limitaciones y advertencias

- Pruebas estrechas y plantilladas: los resultados proceden de 233 prompts de entrenamiento de dialogo y 72 pares de temas; no hay evidencia de generalizacion a conversaciones abiertas.
- Sobreajuste metodologico: el layout se selecciono tras multiples comparaciones y los conjuntos de test se revisaron durante el desarrollo, por lo que las cifras pueden estar sesgadas al alza.
- Riesgo alto de respuestas irrelevantes: la model card advierte explicitamente que prompts fuera de dominio pueden producir respuestas irrelevantes.
- Sin capacidad conversacional general: el modelo no debe interpretarse como un LLM de proposito general ni como equivalente a un modelo de 8B.
- Memoria limitada a la tarea: la sonda de color solo identifica el primer color tras 24 mensajes con precision del 45,2 % / 38,1 % (azar 12,5 %) y no demuestra que el generador recuerde hechos arbitrarios.
- Idiomas: solo ingles; sin soporte documentado de otros idiomas.
- Licencia ambigua: no hay licencia especificada para el codigo ni los pesos originales; la model card remite a los terminos de Llama 3.1 por la procedencia del tokenizador, lo que conviene revisar antes de cualquier uso comercial.
- Procedencia: el nombre "Llama" se debe al uso de un tokenizador construido con Llama a partir de datos sinteticos; no incluye pesos de Meta Llama.
- Entorno: el checkpoint se probo con Python 3.13 en CPU y una inferencia PyTorch personalizada; no se garantiza compatibilidad con servidores de inferencia estandar.
- Uso en produccion: la model card afirma que la construccion no fue entrenada para fines de produccion; no se debe desplegar en aplicaciones reales de atencion al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v2
- Version anterior: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D
- Dataset de referencia del tokenizador: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Terminos de Llama 3.1: https://www.llama.com/llama3_1/license/
