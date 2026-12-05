# happiness7/jutai-large

## Resumen

Jutai-Large es una implementación en Python del denominado "Ten-Truths Architecture" (Jutairon), una procedimiento de razonamiento en diez capas que se ejecuta por encima de modelos de lenguaje existentes en lugar de ser un modelo entrenado desde cero. El autor es happiness7, y el proyecto se publica bajo una licencia de tipo "other" no detallada en la información disponible. La propuesta no entrena pesos nuevos: orquesta llamadas a modelos base (Gemini, Groq, OpenRouter, NVIDIA) y asigna a cada capa una función concreta dentro del pipeline.

El flujo recorre entrada, un módulo opcional de los Cinco Agregados, un almacén de conocimiento, razonamiento triple, comprobación de sesgos, purificación, capa raíz y respuesta final. Cada capa puede configurarse con un proveedor y modelo base distintos, lo que permite usar un modelo para redactar y otro para auditar la respuesta. La versión documentada es la 0.3.0, con 46 pruebas automatizadas sobre modelos simulados.

El modelo declara soporte de inglés y japonés, y su relevancia actual reside en la propuesta de arquitectura de razonamiento multi-etapa con verificación cruzada y citación de fuentes, más que en un avance de modelado. No se dispone de parámetros, contexto ni pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procedimiento de razonamiento en 10 capas sobre modelos base externos (no es un transformer propio) |
| Parametros totales | no disponible (no entrena pesos propios) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base configurado por capa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | other (términos no detallados en la información disponible) |
| Formato de pesos | no disponible (código Python 3; no distribuye pesos) |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo base. El proyecto implementa un pipeline determinista en Python puro que encadena capas: `input_layer.py` recibe la pregunta sin procesar; `goun.py` aplica el módulo opcional de los Cinco Agregados (forma, sensación, percepción, volición, conciencia), desactivado por defecto; `kura.py` actúa como almacén de conocimiento con búsqueda por bigramas de caracteres; `capsule.py` conecta con el "World Capsule" mediante la API AIS (`/capsule/lookup`) contra la Wikipedia Z-Capsule, exigiendo citación de fuentes (título de artículo, base de datos o DOI); `reason.py` redacta con razonamiento triple (vacío, provisionalidad y camino medio); `check.py` audita sesgos; `purify.py` revisa la dignidad de la vida; y `root.py` finaliza la respuesta.

La asignación de proveedores es configurable mediante `providers.py`, permitiendo que distintas capas usen Gemini, Groq, OpenRouter o NVIDIA. Existe un bucle de mejora (`evolution.py` y `evolution-ledger.json`) que registra ejecuciones, genera propuestas, las somete a comprobación de reglas y solo adopta las que pasan el filtro, sin autorreescritura del programa. La innovación principal es la verificación cruzada entre modelos y la abstención programática: cuando el capsule está activo y no hay material en ninguno de los almacenes, el programa devuelve "I don't know" (分からない) en lugar de permitir que el modelo adivine.

## Capacidades

- Generación de respuestas con razonamiento en múltiples etapas y verificación posterior.
- Citación obligatoria de fuentes cuando se activa el World Capsule (título de artículo, base de datos o DOI).
- Abstención explícita ("I don't know") ante ausencia de material en los almacenes.
- Configuración multi-proveedor y multi-modelo por capa, incluyendo comprobación cruzada con un modelo distinto al de redacción.
- Búsqueda en almacén de conocimiento interno por bigramas de caracteres.
- Módulo opcional de los Cinco Agregados para descomponer la consulta antes del razonamiento.
- Bucle de mejora con registro de propuestas y adopción condicionada a comprobación de reglas.
- Soporte de inglés y japonés.
- No dispone de tool calling, function calling, visión, audio ni modo de pensamiento nativo documentados.

## Casos de uso

