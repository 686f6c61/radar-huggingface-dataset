# Arkazzae/KMINI-40M

## Resumen

KMINI-40M es un modelo de lenguaje de 40 millones de parámetros desarrollado por Arkazzae, especializado en una única tarea: transformar una petición en inglés en una llamada a función en JSON a partir de un catálogo de definiciones que se le proporciona en cada petición. El modelo elige la función adecuada, rellena sus argumentos o devuelve `null` si ninguna de las herramientas disponibles es aplicable. Los pesos ocupan unos 160 MB y la inferencia está pensada para ejecutarse en CPU, sin GPU.

Su relevancia radica en la relación entre tamaño y rendimiento en la tarea de function calling: con 40 millones de parámetros, el autor reporta 494 coincidencias exactas de función y argumentos sobre 1.311 peticiones del subconjunto single-call de BFCL Live (37,7 %), frente a 402 (30,7 %) del modelo Needle 3 de 121 millones de parámetros. En Google Mobile Actions alcanza 361 de 640 llamadas correctas (56,4 %), a 6,25 puntos porcentuales de xLAM-1b-fc-r (62,7 %) con un 97 % menos de parámetros.

El modelo se distribuye bajo licencia MIT en formato safetensors, con librería PyTorch y soporte declarado de solo inglés. Forma parte de la colección KMINI del autor y su versión v0.1.0 está publicada también como archivo ZIP en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 40M; detalles de capas y atención no disponibles) |
| Parametros totales | 40M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica 160 MB de pesos para ejecución en CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (también distribuido como ZIP en GitHub) |

Datos adicionales del repositorio: ID `Arkazzae/KMINI-40M`, librería PyTorch, pipeline no disponible, tamaño del repositorio 0,2 GB, creado el 30 de diciembre de 2026. Etiquetas declaradas: `function-calling`, `tool-use`, `structured-output`, `cpu`.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna: no se indican número de capas, dimensión del modelo, tipo de atención ni implementaciones de decodificación especulativa. El autor describe el modelo como un sistema de 40M de parámetros que, dada una petición en inglés y un catálogo de definiciones de funciones incluido en cada petición, devuelve una propuesta JSON con la función seleccionada y sus argumentos, o `null`. En el ejemplo publicado, el mismo modelo genera llamadas distintas cuando cambia el nombre y la estructura de argumentos de una función en el catálogo entre dos peticiones.

Los datos de entrenamiento declarados en la model card combinan corpus generales de texto en inglés (HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb, allenai/c4, AmazonScience/massive) con conjuntos específicos de agentes y llamadas a función: Agent-Ark/Toucan-1.5M, Team-ACE/ToolACE, glaiveai/glaive-function-calling-v2, nvidia/Nemotron-SFT-Agentic-v2, nvidia/Nemotron-SFT-Agentic-v4 y AgenticResourceDiscovery/verified-mcp-tools. No se especifican número de tokens, composición por porcentajes, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de llamadas a función en JSON: selecciona una función de un catálogo dado y rellena sus argumentos a partir de una petición en inglés.
- Abstención explícita: devuelve `null` cuando ninguna herramienta del catálogo es aplicable (655 de 882 aciertos en las peticiones sin herramienta válida de BFCL Live, 74,3 %).
- Adaptación dinámica al catálogo: el nombre y la estructura de argumentos de las funciones se definen en cada petición, de modo que el mismo modelo responde correctamente a catálogos con APIs distintas.
- Salida estructurada: el formato de salida es JSON, orientado a integración directa con código.
- Ejecución en CPU: el modelo está etiquetado y documentado para inferencia offline en CPU con 160 MB de pesos.
- No se documentan capacidades de razonamiento general, generación de texto libre, código, matemáticas, visión, audio, tool calling multi-turno ni agentes multi-paso más allá de la selección de una función y sus argumentos.
- Multilingüe: solo inglés.

## Casos de uso

