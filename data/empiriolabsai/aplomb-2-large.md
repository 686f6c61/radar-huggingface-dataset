# empiriolabsai/aplomb-2-large

## Resumen

Aplomb 2 Large es un modelo de decisión desarrollado por EmpirioLabs AI que responde preguntas tipadas sobre un estado en lugar de generar texto libre. Acepta cuatro tipos de pregunta: `choice` (elegir entre opciones dadas), `noul` (sí o no), `score` (un nivel en una escala) y `tool` (qué función invocar y con qué valores en sus argumentos de conjunto cerrado). Devuelve una probabilidad para cada opción de cada pregunta en una sola petición, sin generar texto.

El modelo es un ensemble de dos modelos de decisión abiertos: karpo-decision-31B (MachinePulse) y Jeffan-27B-1211 (tattrongvu), cuyas probabilidades se promedian para texto y JSON. Las imágenes las resuelve karpo-decision-31B, mientras que el audio, el vídeo y las entradas de texto largas se delegan a los pesos de contexto largo de Aplomb 2 (un modelo separado de EmpirioLabs AI). Soporta entradas de hasta 1.000.000 de tokens leídas íntegramente.

Su relevancia actual radica en que lidera el ranking por defecto del leaderboard S1MB en inglés (1.º de 217, Borda 90,13) y en japonés (1.º de 67, Borda 93,86), y obtiene el índice público más alto de la suite Decision Index 0.3 con 75,66 sobre 140.620 peticiones. Está publicado bajo licencia Apache 2.0 y pensado para despliegue en una sola GPU de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de decisión (karpo-decision-31B + Jeffan-27B-1211, con pesos de contexto largo de Aplomb 2 para entradas extensas) |
| Parametros totales | No disponible (el repositorio ocupa 116,4 GB; los miembros son de 31B y 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens (los miembros leen 32.768 y 65.536 tokens; por encima se usan los pesos de contexto largo de Aplomb 2) |
| Tipos de cuantizacion | fp8 (etiqueta del modelo); no se detallan más variantes |
| Idiomas soportados | Inglés (etiqueta `en`); evaluado también en japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Aplomb 2 Large no es un transformer monolítico entrenado de cero, sino un sistema de decisión compuesto. El núcleo para texto y JSON es un ensemble de dos modelos abiertos: karpo-decision-31B, leído con su propio motor `karpo-decision`, y Jeffan-27B-1211, leído con `jeffan_engine` incluido en `jeffan/inference/`. Para cada pregunta de elección, la respuesta es la media de las probabilidades por opción de ambos miembros y la opción más probable; para preguntas de sí/no, la media de P(verdadero). Las imágenes se enrutan a karpo-decision-31B y el audio, el vídeo y el texto que excede los límites de los miembros (32.768 y 65.536 tokens) se enrutan a los pesos de contexto largo de Aplomb 2, que se descarga por separado y se ejecuta en su propio entorno de Python.

El modelo está empaquetado en fp8 y etiquetado como multimodal y de contexto largo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es el enrutado por tipo de entrada y longitud, junto con la agregación de probabilidades entre miembros y la capacidad de devolver evidencia (citas con desplazamientos de caracteres), abstención y selección de herramientas.

## Capacidades

- Respuesta a preguntas tipadas: `choice`, `noul` (sí/no), `score` (escala) y `tool` (función y valores de argumentos de conjunto cerrado).
- Probabilidad para cada opción de cada pregunta en una sola petición, con múltiples preguntas por solicitud.
- Entradas multimodales: texto, objetos y arrays JSON, imágenes, audio y vídeo.
- Contexto largo de hasta 1.000.000 de tokens leídos en su totalidad.
- Evidencia: citas del texto de entrada que respaldan cada respuesta, con desplazamientos de caracteres.
- Abstención: probabilidad de que el estado no contenga la respuesta (`abstain: true`).
- Selección de herramientas con valores de argumentos de conjunto cerrado.
- Multilingüe: inglés como idioma declarado y evaluación en japonés.
- No genera texto: la salida son probabilidades y decisiones estructuradas.

## Casos de uso

- Clasificación documental a gran escala: el modelo puede recibir lotes de documentos y responder preguntas de elección sobre su contenido con una probabilidad por opción, lo que permite umbrales de confianza y revisión humana.
- Enrutado y triaje de tickets: con preguntas `choice` sobre categoría y `score` sobre urgencia, se obtiene una decisión estructurada por ticket sin generar texto, adecuada para pipelines automatizados.
- Extracción de campos con evidencia: activando `evidence: true`, devuelve las citas que respaldan cada respuesta con desplazamientos de caracteres, útil para auditoría y verificación en procesos regulados.
- Selección de herramientas en agentes: las preguntas `tool` permiten decidir qué función invocar y con qué valores en argumentos de conjunto cerrado, integrándose en orquestadores de agentes.
- Análisis de audio y vídeo: al delegar en los componentes de Aplomb 2, puede responder sobre grabaciones (VocalSound, CREMA-D, ESC-50) y vídeo (TempCompass, NExT-QA, Video-MME), por ejemplo para clasificar llamadas o revisar material audiovisual.
- Búsqueda de agujas en documentos largos: con contexto de hasta 1.000.000 de tokens, localiza un hecho en textos extensos (probabilidad superior a 0,99999 en 100.000, 200.000, 950.000 y 995.000 tokens) en tiempos de 14 segundos a 5 minutos en una RTX PRO 6000.
- Moderación y verificación de contenido: preguntas de sí/no con probabilidad media entre miembros para decidir si un texto cumple una política, con abstención cuando el estado no permite responder.

## Benchmarks y rendimiento

| Benchmark | Aplomb 2 Large | Referencia |
|---|---|---|
| S1MB English v1 (137 benchmarks), Borda | 90,13 (1.º de 217) | Superion S1 89,33 (p), Darwin-27B-ZTC-v9 88,87 (p) |
| S1MB English v1, Task Avg | 74,58 | Superion S1 75,06 (p) |
| S1MB Japanese v1 (27 benchmarks), Borda | 93,86 (1.º de 67) | StartLux-Decision-v1.1-27B 84,96 (p), pplx-decider-v1.3 84,60 (p) |
| S1MB Japanese v1, Task Avg | 66,38 (1.º de 67) | gemini-decision-1 62,93 (p) |
| Decision Index 0.3 public suite (140.620 peticiones), índice público | 75,66 | Copernicus-57B 75,34 (p), karpo-decision-31B 75,05 (p) |
| Atlan Decision Bench (1.071 casos), accuracy | 93,00 % | |
| Typed Decisions test (2.000 decisiones), accuracy | 75,35 % | |
| JevBench public items (231), accuracy | 92,21 % | |

Resultados de audio y vídeo (respondidos por los componentes de Aplomb 2):

| Benchmark | Decisiones | Accuracy |
|---|---:|---:|
| VocalSound | 3.591 | 91,67 |
| CREMA-D | 1.117 | 80,21 |
| ESC-50 | 2.000 | 78,70 |
| MMAU-mini | 1.000 | 64,80 |
| MMSU | 1.000 | 63,80 |
| TempCompass | 4.033 | 80,26 |
| NExT-QA | 1.000 | 81,40 |
| Video-MME (short) | 900 | 72,22 |

Latencia en una RTX PRO 6000 (750 peticiones de la suite pública del Decision Index, una a una): mediana 137 ms, media 476 ms, percentil 80 de 438 ms.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 116,4 GB; el despliegue de texto e imágenes cabe en una GPU de 96 GB según el autor. No se detalla la VRAM exacta por componente.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la referencia medida por el autor; para los miembros por separado, GPU de clase A100/H100 según su tamaño (31B y 27B), aunque no se proporcionan cifras específicas.
- GPU de consumo: no disponible; el tamaño del ensemble y los pesos fp8 hacen improbable su ejecución en GPU de consumo sin cuantización adicional, dato no confirmado.
- Opciones de despliegue: los miembros se leen con sus propios motores (`karpo-decision` y `jeffan_engine`); Aplomb 2 se ejecuta en su propio paquete de Python y entorno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 137 ms por petición y media de 476 ms en la suite pública; para contexto largo, de 14 segundos (100.000 tokens) a 5 minutos (995.000 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aplomb 2 Large | Ensemble 31B + 27B | 1.000.000 tokens | Borda 90,13 en S1MB EN; índice 75,66 en Decision Index 0.3 | Apache 2.0 | Hugging Face |
| Superion S1 | No disponible | No disponible | Borda 89,33 en S1MB EN; Task Avg 75,06 | No disponible | Referenciado como publicado (p) |
| Copernicus-57B | 57B | No disponible | Índice 75,34 en Decision Index 0.3 | No disponible | Referenciado como publicado (p) |
| karpo-decision-31B | 31B | 32.768 tokens | Índice 75,05 en Decision Index 0.3 | No disponible | Hugging Face (miembro del ensemble) |

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades y decisiones estructuradas; no sirve para tareas generativas.
- Idioma declarado únicamente inglés; el rendimiento en otros idiomas (incluido el japonés evaluado) depende de los benchmarks publicados y no está garantizado.
- Los benchmarks son en su mayoría mediciones del propio autor (20 y 21 de noviembre de 2026); los valores marcados (p) proceden de terceros y no se han verificado de forma independiente.
- Riesgo de alucinación en las respuestas de elección: aunque devuelve probabilidades, una opción con alta confianza puede ser incorrecta; la abstención solo está disponible si se solicita.
- Dependencia de componentes externos: el ensemble requiere descargar y ejecutar karpo-decision-31B, Jeffan-27B-1211 y Aplomb 2 por separado, cada uno con su propio motor y entorno, lo que complica el despliegue y la reproducibilidad.
- El texto que excede los límites de los miembros se delega a los pesos de contexto largo de Aplomb 2; el comportamiento en ese rango no está cubierto por los benchmarks de texto de los miembros.
- El audio y el vídeo se responden con los componentes de Aplomb 2, no con los miembros del ensemble, por lo que sus resultados no son directamente comparables con los de texto.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base (karpo-decision-31B y Jeffan-27B-1211) deben verificarse por separado antes de producción.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/empiriolabsai/aplomb-2-large
- Licencia: https://huggingface.co/empiriolabsai/aplomb-2-large/blob/main/LICENSE
- Web de EmpirioLabs AI: https://empiriolabs.ai
- Documentación: https://docs.empiriolabs.ai
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Modelo Aplomb 2: https://huggingface.co/empiriolabsai/aplomb-2
- Modelo base karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base Jeffan-27B-1211: https://huggingface.co/tattrongvu/Jeffan-27B-1211
