# ggufvault/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es la distribucion cuantizada en formato GGUF del modelo base IFM/K2-Horizon-7B, publicada por el usuario ggufvault. El modelo original lo desarrolla IFM y se presenta como un modelo denso de pesos abiertos orientado a generacion de texto conversacional, con una arquitectura propia denominada `K2HorizonForCausalLM` (tipo `k2_horizon`). Aunque la nomenclatura comercial indica "7B", los metadatos del Hub y la model card cifran el total de parametros en 9.000 millones, por lo que en la practica es un modelo de 9B.

La relevancia de esta publicacion reside en que ofrece versiones pre-cuantizadas con K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base declara una ventana de contexto de 524.288 tokens, un dato inusualmente alto para su tamano, y soporte de tool calling mediante plantilla Jinja2 embebida en los ficheros GGUF.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repo ocupa 30,9 GB y acumula 4.501 descargas en el momento de la consulta. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (tipo `k2_horizon`), transformer denso |
| Parametros totales | 9.000 millones (8.999.178.240 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); modelo base en safetensors segun metadatos de transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa identificada como `K2HorizonForCausalLM` con el identificador de arquitectura `k2_horizon`. La model card no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion ni si se aplican tecnicas como atencion lineal o decodificacion especulativa; esos datos no estan disponibles en la informacion proporcionada.

Los datasets declarados para el modelo base son `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data`, lo que indica un entrenamiento en al menos dos fases (preentrenamiento y midtraining). No se especifica el numero de tokens, la composicion del corpus ni si se aplico RLHF o DPO. La model card menciona que el modelo es conversacional y que su plantilla de chat soporta tool calling en formatos json, xml y xml_typed, con presentacion de herramientas en json, xml o markdown.

En cuanto a la cuantizacion, ggufvault emplea K-Quants estaticos generados con llama.cpp y un corpus de calibracion propio denominado `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla chat multi-turno, tool calling, codigo y chain-of-thought. La composicion declarada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat Jinja2 embebida en los GGUF.
- Tool calling / function calling, con formatos de llamada json, xml y xml_typed, y presentacion de herramientas en json, xml o markdown.
- Razonamiento de tipo chain-of-thought, segun la composicion del corpus de calibracion (que incluye gsm8k).
- Generacion de codigo, segun la inclusion de instrucciones de codigo Python en el corpus de calibracion.
- Ventana de contexto de 512K tokens, adecuada para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se declaran capacidades de vision, audio ni multimodalidad.
- No se declara soporte multilingue mas alla del ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 512K tokens, manteniendo el historial completo de la interaccion sin truncar.
- Asistentes con acceso a herramientas: su soporte nativo de tool calling en formatos json y xml permite integrarlo en agentes que consultan APIs, bases de datos o servicios externos.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o en editores para autocompletado y generacion de funciones Python, apoyandose en el corpus de instrucciones de codigo usado en la calibracion.
- Analisis de documentos extensos: la ventana de 512K tokens permite procesar informes, contratos o libros completos en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas sobre el contenido.
- Despliegue local en estaciones de trabajo: las versiones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con GPU de consumo o incluso en CPU mediante llama.cpp u Ollama, sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: la disponibilidad de GGUF con plantilla Jinja2 lista para `--jinja` reduce el trabajo de integracion en LM Studio, Jan u Open WebUI.
- Razonamiento matematico asistido: el entrenamiento y calibracion con datos de gsm8k lo hacen util para resolver problemas aritmeticos paso a paso en entornos educativos o de soporte tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9B parametros): aproximadamente 9-10 GB en Q8_0, 7-8 GB en Q6_K, 6-7 GB en Q5_K_M y 5-6 GB en Q4_K_M, sin contar el overhead de la ventana de contexto (que a 512K tokens puede anadir decenas de GB de KV cache).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 512K; RTX 4090 (24 GB) para contextos medios con Q8_0 o Q6_K; RTX 3090 o RTX 4080 para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M y contextos reducidos; en 16-24 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF | 9,0B | 512K | Apache 2.0 | GGUF en HF | Denso, solo ingles, tool calling |
| Modelos densos de ~8-9B (categoria general) | ~8-9B | Variable | Variable | GGUF en HF | No se dispone de datos concretos de comparacion en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la model card, pero al ser un modelo entrenado principalmente con datos en ingles y corpus de calibracion occidentales, es probable que presente sesgos linguisticos y culturales.
- Alucinacion: no se proporcionan evaluaciones de fidelidad ni tasas de alucinacion; en tareas de generacion abierta debe supervisarse la salida.
- Contexto: aunque la ventana es de 512K tokens, el coste de memoria de la KV cache a esa longitud es muy elevado y puede impedir su uso practico en GPU de consumo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en esta ficha.
- Produccion: la model card no documenta evaluaciones de seguridad, jailbreaks ni robustez frente a prompt injection, aspectos criticos en despliegues con tool calling.
- La cuantizacion Q4_K_M puede degradar la precision en tareas de razonamiento y codigo respecto a Q8_0; se recomienda validar en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
