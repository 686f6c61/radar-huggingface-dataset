# ggufvault/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B es un modelo multimodal de tipo image-text-to-text orientado a la toma de decisiones y la prediccion estructurada, desarrollado originalmente por InternLM y publicado como `internlm/Sage-Decision-1.5-4B`. Esta ficha corresponde a la version cuantizada a GGUF elaborada por ggufvault bajo el identificador `ggufvault/Sage-Decision-1.5-4B-GGUF`, pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Segun la model card del repositorio, el modelo cuenta con 4.54B parametros (4.205.751.296 en los metadatos del Hub) y su arquitectura es `Qwen3_5ForConditionalGeneration`, con linaje upstream en `Qwen/Qwen3.5-4B`. La cuantizacion se realiza mediante conversion estatica K-Quant en llama.cpp en los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, con calibracion sobre un corpus hibrido multi-dominio (chat, tool calling, codigo y chain-of-thought).

Su relevancia actual reside en que ofrece una via practica para ejecutar un modelo de decision multimodal de ~4B parametros en hardware de consumo, con soporte de plantilla ChatML lista para razonamiento y llamadas a herramientas, y una licencia apache-2.0 que facilita el uso comercial. El repositorio acumulaba 1.912 descargas en el momento de elaborar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (family Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 4.54B segun model card (4.205.751.296 en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado `ggufvault/Sage-Decision-1.5-4B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (proyeccion multimodal mmproj incluida), accesible tambien via transformers |
| Plantilla de chat | ChatML (Qwen, preparada para thinking), 7.756 caracteres, lista para `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 10.1 GB |
| Metodo de cuantizacion | Conversion K-Quant estatica via llama.cpp |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y CoT) |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es `Qwen3_5ForConditionalGeneration`, correspondiente a la familia Qwen3.5 y configurada para entrada de texto e imagen (`image-text-to-text`), con proyeccion multimodal en formato `mmproj` para su uso en runtimes compatible con llama.cpp. El modelo base proviene de `internlm/Sage-Decision-1.5-4B`, que a su vez deriva de `Qwen/Qwen3.5-4B`; no se especifica si se emplea un mecanismo de mezcla de expertos, decodificacion especulativa ni atencion lineal en la informacion disponible. La plantilla de chat es ChatML con soporte de etiquetas think, lo que permite activar modos de razonamiento explicitos.

En cuanto a los datos de entrenamiento del modelo base, la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Lo unico documentado de forma concreta corresponde al proceso de cuantizacion: la calibracion usa el corpus `bartowski_v6`, una mezcla estratificada multi-dominio que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a cubrir conversacion multi-turno, llamadas a funciones y herramientas, razonamiento matematico y fragmentos de codigo. Esta eleccion busca que las cuantizaciones pierdan la menor fidelidad posible en tareas de decision y uso de herramientas.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text, con fichero `mmproj` para llama.cpp).
- Toma de decisiones y prediccion estructurada, eje central del modelo segun sus etiquetas y benchmarks.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Compatible con plantillas Jinja (`--jinja`) y con el bloque `<tools>` en el mensaje de sistema.
- Modo de razonamiento explicito mediante etiquetas think, heredado del linaje Qwen3.5.
- Capacidades multilingues: no disponible (sin lista de idiomas en la informacion proporcionada).
- Integracion directa en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints de la libreria transformers y con el formato de pesos GGUF.

## Casos de uso