- Enrutado de peticiones a funciones en aplicaciones de negocio: el modelo recibe la petición del usuario y el catálogo de funciones de la aplicación (por ejemplo, `estimate_fare`, `get_ride_quote`) y devuelve la llamada JSON con los argumentos ya extraídos, lo que permite construir un asistente de API sin un LLM grande.
- Ejecución de modelos de función en dispositivos sin GPU: con 160 MB de pesos y ejecución en CPU, encaja en portátiles, servidores modestos y entornos aislados sin acceso a red, donde desplegar un modelo de miles de millones de parámetros no es viable.
- Procesamiento por lotes de alto volumen: la ventana de contexto es desconocida, pero el coste por petición en CPU y la ausencia de GPU permiten procesar miles de peticiones de selección de herramienta en pipelines offline.
- Integración con herramientas MCP: los datos de entrenamiento incluyen `AgenticResourceDiscovery/verified-mcp-tools`, lo que sitúa al modelo en el escenario de seleccionar herramientas de un catálogo MCP verificado a partir de una petición en inglés.
- Clasificación con abstención: en casos donde el catálogo es amplio y muchas peticiones no deben resolverse con ninguna herramienta, el 74,3 % de abstenciones correctas en BFCL Live permite usar el modelo como filtro previo que descarta peticiones no aplicables antes de invocar un modelo mayor.
- Automatización móvil: sobre Google Mobile Actions obtiene 361 de 640 llamadas correctas (56,4 %), por lo que es utilizable para prototipos de control de acciones de aplicación móvil, aunque por debajo de modelos como LFM2.5 230M (66,4 %) o xLAM-1b-fc-r (62,7 %).
- Extracción de argumentos en formularios o asistentes de voz: la tarea de convertir texto en argumentos estructurados de una función encaja con la extracción de campos (origen, destino, vehículo) en interfaces conversacionales, siempre que los campos y la función estén definidos en el catálogo de la petición.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el mismo conjunto de peticiones, catálogos iniciales y reglas de puntuación local. Una llamada se considera correcta solo si coinciden la función y todos sus argumentos; los errores de parseo y las entradas rechazadas cuentan como fallo, también en las tareas sin llamada. Live es un subconjunto de BFCL v3 y los porcentajes usan denominadores distintos.

| Modelo | Tamaño | Mobile calls | BFCL calls | BFCL abstain | Live calls | Live abstain |
|---|---:|---:|---:|---:|---:|---:|
| KMINI 40M | 40M | 56,4 % | 45,6 % | 74,1 % | 37,7 % | 74,3 % |
| SmolLM2 xLAM | 135M | 0,5 % | 18,9 % | 0,2 % | 9,4 % | 0,2 % |
| LFM2.5 230M | 230M | 66,4 % | 61,6 % | 77,6 % | 48,3 % | 78,8 % |
| Granite 4.0 | 352M | 64,7 % | 59,0 % | 69,1 % | 49,9 % | 63,2 % |

Datos adicionales reportados por el autor:

- BFCL Live, subconjunto single-call (1.311 peticiones): KMINI 494 coincidencias exactas (37,7 %) frente a 402 (30,7 %) de Needle 3 (121M). De las 92 coincidencias adicionales, 90 provienen de peticiones con varias funciones disponibles; con una sola función disponible, 102 frente a 100.
- BFCL Live, peticiones sin herramienta aplicable (882 peticiones): 655 abstenciones correctas (74,3 %), 89 más que xLAM.
- BFCL Live, peticiones que requieren llamada (1.311 peticiones): xLAM-1b-fc-r obtiene 747 coincidencias exactas frente a 494 de KMINI.
- BFCL v3 (subconjunto más amplio): 940 llamadas completas sobre 473 nombres de función distintos, 83 más que Needle 2 (45M) y 198 abstenciones correctas más; Hammer 2.1 (494M) obtiene 1.249 llamadas correctas frente a 940.
- Google Mobile Actions (640 peticiones): KMINI 361 (56,4 %) frente a xLAM-1b-fc-r 401 (62,7 %) y Hammer 2.1 (494M) 275. KMINI acierta 115 llamadas que xLAM falla; xLAM acierta 155 que KMINI falla; ambos aciertan 246 y fallan 124.

No hay resultados de MMLU, HumanEval, GSM8K ni rankings oficiales de leaderboard en la información disponible.

## Requisitos de hardware

- VRAM: no aplica si se ejecuta en CPU; el autor indica 160 MB de pesos.
- Inferencia en CPU: soportada de forma explícita y etiquetada como capacidad del modelo; no se publican latencias ni throughput.
- GPU recomendadas: no disponibles; la comparativa del autor se ejecutó en CPU.
- GPU de consumo: el modelo cabe sobradamente en cualquier GPU consumer, pero no se detallan requisitos.
- Opciones de despliegue: librería PyTorch y archivos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El autor publica un ZIP descargable desde GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Mobile calls | BFCL calls | BFCL abstain | Live calls | Live abstain |
|---|---:|---|---:|---:|---:|---:|---:|
| KMINI 40M | 40M | MIT | 56,4 % | 45,6 % | 74,1 % | 37,7 % | 74,3 % |
| Needle 2 | 45M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Needle 3 | 121M | no disponible | no disponible | no disponible | no disponible | 30,7 % | no disponible |
| LFM2.5 230M | 230M | no disponible | 66,4 % | 61,6 % | 77,6 % | 48,3 % | 78,8 % |
| xLAM-1b-fc-r | ~1.000M | no disponible | 62,7 % | no disponible | no disponible | no disponible | no disponible |
| Hammer 2.1 | 494M | no disponible | 275 de 640 | 1.249 llamadas | no disponible | no disponible | no disponible |

