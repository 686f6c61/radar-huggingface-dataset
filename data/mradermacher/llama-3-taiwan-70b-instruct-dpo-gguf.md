# mradermacher/Llama-3-Taiwan-70B-Instruct-DPO-GGUF

## Resumen

Llama-3-Taiwan-70B-Instruct-DPO-GGUF es la version cuantizada en formato GGUF del modelo yentinglin/Llama-3-Taiwan-70B-Instruct-DPO, un modelo de lenguaje de 70.553.706.496 parametros (~70,6 mil millones) basado en la arquitectura Llama 3 y ajustado para chino tradicional (zhtw) e ingles. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF para inferencia local, a partir del modelo original afinado con DPO (Direct Preference Optimization) por yentinglin.

El modelo resuelve el problema de ejecutar un LLM de 70B en hardware de consumo o servidores sin GPU de gama alta, ofreciendo cuantizaciones desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB). Es relevante porque permite desplegar un modelo especializado en chino tradicional con calidad de instrucciones en entornos con recursos limitados mediante llama.cpp y derivados.

La ficha se centra en la version GGUF publicada por mradermacher; los datos de entrenamiento, arquitectura interna y benchmarks del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3, segun el modelo base) |
| Parametros totales | 70.553.706.496 (~70,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix/weighted en repo i1-GGUF |
| Idiomas soportados | zh (zhtw), en |
| Licencia | llama3 |
| Formato de pesos | GGUF (cuantizaciones estaticas; Q6_K y Q8_0 en dos partes) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo base yentinglin/Llama-3-Taiwan-70B-Instruct-DPO, que a su vez deriva de la familia Llama 3 de Meta con 70.553.706.496 parametros. La model card del repositorio GGUF no proporciona detalles sobre la arquitectura interna (numero de capas, dimensiones, atencion), el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de DPO mas alla de lo que indica el nombre del modelo base.

La innovacion tecnica destacable de este repositorio es la cuantizacion: mradermacher ofrece cuantizaciones estaticas en multiples niveles de precision (Q2_K a Q8_0) y, en un repositorio separado, versiones con imatrix/weighted que suelen ofrecer mejor calidad por tamano. El proceso de cuantizacion se documenta con `quantize_version: 2` y `output_tensor_quantised: 1` en los metadatos del README.

## Capacidades

- Generacion de texto conversacional en chino tradicional (zhtw) e ingles.
- Modelo afinado con instrucciones (Instruct) y DPO, orientado a seguir instrucciones y responder en formato conversacional.
- Capacidad de razonamiento y generacion de codigo: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a chino (tradicional) e ingles segun los tags.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Atencion al cliente en chino tradicional: el modelo puede gestionar conversaciones multi-turno en zhtw gracias a su ajuste especifico para ese idioma, desplegado con llama.cpp en servidores con GPU de 24-48 GB usando cuantizaciones Q4_K_M o Q5_K_M.
- Generacion de contenido en chino tradicional para mercados de Taiwan, Hong Kong o comunidades de habla zhtw: el ajuste DPO mejora la calidad de las respuestas frente al modelo base.
- Traduccion y asistencia bilingue zh-en: el modelo soporta ambos idiomas, lo que permite tareas de traduccion, resumen y reescritura entre ingles y chino tradicional.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) permiten ejecutar el modelo con offloading parcial en GPUs como RTX 4090 (24 GB) combinando VRAM y RAM del sistema.
- Investigacion y evaluacion de modelos en chino: util para experimentar con un 70B especializado en zhtw sin necesidad de infraestructura de datacenter.
- Integracion en pipelines de generacion de texto con llama.cpp: el formato GGUF es compatible con Ollama, llama.cpp y servidores compatibles con endpoints, facilitando su inclusion en aplicaciones existentes.
- Fine-tuning o adaptacion posterior: al estar disponible en GGUF y en el modelo base en safetensors (yentinglin/Llama-3-Taiwan-70B-Instruct-DPO), se puede partir de la version completa para ajustes y luego cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB (tamanos de archivo; la VRAM necesaria es similar o algo mayor por el contexto y los buffers).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPUs de 48 GB para cuantizaciones altas (Q6_K, Q8_0); una A6000/RTX 6000 Ada (48 GB) o similar para Q4/Q5 completos; configuraciones multi-GPU para Q8_0.
- En GPU de consumo: no cabe completo en una RTX 4090 (24 GB) en ninguna cuantizacion; es posible con offloading parcial a RAM del sistema (por ejemplo Q4_K_M con ~43 GB de RAM adicional) usando llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mradermacher/Llama-3-Taiwan-70B-Instruct-DPO-GGUF | ~70,6B | no disponible | zh, en | llama3 | GGUF |
| yentinglin/Llama-3-Taiwan-70B-Instruct-DPO (base) | ~70,6B | no disponible | zh, en | llama3 | safetensors (transformers) |
| mradermacher/Llama-3-Taiwan-70B-Instruct-DPO-i1-GGUF | ~70,6B | no disponible | zh, en | llama3 | GGUF (imatrix/weighted) |
| Llama 3 70B Instruct (Meta) | ~70,6B | no disponible en esta ficha | multilingue | llama3 | safetensors, GGUF (terceros) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Llama 3 y de datos en chino/ingles, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado; como cualquier LLM de 70B, puede generar contenido incorrecto, especialmente fuera de sus idiomas de entrenamiento.
- Limitaciones de contexto o idioma: los tags solo declaran zh (zhtw) y en; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada en esta ficha.
- Restricciones de licencia: licencia llama3, que impone condiciones de uso (incluidas restricciones para empresas con mas de 700 millones de usuarios mensuales y obligaciones de atribucion); revisar los terminos antes de uso comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. Q6_K y Q8_0 estan divididos en dos partes que deben concatenarse antes de usar. Los archivos GGUF no incluyen el tokenizer en formato transformers, por lo que requieren llama.cpp o herramientas compatibles.
- El repositorio ocupa 481,3 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3-Taiwan-70B-Instruct-DPO-GGUF
- Modelo base: https://huggingface.co/yentinglin/Llama-3-Taiwan-70B-Instruct-DPO
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Llama-3-Taiwan-70B-Instruct-DPO-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3-Taiwan-70B-Instruct-DPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
