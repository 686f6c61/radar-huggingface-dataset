# mradermacher/Bespoke-MiniChart-7B-GGUF

## Resumen

Bespoke-MiniChart-7B-GGUF es la distribucion en formato GGUF del modelo Bespoke-MiniChart-7B, desarrollado por Bespoke Labs y cuantizado por mradermacher. Se trata de un modelo de 7.612.756.480 parametros (aproximadamente 7,6 mil millones) orientado a tareas de comprension y analisis de graficos a partir de imagenes, aunque la model card disponible no detalla el pipeline ni las capacidades exactas.

Esta ficha cubre exclusivamente la version cuantizada en GGUF, que facilita la ejecucion en hardware de consumo mediante llama.cpp, Ollama y otros motores compatibles con GGUF. El repositorio ofrece 12 niveles de cuantizacion, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

Su relevancia practica radica en que permite desplegar un modelo de analisis visual de graficos en equipos con GPU de consumo o incluso en CPU, sin depender de infraestructura en la nube. La informacion publica sobre el modelo base es escasa: no se dispone de datos sobre arquitectura interna, contexto, datos de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun la libreria transformers; detalles internos no disponibles) |
| Parametros totales | 7.612.756.480 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type hf; tambien existen cuantizaciones ponderadas/imatrix en el repositorio i1) |

Tamano del repositorio: 68,1 GB (incluye todas las cuantizaciones). Fecha de creacion: 24 de abril de 2025.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Bespoke-MiniChart-7B. Los metadatos indican que el modelo original se distribuye para la libreria transformers y que esta version es una conversion a GGUF realizada con un proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1). El tamano de 7,6 mil millones de parametros es consistente con un transformer denso de escala 7B, pero no se confirma la arquitectura exacta ni si emplea mecanismos de atencion especiales.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. La denominacion MiniChart sugiere un enfoque en tareas de interpretacion de graficos, pero la model card no describe el procedimiento de entrenamiento ni los datos utilizados. La cuantizacion la realiza mradermacher mediante herramientas estandar del ecosistema GGUF; existe ademas una variante con cuantizaciones imatrix en el repositorio Bespoke-MiniChart-7B-i1-GGUF.

## Capacidades

