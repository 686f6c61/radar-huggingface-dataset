# mradermacher/Glaux-1.0-GGUF

## Resumen

Glaux-1.0 es un modelo de lenguaje de tipo asistente conversacional, especializado en uso de herramientas (tool use), desarrollado originalmente por Openwist y distribuido en formato GGUF por mradermacher. Se trata de un modelo compacto de aproximadamente 1.170 millones de parámetros (1,17B), derivado de una arquitectura base tipo transformer y ajustado mediante LoRA y posterior fusion (merged) para tareas de asistencia y function calling. Su licencia efectiva es lfm1.0, lo que condiciona su uso comercial.

Este repositorio concreto no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher para facilitar la inferencia local en CPU y GPU de gama baja. La relevancia practica del modelo reside en su tamano reducido (0,6-2,4 GB segun cuantizacion), que permite desplegarlo en hardware de consumo, y en su orientacion explicita a tool-use y flujos de asistente.

La informacion publica disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantizaciones y no aporta detalles sobre datos de entrenamiento, contexto o benchmarks. Los datos que no constan se indican como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado del modelo base Openwist/Glaux-1.0; detalles no disponibles) |
| Parametros totales | 1.170.340.608 (~1,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (licencia "other" en el campo license del repo) |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |
| Tamano del repo | 10,6 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer de ~1,17B parametros. Segun los tags del repositorio, el modelo base Openwist/Glaux-1.0 se construyo mediante un ajuste LoRA sobre una arquitectura subyacente y posteriormente se fusiono (merged) en un unico conjunto de pesos. Los tags indican especializacion en tool-use y comportamiento de asistente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio de mradermacher se limita a generar cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card indica que no se han generado cuantizaciones ponderadas/imatrix en el momento de la publicacion, y que podrian solicitarse mediante una discusion en la comunidad. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a rol de asistente.
- Uso de herramientas y function calling (tool-use), segun los tags del modelo.
- Integracion con endpoints compatibles (tag endpoints_compatible).
- Soporte de conversaciones multi-turno (tag conversational).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso explicito.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar dialogos multi-turno en ingles con un consumo de memoria de entre 0,6 y 2,4 GB segun cuantizacion, adecuado para entornos sin GPU dedicada.
- Automatizacion de function calling en agentes: gracias a su orientacion a tool-use, puede integrarse en flujos donde el modelo decide que herramienta invocar y con que parametros, por ejemplo en pipelines de automatizacion interna.
- Prototipado rapido de asistentes: su reducido tamano permite iterar sobre prompts y flujos de agente en un portatil antes de escalar a modelos mayores.
- Enrutamiento y clasificacion de intenciones: puede emplearse como primer eslabon de un sistema multi-modelo para decidir si una consulta requiere un modelo mayor o una llamada a herramienta.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K y Q3_K caben en entornos con poca RAM, utiles para demos o pruebas de concepto.
- Generacion de respuestas en asistentes de soporte de baja latencia: el tamano de 1,17B permite throughput alto en CPU con llama.cpp u Ollama, adecuado para tareas de clasificacion y respuesta breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6 GB (Q2_K) hasta 1,3 GB (Q8_0) y 2,4 GB (f16). La carga real depende del contexto y del backend.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones pequenas; tambien es viable en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. El modelo base en safetensors puede servirse con transformers; para vLLM o TGI no se confirma compatibilidad en la informacion disponible.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera baja latencia en hardware consumer, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glaux-1.0 (este repo, GGUF) | ~1,17B | no disponible | lfm1.0 | GGUF | Especializado en tool-use y asistente; solo ingles |
| Modelos de ~1B de proposito general | ~1B | variable | variable | safetensors/GGUF | No disponible comparativa directa en la informacion proporcionada |

No se dispone de datos de rendimiento ni de modelos comparables verificables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en ingles, puede reflejar sesgos de ese corpus.
- Riesgo de alucinacion: inherente a los modelos de ~1B; la capacidad de razonamiento y factualidad es limitada en comparacion con modelos mayores.
- Limitaciones de idioma: soporte unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Restricciones de licencia: la licencia lfm1.0 condiciona el uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de cualquier despliegue en produccion.
- Caveat de produccion: este repositorio es una redistribucion de cuantizaciones por un tercero (mradermacher); para trazabilidad conviene referenciar el modelo base Openwist/Glaux-1.0.
- No se han generado cuantizaciones ponderadas/imatrix, por lo que la calidad de las cuantizaciones pequenas puede ser inferior a la de variantes con imatrix.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Glaux-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Glaux-1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#Glaux-1.0-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
