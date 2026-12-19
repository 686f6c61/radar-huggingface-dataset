# Airavat-ai/erawan-2-GGUF

## Resumen

Erawan-2 GGUF es la distribucion cuantizada en formato GGUF del modelo Erawan-2, un fine-tune de Ornith-1.5-9B desarrollado por Airavat AI. El repositorio recoge cuatro variantes de pesos (BF16, F16, Q8_0 y Q4_K_M) pensadas para su uso con llama.cpp, tanto en CPU como en GPU CUDA, con el objetivo de facilitar el despliegue local del modelo base sin necesidad de infraestructura de servidor dedicada.

El modelo base declara una ventana de contexto de 262.144 tokens, heredada de Ornith-1.5-9B, aunque el autor solo ha evaluado hasta 32K tokens. El repositorio ocupa 52,4 GB en total e incluye sumas SHA-256 verificables para cada fichero. La licencia es MIT, con creditos de componentes upstream recogidos en el fichero NOTICE del repositorio principal.

La relevancia de esta publicacion es practica: permite ejecutar Erawan-2 en hardware de consumo con cuantizaciones de 5,78 GB (Q4_K_M) y 9,79 GB (Q8_0), y ofrece baselines sin cuantizar (F16 y BF16, 18,41 GB cada uno) para quien quiera generar sus propias cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque adicional de prediccion multi-token (multi-token prediction); detalles completos no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base es un fine-tune de Ornith-1.5-9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados; evaluado hasta 32K tokens |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | MIT (con creditos upstream en NOTICE) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Erawan-2 es un fine-tune de Ornith-1.5-9B realizado por Airavat AI. La model card del repositorio GGUF no detalla la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO; toda esa informacion se remite al repositorio principal (Airavat-ai/erawan-2).

El unico detalle tecnico especifico que aparece en la model card es la existencia de un bloque adicional de prediccion multi-token (multi-token prediction). llama.cpp registra lineas de "unused tensor" para ese bloque, lo ignora y la salida no se ve afectada. El modelo declara un contexto de 262.144 tokens heredado del modelo base, aunque la evaluacion realizada por el autor solo llega a 32K tokens, con una prueba sintetica adicional para contextos mayores.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no verificadas en la model card del GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explicito.
- Vision y audio: no disponible; el pipeline es exclusivamente text-generation.
- Prompt de sistema recomendado: `You are Erawan-2, a model built by Airavat AI.` (recomendacion, no requisito).

## Casos de uso

- Despliegue local en estacion de trabajo: con la variante Q4_K_M (5,78 GB) o Q8_0 (9,79 GB) el modelo se ejecuta con llama-server en CPU o GPU CUDA, lo que permite prototipar asistentes conversacionales sin depender de APIs externas.
- Generacion de texto en entornos sin GPU: la model card indica que se probo la carga en CPU con llama.cpp b10472; las variantes F16 y BF16 se validaron especificamente con una prueba de carga en CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio publica perplejidad en wikitext-2 para cada formato (BF16 8,5287; F16 8,5329; Q8_0 8,4633; Q4_K_M 8,0404), lo que permite a un equipo medir la degradacion de una cuantizacion concreta antes de adoptarla.
- Creacion de cuantizaciones propias: los ficheros F16 y BF16 sin cuantizar (18,41 GB) se ofrecen como base para generar formatos adicionales con herramientas de llama.cpp.
- Procesamiento de documentos largos: el contexto declarado de 262.144 tokens permite, en teoria, tareas de resumen o analisis sobre documentos extensos, aunque el autor solo ha validado hasta 32K tokens y recomienda cautela por encima de ese umbral.
- Integracion en pipelines compatibles con endpoints: la etiqueta endpoints_compatible sugiere que el modelo puede servirse a traves de interfaces compatibles con la API de OpenAI, facilitando su sustitucion en aplicaciones existentes.
- Verificacion de integridad en produccion: las sumas SHA-256 publicadas para los cuatro ficheros permiten validar los pesos tras la descarga antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no ejecuto la bateria de benchmarks sobre los ficheros GGUF.

Los unicos datos publicados son de perplejidad en wikitext-2 y de una prueba de identidad:

| Fichero | Tamano | Perplejidad (wikitext-2) | Variacion vs BF16 | Prueba de identidad (sin system prompt) |
|---|---|---|---|---|
| erawan2-BF16.gguf | 18,41 GB | 8,5287 (baseline) | - | No ejecutada |
| erawan2-F16.gguf | 18,41 GB | 8,5329 | +0,05% | No ejecutada |
| erawan2-Q8_0.gguf | 9,79 GB | 8,4633 | -0,77% | 45/50, 0 off-target |
| erawan2-Q4_K_M.gguf | 5,78 GB | 8,0404 | -5,73% | 42/50, 0 off-target |

El autor advierte que Q4_K_M obtuvo una perplejidad menor que los ficheros de 16 bits en este texto, que no conocen la causa y que no afirman que sea mejor. Tambien senalan que la perplejidad en texto plano dice poco sobre la calidad de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para Q4_K_M (5,78 GB de pesos), 10 GB para Q8_0 (9,79 GB) y 19-20 GB para F16/BF16 (18,41 GB), sin contar el espacio de contexto KV cache.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se probo con llama.cpp b10472 en CPU y CUDA.
- Compatibilidad con GPU de consumo: Q4_K_M y Q8_0 caben en tarjetas de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080); F16 y BF16 requieren al menos 24 GB (RTX 3090, RTX 4090) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-server) en version b10472 o superior; compatible con endpoints (etiqueta endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se menciona que F16 y BF16 se sometieron a una prueba de carga en CPU, sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El unico punto de referencia disponible es el propio modelo base:

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Airavat-ai/erawan-2 | Pesos originales (no especificado) | No disponible | 262.144 tokens | MIT | Hugging Face |
| Airavat-ai/erawan-2-GGUF | GGUF (BF16, F16, Q8_0, Q4_K_M) | 5,78 a 18,41 GB por fichero | 262.144 tokens | MIT | Hugging Face |

Comparativas con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinacion: no cuantificado; no se han publicado evaluaciones de fidelidad ni de benchmarks de tareas.
- Contexto: aunque se declaran 262.144 tokens, la evaluacion solo llega a 32K tokens; por encima de ese umbral no hay validacion salvo una prueba sintetica.
- Idiomas: no se indica que idiomas soporta el modelo.
- Licencia: MIT, pero el autor remite a la seccion de licencia y creditos del repositorio principal, que incluye una nota sobre licencias de datos de entrenamiento; conviene revisarla antes de uso comercial.
- Cuantizacion: la perplejidad de Q4_K_M es menor que la de los ficheros de 16 bits y el autor no conoce la causa; no debe interpretarse como una mejora de calidad.
- Prueba de identidad: Q8_0 obtiene 45/50 y Q4_K_M 42/50 sin prompt de sistema; la cuantizacion mas agresiva degrada ligeramente la adherencia a la identidad del modelo.
- Bloque multi-token prediction: llama.cpp lo ignora y registra lineas de "unused tensor"; no afecta a la salida, pero puede confundir en los logs.
- Version de llama.cpp: se requiere la build b10472 o superior; versiones anteriores pueden no cargar el modelo correctamente.
- Integridad: las sumas SHA-256 se midieron en el almacenamiento del autor; deben recalcularse tras la descarga.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que la comunidad haya detectado problemas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Airavat-ai/erawan-2-GGUF
- Modelo base: https://huggingface.co/Airavat-ai/erawan-2
- Modelo del que deriva el fine-tune: Ornith-1.5-9B (sin enlace disponible en la informacion proporcionada)
