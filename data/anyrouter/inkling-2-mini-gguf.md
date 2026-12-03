# anyrouter/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje y vision desarrollado por Thinking Machines, publicado en su version base como `thinkingmachines/Inkling-2-Mini`. Esta ficha cubre la distribucion de cuantizaciones GGUF publicada por el usuario anyrouter bajo el identificador `anyrouter/Inkling-2-Mini-GGUF`, orientada a ejecucion en dispositivos moviles y equipos de consumo mediante llama.cpp. El modelo base tiene 26.400 millones de parametros totales con 3.400 millones activos, una arquitectura de mezcla de expertos (MoE) con 128 expertos y 8 activos por token, y un nucleo "looped" en el que 12 de las 24 capas se ejecutan tres veces.

La relevancia de esta distribucion concreta radica en que comprime un modelo de 26B en archivos de entre 6,88 y 7,90 GB, lo que permite abrirlo en un iPhone de 12 GB o mantenerlo en memoria en un iPad de 16 GB o un Mac. No se trata de un modelo pequeno: es un MoE grande con pocos parametros activos, lo que explica que quepa en memoria movil pese a su tamano total. La cuantizacion se ha medido contra los pesos BF16 originales con `llama-perplexity --kl-divergence` sobre 87 fragmentos en 30 idiomas.

El repo incluye tres pesos principales (IQ1_S, IQ1_M e IQ2_XXS-Q2) y un proyector de vision opcional en Q8_0. Los archivos son copia byte a byte de los publicados por AtomicChat en `AtomicChat/Inkling-2-Mini-GGUF`, y requieren llama.cpp b12600 o superior, tras la integracion del bucle de Inkling 2 en la PR 32694.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo "looped" (12 de 24 capas ejecutadas tres veces); 4 capas de atencion completa y el resto ventana de 1024 tokens |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | 3,4B (128 expertos, 8 activos) |
| Longitud de contexto | No disponible (la model card solo menciona ventana de 1024 tokens en las capas no-full-attention) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS-Q2 (pesos); Q8_0 (proyector de vision) |
| Idiomas soportados | No disponible (evaluacion de cuantizacion sobre 30 idiomas, sin lista publicada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B parametros totales y 3,4B activos, distribuidos en 128 expertos con 8 activos por token. La innovacion estructural principal es el nucleo "looped": de las 24 capas, las 12 centrales se ejecutan tres veces, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Solo 4 de las 24 capas emplean atencion completa; el resto usa una ventana de 1024 tokens, lo que reduce el coste del KV cache y explica que el modelo pueda caber en memoria movil. El modelo es multimodal texto-imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta distribucion no detalla el proceso de entrenamiento del modelo base. La cuantizacion se ha validado con `llama-perplexity --kl-divergence` sobre 87 fragmentos en 30 idiomas, comparando cada archivo contra los pesos BF16. El autor senala que incluso Q8_0 se queda en 97,7% de top-1 por efecto del bucle de capas.

## Capacidades

- Generacion de texto conversacional en multiples turnos.
- Razonamiento y respuesta a preguntas (el ejemplo de la model card es "What is 2+2?").
- Procesamiento de imagenes mediante el proyector de vision opcional `mmproj-Inkling-2-Mini-Q8_0.gguf`, que se carga con `--mmproj`.
- Capacidades multilingues: la evaluacion de cuantizacion cubre 30 idiomas, aunque no se publica la lista ni el nivel de competencia por idioma.
- Ejecucion en llama.cpp con soporte del bucle de capas a partir de la build b12600 (PR 32694); la app AnyRouter fija la build b12811.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en movil: la app AnyRouter iOS descarga `Inkling-2-Mini-AD-IQ1_S.gguf` (6,88 GB) y lo ejecuta en un iPhone de 12 GB haciendo streaming desde almacenamiento; es el caso de uso principal documentado por el autor.
- Descripcion y analisis de imagenes en dispositivo: cargando el proyector Q8_0 con `--mmproj`, el modelo puede procesar fotos sin salir del dispositivo, util para apps de accesibilidad o catalogacion de fotos.
- Asistente local en iPad o Mac: el archivo IQ2_XXS-Q2 (7,90 GB) cabe en memoria en un iPad de 16 GB o un Mac, permitiendo conversaciones sin conexion ni coste de API.
- Prototipado rapido de aplicaciones LLM: con llama.cpp y un unico archivo GGUF se puede montar un endpoint local para pruebas de integracion antes de escalar a infraestructura mayor.
- Procesamiento por lotes en CPU/GPU de gama baja: el bajo numero de parametros activos (3,4B) reduce el coste computacional por token, adecuado para tareas de generacion de texto en equipos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: los datos de top-1 y KLD publicados permiten elegir el compromiso tamano/calidad adecuado para cada dispositivo (por ejemplo, IQ1_S para moviles justos de RAM, IQ2_XXS-Q2 cuando hay margen).
- Distribucion de un asistente multimodal en entornos con requisitos de privacidad: al ejecutarse localmente y bajo Apache-2.0, encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card publica unicamente metricas de calidad de cuantizacion frente a BF16 (87 fragmentos, 30 idiomas), no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Archivo | GB | Top-1 | KLD media |
|---|---|---|---|
| AD-IQ1_S | 6,88 | 79,5% | 0,278 |
| AD-IQ1_M | 7,26 | 81,1% | 0,236 |
| AD-IQ2_XXS-Q2 | 7,90 | 84,3% | 0,158 |
| AD-Q4_K | 16,53 | 96,3% | 0,0080 |
| Q8_0 | 27,74 | 97,7% | 0,0033 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el tamano del archivo mas un KV cache pequeno (solo 4 de 24 capas son de atencion completa; el resto usa ventana de 1024 tokens) mas aproximadamente 1 GB de buffers.
- iPhone de 12 GB: puede abrir IQ1_S, IQ1_M e IQ2_XXS-Q2; el primero se ejecuta haciendo streaming desde almacenamiento.
- iPad de 16 GB o Mac: IQ2_XXS-Q2 cabe en memoria.
- GPU dedicadas: no se especifican modelos recomendados (A100, H100, RTX 4090) en la informacion disponible; el enfoque de esta distribucion es movil y consumo.
- Despliegue: llama.cpp b12600 o superior (build b12811 en la app AnyRouter); comando de ejemplo `llama-cli -m Inkling-2-Mini-AD-IQ1_S.gguf -p "What is 2+2?"`. Vision con `--mmproj mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits pierden calidad de forma notable: IQ1_S tiene un top-1 del 79,5% y una KLD de 0,278 frente a BF16, lo que puede degradar tareas que requieren precision en la distribucion de siguiente token.
- Incluso Q8_0 se queda en 97,7% de top-1 por el efecto del bucle de capas; no se alcanza paridad exacta con BF16 en ninguna cuantizacion.
- La ventana de contexto efectiva no esta documentada; solo se sabe que 20 de 24 capas usan ventana de 1024 tokens, lo que limita el contexto en esas capas.
- No se publica lista de idiomas soportados ni evaluacion de calidad por idioma; la cobertura de 30 idiomas en la prueba de cuantizacion no implica competencia equivalente.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y de la distribucion intermedia de AtomicChat.
- Requiere una build especifica de llama.cpp (b12600 o superior); versiones anteriores no soportan el bucle de capas de Inkling 2.
- Los archivos son copia byte a byte de otra distribucion (AtomicChat), no una cuantizacion propia del autor de este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anyrouter/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Distribucion de origen: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- PR de llama.cpp con el bucle de Inkling 2: PR 32694 (sin URL directa en la informacion disponible)
