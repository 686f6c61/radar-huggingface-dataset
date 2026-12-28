# larql/gemma-3-4b-it

## Resumen

`larql/gemma-3-4b-it` es un contenedor VINDEX3 del modelo `google/gemma-3-4b-it` de Google, publicado por el autor larql el 6 de noviembre de 2026. No es un modelo nuevo ni un ajuste fino: contiene los pesos BF16 originales de Gemma 3 4B instruct, sin modificar, empaquetados junto a la estructura del modelo como un grafo ejecutable e inspeccionable para el runtime LARQL.

El objetivo del contenedor es doble. Por un lado, permite ejecutar el modelo desde la CLI de LARQL (`larql pull`, `larql run`, `larql chat`, `larql serve` con API compatible con OpenAI) y consultarlo mediante el lenguaje LQL o el comando `vindex3 observe`. Por otro, expone la topología interna del transformer como grafo, lo que facilita tareas de análisis, depuración y trazabilidad de la inferencia sobre los pesos originales.

El repositorio ocupa 8,6 GB y se deriva exactamente de la revisión `google/gemma-3-4b-it@093f9f388b31de276ce2de164bdc2081324b9767`, con digests de verificación documentados en `PROVENANCE.md`. La licencia aplicable es la Gemma Terms of Use. En esta build de LARQL solo está soportada la generación de texto: los pesos de visión viajan en el contenedor, pero el runtime no admite entrada de imagen ni audio para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 3 (heredada de `google/gemma-3-4b-it`); empaquetada como grafo ejecutable VINDEX3 |
| Parametros totales | 4B (según la nomenclatura del modelo base; cifra exacta no disponible en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor almacena los pesos BF16 originales sin modificar |
| Idiomas soportados | No disponibles en la información proporcionada (los del modelo base Gemma 3) |
| Licencia | Gemma Terms of Use (https://ai.google.dev/gemma/terms) |
| Formato de pesos | BF16 dentro de contenedor VINDEX3 (runtime `larql`) |
| Tamaño del repositorio | 8,6 GB |
| Modelo base | `google/gemma-3-4b-it` (revisión 093f9f388b31de276ce2de164bdc2081324b9767) |
| Librería | `larql` |
| Descargas / likes | 0 / 0 |
| Fecha de creación / actualización | 2026-11-06 / 2026-12-24 |

## Arquitectura y entrenamiento

El contenedor no introduce entrenamiento propio: reproduce los pesos BF16 de `google/gemma-3-4b-it` sin modificación y añade una representación de la estructura del modelo como grafo ejecutable e inspeccionable (formato VINDEX3). Esa representación es la que consume el runtime LARQL para ejecutar inferencia, servir una API compatible con OpenAI y permitir inspección con `vindex3 observe` y consultas en LQL.

Al tratarse de un repackaging, los datos de entrenamiento, la composición del dataset y las fases de alineamiento (RLHF/DPO) son los del modelo base de Google, no los de este repositorio. La ficha no aporta información adicional sobre ellos, por lo que no se dispone de cifras de tokens de entrenamiento ni de detalles sobre innovaciones del modelo original. La única particularidad técnica atribuible a este contenedor es el formato VINDEX3 y su integración con LARQL, con digests de procedencia verificables en `PROVENANCE.md`.

## Capacidades

- Generación de texto en modo instruct (`run`, `chat` y `serve`).
- Servicio HTTP con API compatible con OpenAI mediante `larql serve`.
- Inspección de la estructura interna del modelo como grafo (`vindex3 observe`) y consultas con el lenguaje LQL.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles en la información proporcionada).
- Pesos de visión incluidos en el contenedor, pero **no utilizables** en esta build: el runtime no admite imagen ni audio para este modelo.
- Soporte de tool calling, agentes, modo de razonamiento o decodificación especulativa: no disponible en la información proporcionada.

## Casos de uso

- **Evaluación de modelos en local desde CLI**: `larql pull` y `larql run` permiten descargar y ejecutar el modelo con una sola orden, útil para pruebas rápidas de calidad de respuesta en un equipo de desarrollo sin montar un stack de inferencia completo.
- **Sustitución de endpoint compatible con OpenAI**: `larql serve gemma-3-4b-it --port 8080` expone una API OpenAI-compatible que puede apuntarse desde clientes existentes (SDKs de OpenAI, frameworks de orquestación) cambiando solo la URL base, lo que simplifica prototipos de aplicaciones de chat.
- **Investigación sobre interpretabilidad y estructura interna**: al exponer la topología del transformer como grafo ejecutable, el contenedor sirve para inspeccionar capas, conexiones y flujo de activaciones con `vindex3 observe`, sin necesidad de instrumentar manualmente el modelo.
- **Auditoría de procedencia de pesos**: los digests de `PROVENANCE.md` y la referencia a una revisión concreta de `google/gemma-3-4b-it` permiten verificar que los pesos desplegados coinciden con los publicados por Google, algo relevante en entornos con requisitos de trazabilidad.
- **Prototipado de asistentes de texto en estaciones de trabajo**: un modelo de 4B en BF16 que ocupa 8,6 GB de repositorio es viable en GPUs de gama alta de consumo para tareas de generación y resumen de documentos en un entorno controlado.
- **Docencia y formación en arquitecturas de LLM**: el formato permite mostrar a estudiantes cómo se estructura un transformer real y cómo se ejecuta paso a paso mediante LQL y el comando de observación, usando pesos de referencia en lugar de implementaciones simplificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones propias y, al repackaging de pesos sin modificar, los resultados de referencia serían los del modelo base `google/gemma-3-4b-it`, que no se detallan en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada**: los pesos se distribuyen en BF16 y el repositorio ocupa 8,6 GB, lo que implica del orden de 8-10 GB de VRAM solo para pesos, más memoria para KV cache y overhead del runtime. La cifra exacta no está publicada.
- **GPU recomendadas**: no disponible en la información proporcionada. Por el tamaño en BF16, encaja en tarjetas con 16 GB o más, como A100 40/80 GB, H100 o L40S; las cifras concretas de rendimiento no se detallan.
- **GPU de consumo**: previsiblemente viable en RTX 4090 (24 GB) y en tarjetas de 16 GB, aunque no se proporcionan requisitos oficiales del runtime LARQL.
- **Opciones de despliegue**: runtime propio de LARQL (CLI `larql run`/`larql chat`, servidor `larql serve` con API compatible con OpenAI). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `larql/gemma-3-4b-it` | 4B (BF16) | No disponible | Contenedor VINDEX3 / LARQL | Gemma Terms of Use | Publicado por larql, 0 descargas |
| `google/gemma-3-4b-it` | 4B | No disponible en la información proporcionada | Pesos originales (safetensors) | Gemma Terms of Use | Modelo base oficial |
| Otras alternativas de 4B (Qwen, Llama, Phi) | 4B aprox. | No disponible | Safetensors / GGUF | Diversas | No evaluadas en la información proporcionada |

La comparación relevante es con el modelo base: los pesos son idénticos y la licencia la misma, por lo que la elección entre ambos depende exclusivamente del runtime (LARQL frente a un stack estándar) y de la necesidad de inspeccionar la estructura interna. No se ofrecen datos comparativos de rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- **Sin utilidades completas de Gemma 3**: aunque el contenedor incluye los pesos de visión, esta build de LARQL no acepta entradas de imagen ni audio, de modo que no se pueden usar las capacidades multimodales del modelo original.
- **Licencia restrictiva**: el uso y la redistribución están sujetos a las Gemma Terms of Use, incluida la sección 3.2 de restricciones de uso y la Gemma Prohibited Use Policy; hay que revisarlas antes de cualquier despliegue comercial.
- **Runtime de nicho**: depende de LARQL y del formato VINDEX3, con 0 descargas y 0 likes en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la interoperabilidad con infraestructura ya desplegada.
- **Tamaño en BF16**: 8,6 GB de repositorio sin cuantización publicada dificulta el despliegue en hardware limitado.
- **Metadatos incompletos**: no se indican pipeline, idiomas soportados, longitud de contexto, benchmarks ni requisitos de hardware en la información disponible.
- **Riesgos intrínsecos del modelo base**: sesgos, alucinaciones y limitaciones idiomáticas propios de `google/gemma-3-4b-it` no se documentan en este repositorio y deben consultarse en la ficha del modelo base de Google.
- **Verificación de procedencia**: conviene comprobar los digests de `PROVENANCE.md` y fijar la revisión concreta del modelo base antes de usar los pesos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Proyecto VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Archivos del repositorio: `PROVENANCE.md`, `GEMMA_TERMS.txt` (incluidos en el propio repositorio de Hugging Face)
