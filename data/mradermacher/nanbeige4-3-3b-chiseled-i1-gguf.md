# mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-i1-GGUF es la version cuantizada en formato GGUF, generada con metodo imatrix (i1), del modelo Nanbeige4.3-3B-Chiseled publicado por WarCollarIndustries. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp. El modelo base pertenece a la familia Nanbeige 4.3, orientada a razonamiento, eficiencia, uso agentico, programacion y matematicas, con soporte declarado para ingles y chino.

El modelo cuenta con 4.169.800.704 parametros segun los metadatos del Hub (aproximadamente 4,17 mil millones, aunque el nombre comercial indique 3B), y se distribuye bajo licencia Apache 2.0. El repositorio ofrece un abanico amplio de cuantizaciones que va desde IQ1_S (1,3 GB) hasta Q6_K (3,5 GB), lo que permite desplegarlo en equipos con recursos muy limitados, desde portatiles con GPU de gama media hasta servidores.

Su relevancia actual radica en que combina un modelo de menos de 5.000 millones de parametros con capacidades declaradas de razonamiento y agenticas, empaquetado en GGUF con cuantizacion imatrix, lo que facilita la inferencia local en CPU o GPU consumer sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base tipo transformer, no confirmado en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, ademas de fichero imatrix |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B-Chiseled: no se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

Lo que si se conoce es el proceso de cuantizacion aplicado por mradermacher: se trata de cuantizaciones i1 (imatrix) generadas a partir del modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled, con un fichero imatrix propio (0,1 GB) que permite generar cuantizaciones adicionales. Las etiquetas del modelo apuntan a un enfoque en razonamiento, eficiencia, capacidades agenticas, programacion y matematicas, lo que sugiere un entrenamiento orientado a tareas de codigo y resolucion de problemas, aunque no se aportan detalles cuantitativos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas, segun las etiquetas del modelo (reasoning).
- Programacion y generacion de codigo (tag coding).
- Matematicas (tag math).
- Capacidades agenticas y de eficiencia (tags agentic y efficiency).
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de pensamiento en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: con cuantizaciones Q4_K_M (2,7 GB) o Q5_K_M (3,1 GB) el modelo puede ejecutarse en una GPU consumer y emplearse como asistente de autocompletado y generacion de codigo en entornos de desarrollo sin conexion a la nube.
- Razonamiento matematico en entornos educativos: las etiquetas de math y reasoning lo hacen adecuado para resolver problemas paso a paso en tutoria automatizada, siempre que se valide la salida por el riesgo de alucinacion propio de modelos de este tamano.
- Agentes ligeros en local: su tamano reducido y el formato GGUF permiten integrarlo en pipelines agenticos que corren en portatiles o mini-PC, con la ventaja de no exponer datos a servicios externos.
- Chatbot multilingue ingles-chino: para atencion al cliente o soporte interno en organizaciones que operan en ambos idiomas, desplegado con llama.cpp u Ollama.
- Prototipado rapido de aplicaciones conversacionales: la disponibilidad de cuantizaciones desde 1,3 GB hasta 3,5 GB permite ajustar el equilibrio calidad/velocidad segun el hardware disponible durante la fase de desarrollo.
- Inferencia en CPU para entornos sin GPU: las cuantizaciones IQ2 e IQ3 (1,5-2,4 GB) hacen viable ejecutar el modelo en servidores modestos o incluso en Raspberry Pi de gama alta, con calidad reducida pero funcional para tareas simples.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de tests en entornos con recursos limitados, aunque no se documenta soporte de tool calling que facilitaria la integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (IQ2_XXS) y 4 GB (Q6_K) aproximadamente, segun la cuantizacion elegida y el contexto utilizado.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores. Para cuantizaciones bajas (IQ2, IQ3) basta con 2 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; las cuantizaciones IQ2/IQ3 incluso en GPUs de 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede cargarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-i1-GGUF | 4,17B | No disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix desde 1,3 GB |
| Nanbeige4.3-3B-Chiseled (base) | 4,17B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de ~3-4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas como Qwen2.5-3B, Llama-3.2-3B o Phi-3.5-mini, ya que no se aportan datos de rendimiento ni especificaciones de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado principalmente en ingles y chino es probable que tenga un rendimiento inferior en castellano y otros idiomas.
- Riesgo de alucinacion: inherente a modelos de este tamano; las cuantizaciones muy agresivas (IQ1, IQ2) degradan la calidad y aumentan el riesgo de respuestas incoherentes.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el soporte de castellano no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: las cuantizaciones IQ1_S, IQ1_M y Q2_K_S estan marcadas por el propio autor como de calidad muy baja ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo base no documenta arquitectura ni datos de entrenamiento, lo que dificulta evaluar su robustez.
- El repositorio ocupa 50,8 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nanbeige4.3-3B-Chiseled-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
