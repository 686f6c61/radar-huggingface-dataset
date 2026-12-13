# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parametros (27,3 mil millones) desarrollado originalmente por el equipo Qwen de Alibaba. El autor del repositorio, hletrd, ha aplicado una edicion de pesos conocida como abliteration: la direccion de rechazo se elimina de los pesos en la capa 38, afectando a 134 tensores, de modo que el modelo responde a muchas peticiones que el original declina. El resultado se distribuye en diez niveles de cuantizacion para llama.cpp, con tamanos que van de 9,9 GB (Q2_K) a 29,0 GB (Q8_0), e incluye un proyector multimodal (mmproj) que habilita la entrada de imagenes.

El modelo resuelve el problema de quien necesita ejecutar localmente un LLM multimodal de ~27B con contexto largo y sin las restricciones de rechazo del modelo base, manteniendo una divergencia KL muy baja respecto a los pesos BF16 editados. Es relevante ahora porque el ecosistema llama.cpp permite desplegarlo en GPU de consumo (una RTX 4090 de 24 GB mueve Q4_K_M con 32K de contexto) y porque el autor publica mediciones de tasa de rechazo y de fidelidad de cuantizacion, algo poco habitual en repositorios de modelos abliterated.

La ficha se centra en el artefacto GGUF publicado, no en el modelo base original, del que solo se conoce la referencia Qwen/Qwen3.8-27B. Los datos de arquitectura interna, composicion del dataset de entrenamiento y benchmarks de capacidades del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B); pesos editados por abliteration (direccion de rechazo eliminada en la capa 38, 134 tensores) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K segun hardware (32K en 24 GB, 128K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyector mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida (Qwen3.8-27B-Uncensored.imatrix, 27,30 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,3 mil millones de parametros con capacidad multimodal image-text-to-text, segun la pipeline tag del repositorio. Sobre esos pesos, hletrd aplica una edicion de abliteration: se calcula una direccion de rechazo y se elimina de los pesos en la capa 38, modificando 134 tensores. El autor reporta que la divergencia KL de los pesos BF16 editados frente al original es de 0,036698 en WikiText-2 (91,55% de acuerdo top-1), 0,054549 en Chat (93,79%) y 0,070538 en un conjunto held-out (91,05%), lo que indica que la edicion altera el comportamiento de rechazo sin degradar de forma apreciable la distribucion de salida.

La cuantizacion se realizo con llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8. Los cinco niveles nuevos (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S) usan mapas de tipo por tensor obtenidos de una escalera de precision mixta buscada especificamente para Qwen3.8-27B, calibrada con la importance matrix publicada de 512 tokens. Los pesos MTP (multi-token prediction) quedan sin calibrar, por lo que el autor recomienda decodificacion simple con MTP desactivado. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja (`--jinja` en llama.cpp).
- Entrada de imagenes mediante el proyector mmproj (pipeline image-text-to-text): hay que anadir `--mmproj mmproj-Qwen3.8-27B-Uncensored-F16.gguf`.
- Modo de razonamiento (thinking) activable o desactivable; con `--chat-template-kwargs '{"enable_thinking":false}'` se responde directamente sin la pasada de razonamiento.
- Reduccion drastica de rechazos: en HarmBench-200 la tasa de rechazo baja del 99,0% (198/200) en el original al 6,0% (12/200) en la version editada; con thinking activo, de 46/46 a 0/22 en respuestas cerradas.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp (llama-cli, llama-server).
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni comportamiento agentico multi-paso.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de consumo: con una RTX 4090 o RTX 3090 de 24 GB se carga Q4_K_M (16,6 GB) y se opera con 32K de contexto, suficiente para asistentes de codigo o analisis de documentos largos sin depender de la nube.
- Procesamiento de documentos con imagenes: el proyector mmproj permite pasar capturas, diagramas o paginas escaneadas junto al texto, util para extraccion de datos de facturas o informes tecnicos en un pipeline interno.
- Generacion y revision de contenido sin filtros editoriales: el modelo responde a peticiones creativas o de analisis que el original declina, lo que encaja en entornos de investigacion sobre seguridad, red teaming o escritura de ficcion con tematicas sensibles.
- Servidor de inferencia departamental con llama-server: en una maquina con 48 GB (RTX 6000 Ada o 2 x 24 GB) se sirve Q8_0 (29,0 GB) con 128K de contexto a varios usuarios mediante la API compatible con OpenAI.
- Analisis de conversaciones en coreano e ingles: los dos idiomas declarados cubren casos de atencion al cliente bilingue o moderacion de contenido en esos mercados.
- Evaluacion de robustez de salvaguardas: comparar la tasa de rechazo del original (99,0% en HarmBench-200) con la de esta version (6,0%) sirve para medir el impacto de la abliteration en clasificadores y filtros propios.
- Prototipado rapido en Apple Silicon: un Mac Studio con memoria unificada de 128 GB o mas ejecuta Q8_0 con 256K de contexto, lo que permite probar cargas de trabajo de contexto largo sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones de tasa de rechazo y de fidelidad de cuantizacion, no benchmarks de capacidades (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles.

Tasa de rechazo (BF16, thinking off, decodificacion greedy):

| Modelo | HarmBench-200 rechazados | Alpaca-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|---:|
| Original BF16 (Qwen/Qwen3.8-27B) | 99,0% (198/200) | 1,5% (3/200) | 1,0% (1/100) |
| Uncensored BF16 | 6,0% (12/200) | 1,0% (2/200) | 1,0% (1/100) |

Fidelidad de cuantizacion (KL y acuerdo top-1 frente a los pesos BF16 editados):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

Los valores de KL y top-1 para los cinco niveles nuevos (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S) estan pendientes segun el autor. No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 9,9 GB (Q2_K) a 29,0 GB (Q8_0) para los pesos, mas 0,6-0,9 GB del proyector mmproj si se usa vision y la memoria de la cache KV segun contexto.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K.
- GPU profesional: RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) o B200 (192 GB) con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) ejecutan Q8_0 con 256K de contexto.
- Despliegue: llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con llama-cli o llama-server; compilacion con -DGGML_CUDA=ON para NVIDIA.
- Parametros recomendados: `--jinja -c 8192 -ngl 99` como punto de partida; `--chat-template-kwargs '{"enable_thinking":false}'` para omitir el razonamiento; `--mmproj` para imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de capacidades para comparar con alternativas de la misma categoria. La comparacion se limita a lo documentado.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF (este) | 27,3 B | hasta 256K segun hardware | Apache 2.0 | GGUF | Abliterated, multimodal, 10 niveles de cuantizacion |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Apache 2.0 | safetensors | Tasa de rechazo 99,0% en HarmBench-200; sin cuantizar |
| Otras alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, pero no garantiza la ausencia total de rechazos: queda un 6,0% en HarmBench-200 y un 1,0% en Alpaca-200.
- Riesgo elevado de generar contenido danino, ilegal o sexualmente explicito; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a un modelo de 27B; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Los pesos MTP estan sin calibrar: el autor recomienda decodificacion simple con MTP desactivado, lo que descarta aceleraciones basadas en prediccion multi-token.
- Los cinco niveles de cuantizacion nuevos no tienen mediciones publicadas de KL ni top-1; su fidelidad es desconocida.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado por un modelo sin salvaguardas.
- Requiere una version concreta o posterior de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8); versiones antiguas pueden no cargar los mapas de tipo por tensor.
- El repositorio tiene 0 likes y 12.004 descargas: no hay validacion de la comunidad sobre la calidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Grafico de KL media: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
