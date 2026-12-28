# Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF

## Resumen

DR-Tulu2-4B-Pascal-sm61-GGUF es una redistribucion cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, publicada por el usuario Beer-Gut-Boomer como parte de la coleccion "Pascal Factory". El objetivo no es crear un modelo nuevo, sino adaptar un modelo de 4.000 millones de parametros para que funcione de forma eficiente en GPU NVIDIA con arquitectura Pascal (compute capability sm_61, sin Tensor Cores y con una tasa nativa de FP16 de 1:64) y en hosts x86 con AVX1.

La ficha tecnica del autor describe un pipeline de tres etapas: un ajuste fino LoRA dirigido a generacion de codigo y tool calling sobre 3.783 ejemplos verificados en ejecucion, una calibracion imatrix con un corpus de aproximadamente 630.000 tokens orientado a codigo, JSON y razonamiento, y una cuantizacion lineal K-quant restringida a Q4_K, Q6_K y Q8_0 con normas y routers en F32. El resultado se somete a una auditoria automatizada que verifica la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4.

Con 3.992 descargas registradas en el Hub y un repositorio de 10,5 GB, el modelo esta pensado para equipos de gama baja y media (GTX 1050 Ti, GTX 1060, Quadro P2000/P2200) y para desplegarse mediante llama.cpp o ik_llama.cpp. Su relevancia actual radica en ocupar un nicho que la mayoria de los GGUF comunitarios ignoran: hardware Pascal y CPUs sin AVX2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada del modelo base allenai/DR-Tulu2-4B (arquitectura interna no detallada por el autor) |
| Parametros totales | 4B nominales segun el nombre del modelo; el Hub indica que el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos |
| Parametros activos | No aplica; no se indica que sea un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (perfiles lineales K-quant); normas y routers en F32; auditado con cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mitad para llama.cpp); repositorio de 10,5 GB |
| Modelo base | allenai/DR-Tulu2-4B |
| Pipeline | Text-generation / conversacional |
| Metodo de calibracion | llama-imatrix sobre aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % tool_call/JSON, 20 % matematicas y razonamiento, 15 % prosa) |
| Ajuste adicional | LoRA SFT de 140 pasos en proyecciones de atencion (q_proj, k_proj, v_proj, o_proj; r=16, lora_alpha=32, lr=2e-5, schedule coseno) sobre 3.783 ejemplos verificados, fusionado en BF16 antes de cuantizar |

## Arquitectura y entrenamiento

El modelo de partida es un transformer de aproximadamente 4.000 millones de parametros publicado por el Allen Institute for AI (allenai) bajo el nombre DR-Tulu2-4B. El autor de esta redistribucion no documenta detalles como el numero de capas, la dimension oculta, la funcion de atencion (MLA, GQA, etc.) ni la ventana de contexto nativa, por lo que esos datos figuran como no disponibles.

Sobre ese modelo base se aplica un LoRA especifico de codigo y tool calling: 140 pasos de SFT sobre 3.783 ejemplos de codigo y etiquetas tool_call verificados ejecucionalmente, con control estricto de solapamiento con los conjuntos de evaluacion de codigo (coding_eval_v1). El adaptador se fusiona en BF16 en las cuatro proyecciones de atencion de cada capa. Posteriormente se genera una matriz de importancia con llama-imatrix sobre un corpus de unos 630.000 tokens cuya composicion orienta de forma deliberada la cuantizacion hacia los pesos relevantes para codigo estructurado y JSON.

La innovacion principal no reside en la arquitectura del modelo sino en el perfil de cuantizacion: se restringen los tensores a bloques lineales q4_K (144 bytes por bloque de 256 pesos, alineados a lineas de cache GPU de 128 B), q6_K y q8_0, con normas y routers sin cuantizar en F32. El objetivo es que los kernels de llama.cpp compilen para sm_61 sin recurrir a tablas de busqueda de las cuantizaciones IQ* ni a esquemas de 5 bits, y que las operaciones de desempaquetado encajen en instrucciones INT8 dp4a, faciles de acelerar en GPU Pascal. El autor indica que la auditoria automatizada pascal_gguf_audit.py obtuvo PASS con cero tensores prohibidos.

## Capacidades

- Generacion de texto conversacional multirrolo, heredada del modelo base DR-Tulu2-4B.
- Generacion de codigo y reparacion de fragmentos, reforzada mediante el LoRA de codigo entrenado sobre ejemplos verificados.
- Tool calling / function calling mediante etiquetas tool_call en JSON, reforzado especificamente con el ajuste LoRA y la calibracion imatrix.
- Razonamiento de multiples pasos y resolucion de problemas matematicos, segun la composicion del corpus de calibracion (20 % matematicas y razonamiento).
- Soporte conversacional en estilo chat, indicado por el tag conversational.
- Capacidades multilingues: no disponibles (el Hub no lista idiomas).
- No se documenta soporte de vision, audio, modo de razonamiento explicito ni decodificacion especulativa especifica para esta variante.

## Casos de uso

