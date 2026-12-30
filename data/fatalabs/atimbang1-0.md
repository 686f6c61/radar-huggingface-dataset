# FataLabs/Atimbang1.0

## Resumen

Atimbang1.0 es un sistema de decision ligero y de pesos abiertos desarrollado por FataLabs, publicado bajo licencia Apache 2.0. No es un modelo generativo: es un clasificador de intenciones y enrutador de herramientas que asigna una peticion del usuario a una de diez etiquetas de accion (`weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`) en 35 idiomas (30 lenguas naturales mas Go, JavaScript, Python, SQL y TypeScript).

Su relevancia radica en la relacion tamano-prestaciones: el paquete completo pesa 10,05 MB en formato seguro (`model.safetensors` + `model.json`), se ejecuta solo en CPU y no requiere GPU ni ejecucion de codigo serializado. Con 1.155.217 parametros de pesos completos y entrenamiento con aumento de robustez frente a erratas, letras intercambiadas, palabras omitidas y puntuacion eliminada, alcanza un 96,03 % de precision en el conjunto de test reservado.

El sistema es un ensemble de tres modelos clasicos que vota de forma ponderada y deriva las peticiones de baja confianza a un LLM mediante la etiqueta `needs_llm` cuando la confianza cae por debajo de 0,55. Es una pieza pensada para integrarse como capa previa de enrutamiento en asistentes y agentes, no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble por voto suave de tres modelos: TF-IDF de palabras (1-2 grams) + regresion logistica; TF-IDF de caracteres + regresion logistica; caracteristicas de texto estructuradas + Random Forest |
| Parametros totales | 1.155.217 (metadatos del Hub para pesos completos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `model.safetensors` y `model.json` |
| Idiomas soportados | 35: ar, bn, cs, da, de, el, en, es, fi, fr, he, hi, hu, id, it, ja, ko, ms, nl, no, pl, pt, ro, ru, sv, th, tr, uk, vi, zh, ademas de Go, JavaScript, Python, SQL y TypeScript |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + JSON (carga con numpy; sin pickle) |

Detalles adicionales: tamano del repositorio 0.0 GB en el Hub y tamano de pesos declarado de 10,05 MB. Biblioteca declarada: numpy. Pipeline: text-classification. Descargas registradas: 41. Likes: 1. Creado el 2026-12-18 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

Atimbang1.0 es un sistema de decision multi-modelo compuesto por tres clasificadores entrenados por separado y combinados mediante voto suave con pesos explicitos: 0,30 para TF-IDF de palabras (n-gramas de 1 y 2) con regresion logistica; 0,60 para TF-IDF de caracteres con regresion logistica; y 0,10 para caracteristicas de texto estructuradas con Random Forest. Los pesos del ensemble y los hiperparametros se seleccionaron sobre una particion de validacion y se evaluaron una sola vez sobre una particion de test intacta.

El entrenamiento incorpora aumento de robustez con erratas, letras intercambiadas, palabras eliminadas y puntuacion recortada, de modo que el jerga y las faltas de ortografia se enrutan con mayor fiabilidad. Se aplico peso adicional a los segmentos dificiles (`web_search`, hungaro, tailandes, japones y mandarin). El paquete publicado usa la misma receta que el modelo evaluado (70 % de train), pero aplicada al 100 % de los datos. No se dispone de informacion sobre el volumen total de ejemplos, la composicion del dataset ni sobre uso de RLHF o DPO, ya que al no ser un modelo generativo no se aplican esas tecnicas.

La logica de decision incluye una ruta de escape: las peticiones cuya confianza queda por debajo de 0,55 se etiquetan como `needs_llm`, lo que permite delegar en un LLM las entradas ambiguas o fuera de alcance.

## Capacidades

- Clasificacion de intencion en diez etiquetas: `weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`.
- Enrutamiento de herramientas (tool routing): asigna cada peticion a la accion o herramienta adecuada antes de invocar un sistema posterior.
- Multilingue en 35 idiomas, incluidos los cinco lenguajes de programacion y consulta (Go, JavaScript, Python, SQL, TypeScript).
- Etiqueta de escape `needs_llm` por umbral de confianza (0,55) para derivar peticiones dificiles a un LLM.
- Robustez ante erratas, letras intercambiadas, palabras omitidas y puntuacion eliminada.
- Inferencia solo en CPU, sin dependencia de GPU.
- No genera texto, no razona de forma autoregresiva, no tiene modo thinking ni capacidades de vision, audio o tool calling nativo: su funcion es clasificar, no ejecutar.

## Casos de uso

- Enrutamiento previo en asistentes conversacionales: cada mensaje del usuario se clasifica en una de las diez etiquetas y se envia al backend correspondiente (API del tiempo, calculadora, buscador), reduciendo llamadas innecesarias al LLM.
- Pasarela de bajo coste para LLM: las peticiones con confianza superior a 0,55 se resuelven con la herramienta directa y solo las ambiguas se escalan via `needs_llm`, lo que rebaja el gasto en tokens.
- Asistentes multilingues de atencion al cliente: permite atender peticiones en espanol (95,3 % de precision), portugues (98,0 %), italiano (94,7 %) u holandes (96,0 %) sin desplegar un clasificador por idioma.
- Aplicaciones en dispositivos de borde sin GPU: el paquete de 10,05 MB en numpy se ejecuta en CPUs modestas, lo que permite integrarlo en asistentes locales, moviles o sistemas embebidos.
- Componente de pipelines de agentes: como primer eslabon, decide si el agente debe ejecutar una herramienta concreta o si la peticion no tiene herramienta (`no_tool`) y debe responder directamente.
- Filtro de calidad en busqueda web: la etiqueta `web_search` (92,8 % de F1 en la particion de test) permite detectar automaticamente que consultas requieren recuperacion externa.
- Normalizacion de consultas de programacion: las etiquetas Go, JavaScript, Python, SQL y TypeScript alcanzan un 100 %, 99,3 % y 98,7 % de precision, utiles para enrutar solicitudes tecnicas a un asistente de codigo.
- Clasificacion masiva de tickets o correos entrantes: asignacion rapida de categorias operativas (recordatorio, calendario, correo, resumen) en lotes grandes por su bajo coste computacional.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el modelo entrenado sobre el 70 % de la particion de train; el paquete distribuido aplica la misma receta al 100 % de los datos.

| Metrica | Valor |
|---|---:|
| Precision en test reservado (5117 ejemplos) | 96,03 % |
| F1 macro en test reservado | 96,05 % |
| Conjunto nuevo de jerga y erratas en ingles (60 ejemplos) | 93,33 % |
| Tamano del modelo | 10,05 MB |

Peores idiomas en test: `ja` 91,3 %, `ar` 91,3 %, `hi` 92,0 %, `bn` 92,7 %, `cs` 92,7 %. Mejores: Go, JavaScript y TypeScript 100,0 %, Python 99,3 %, sueco 99,3 %, danes 98,7 %, malayo 98,7 %, noruego 98,7 %, SQL 98,7 %.

Peores etiquetas: `no_tool` 90,7 %, `web_search` 92,8 %, `calendar` 94,5 %.

Precision por idioma (extracto): en 98,0 %, es 95,3 %, fr 94,7 %, de 96,0 %, it 94,7 %, pt 98,0 %, nl 96,0 %, ru 96,7 %, ko 96,7 %, zh 94,7 %, th 94,0 %, tr 95,3 %, vi 95,3 %, pl 94,7 %, fi 94,7 %, ro 94,7 %, hu 93,3 %, he 96,0 %, uk 96,7 %, id 98,0 %, el 98,0 %, da 98,7 %, no 98,7 %, ms 98,7 %, sv 99,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta solo en CPU y el paquete pesa 10,05 MB.
- GPU recomendadas: ninguna necesaria. Es compatible con cualquier CPU; no se publican requisitos minimos especificos.
- Cabe en cualquier GPU consumer, pero su despliegue natural es CPU, en portatiles, servidores de bajo perfil o entornos embebidos.
- Opciones de despliegue: el autor proporciona `predict.py` que carga los pesos con numpy (`pip install numpy`, seguido de `python predict.py "<peticion>"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de pesos tipo transformer.
- Latencia y throughput estimados: no disponibles; por su naturaleza (TF-IDF + regresion logistica y Random Forest sobre 1,15 M de pesos) se espera una inferencia inferior al segundo en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de la misma categoria en la informacion disponible. Como referencia de categoria, los clasificadores de intencion basados en TF-IDF y regresion logistica son la alternativa clasica a modelos de lenguaje pequenos (por ejemplo, clasificadores BERT de ~100 M de parametros) que exigen GPU o un coste de inferencia mayor. Atimbang1.0 se distingue por el formato de pesos seguro (safetensors + JSON, sin pickle), la cobertura de 35 idiomas y la etiqueta `needs_llm`; sin embargo, no se dispone de datos de benchmarks de terceros para trazar una tabla comparativa con cifras verificables.

## Limitaciones y advertencias

- Solo diez etiquetas de intencion: las peticiones fuera de alcance pueden forzarse a una etiqueta incorrecta; el escape `needs_llm` lo mitiga, pero no lo elimina.
- Los modelos TF-IDF reconocen patrones de redaccion, no significado profundo; las parafrasis inusuales pueden fallar.
- Los peores resultados se concentran en japones (91,3 %), arabe (91,3 %), hindi (92,0 %), bengali (92,7 %) y checo (92,7 %), y en las etiquetas `no_tool` (90,7 %), `web_search` (92,8 %) y `calendar` (94,5 %).
- El umbral de confianza de 0,55 es un hiperparametro fijado en el repositorio; en produccion conviene recalibrarlo segun la tolerancia a falsos positivos del sistema.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de copyright y la licencia; no incluye garantias.
- Todo el contenido del repositorio (etiquetas, codigo, configuracion y documentacion) esta en ingles; solo los ejemplos de entrenamiento son multilingues.
- No se dispone de informacion sobre sesgos por idioma o dominio; al ser un clasificador entrenado con ejemplos sinteticos de robustez, conviene validar sobre datos reales del dominio objetivo.
- Formato de pesos no convencional (`model.json` + safetensors cargados desde numpy): no es directamente compatible con servidores de inferencia estandar como vLLM, TGI u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FataLabs/Atimbang1.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