El modelo más cercano en tamaño es Needle 2 (45M), sobre el que KMINI reporta 83 llamadas correctas más y 198 abstenciones correctas más en BFCL v3. Frente a modelos de 5 a 12 veces más grandes (LFM2.5 230M, Granite 4.0 350M, Hammer 2.1 494M, xLAM-1b-fc-r) pierde en BFCL calls y Live calls pero mantiene abstenciones competitivas (74,1 % frente a 69,1 % de Granite y 77,6 % de LFM2.5).

## Limitaciones y advertencias

- Modelo de tarea única: está entrenado para emitir una llamada a función JSON desde un catálogo y no se documenta uso como modelo de chat, generación de texto libre, código o razonamiento general.
- Solo inglés: las etiquetas y el entrenamiento declarado apuntan a inglés; no hay soporte multilingüe documentado.
- Longitud de contexto desconocida: no se especifica el límite de tokens de entrada, lo que es crítico porque el catálogo de funciones se incluye en cada petición; catálogos grandes podrían truncarse.
- Abstención mejorable en comparación con modelos mayores: en BFCL Live, el autor indica que Needle 3 completo lidera en abstenciones y que tanto Needle 2 como Needle 3 completo superan a KMINI en Mobile Actions.
- Riesgo de alucinación de argumentos: la métrica exige coincidencia exacta de función y argumentos, y existe una tasa de fallos no desglosada en la información disponible.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no se indican restricciones adicionales.
- Procedencia de los resultados: los benchmarks son autoinformados por el autor, ejecutados en CPU con un scorer local sobre tareas seleccionadas, sin ranking oficial de leaderboard.
- Metadatos incompletos: el repositorio no indica pipeline, no se documenta la longitud de contexto y no hay información sobre cuantizaciones ni formatos GGUF.
- Repositorio recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Arkazzae/KMINI-40M
- Colección KMINI: https://huggingface.co/collections/Arkazzae/kmini-6b353faa421cdd0b89d0387b
- Repositorio GitHub (modelo): https://github.com/Arkazzae/KMINI/tree/main/models/kmini-40m
- Paper (PDF): https://github.com/Arkazzae/KMINI/blob/main/models/kmini-40m/paper/KMINI-40M.pdf
- Descarga ZIP v0.1.0: https://github.com/Arkazzae/KMINI/releases/download/kmini-40m-v0.1.0/KMINI-40M-v0.1.0.zip
- Benchmarks reproducibles: https://github.com/Arkazzae/KMINI/tree/main/models/kmini-40m/benchmark
- Comparativa de modelos CPU: https://github.com/Arkazzae/KMINI/tree/main/comparisons/tools
- Resultados emparejados: https://github.com/Arkazzae/KMINI/blob/main/comparisons/tools/data/paired.csv
- Protocolo y límites: https://github.com/Arkazzae/KMINI/tree/main/comparisons/tools#protocol-and-limits
- Demo de catálogo: https://github.com/Arkazzae/KMINI/blob/main/comparisons/tools/catalog_demo.py
- JSON de la demo: https://github.com/Arkazzae/KMINI/blob/main/comparisons/tools/catalog_demo.json
- Lista de nombres de función: https://github.com/Arkazzae/KMINI/blob/main/comparisons/tools/data/names.csv
- BFCL Live (blog): https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html
- Needle 2: https://huggingface.co/Cactus-Compute/needle2
- Needle 3: https://huggingface.co/Cactus-Compute/needle3
- LFM2.5 230M: https://huggingface.co/LiquidAI/LFM2.5-230M/tree/40cb2ad3b3044d5a41eee083a6103c8b523afa45
- Granite 4.0 350M: https://huggingface.co/ibm-granite/granite-4.0-350m/tree/bd8a1497065c0d6ba1ef19af6b0d2b14bacf71c2
- SmolLM2 xLAM: https://huggingface.co/Chloemp/smollm2-135m-xlam-fullft/tree/050f71474648a88c470640c1b820aff9b8aa6113