- Asistencia de codigo en entornos con hardware modesto: el modelo cabe en GPU Pascal de 4-6 GB (GTX 1050 Ti, GTX 1060, Quadro P2000) gracias a las variantes Q4_K y Q6_K, lo que permite integrarlo en IDE o editores de codigo locales sin depender de la nube.
- Agentes locales con tool calling: el LoRA especifico para tool_call y el corpus imatrix orientado a JSON mejoran la fidelidad del formato JSON de llamadas a herramientas, un requisito critico cuando el modelo actua como agente en tareas de ejecucion de comandos o consulta de APIs.
- Copiloto de scripts de automatizacion: en equipos de trabajo heredados con estaciones basadas en Ivy Bridge (AVX1) o Pascal, el modelo se ejecuta con llama.cpp compilado para esas instrucciones sin los problemas de AVX2/AVX-512 de otros cuantizaciones comunitarias.
- Generacion asistida de tests y refactorizacion: los ejemplos del LoRA provienen de un conjunto verificado en ejecucion, lo que reduce el riesgo de sintaxis invalida en Python, C++17 o CUDA, un escenario frecuente en pipelines de tests generados automaticamente.
- Prototipado de razonamiento matematico con un modelo de 4B: la composicion del corpus imatrix incluye un 20 % de matematicas, por lo que el modelo puede resolver problemas de algebra o calculo de forma razonable en un contexto educativo o de demostracion local.
- Servicio de inferencia interno con vLLM o llama-server: al estar empaquetado en GGUF y con perfiles Q4_K_M/Q6_K, se puede desplegar en un endpoint HTTP compatible con la API de OpenAI y atender peticiones de texto en entornos privados.
- Evaluacion comparativa de cuantizaciones Pascal: el repositorio incluye ficheros de auditoria (.audit.json) y sumas SHA256, lo que lo convierte en una referencia reproducible para medir el impacto de la cuantizacion en modelos de 4B sobre GPU sm_61.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no proporciona cifras de MMLU, HumanEval, GSM8K u otros tests en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 y 3 GB en Q4_K, 3,5-4 GB en Q6_K y 4,5-5 GB en Q8_0, para un modelo de 4B (el Hub advierte que el recuento de parametros no esta verificado, por lo que estas cifras son orientativas).
- GPU recomendadas: GTX 1050 Ti (4 GB), Quadro P2000/P2200 (5-6 GB), GTX 1060 (6 GB), GTX 1070/1080 (8 GB) para las versiones Q4_K y Q6_K; GTX 1080 Ti, Tesla P40 o Quadro P6000 (12-24 GB) para la variante Q8_0 y para mayores contextos.
- Corre en GPU consumer: si, en las GTX 1050 Ti, 1060, 1070 y 1080 con Pascal sm_61; no se recomienda en GPUs sin Tensor Cores pero con soporte parcial como las GT 1030, que solo tienen 2 GB y limitarian el contexto.
- Opciones de despliegue: llama.cpp (compilacion custom para sm_61 y AVX1), ik_llama.cpp, llama-server (endpoint compatible OpenAI), Kubernetes con llama.cpp, y el proyecto aparte Pascal-GP102-sFNX-Port para decodificacion especulativa en GP102.
- Latencia y throughput estimados: no disponibles; el autor menciona ventajas de rendimiento derivadas de las instrucciones dp4a y los bloqueos de 128 B, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF | 4B | No disponible | GGUF (Q4_K, Q6_K, Q8_0) | Apache 2.0 | Ajuste LoRA de codigo y tool call, imatrix orientado a programacion, auditado para sm_61 y AVX1 |
| allenai/DR-Tulu2-4B (modelo base) | 4B | No disponible | safetensors | Apache 2.0 | Sin cuantizacion de Pascal ni LoRA especifico; requiere conversion y cuantizacion propias |
| GGUFs comunitarios de modelos 4B (p. ej. Qwen, Llama 3) | ~4B | Variable | GGUF | Variable | Habitualmente cuantizados con perfiles Mixtral/IQ* no compatibles optimamente con sm_61 |

La tabla anterior solo recoge comparaciones con modelos directamente relacionados con el dataset. No hay datos suficientes para comparar benchmarks numericos.

## Limitaciones y advertencias

- Sesgos conocidos: desconocidos; no hay analisis documentado, y el modelo hereda los del modelo base allenai/DR-Tulu2-4B.
- Riesgo de alucinacion: propio de modelos de 4B cuantizados a 4 bits; el autor indica que el ajuste LoRA se entrena sobre ejemplos verificados, pero no garantiza salida valida en todos los dominios.
- Limitaciones de contexto y idioma: la model card no documenta la longitud de contexto maxima ni los idiomas soportados; el ajuste LoRA se realizo solo sobre ejemplos de codigo y tool call en ingles, por lo que el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con atribucion. El modelo base se rige por su propia licencia.
- Caveats para produccion: las cuantizaciones cuantizan la mayoria de las proyecciones a 4 bits (Q4_K_M), lo que introduce degradacion de precision frente al modelo base BF16. No se ha publicado ninguna evaluacion cuantitativa del impacto, por lo que conviene validar en el dominio objetivo. El autor exige compilaciones de llama.cpp especificas para sm_61; las versiones genericas del binario pueden no ofrecer las ventajas de rendimiento descritas.
- El repositorio no tiene likes y el autor no documenta evaluacion reproducible fuera de su propio pipeline de auditoria; tratese como una redistribucion experimental.
- La veracidad del recuento de parametros no esta verificada por el Hub; las recomendaciones de VRAM son estimaciones basadas en el nombre del modelo.

## Enlaces

- Repositorio en el Hugging Face Hub: https://huggingface.co/Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Space "Pascal sm_61 Architecture Guide": https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Guia de motores: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Pascal-GP102-sFNX-Port (GitHub): https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
