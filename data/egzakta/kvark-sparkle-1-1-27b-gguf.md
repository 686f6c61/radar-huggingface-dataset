# Egzakta/Kvark-Sparkle-1.1-27B-GGUF

## Resumen

KVARK Sparkle 1.1 (27B) es un modelo multimodal de tipo image-text-to-text desarrollado por Egzakta, publicado en Hugging Face bajo licencia Apache 2.0. Esta ficha corresponde a su distribucion en formato GGUF, pensada para su ejecucion en llama.cpp, Ollama y LM Studio. El modelo base es `Egzakta/Kvark-Sparkle-1.1-27B` y cuenta con 27.320.697.856 parametros totales (aproximadamente 27,3 mil millones), con un enfoque declarado en razonamiento, agentes RAG y trabajo documental.

La propuesta del modelo gira en torno a la eficiencia en tokens de razonamiento: segun los datos de la model card, Sparkle 1.1 consume aproximadamente la mitad de tokens de razonamiento que un modelo comparable (identificado como Qwen3.8-27B) en pruebas como GPQA Diamond (4.471 frente a 7.670 tokens medianos), AIME 2026 (8.732 frente a 14.822) o LiveCodeBench (8.607 frente a 15.276), manteniendo una precision similar. Ademas, incorpora una regla de parada de sistema (`stop_system.txt`) entrenada especificamente para que el modelo decline responder cuando la respuesta no esta en los documentos proporcionados, lo que resulta relevante para pipelines RAG.

