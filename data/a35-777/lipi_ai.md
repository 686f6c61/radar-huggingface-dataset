# A35-777/Lipi_AI

## Resumen

Lipi Next (v2.0.0) es un modelo ligero de identificacion de idioma y clasificacion de spans de code-mixing desarrollado por Arin Goel (A35-777). No es un modelo generativo ni un LLM: es un clasificador especializado en texto romanizado de lenguas indias (hinglish, tanglish, banglish) y en escrituras nativas, con capacidad de segmentar una frase palabra a palabra segun el idioma de cada token. Su paquete de pesos comprimido ocupa 9,55 MiB (14,05 MiB sin comprimir) y se ejecuta integramente en CPU con NumPy, sin dependencias de runtime en Python, y tambien en navegador o Node.js.

El modelo resuelve un problema concreto y poco cubierto: detectar el idioma de mensajes cortos, informales y mezclados, tipicos de redes sociales en India, donde un mismo texto alterna hindi romanizado, ingles y otras lenguas. Lo hace mediante una arquitectura de hashing de subwords (Dual-Bag SubwordMLP), un clasificador lineal ancho de 262.144 cubetas cuantizado a int8 y especialistas nativos para devanagari, bengali y arabe, sumando 13.430.879 parametros entrenables.

Su relevancia actual radica en que mejora de forma sustancial la generalizacion fuera de dominio: en un conjunto OOD estricto de nueve datasets no vistos pasa del 73,05% al 89,43% de exactitud respecto a la version 1.0.0, y en deteccion de code-mixing alcanza un 96,50% de Macro Span-F1. Todo ello con licencia MIT y un coste de inferencia de milisegundos por frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador no generativo: Dual-Bag SubwordMLP con hashing de palabras/bigramas (49.152 cubetas) y caracteres 2..5-gramas (65.536 cubetas), clasificador lineal ancho de 262.144 cubetas, tagger contextual de spans de palabras (65.536 cubetas, contexto +-1) y especialistas nativos (devanagari, bengali, arabe) |
| Parametros totales | 13.430.879 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion por frase; el tagger usa ventana de contexto +-1 palabra) |
| Tipos de cuantizacion | Pesos empaquetados en int8 con escalas float16 |
| Idiomas soportados | 22 lenguas programadas de India mas ingles (23 escrituras nativas; 21 clases romanizadas mas ingles): hi, ta, bn, te, mr, gu, kn, ml, pa, ur, sd, en, as, ne, or, sa, mai, kok, ks, brx, mni, doi, sat |
| Licencia | MIT |
| Formato de pesos | Bundle binario propio comprimido con gzip (`lipi-next-v2.bin.gz`, 9,55 MiB / 10,01 MB; 14,05 MiB / 14,73 MB sin comprimir); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

Lipi Next no es un transformer: es un conjunto de clasificadores de hashing de features con dos bolsas separadas. La primera codifica palabras completas y bigramas en 49.152 cubetas; la segunda codifica n-gramas de caracteres de longitud 2 a 5 en 65.536 cubetas, lo que captura morfologia y sufijos de lenguas romanizadas. Sobre esas representaciones se aplica un clasificador lineal ancho de 262.144 cubetas cuantizado a int8, que concentra 5.505.045 parametros. Un tagger contextual de spans de palabras, con 65.536 cubetas y ventana de contexto de mas o menos una palabra, produce la segmentacion palabra a palabra que devuelve `detect_detailed()`. Los especialistas nativos cubren devanagari (131k x 9), bengali (16k x 3) y arabe (16k x 3), con 1.277.967 parametros en total.

