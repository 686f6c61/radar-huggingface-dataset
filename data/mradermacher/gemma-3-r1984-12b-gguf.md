# mradermacher/Gemma-3-R1984-12B-GGUF

## Resumen

Gemma-3-R1984-12B-GGUF es la version cuantizada en formato GGUF del modelo VIDraft/Gemma-3-R1984-12B, un fine-tune de la familia Gemma 3 de Google con aproximadamente 11.770 millones de parametros. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema de ficheros GGUF para llama.cpp y Ollama, y esta pensada para ejecutar el modelo en hardware de consumo o en entornos sin GPU de datacenter.

El modelo base hereda la arquitectura transformer decoder-only de Gemma 3, con soporte multimodal (existe un fichero mmproj para vision) y una ventana de contexto amplia. La model card del repositorio cuantizado no documenta el proceso de fine-tune especifico de VIDraft, por lo que los detalles sobre el dataset de ajuste y el comportamiento diferencial frente a Gemma 3 original no estan disponibles en la informacion proporcionada.

Su relevancia practica reside en que ofrece un modelo de 12B en multiples niveles de cuantizacion (desde Q2_K de 4,9 GB hasta Q8_0 de 12,6 GB), lo que permite desplegarlo en GPUs de consumo como la RTX 4090 o incluso en equipos con 8-16 GB de VRAM segun el nivel elegido, manteniendo el soporte multilingue de 12 idiomas y la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), con soporte multimodal via mmproj |
| Parametros totales | 11.765.788.416 (~11,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | en, ko, ja, zh, es, ru, ar, hi, id, ml, fr, de |
| Licencia | gemma |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Gemma 3, con 11.765.788.416 parametros. Gemma 3 introduce mejoras sobre Gemma 2 como atencion con ventana deslizante local y global alternada, mayor ventana de contexto y capacidades multimodales en las variantes que incluyen vision. El repositorio cuantizado incluye ficheros mmproj (Q8_0 y f16), lo que confirma que el modelo base conserva la torre visual de Gemma 3 y puede procesar imagenes.

No se dispone de informacion sobre el dataset de fine-tune empleado por VIDraft para producir Gemma-3-R1984-12B, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT. La model card del repositorio cuantizado es una plantilla estandar de mradermacher que solo documenta el proceso de cuantizacion estatica (quantize_version 2, convert_type hf), sin detallar el entrenamiento del modelo original. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de Gemma 3.

## Capacidades

- Generacion de texto conversacional multi-turno en 12 idiomas (ingles, coreano, japones, chino, espanol, ruso, arabe, hindi, indonesio, malayo, frances y aleman).
- Procesamiento de imagenes gracias a los ficheros mmproj incluidos, que permiten cargar la torre visual en llama.cpp.
- Razonamiento y respuesta a instrucciones heredados del fine-tune sobre Gemma 3.
- Generacion de codigo y matematicas como capacidades propias de la familia Gemma 3 (sin datos especificos de este fine-tune).
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama y otros runners compatibles con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios tipo OpenAI API a traves de servidores GGUF.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (7,4 GB) el modelo cabe en una GPU de 12 GB de VRAM, lo que permite ejecutar un asistente conversacional privado sin depender de la nube.
- Prototipado rapido de aplicaciones multilingues: al cubrir 12 idiomas, sirve para validar flujos de traduccion o atencion al cliente en espanol, frances, aleman, arabe o hindi antes de escalar a modelos mayores.
- Analisis de documentos con imagenes: gracias a los ficheros mmproj, se puede usar en pipelines de OCR asistido o descripcion de capturas dentro de herramientas como llama.cpp.
- Experimentacion academica con fine-tunes de Gemma 3: el modelo permite estudiar el efecto del ajuste de VIDraft frente al Gemma 3 original en tareas concretas, con un coste de hardware reducido.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, se puede integrar en editores o scripts sin enviar codigo a servicios externos.
- Chatbot embebido en aplicaciones de escritorio: la version Q2_K (4,9 GB) o Q3_K_S (5,6 GB) permite incluir un asistente en equipos con 8 GB de VRAM, sacrificando calidad por footprint.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles distintos, lo que facilita medir el impacto de la cuantizacion en perplejidad y calidad para un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Q2_K ~4,9 GB, Q4_K_M ~7,4 GB, Q6_K ~9,8 GB, Q8_0 ~12,6 GB. Para vision hay que sumar el mmproj (0,7-1,0 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q4_K_M o Q5_K_M; RTX 3060 12 GB para Q4_K_S; GPUs de 8 GB para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas segun el nivel de cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI que acepten GGUF. No es compatible con vLLM ni TGI en su forma GGUF (requeririan safetensors del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-3-R1984-12B-GGUF (este) | ~11,77 B | no disponible | gemma | GGUF | Fine-tune de Gemma 3 por VIDraft, cuantizado por mradermacher |
| Gemma 3 12B (Google) | ~12 B | amplia (heredada) | gemma | safetensors, GGUF | Modelo original de referencia |
| Mistral Nemo 12B | ~12 B | 128k | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |
| Qwen2.5 14B | ~14 B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa de tamano cercano con buen rendimiento en codigo |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks de este fine-tune. La principal diferencia frente a Gemma 3 12B original es el ajuste de VIDraft, cuyos detalles no se documentan.

## Limitaciones y advertencias

- La model card no documenta el dataset de fine-tune ni el proposito especifico de VIDraft/Gemma-3-R1984-12B, por lo que se desconoce que sesgos o comportamientos diferenciales puede introducir el ajuste.
- Riesgo de alucinacion inherente a los modelos de ~12B, especialmente en tareas de razonamiento largo o datos factuales recientes.
- La licencia Gemma impone restricciones de uso comercial (terminos de uso de Gemma de Google) que deben revisarse antes de desplegar en produccion.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El soporte multilingue es el declarado por Gemma 3; el espanol esta incluido, pero el rendimiento puede ser inferior al del ingles.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no conviene asumirlo sin validacion previa.
- El tag endpoints_compatible indica compatibilidad con endpoints, pero no se detalla que servidor concreto lo implementa.
- El repositorio tiene solo 212 descargas y 3 likes, lo que sugiere poca validacion comunitaria del fine-tune.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-3-R1984-12B-GGUF
- Modelo base: https://huggingface.co/VIDraft/Gemma-3-R1984-12B
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Gemma-3-R1984-12B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Gemma-3-R1984-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