- Analisis de graficos e imagenes: el nombre del modelo (MiniChart) apunta a capacidades de interpretacion de graficos, aunque la model card no detalla las tareas exactas soportadas.
- Generacion de texto conversacional: el modelo esta etiquetado como conversational y como modelo base para transformers.
- Capacidad multimodal: el modelo base se distribuye a traves de transformers, lo que sugiere entrada de imagen, pero no se confirma en la informacion disponible el soporte exacto de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (en), segun los metadatos del Hub.
- Modo de pensamiento (thinking mode) o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Extraccion de datos de graficos en informes: usar el modelo para transcribir series temporales, tendencias y valores de graficos en documentos financieros o cientificos, reduciendo el trabajo manual de digitalizacion de figuras.
- Automatizacion de analisis financiero: interpretar graficos de precios o balances extraidos de informes PDF y generar resumenes textuales en ingles para equipos de analisis.
- Accesibilidad de contenido visual: convertir graficos y diagramas en descripciones textuales para publicaciones o lectores con discapacidad visual, ejecutando el modelo localmente en infraestructura propia.
- Procesamiento por lotes en local: con cuantizaciones Q4_K_S (4,6 GB) o Q4_K_M (4,8 GB), es posible procesar grandes volumenes de imagenes en una estacion de trabajo sin coste de API ni transferencia de datos a terceros.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse con llama.cpp u Ollama en local, permite analizar documentos confidenciales con graficos sin salida de datos a la nube.
- Prototipado de aplicaciones de vision por computadora: servir como componente de extraccion de informacion visual dentro de pipelines de transformers o mediante servidores compatibles con la API de OpenAI (endpoints_compatible), integrándose en prototipos de analisis documental.
- Generacion de preguntas y respuestas sobre graficos: integrar el modelo en un asistente interno que responda preguntas concretas sobre figuras adjuntas, como valores maximos, tendencias o comparaciones entre series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card de la version cuantizada ni los metadatos del Hub incluyen puntuaciones en MMLU, HumanEval, GSM8K, ChartQA, PlotQA u otras metricas. No se dispone de comparaciones oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (inferencia; los valores anadidos de overhead de contexto pueden aumentar el uso real):
  - Q2_K: 3,1 GB, apto para GPU de 4-6 GB o CPU con suficiente RAM.
  - Q3_K_S / Q3_K_M / Q3_K_L: 3,6-4,2 GB, cabe en GPUs de 6 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 4,3-4,8 GB, apto para GPUs de 8 GB con margen limitado para contexto.
  - Q5_K_S / Q5_K_M: 5,4-5,5 GB, requiere GPU de 8-12 GB.
  - Q6_K: 6,4 GB, requiere 8-12 GB de VRAM.
  - Q8_0: 8,2 GB, recomendado GPU de 12 GB o mas.
  - f16: 15,3 GB, requiere GPU de 16-24 GB (la model card lo califica de "overkill").
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) ofrecen margen amplio; para Q8_0, GPUs de 16 GB como RTX 4080 o A4000 son suficientes; para f16, se requiere una GPU de clase A100 40 GB o H100 para contexto amplio. No hay datos especificos de rendimiento por GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en cuantizaciones de Q2_K a Q6_K, practicamente en cualquier GPU consumer moderna de 8 GB o mas; las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; la metadata indica endpoints_compatible, lo que permite servidores con API compatible con OpenAI. Tambien puede usarse via transformers si se dispone del modelo base en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware, la cuantizacion y el longitud de contexto empleada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada (no se incluyen datos de benchmarks ni de alternativas de la misma categoria, como otros modelos de analisis de graficos de tamano 7B). La tabla siguiente recoge unicamente lo que puede afirmarse con los datos disponibles.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bespoke-MiniChart-7B-GGUF (este) | 7,6B | no disponible | GGUF | no disponible | Hugging Face, 12 cuantizaciones |
| Bespoke-MiniChart-7B (base) | 7,6B | no disponible | transformers | no disponible | Hugging Face (bespokelabs) |
| Bespoke-MiniChart-7B-i1-GGUF | 7,6B | no disponible | GGUF (imatrix) | no disponible | Hugging Face (mradermacher) |
| Otras alternativas de analisis de graficos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, es probable que su rendimiento en otros idiomas sea limitado, aunque esto no se ha documentado.
- Riesgo de alucinacion: como todo modelo generativo de 7B, puede producir valores, tendencias o descripciones incorrectas al interpretar graficos; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles (en). La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas extensas de forma fiable.
- Restricciones de licencia: la licencia no esta disponible ni en la ficha del Hub ni en la model card. Antes de usar el modelo en produccion o con fines comerciales, debe consultarse la licencia del modelo base bespokelabs/Bespoke-MiniChart-7B.
- Cuantizacion: las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio velocidad/calidad. La cuantizacion f16 (15,3 GB) se describe como excesiva para el uso tipico.
- Version imatrix: las cuantizaciones ponderadas/imatrix estan en un repositorio separado y pueden ofrecer mejor calidad por tamano; no estan incluidas en este repositorio.
- Documentacion insuficiente: la model card de esta version es una plantilla generica de mradermacher y no describe las capacidades reales del modelo, por lo que cualquier uso en produccion deberia validarse empiricamente.
- Compatibilidad de pipeline: el campo pipeline del Hub no esta disponible, por lo que la integracion en herramientas de transformers puede requerir verificacion manual.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/mradermacher/Bespoke-MiniChart-7B-GGUF
- Modelo base: https://huggingface.co/bespokelabs/Bespoke-MiniChart-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Bespoke-MiniChart-7B-i1-GGUF
- Pagina de resumen del modelo cuantizado: https://hf.tst.eu/model#Bespoke-MiniChart-7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Compania de mradermacher: https://www.nethype.de/