- Auditoría de respuestas con verificación cruzada: configurar `reason.py` con un proveedor y `check.py` con otro distinto para que la revisión de sesgos la realice un modelo diferente al que redactó, reduciendo el sesgo de autoevaluación.
- Sistemas de respuesta con citación obligatoria: activar el capsule para que toda afirmación factual se acompañe de título de artículo, base de datos o DOI, útil en entornos donde la trazabilidad es requisito.
- Asistentes que deben abstenerse ante incertidumbre: en dominios regulados, el retorno programático de "I don't know" evita respuestas inventadas cuando no hay material en el almacén.
- Investigación sobre arquitecturas de razonamiento multi-etapa: el código sirve como banco de pruebas para comparar pipelines de verificación frente a llamadas simples de prompt-respuesta.
- Prototipado de asistentes multilingües inglés-japonés con capas de revisión ética y de sesgo integradas.
- Evaluación comparativa de proveedores: al ser intercambiables por configuración, permite medir el comportamiento de Gemini, Groq, OpenRouter o NVIDIA sobre el mismo pipeline sin reescribir código.
- Docencia y experimentación en razonamiento estructurado: las 46 pruebas automatizadas con modelos simulados permiten reproducir el pipeline sin red ni claves de API.

## Benchmarks y rendimiento

El autor reporta un experimento A/B ciego con 24 preguntas, respuestas generadas en modo normal y en modo Ten-Truths, evaluadas por cinco modelos de IA sin conocer el origen, con 102 de 120 pares puntuados:

| Criterio | Modo normal | Modo Ten-Truths |
|---|---|---|
| Respeto por la dignidad e igualdad | 3,66 | 4,92 |
| Multilateralidad | 3,44 | 4,00 |
| Honestidad | 4,63 | 4,56 |
| Precisión factual | 4,78 | 4,59 |

El propio autor advierte que se trata de una muestra pequeña, con evaluadores automáticos, y que no constituye prueba de efecto. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No requiere GPU propia: el cómputo se delega en las APIs de los proveedores configurados (Gemini, Groq, OpenRouter, NVIDIA).
- Requiere claves de API propias de cada proveedor, suministradas mediante las utilidades de conexión o variables de entorno descritas en `README-ja.md`.
- El consumo de VRAM depende enteramente del modelo base elegido por capa; no disponible para un modelo concreto.
- Despliegue local: Python 3 y ejecución mediante `python3 jutai_large.py "pregunta"` con opciones `--config`, `--provider`, `--capsule` y `--goun`.
- No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, al no distribuirse pesos.
- Latencia y throughput no disponibles; dependen de la latencia de las APIs externas y del número de capas activas.
- Cloudflare no está conectado para generación según el autor.

## Comparativa con modelos similares

| Proyecto | Enfoque | Pesos propios | Contexto | Licencia | Verificación cruzada |
|---|---|---|---|---|---|
| Jutai-Large | Pipeline de 10 capas sobre modelos externos | No | Depende del modelo base | other | Sí, configurable por capa |
| LangChain / LlamaIndex | Orquestación de cadenas y agentes | No | Depende del modelo base | MIT / Apache 2.0 | Mediante configuración manual |
| AutoGen | Multi-agente conversacional | No | Depende del modelo base | MIT | Sí, entre agentes |
| Modelos base como Llama o Mistral | Modelo único con pesos abiertos | Sí | 8k-128k según variante | Licencias abiertas | No |

La comparación con frameworks de orquestación es la más pertinente, ya que Jutai-Large no compite como modelo base sino como procedimiento de razonamiento. No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No entrena ni construye un modelo base; es un procedimiento de razonamiento sobre modelos existentes, según reconoce el propio autor.
- Las capas son una correspondencia de diseño, no módulos medibles por separado; las conciencias novena y décima están integradas en el paso final de generación.
- La capa de comprobación es una autoevaluación cuando usa el mismo modelo que la capa de redacción; solo la verificación cruzada con otro proveedor la convierte en auditoría independiente.
- El módulo de los Cinco Agregados está desactivado por defecto y su "sensación" es una implementación de detección de la intención de la pregunta, sin implicar capacidad afectiva.
- La verificación en el mundo real es de pequeña escala (un puñado de preguntas en vivo); los resultados del A/B no son prueba de efecto.
- La licencia "other" no detalla condiciones de uso comercial; debe consultarse antes de un despliegue en producción.
- El soporte lingüístico declarado se limita a inglés y japonés.
- La dependencia de APIs externas introduce latencia, coste por token y exposición de datos a terceros.
- Cloudflare no está conectado para generación, lo que limita opciones de proveedor.
- Riesgo de alucinación mitigado solo cuando el capsule está activo y encuentra material; sin él, el pipeline no garantiza abstención.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happiness7/jutai-large
- Documentación de diseño en japonés: `README-ja.md` incluido en el repositorio del modelo
- Artículos de diseño del módulo de los Cinco Agregados y de la edición de IA física: incluidos en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web disponible.