- **Asistentes de decision estructurada en local**: el modelo esta entrenado especificamente para tareas de decision y prediccion estructurada, por lo que puede recibir contexto textual o visual y devolver una decision en formato JSON o similar, util en sistemas de triaje o clasificacion con requisitos de privacidad.
- **Atencion al cliente con soporte visual**: gracias al pipeline image-text-to-text y al fichero `mmproj`, puede integrarse en flujos donde el usuario adjunta capturas o fotos (tickets, productos, errores) y el modelo responde con contexto multi-turno.
- **Agentes con function calling**: la plantilla incluye soporte nativo de bloques `<tool_call>` y `<tools>`, lo que permite construir agentes que invocan APIs externas como calendarios, bases de datos o servicios de busqueda dentro de un bucle multi-paso.
- **Automatizacion de tareas con razonamiento matematico**: el 88.20 obtenido en el indice Tools y el 51.59 en Knowledge del modelo base lo hacen adecuado para resolver problemas de logica y aritmetica intermedios en flujos de validacion o generacion de informes.
- **Generacion de codigo asistida en entornos aislados**: con codigo como parte del corpus de calibracion y soporte de tool calling, puede usarse en pipelines de CI/CD para revisar diffs o generar snippets sin salida a internet.
- **Prototipado de aplicaciones multimodales en hardware de consumo**: al estar cuantizado en Q4_K_M y formatos superiores, permite experimentar con vision + lenguaje en GPUs de gama media o en CPU con llama.cpp, sin necesidad de infraestructura de servidor.
- **Modo thinking para revisiones extensas**: la plantilla ChatML lista para thinking permite activar un modo de razonamiento paso a paso para tareas de analisis de documentos o verificación de hipótesis.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y corresponden al modelo base antes de cuantizacion. Se presenta la comparativa completa de la familia Sage-Decision-1.5 junto con modelos de referencia y las versiones pequenas de Intern-Decision.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| Sage-Decision-1.5-0.8B | 50.82 | 58.71 | 26.50 | 53.51 | 66.14 | 71.82 | 37.64 |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| **Sage-Decision-1.5-4B** | **68.63** | **75.61** | **51.59** | **71.58** | **74.28** | **88.20** | **58.00** |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

No se han publicado en la informacion disponible mediciones especificas para las variantes GGUF cuantizadas; los numeros anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- Tamano del repositorio completo: 10.1 GB (contiene todos los formatos GGUF, no una sola cuantizacion).
- Con 4.2B a 4.54B parametros, una cuantizacion Q4_K_M ocupa del orden de 2,5-3 GB de pesos; Q5_K_M entre 3 y 3,5 GB; Q6_K entre 3,5 y 4 GB; Q8_0 en torno a 4,5-5 GB. Debe anadirse el fichero `mmproj` para uso multimodal.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 24 GB pueden cargar el modelo completo en Q4_K_M o Q6_K con margen para el proyector de vision y el contexto.
- Para despliegues en servidor, GPU como A100 40/80 GB o H100 resultan sobredimensionadas para este tamano, pero permiten alto throughput con loteo concurrente.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI y transformers con el checkpoint GGUF.
- Variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) disponibles en el repositorio `ggufvault/Sage-Decision-1.5-4B-i1-GGUF` para entornos con restricciones de memoria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice Decision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (base y GGUF) | 4.54B | no disponible | 68.63 / Vision 75.61 | apache-2.0 | Hugging Face (modelo base y cuantizaciones) |
| Sage-Decision-1.5-2B | 2B (aprox.) | no disponible | 59.18 / Vision 68.62 | apache-2.0 | Hugging Face via internlm |
| Sage-Decision-1.5-9B | 9B (aprox.) | no disponible | 70.60 / Vision 76.24 | apache-2.0 | Hugging Face via internlm |
| Intern-Decision-4B | 4B (aprox.) | no disponible | 25.48 / Vision 61.83 | no disponible | Hugging Face via internlm |
| Gemini Decision 1 | no disponible | no disponible | 60.82 / Vision 73.34 | propietaria | API |

Dentro de la propia familia, Sage-Decision-1.5-4B representa el punto de equilibrio entre la 2B y las 9B/27B, superando al modelo propietario Gemini Decision 1 en el indice global y acercandose a Microsoft Decision 1.1 y Jev 1.14 en vision. Otros modelos comparables de la misma categoria y mismo tamano no estan disponibles en la informacion consultada.

## Limitaciones y advertencias

- Las cuantizaciones K-Quant introducen perdida de calidad frente al modelo base; no se han publicado evaluaciones especificas sobre Q4_K_M o Q6_K, por lo que el impacto real debe medirse en la tarea concreta.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en Knowledge (51.59) y Arts (58.00), que son los indices mas bajos de la familia.
- La lista de idiomas soportados no esta documentada; el uso fuera de ingles debe validarse empiricamente.
- Longitud de contexto no especificada en la informacion disponible; conviene verificar el limite efectivo en el GGUF antes de disenar flujos con contextos largos.
- La licencia apache-2.0 permite uso comercial con atribucion; el modelo base conserva la misma licencia, pero el autor de la cuantizacion debe acreditarse cuando corresponda.
- Aunque el modelo soporta tool calling, los argumentos generados deben validarse contra un esquema JSON en produccion para mitigar llamadas mal formadas.
- La inversion de mayusculas y minusculas en los nombres de los tokens de parada (`<|im_end|>`, `<|im_start|>`) debe respetarse en la configuracion del runtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Repositorio iQuant ponderado: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
