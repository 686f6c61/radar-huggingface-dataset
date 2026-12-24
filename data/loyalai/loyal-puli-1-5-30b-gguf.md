# LoyalAI/Loyal-Puli-1.5-30B-GGUF

## Resumen

Loyal Puli 1.5 30B GGUF es la distribucion en formato GGUF de Loyal Puli 1.5, una construccion ternaria del modelo Muse Glimmer 1.5 30B de Meta, desarrollada por LoyalAI. El modelo esta orientado a generacion de texto conversacional con razonamiento previo y uso de herramientas mediante su plantilla de chat integrada, y se distribuye en cinco cuantizaciones para su ejecucion en llama.cpp y aplicaciones derivadas.

El paquete incluye cuatro archivos GGUF estandar compatibles con builds recientes de llama.cpp y un archivo TQ1_G que conserva los pesos ternarios empaquetados en 7,6 GB. Este ultimo requiere un parche propio de llama.cpp incluido en el repositorio y reproduce el comportamiento de los pesos de 16 bits con mayor fidelidad (99,4 % de coincidencia en el token de mayor probabilidad y divergencia KL media de 0,0002) que Q8_0.

Los metadatos del Hub registran 27.854.794.240 parametros de pesos completos y un tamano de repositorio de 96,8 GB. La licencia No Anthropic License v1.0 restringe el uso por parte de Anthropic y la utilizacion de los archivos o sus salidas para entrenar, evaluar o mejorar productos de Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo derivado de Muse Glimmer 1.5 30B con pesos ternarios y generacion en llama.cpp |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens; llama.cpp reserva el valor indicado en `-c` (ejemplo de la documentacion: 32768) |
| Tipos de cuantizacion | TQ1_G (ternaria empaquetada), Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No Anthropic License v1.0 (nal); modelo base bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La documentacion describe Puli 1.5 como una construccion ternaria del modelo Muse Glimmer 1.5 30B de Meta. Los pesos ternarios se empaquetan mediante formato TQ1_G, que conserva las matrices ternarias bit a bit y anade en el grafo dos operaciones: escalado por canal de la entrada y rotacion de Hadamard. Las proyecciones de clave y valor son de 4 bits exactas, y la cabeza de salida y el embedding se almacenan como Q4_1, cuya unica diferencia respecto a los pesos empaquetados es el redondeo del offset de cada grupo a 16 bits.

Los archivos GGUF estandar almacenan los pesos sin rotar porque llama.cpp oficial no aplica esas dos operaciones en tiempo de ejecucion. Q4_K_M se cuantizo con una matriz de importancia derivada de 48 fragmentos de texto de chat, y la validacion de los cinco archivos se realizo frente a un GGUF de 16 bits decodificado directamente de los pesos empaquetados de Puli 1.5, sobre 24 fragmentos de 512 tokens de texto conversacional. La comparacion entre ese GGUF de 16 bits y Puli 1.5 servido con vLLM fue token a token en las pruebas realizadas: 40 tokens codiciosos en un prompt y los primeros 30 en otro, donde diverge en un empate casi exacto y ambos llegan a la respuesta correcta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con soporte de razonamiento previo a la respuesta; la documentacion menciona etiquetas think y el control `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Uso de herramientas (tool calling) a traves de la plantilla de chat integrada; llama-server expone las llamadas como `tool_calls`.
- Separacion de razonamiento y respuesta en la API compatible con OpenAI: el razonamiento en `reasoning_content` y la respuesta en `content`.
- Ventana de contexto de 131.072 tokens, configurable en tiempo de ejecucion.
- Muestreo recomendado por el autor: temperatura 1.0, top-p 0.95 y top-k 64.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de 131.072 tokens el modelo puede mantener conversaciones multi-turno con historial extenso; el soporte de `reasoning_effort` permite reducir el razonamiento en consultas simples y aumentarlo en casos complejos.
- Asistentes con acceso a herramientas: al devolver `tool_calls` en la API compatible con OpenAI, puede invocar funciones de consulta a bases de datos, busqueda o APIs internas dentro de un bucle de agente.
- Ejecucion local en equipos Apple Silicon: el archivo TQ1_G de 7,6 GB funciona con el parche y los kernels de CPU y Metal, con 40,7 tokens por segundo de generacion y 771 tokens por segundo de lectura de prompt medidos en un M5 Max con 48 GB.
- Despliegue en servidores x86 sin GPU dedicada: el mismo archivo ternario alcanza 10 tokens por segundo en 32 nucleos de CPU, lo que permite entornos de pruebas o cargas moderadas.
- Razonamiento asistido en entornos aislados: al ser un GGUF ejecutable con llama-server, puede desplegarse en maquinas sin conexion externa con el binario compilado y los pesos descargados previamente.
- Generacion de codigo con verificacion paso a paso: el modo de razonamiento previo y los niveles `low` a `xhigh` permiten ajustar el coste computacional en tareas de programacion donde se requiere analisis intermedio.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a los pesos de 16 bits, medidas sobre 24 fragmentos de 512 tokens de texto de chat:

| Archivo | Tamano | Coincidencia en el token de mayor probabilidad | Divergencia KL media |
|---|---:|---:|---:|
| TQ1_G (ternaria) | 7,6 GB | 99,4 % | 0,0002 |
| Q8_0 | 29,6 GB | 98,8 % | 0,0009 |
| Q6_K | 22,9 GB | 97,1 % | 0,0032 |
| Q5_K_M | 19,8 GB | 95,9 % | 0,0087 |
| Q4_K_M | 16,9 GB | 93,8 % | 0,0196 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada necesaria segun archivo: 7,6 GB (TQ1_G), 16,9 GB (Q4_K_M), 19,8 GB (Q5_K_M), 22,9 GB (Q6_K) y 29,6 GB (Q8_0), mas la memoria adicional para la cache KV segun la ventana de contexto reservada.
- GPU recomendadas: no se indican modelos concretos de GPU en la informacion disponible; solo se citan pruebas en Apple M5 Max de 48 GB y en un servidor x86 de 32 nucleos.
- Compatibilidad con GPU de consumo: los archivos de 7,6 GB a 19,8 GB caben en tarjetas con 16 GB o 24 GB de VRAM; Q8_0 (29,6 GB) supera las tarjetas de 24 GB. No se documentan pruebas especificas en RTX 4090, A100 o H100.
- Despliegue: llama.cpp mediante `llama-server` con la opcion `--jinja`; la API compatible con OpenAI queda disponible en `http://127.0.0.1:8080/v1`. Los cuatro archivos estandar requieren un build de llama.cpp con soporte de Muse Glimmer (anadido en agosto de 2026; probado con el build 13449). El archivo TQ1_G requiere aplicar `llama.cpp-puli-tq1g.patch` sobre el build b13449, que anade el tipo TQ1_G con kernels de CPU y Apple Metal. No se mencionan vLLM, TGI, Ollama ni otros servidores para estos archivos GGUF.
- Latencia y throughput medidos: en M5 Max de 48 GB con TQ1_G, 40,7 tokens por segundo de generacion y 771 tokens por segundo de lectura de prompt; en 32 nucleos x86 con TQ1_G, 10 tokens por segundo de generacion.

