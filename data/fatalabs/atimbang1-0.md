# FataLabs/Atimbang1.0

## Resumen

Atimbang1.0 es un sistema ligero de decision y enrutamiento de intenciones desarrollado por FataLabs y publicado con licencia Apache 2.0. No es un modelo de lenguaje generativo, sino un clasificador de texto que asigna una peticion del usuario a una de diez etiquetas de herramienta o accion (`weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`), con una ruta de escape (`needs_llm`) para peticiones de baja confianza.

El sistema es un ensamble de tres clasificadores clasicos de scikit-learn (TF-IDF de palabras con regresion logistica, TF-IDF de caracteres con regresion logistica y caracteristicas estructuradas con Random Forest) que ocupa 12,45 MB y predice en unos 18,2 ms de mediana en CPU, sin necesidad de GPU. Cubre 35 idiomas: 30 lenguas naturales mas Go, JavaScript, Python, SQL y TypeScript.

Su relevancia practica esta en el enrutamiento previo a un LLM: al resolver en milisegundos y en local la mayoria de peticiones que corresponden a herramientas deterministas, reduce coste y latencia en pipelines de agentes y asistentes conversacionales. Se entreno sobre 35.000 ejemplos balanceados (100 por par idioma-etiqueta) y alcanza un 96,03 % de exactitud en un conjunto de test reservado de 5.117 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de voto suave de tres clasificadores: TF-IDF de palabras (1-2 gramos) + regresion logistica (peso 0,30); TF-IDF de caracteres + regresion logistica (peso 0,60); caracteristicas de texto estructuradas + Random Forest (peso 0,10) |
| Parametros totales | No disponible (modelo clasico de scikit-learn, no neuronal; el bundle completo pesa 12,45 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por bolsa de n-gramas y caracteristicas, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | 35: ar, bn, cs, da, de, el, en, es, fi, fr, he, hi, hu, id, it, ja, ko, ms, nl, no, pl, pt, ro, ru, sv, th, tr, uk, vi, zh, mas go, javascript, python, sql y typescript |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de Python (bundle de scikit-learn y numpy) |

## Arquitectura y entrenamiento

El modelo es un ensamble de voto suave sobre tres clasificadores de scikit-learn. El componente de mayor peso es el TF-IDF de caracteres con regresion logistica (0,60), que aporta robustez frente a errores tipograficos y variaciones morfologicas; le sigue el TF-IDF de palabras con n-gramas de 1 a 2 y regresion logistica (0,30), y por ultimo un Random Forest sobre caracteristicas de texto estructuradas (0,10). Los pesos del ensamble y los hiperparametros se seleccionaron sobre una particion de validacion y se evaluaron una sola vez sobre un test intacto. Las peticiones con confianza inferior a 0,55 se derivan a un LLM mediante la etiqueta `needs_llm`.

El entrenamiento uso un conjunto balanceado de 35.000 ejemplos (100 por cada par idioma-etiqueta en los 35 idiomas), reducido a 34.108 ejemplos unicos tras deduplicacion exacta de texto. Se aplico aumentacion de robustez con erratas, letras intercambiadas, palabras eliminadas y puntuacion eliminada, y se dio peso extra a los segmentos dificiles (`web_search`, hungaro, tailandes, japones y mandarin). El dataset de entrenamiento no se redistribuye en el repositorio. Las metricas publicadas corresponden al modelo entrenado con el 70 % de los datos; el bundle distribuido usa la misma receta sobre el 100 %.

## Capacidades

- Clasificacion de intencion en texto para enrutar peticiones a diez herramientas o acciones: `weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`.
- Enrutamiento de herramientas (tool routing) en pipelines de agentes, con salida de etiqueta unica.
- Deteccion de peticiones fuera de alcance mediante la etiqueta `no_tool` y derivacion a un LLM cuando la confianza es inferior a 0,55 (`needs_llm`).
- Multilingue en 35 idiomas, incluidos cinco lenguajes de programacion y consulta (Go, JavaScript, Python, SQL, TypeScript).
- Robustez ante erratas, letras intercambiadas, palabras omitidas y puntuacion eliminada gracias a la aumentacion de datos y al TF-IDF de caracteres.
- Ejecucion en CPU sin GPU, con latencia mediana de 18,2 ms por prediccion.
- No dispone de generacion de texto, razonamiento generativo, vision, audio ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo a un LLM en asistentes conversacionales: el clasificador decide en unos 18,2 ms si la peticion va a una herramienta determinista (calculadora, clima, recordatorio) o a un LLM, reduciendo llamadas costosas y latencia percibida.
- Automatizacion de comandos de voz o chat en aplicaciones moviles: con 12,45 MB y ejecucion en CPU, puede embeberse en el dispositivo para clasificar peticiones en 35 idiomas sin conexion a un servicio externo.
- Gestion de agenda y recordatorios: las etiquetas `calendar` y `reminder` permiten separar peticiones de creacion o consulta de eventos antes de invocar las APIs correspondientes.
- Filtrado y triaje de correo: la etiqueta `email` identifica solicitudes relacionadas con redaccion o gestion de correo, que luego se derivan a un generador o a un conector de correo.
- Clasificacion de consultas en buscadores internos: la etiqueta `web_search` aísla las peticiones que requieren recuperacion externa, con un 92,8 % de exactitud en test, la segunda etiqueta mas debil del modelo.
- Deteccion de peticiones fuera de dominio en APIs publicas: `no_tool` (90,7 % de exactitud) permite rechazar o redirigir consultas que no encajan en las herramientas disponibles, con el respaldo de `needs_llm` para los casos dudosos.
- Soporte multilingue en atencion al cliente: cubre 30 lenguas naturales con exactitudes entre el 91,3 % (arabe y japones) y el 99,3 % (sueco), suficiente para un primer nivel de clasificacion antes de un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Valor |
| --- | ---: |
| Exactitud en test reservado (5.117 ejemplos) | 96,03 % |
| Macro F1 en test reservado | 96,05 % |
| Conjunto nuevo de jerga y erratas en ingles (60 ejemplos) | 93,33 % |
| Tamano del modelo | 12,45 MB |
| Latencia mediana (CPU) | 18,2 ms |

Exactitud por idioma en el test reservado (seleccion de los extremos y los mas debiles):

| Idioma | Codigo | Exactitud |
| --- | --- | ---: |
| Go | `go` | 100,0 % |
| JavaScript | `javascript` | 100,0 % |
| TypeScript | `typescript` | 100,0 % |
| Python | `python` | 99,3 % |
| Sueco | `sv` | 99,3 % |
| Ingles | `en` | 98,0 % |
| Espanol | `es` | 95,3 % |
| Mandarin | `zh` | 94,7 % |
| Hungaro | `hu` | 93,3 % |
| Hindi | `hi` | 92,0 % |
| Japones | `ja` | 91,3 % |
| Arabe | `ar` | 91,3 % |

Etiquetas mas debiles en test: `no_tool` 90,7 %, `web_search` 92,8 % y `calendar` 94,5 %.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre integramente en CPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y dispositivos con recursos limitados, dado el tamano de 12,45 MB.
- Opciones de despliegue: inferencia directa con scikit-learn y numpy (`pip install scikit-learn numpy` y el script `predict.py` incluido en el repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo no neuronal.
- Latencia y throughput: mediana de 18,2 ms por prediccion en CPU. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento publicado | Licencia |
| --- | --- | --- | --- | --- | --- |
| Atimbang1.0 | Ensamble TF-IDF + regresion logistica + Random Forest | 12,45 MB | No disponible | 96,03 % de exactitud en test (5.117 ejemplos), 18,2 ms en CPU | Apache 2.0 |
| Clasificadores de intencion basados en TF-IDF + regresion logistica (genericos) | Clasico | No disponible | No disponible | No disponible | Variable |
| Modelos de clasificacion de texto basados en transformers (p. ej. familia BERT) | Transformer encoder | Cientos de millones de parametros | Limitado por el encoder | No disponible | Variable |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos alternativos concretos; la comparacion se limita a la categoria tecnica.

## Limitaciones y advertencias

- Solo hay diez etiquetas de intencion: las peticiones fuera de alcance pueden forzarse a una etiqueta incorrecta, riesgo mitigado pero no eliminado por el respaldo `needs_llm`.
- Los modelos TF-IDF reconocen patrones de redaccion, no significado profundo; las parafrasis inusuales pueden fallar.
- El archivo del modelo es un pickle de Python: solo debe cargarse desde fuentes de confianza, ya que la deserializacion de pickle puede ejecutar codigo arbitrario.
- Exactitud desigual por idioma: los peores casos son japones y arabe (91,3 %), hindi (92,0 %) y bengali y checo (92,7 %); las etiquetas mas debiles son `no_tool` (90,7 %) y `web_search` (92,8 %).
- La documentacion, las etiquetas y la configuracion estan solo en ingles; los ejemplos de entrenamiento son los unicos elementos multilingues.
- Las metricas publicadas corresponden al modelo entrenado con el 70 % de los datos; el bundle distribuido se entrena con el 100 %, por lo que las cifras exactas del bundle no estan verificadas de forma independiente.
- El dataset de entrenamiento no se redistribuye, lo que limita la reproducibilidad completa.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Atimbang1.0
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