El modelo soporta vision mediante un proyector multimodal separado (`mmproj`), decodificacion especulativa mediante una cabeza MTP incluida en los ficheros, y una ventana de contexto que, segun las tablas de memoria de la model card, alcanza los 262.144 tokens. Los cuantizados emplean una importance matrix calculada sobre datos SFT propios del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con attention lineal (linear-attention state) y cabeza MTP para decodificacion especulativa; multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (segun tabla de memoria); configuracion recomendada de 65.536 en LM Studio |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0 (8,5 bpw), Q6_K (6,56 bpw), Q5_K_M (5,5 bpw), Q4_K_M (4,5 bpw, recomendado para GPU de 24 GB), IQ4_XS (4,25 bpw); proyector de vision en F16 |
| Idiomas soportados | en (ingles) en los tags de Hugging Face; sr (serbio) en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea attention lineal (el estado de linear-attention ocupa menos de 0,2 GB independientemente del contexto) combinada con attention clasica, y que cada fichero GGUF conserva una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`. El modelo es multimodal: el proyector de vision se distribuye como fichero separado `mmproj-Kvark-Sparkle-1.1-27B-F16.gguf` de 0,9 GB.

En cuanto al entrenamiento, la model card menciona que los cuantizados usan una importance matrix calculada sobre los datos SFT propios del autor (`imatrix.gguf`, incluido en el repo), lo que confirma que hubo una fase de supervised fine-tuning. Tambien se deduce un entrenamiento especifico para la regla de parada de sistema orientada a agentes documentales y de busqueda, con la que el modelo aprende a declinar responder cuando la respuesta no figura en los documentos (la tasa de declinacion correcta pasa del 36% en Sparkle 1.0 al 91,5% en Sparkle 1.1 con la regla). No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking), devuelto en el campo `reasoning_content` de la API compatible con OpenAI.
- Razonamiento matematico y cientifico (evaluado en GPQA Diamond, AIME 2026, HMMT).
- Generacion de codigo (evaluado en LiveCodeBench) y soporte declarado para agentes de codigo, mejorado en la version 1.5.
- Vision: procesamiento de imagen y texto combinados mediante el proyector mmproj (pipeline image-text-to-text).
- RAG documental y de busqueda: regla de parada de sistema entrenada para rechazar respuestas no fundamentadas en los documentos.
- Capacidades agenticas y multi-step reasoning orientadas a agentes documentales y de busqueda.
- Decodificacion especulativa con cabeza MTP integrada.
- Capacidades multilingues limitadas: ingles y serbio segun la model card; el resto de idiomas no esta declarado.
- Modo sin razonamiento mediante `--reasoning off`.

## Casos de uso

- Preguntas y respuestas sobre documentacion (document Q&A): el modelo esta entrenado con una regla de parada que le permite declinar responder cuando la respuesta no esta en los documentos, con una tasa de declinacion correcta del 91,5% segun la model card, lo que lo hace adecuado para asistentes internos sobre corpus controlados.
- Agentes RAG de busqueda: la combinacion de contexto largo (hasta 262.144 tokens) y la regla de parada permite construir agentes que consultan multiples documentos y herramientas antes de responder, reduciendo respuestas inventadas.
- Razonamiento matematico y cientifico asistido: con un consumo de tokens de razonamiento aproximadamente la mitad que el modelo de referencia en GPQA Diamond, AIME 2026 y HMMT, resulta util en entornos donde el coste por consulta importa.
- Generacion y revision de codigo en pipelines de desarrollo: el modelo se evalua en LiveCodeBench y la version 1.5 mejora el rendimiento como agente de codigo; puede integrarse en flujos de revision o generacion asistida.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios escaneados o graficos combinando el proyector de vision con el contexto largo.
- Despliegue local en estaciones de trabajo: el cuantizado Q4_K_M (16,8 GB) cabe en GPU de consumo de 24 GB, lo que permite ejecutar un modelo de 27B con vision y contexto de 65.536 tokens en hardware local mediante llama.cpp, Ollama o LM Studio.
- Asistentes conversacionales multi-turno: la ventana de contexto amplia y el formato de chat compatible con la API de OpenAI facilitan su integracion en aplicaciones conversacionales con historial largo.

## Benchmarks y rendimiento

Los datos disponibles en la model card comparan Sparkle 1.1 con un modelo identificado como Qwen3.8-27B. La model card advierte que las cifras de la imagen no se midieron con estos ficheros GGUF.

| Benchmark | Sparkle 1.1 (precision) | Qwen3.8-27B (precision) | Tokens de razonamiento medianos Sparkle 1.1 | Tokens de razonamiento medianos Qwen3.8-27B |
|---|---|---|---|---|
| GPQA Diamond | 88,3 | 88,8 | 4.471 | 7.670 |
| AIME 2026 | 92,5 | 95,8 | 8.732 | 14.822 |
| HMMT | 88,1 | 86,1 | 13.540 | 21.182 |
| LiveCodeBench | 86,0 | 82,0 | 8.607 | 15.276 |
| IFEval | 91,1 | 90,8 | 646 | 695 |
| MMLU-Pro | 84,0 | 83,6 | 518 | 708 |
| FRAMES | 69,8 | 70,6 | 644 | 1.228 |

Ademas, en la tarea GroundedWork de trabajo documental: Sparkle 1.0 obtiene 86,2, Sparkle 1.0 con la regla de parada 89,5 y Sparkle 1.1 con la regla de parada 91,0; la tasa de declinacion correcta cuando la respuesta no esta en los documentos pasa del 36% (Sparkle 1.0) al 74% (con regla) y al 91,5% (Sparkle 1.1).

## Requisitos de hardware

- VRAM para los pesos: BF16 54,7 GB; Q8_0 29,0 GB; Q6_K 22,4 GB; Q5_K_M 19,5 GB; Q4_K_M 16,8 GB; IQ4_XS 15,3 GB; proyector de vision F16 0,9 GB adicional.
- Cache KV segun contexto (f16): 2 GiB a 32.768 tokens, 4 GiB a 65.536, 8 GiB a 131.072 y 16 GiB a 262.144; con cache q8_0 se reduce aproximadamente a la mitad (1,1 / 2,1 / 4,3 / 8,5 GiB). El estado de attention lineal ocupa menos de 0,2 GB sea cual sea el contexto.
- GPU de consumo: el cuantizado Q4_K_M (16,8 GB) esta recomendado para tarjetas de 24 GB, como la RTX 4090; sumando cache KV q8_0 a 65.536 tokens (2,1 GiB) y el proyector de vision, el total ronda los 20 GB.
- GPU de datacenter: A100 y H100 permiten ejecutar BF16 o Q8_0 con contextos largos; no se proporcionan cifras de throughput ni latencia.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/Egzakta/Kvark-Sparkle-1.1-27B-GGUF:Q4_K_M`) y LM Studio; el servidor expone la API de chat compatible con OpenAI en el puerto 8080.
- Parametros de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 20; decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KVARK Sparkle 1.1 27B (GGUF) | 27,3B | hasta 262.144 tokens | Apache 2.0 | GGUF, safetensors (base) | Multimodal, cabeza MTP, regla de parada para RAG |
| Qwen3.8-27B (referencia de la model card) | no disponible | no disponible | no disponible | no disponible | Usado como comparador en benchmarks; mayor precision en AIME 2026 y GPQA Diamond, menor en HMMT, LiveCodeBench y MMLU-Pro; consume mas tokens de razonamiento |
| KVARK Sparkle 1.5 27B (GGUF) | 27B (segun nombre) | no disponible | no disponible | GGUF | Version posterior que elimina la regla `stop_system.txt`, amplia el RAG documental balcanico a 6 idiomas y mejora el rendimiento como agente de codigo |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas declarados limitados a ingles y serbio; el resto de idiomas, incluido el espanol, no estan declarados como soportados.
- Riesgo de alucinacion en tareas documentales: la regla de parada mitiga el problema, pero solo si se anade `stop_system.txt` al final del system prompt, despues de las instrucciones de herramientas; sin ella, la tasa de declinacion correcta cae al 36% (dato de Sparkle 1.0).
- Las cifras de benchmarks de la model card no se midieron con los ficheros GGUF de este repositorio, segun advierte el propio autor.
- El modelo base es la version 1.1; existe una version 1.5 posterior que elimina la regla de parada y mejora el rendimiento como agente de codigo, por lo que conviene evaluar si 1.1 sigue siendo la eleccion adecuada.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- El estado de linear-attention y la cabeza MTP requieren versiones de llama.cpp compatibles con estas funciones; el soporte en otras herramientas (vLLM, TGI) no esta declarado.
- El tamano del repositorio es de 158,7 GB, lo que implica una descarga considerable si se quieren varios cuantizados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Version posterior (1.5): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
