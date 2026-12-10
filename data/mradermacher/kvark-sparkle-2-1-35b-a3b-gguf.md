# mradermacher/Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Egzakta, publicado bajo licencia Apache 2.0 y orientado a tareas de razonamiento eficiente y agentes de programacion. El modelo combina una arquitectura MoE con mecanismos de razonamiento eficiente y multi-token prediction (MTP), segun indican las etiquetas de su model card. La version aqui descrita es una cuantizacion GGUF estatica producida por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo cuenta con 56.376.690.560 parametros totales segun los pesos en safetensors, aunque su denominacion comercial indica 35B-A3B, lo que sugiere aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token en el esquema MoE. Esta discrepancia entre el recuento real de safetensors y la denominacion del modelo debe tenerse en cuenta al planificar el despliegue. El repositorio GGUF ocupa 62,3 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de un proyector multimodal (mmproj) que sugiere capacidades de vision.

La relevancia de esta ficha radica en que se trata de una cuantizacion reciente (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, lo que indica que es un modelo de nicho o de reciente publicacion. La informacion disponible es limitada: la model card del cuantizador es generica y no incluye detalles sobre entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con multi-token prediction (MTP), segun etiquetas de la model card |
| Parametros totales | 56.376.690.560 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (inferido de la denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura Mixture of Experts (MoE) con mecanismos de multi-token prediction (MTP). Las etiquetas de la model card incluyen "qwen4", lo que sugiere que la arquitectura esta basada o inspirada en la familia Qwen 4. Tambien aparecen las etiquetas "reasoning" y "efficient-reasoning", lo que indica que el modelo ha sido optimizado para tareas de razonamiento con un coste computacional reducido, probablemente mediante modos de pensamiento controlados o decodificacion eficiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card del cuantizador no incluye estos detalles y la del modelo base no ha sido proporcionada. La presencia de un proyector multimodal (mmproj) en el repositorio GGUF sugiere que el modelo base tiene capacidades de vision, aunque no se detalla la arquitectura del encoder visual ni el volumen de datos multimodales utilizados.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta etiquetado como "reasoning" y "efficient-reasoning", lo que indica capacidad para tareas de razonamiento multi-paso con un enfoque en eficiencia computacional.
- Programacion y agentes de codigo: la etiqueta "coding-agents" sugiere soporte para generacion de codigo y tareas de agente en entornos de desarrollo.
- Capacidades multimodales: la presencia de archivos mmproj (proyector multimodal) en el repositorio GGUF indica soporte para entrada de imagenes, aunque no se detalla el alcance.
- Multi-token prediction (MTP): segun las etiquetas, el modelo incorpora prediccion de multiples tokens, lo que puede acelerar la decodificacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: inferido de las etiquetas "coding-agents" y "reasoning"; no se detalla el mecanismo.
- Capacidades multilingues: limitadas al ingles segun el campo "language" de la model card.
- Modo de pensamiento (thinking mode): no confirmado explicitamente; las etiquetas de razonamiento sugieren algun mecanismo de este tipo, pero no se detalla.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, aprovechando su orientacion a agentes de codigo y su eficiencia MoE (aproximadamente 3B parametros activos), que reduce el coste por token en comparacion con un modelo denso de 35B.
- Asistente de razonamiento eficiente: en entornos con presupuesto computacional ajustado, la arquitectura MoE permite ejecutar tareas de razonamiento multi-paso con una fraccion de los parametros activos, adecuado para sistemas de soporte a decisiones.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPUs consumer con 24 GB o menos de VRAM, segun el tamano del archivo cuantizado, lo que facilita prototipado local.
- Analisis de documentos con imagenes: el proyector multimodal (mmproj) permite procesar entradas visuales, util para extraccion de informacion de capturas, diagramas o documentos escaneados, aunque el soporte multilingue se limita al ingles.
- Educacion y tutoria tecnica: el modelo puede generar explicaciones paso a paso de conceptos de programacion o matematicas, aprovechando su modo de razonamiento, en entornos de habla inglesa.
- Investigacion en eficiencia de modelos MoE: al ser una cuantizacion GGUF de un MoE con MTP, sirve como banco de pruebas para estudiar el equilibrio entre calidad y coste en decodificacion especulativa y cuantizacion de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para Q8_0 se requiere aproximadamente el tamano del archivo (cercano a los 35-56 GB segun el recuento real de parametros); para Q4_K_M, aproximadamente 20-25 GB; para Q3_K_M, aproximadamente 15-18 GB; para Q2_K, aproximadamente 12-14 GB. Estas cifras son estimaciones basadas en el tamano del repositorio (62,3 GB) y el numero de parametros, no datos confirmados.
- GPU recomendadas: para Q8_0 o f16, GPUs con 48-80 GB (A100 80GB, H100). Para Q4_K_M, una RTX 4090 (24 GB) podria ser suficiente si el modelo cabe ajustado; para Q3_K_M o Q2_K, GPUs consumer de 16-24 GB.
- Cabe en GPU consumer: probablemente si, en cuantizaciones Q2_K a Q4_K_M, dependiendo de la VRAM disponible y de si se descargan expertos a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base (safetensors) podria desplegarse con vLLM o TGI si soporta la arquitectura MoE concreta, pero no se confirma.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con aproximadamente 3B parametros activos y MTP sugiere un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. La model card no incluye benchmarks ni detalles de arquitectura que permitan una comparacion fiable. Se indica "no disponible".

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles, lo que limita su uso en produccion para castellano u otros idiomas sin evaluacion adicional.
- Sesgos conocidos: no se documentan en la informacion disponible; como modelo entrenado con datos web, es probable que herede sesgos, pero no se puede confirmar.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no se puede evaluar la fiabilidad factual.
- Licencia: Apache 2.0 permite uso comercial, pero se debe verificar la procedencia de los datos de entrenamiento y las licencias de los componentes base (posible base Qwen 4) antes de un despliegue comercial.
- Discrepancia de parametros: la denominacion 35B-A3B no coincide con los 56,3B parametros de safetensors, lo que puede afectar a las estimaciones de VRAM y coste; se recomienda verificar el modelo base antes de planificar el despliegue.
- Cuantizaciones estaticas: el cuantizador indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion, lo que puede reducir la calidad en comparacion con cuantizaciones ponderadas.
- Soporte limitado: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Capacidades multimodales: el proyector mmproj sugiere vision, pero no se detalla la resolucion, el tipo de imagenes soportadas ni la calidad; se debe validar antes de usar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Kvark-Sparkle-2.1-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
