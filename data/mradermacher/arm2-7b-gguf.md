# mradermacher/ARM2-7B-GGUF

## Resumen

ARM2-7B-GGUF es la distribucion en formato GGUF del modelo ARM2-7B, un modelo de lenguaje de 7.615.616.512 parametros (7,6 mil millones) desarrollado por el equipo arm-team y cuantizado por mradermacher (empresa nethype GmbH). Resuelve el problema de ejecutar un modelo conversacional de 7B en entornos de consumo y servidores sin GPU de gran capacidad, ofreciendo versiones cuantizadas desde Q2_K (3,1 GB) hasta f16 (15,3 GB).

La relevancia actual radica en que el modelo base se publica bajo licencia MIT, lo que permite uso comercial sin restricciones, y la disponibilidad de cuantizaciones GGUF lo hace compatible con llama.cpp, Ollama y otros motores de inferencia locales. El repo incluye ademas suplementos multimodales (mmproj) en Q8_0 y f16, lo que sugiere que el modelo base incorpora capacidades de vision o audio, aunque la model card no lo detalla explicitamente.

La ficha recoge los datos disponibles en el Hub y la model card; los apartados que no constan en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (metadatos indican transformers; se desconoce si es dense, MoE o hybrid) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS (mas mmproj Q8_0 y f16); variantes ponderadas/imatrix en repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | GGUF (modelo base en formato transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ARM2-7B en la documentacion proporcionada. Los metadatos del Hub indican que el modelo original se distribuye en formato transformers y que la version GGUF ha sido convertida y cuantizada por mradermacher con convert_type "hf" y quantize_version 2. Se desconoce si emplea un transformer clasico, una mezcla de expertos (MoE) o una arquitectura hibrida, asi como el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF, DPO u otras.

La model card de la cuantizacion indica que el modelo base es arm-team/ARM2-7B y que se ofrecen tanto cuantizaciones estaticas (este repo) como cuantizaciones ponderadas/imatrix en el repo mradermacher/ARM2-7B-i1-GGUF. La presencia de ficheros mmproj (Q8_0 y f16) sugiere soporte multimodal en el modelo base, aunque no se especifica el tipo de modalidad (vision, audio u otra). No se documentan innovaciones tecnicas concretas como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational" y el campo language "en" del Hub.
- Capacidades multimodales presumibles por la presencia de ficheros mmproj, sin detalle de la modalidad en la documentacion.
- Razonamiento, generacion de codigo, matematicas y otras capacidades: no documentadas en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento tipo "thinking" o cualquier caracteristica especial: no disponible.

## Casos de uso

- Atencion al cliente en ingles sobre despliegue local: el modelo puede gestionarse como un chatbot conversacional en ingles mediante llama.cpp u Ollama, con la licencia MIT facilitando su integracion en productos comerciales.
- Prototipado de asistentes en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_S (4,6 GB) y Q3_K_M (3,9 GB) permiten ejecutar el modelo en CPU con RAM moderada.
- Despliegue en edge y dispositivos de consumo: la cuantizacion Q2_K (3,1 GB) reduce el requisito de memoria a niveles compatibles con portatiles y mini-PCs.
- Evaluacion comparativa de cuantizaciones: al ofrecerse 12 niveles de cuantizacion (desde Q2_K hasta f16), el modelo sirve como banco de pruebas para medir el impacto de la cuantizacion en perplejidad y calidad.
- Integracion en pipelines de generacion de texto con requisitos de licencia permisiva: la licencia MIT del modelo base evita las restricciones habituales de modelos open weight con terminos personalizados.
- Aplicaciones multimodales basicas: los ficheros mmproj Q8_0 y f16 permiten, si el motor lo soporta, procesar entradas multimodales de forma local, aunque la documentacion no detalla las modalidades.
- Experimentacion en investigacion con modelos de 7B en ingles: los cuantizados Q8_0 (8,2 GB) y Q6_K (6,4 GB) acercan la calidad a la version f16 con huella de memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 3,1 GB; Q3_K_S 3,6 GB; Q3_K_M 3,9 GB; Q3_K_L 4,2 GB; IQ4_XS 4,4 GB; Q4_K_S 4,6 GB; Q4_K_M 4,8 GB; Q5_K_S 5,4 GB; Q5_K_M 5,5 GB; Q6_K 6,4 GB; Q8_0 8,2 GB; f16 15,3 GB. A estas cifras hay que sumar el overhead de KV cache y el grafo de ejecucion.
- Suplementos multimodales: mmproj Q8_0 1,0 GB y mmproj f16 1,5 GB, que se cargan adicionalmente si se usan capacidades multimodales.
- GPU recomendadas: no se especifican; por tamano, cabe en RTX 3060 12 GB, RTX 4070/4080, RTX 4090 y GPUs de datacenter como A100 o H100 para las versiones altas.
- Consumer GPU: las cuantizaciones Q4_K_S y Q4_K_M (4,6-4,8 GB) caben en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060 Ti, RX 7600); Q8_0 requiere aproximadamente 8-10 GB considerando overhead (RTX 3070/4070 o superiores).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier motor que soporte formato GGUF; para el modelo base en transformers, frameworks estandar de Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formatos GGUF | Idiomas |
|---|---|---|---|---|---|
| ARM2-7B (este) | 7,6 mil millones | no disponible | MIT | Si (este repo, 12 cuantizaciones + mmproj) | en |
| Llama 3.1 8B | 8 mil millones | 128K (segun documentacion publica del modelo) | Llama 3.1 Community License | Si | multiples |
| Mistral 7B v0.3 | 7,3 mil millones | 32K (segun documentacion publica del modelo) | Apache 2.0 | Si | en, multiples parciales |
| Qwen2.5 7B | 7,6 mil millones | 128K (segun documentacion publica del modelo) | Apache 2.0 (según ficha del modelo) | Si | multiples |

Nota: los datos de los modelos comparables provienen de sus respectivas fichas publicas y no se han verificado en la informacion proporcionada para esta ficha; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Idioma: el modelo esta documentado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; cualquier modelo entrenado con datos web en ingles hereda sesgos de la web.
- Alucinacion: no se publican metricas de fidelidad ni evaluaciones de alucinacion; como modelo de 7B, es previsible un riesgo notable de alucinacion en tareas de conocimiento factual.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- Licencia: MIT permite uso comercial, modificacion y redistribucion sin restricciones significativas; es una de las licencias mas permisivas disponibles.
- Cuantizacion de baja precision: las variantes Q2_K, Q3_K_S y Q3_K_M tienen perdida de calidad documentada (la propia model card marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- F16 como "overkill": la model card califica el f16 (15,3 GB) como excesivo para la mayoria de usos, lo que indica que Q8_0 es el techo practico de calidad.
- Multimodalidad no documentada: la existencia de mmproj sugiere capacidades multimodales, pero no se especifica la modalidad ni se publican ejemplos de uso.
- Numeros de benchmark ausentes: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que la comparacion de calidad frente a otros modelos de 7B no esta fundamentada.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/ARM2-7B-GGUF
- Modelo base: https://huggingface.co/arm-team/ARM2-7B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ARM2-7B-i1-GGUF
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#ARM2-7B-GGUF
- Repo de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