El entrenamiento se apoya en corpus publicos de lenguas indias, con reparaciones documentadas por el autor: se elimino contaminacion de marati (aproximadamente un 19,3% de marcadores) en `gom.txt` de IndicCorpV2 para konkani y se sustituyo por libros en devanagari con licencia MIT y datos de Bhasha; se limpiaron anotaciones erroneas de ingles puro (aproximadamente un 25%) en maithili de Bhasha-Abhijnaanam y se enriquecio con corpus MIT y Apache-2.0. No se menciona uso de RLHF ni DPO, algo coherente con un modelo de clasificacion. Las evaluaciones reportadas se ejecutaron con aislamiento estricto de train y test (`leak_report == 0`).

## Capacidades

- Identificacion de idioma a nivel de frase, con salida de idioma, estilo de escritura (nativo o romanizado) y confianza.
- Clasificacion de spans de code-mixing a nivel de palabra mediante `detect_detailed()` / `detectDetailed()`, devolviendo segmentos contiguos con su idioma y un indicador `isCodeMixed`.
- Deteccion de texto romanizado de lenguas indias: hinglish, tanglish, banglish y equivalentes para las 21 clases romanizadas.
- Deteccion en escrituras nativas: devanagari, bengali y arabe, con especialistas dedicados.
- Funcion `supported_languages()` / `supportedLanguages()` para consultar el conjunto de idiomas.
- Filtrado de puntuacion Unicode, digitos indicos, URL y menciones `@` en la version 2.0.2 del SDK.
- Ejecucion 100% offline en CPU con NumPy y en navegador o Node.js sin dependencias de runtime.
- Interfaz de linea de comandos (`lipi --detailed "..."`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Moderacion de contenido en redes sociales: clasificar automaticamente mensajes cortos y mezclados en hindi romanizado e ingles para dirigirlos al filtro o al revisor adecuado; el modelo esta entrenado especificamente para frases de cuatro palabras o menos, el formato dominante en comentarios.
- Enrutamiento de atencion al cliente: detectar el idioma de un ticket o chat antes de asignarlo a un agente o a un modelo generativo, usando la salida de confianza para decidir si se necesita revision humana.
- Analisis de sentimiento multilingue en pipelines existentes: como paso previo, segmentar cada frase por idioma para que los modelos de sentimiento reciban texto homogeneo en lugar de mezclas.
- Construccion de corpus y anotacion: generar etiquetas de idioma a nivel de token con `detect_detailed()` para entrenar o auditar modelos mayores de procesamiento de lenguaje natural en lenguas indias.
- Busqueda y recuperacion de informacion: indexar documentos por idioma detectado y filtrar consultas romanizadas antes de aplicar un buscador o un sistema de recuperacion.
- Normalizacion de texto para sintesis de voz o traduccion: identificar los tramos en ingles dentro de una frase en hindi romanizado para aplicar pronunciacion o traduccion solo a esos tramos.
- Procesamiento en el navegador o en el dispositivo: al ejecutarse en JavaScript sin dependencias y con 9,55 MiB comprimidos, permite clasificar texto en el cliente sin enviar datos a un servidor.
- Preprocesado en entornos con recursos limitados: con 2,77 ms por frase en CPU de cuatro nucleos y 8 GB de RAM, es viable en servidores pequenos o en contenedores sin GPU.

## Benchmarks y rendimiento

Todos los datos son reportados por el autor, con aislamiento estricto de train y test; no consta evaluacion independiente de terceros. Entorno de medida: CPU AMD PRO A12-9800B R7, 4 nucleos, 8 GB de RAM.

| Conjunto de evaluacion | Muestras | Lipi v1.0.0 | Lipi Next v2.0.0 |
|---|---:|---:|---:|
| Test global original (`test.jsonl`) | 25.520 | 97,16% | 97,68% |
| Romanizado + ingles original | 12.997 | 95,51% | 96,11% |
| Bhasha romanizado + ingles limpio (sin el fallo de `mai`) | 12.974 | 95,68% | 96,29% |
| OOD estricto sin exposicion (9 datasets no vistos) | 3.981 | 73,05% | 89,43% |
| Mensajes cortos dedicados (<= 4 palabras, rom+en) | 1.952 | 72,18% | 77,36% |
| Frases code-mixed (Dakshina no visto) | 723 | 76,90% | 95,44% |
| Macro-F1 de tokens/spans code-mixed (`CodeMixBench`) | 11.790 tokens | 58,47% | 96,50% |
| Escrituras nativas (Bhasha Test) | 12.523 | 98,87% | 99,31% |
| OOD estricto nativo (`kok` + `mai`) | 1.700 | 99,76% | 99,94% |
| Latencia por frase en CPU | 1.000 | 2,13 ms | 2,77 ms |

Mejoras por idioma reportadas en la model card: F1 de konkani romanizado de 63,87% a 84,35% y konkani nativo de 88,42% a 98,83%; F1 de maithili romanizado de 50,88% a 70,89%. En el conjunto OOD externo de nueve lenguas con romanizado e ingles, el autor compara con IndicLID-FTR (53,96%) y GlotLID-v4-small (29,92%).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El paquete comprimido ocupa 9,55 MiB y 14,05 MiB descomprimido, por lo que el consumo de memoria es del orden de decenas de megabytes.
- GPU: no requiere GPU. El autor reporta mejoras de aproximadamente un 71% en RAM retenida en Python en la version 2.0.2 del SDK.
- GPU de consumo: irrelevante; el modelo no necesita aceleracion grafica y funciona en cualquier CPU moderna.
- Despliegue: paquete Python `lipi-lid` (>= 2.0.2), paquete npm `lipi-lid` (>= 2.0.2) para navegador y Node.js, y CLI `lipi`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de generacion.
- Latencia y throughput: 2,77 ms por frase en CPU de cuatro nucleos (AMD PRO A12-9800B R7); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Contexto | Rendimiento OOD reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Lipi Next v2.0.0 | Clasificador de idioma y spans | 13.430.879 | 23 lenguas indias + ingles | No disponible (clasificacion por frase) | 89,43% en OOD estricto (9 datasets) | MIT | Hugging Face, PyPI, npm |
| IndicLID-FTR | Clasificador de idioma | No disponible | Lenguas indias | No disponible | 53,96% en el mismo OOD del autor | No disponible | No disponible |
| GlotLID-v4-small | Clasificador de idioma | No disponible | Multilingue amplio | No disponible | 29,92% en el mismo OOD del autor | No disponible | No disponible |

Las cifras de IndicLID-FTR y GlotLID-v4-small proceden de la propia model card de Lipi Next, no de evaluaciones independientes. No se dispone de datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Fragmentos conversacionales muy cortos (<= 4 palabras): aunque la exactitud sube 5,18 puntos hasta el 77,36%, palabras ambiguas como "seri", "na" o "in" siguen teniendo ambiguedad real entre idiomas sin contexto; el autor reporta un 85,13% de exactitud selectiva cuando la confianza es baja.
- Todos los benchmarks son autoinformados por el autor; no hay evaluacion independiente de terceros.
- El modelo no genera texto ni razona: no debe usarse para tareas de comprension, resumen o generacion.
- La cobertura se limita a 23 lenguas indias y al ingles; otros idiomas o variedades no estan soportados.
- El formato de pesos es un bundle binario propietario empaquetado en gzip, no safetensors ni GGUF, lo que limita su uso con herramientas estandar de inferencia.
- La model card no detalla sesgos por dominio, genero o registro; no hay informacion disponible sobre sesgos conocidos.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene verificar las licencias de los corpus de entrenamiento citados (MIT, Apache-2.0 y otros) si se redistribuye el modelo.
- No hay informacion sobre el comportamiento con texto muy largo, ya que la arquitectura clasifica por frase y el tagger usa una ventana de contexto de mas o menos una palabra.

## Enlaces

- Hugging Face: https://huggingface.co/A35-777/Lipi_AI
- Repositorio del modelo: no disponible
- Paper: no disponible
- Blog o demo: no disponible
- Paquete Python `lipi-lid` en PyPI: no disponible
- Paquete npm `lipi-lid`: no disponible