## Comparativa con modelos similares

| Aspecto | Loyal Puli 1.5 30B GGUF | Q8_0 del mismo modelo | Modelo base Muse Glimmer 1.5 30B |
|---|---|---|---|
| Tamano en disco | 7,6 GB (TQ1_G) a 29,6 GB (Q8_0) | 29,6 GB | No disponible en GGUF |
| Parametros | 27.854.794.240 (metadatos del Hub) | 27.854.794.240 | 30B segun la denominacion |
| Contexto | 131.072 tokens | 131.072 tokens | No disponible en la informacion |
| Fidelidad frente a 16 bits | TQ1_G: 99,4 % / KL 0,0002 | 98,8 % / KL 0,0009 | Referencia |
| Licencia | No Anthropic License v1.0 | No Anthropic License v1.0 | Apache 2.0 mas politica de uso |
| Requiere parche de llama.cpp | Si (solo TQ1_G) | No | No aplica |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia No Anthropic License v1.0 prohibe el uso de los archivos o sus salidas por parte de Anthropic y sus subsidiarias, y prohibe su uso para entrenar, evaluar o mejorar productos de Anthropic, incluidos Claude y Claude Code. La licencia del modelo base es Apache 2.0, con una politica de uso adicional para Muse Glimmer 1.5.
- El archivo TQ1_G no funciona en llama.cpp sin el parche `llama.cpp-puli-tq1g.patch`; los demas archivos requieren un build con soporte de Muse Glimmer, lo que limita la portabilidad a distribuciones que no actualicen su version de llama.cpp.
- La cuantizacion Q4_K_M presenta la mayor divergencia respecto a los pesos de 16 bits (93,8 % de coincidencia en el token de mayor probabilidad y KL media de 0,0196), por lo que conviene considerar archivos de mayor precision en tareas sensibles.
- No se dispone de datos sobre idiomas soportados ni sobre sesgos conocidos en la informacion proporcionada.
- No se dispone de datos sobre riesgo de alucinacion ni evaluaciones de seguridad del modelo en la informacion proporcionada.
- La documentacion advierte de que la salida de los prompts codiciosos puede divergir de vLLM en empates casi exactos, tanto con el archivo ternario como con el GGUF de 16 bits.
- El control `reasoning_effort` tiene por defecto `xhigh`, lo que incrementa el consumo de tokens de razonamiento si no se ajusta explicitamente.
- No se han publicado evaluaciones de benchmarks de tareas que permitan verificar el rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Modelo base Loyal Puli 1.5 30B: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Modelo original Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia No Anthropic License v1.0: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE-NAL.txt
- Politica de uso de Muse Glimmer 1.5: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del desarrollador: https://loyal.ai
