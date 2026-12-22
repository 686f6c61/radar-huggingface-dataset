# ggufvault/K2-Horizon-7B-GGUF

## Resumen
K2-Horizon-7B-GGUF es la version cuantizada en formato GGUF del modelo denso IFM/K2-Horizon-7B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de arquitectura K2HorizonForCausalLM (etiqueta `k2_horizon`) con 9.000 millones de parametros y una ventana de contexto maxima de 524.288 tokens, pensado para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir de los pesos originales, e incluye la plantilla de chat Jinja2 verbatim del modelo base, con soporte para `--jinja`. Esto permite ejecutar un modelo de 9B con contexto muy largo en hardware de consumo sin necesidad de infraestructura de servidor.

Su relevancia actual radica en la combinacion de contexto de 512K tokens, licencia Apache 2.0 y un formato universal (GGUF) compatible con el ecosistema de inferencia local. El modelo es conversacional y declara soporte de tool calling mediante formatos json, xml y xml_typed en su plantilla de chat, aunque toda la documentacion disponible esta en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (`k2_horizon`), densa |
| Parametros totales | 9,00B (8.999.178.240 segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base usa safetensors y transformers |
| Tamano del repositorio | 30,9 GB |
| Plantilla de chat | Jinja2 embebida en el GGUF, copiada del tokenizer del modelo base (52.156 caracteres) |
| Token EOS | `<|ifm|endoftext|>` |
| Modelo base | IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de tipo causal LM identificado como `K2HorizonForCausalLM` (`k2_horizon`) con 9.000 millones de parametros y una ventana de contexto de 524.288 tokens. El modelo base fue entrenado por IFM sobre dos conjuntos de datos declarados: `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta ficha corresponde a la version cuantizada, no al entrenamiento. La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp, usando como corpus de calibracion el conjunto `bartowski_v6` de GGUFVault (mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno, con plantilla de chat Jinja2 embebida y soporte `--jinja`.
- Razonamiento de cadena de pensamiento (el corpus de calibracion incluye CoT), aunque la model card no detalla un modo de razonamiento explicito.
- Soporte de tool calling / function calling mediante la plantilla de chat, con formatos de presentacion de herramientas json, xml y markdown, y formatos de llamada json, xml y xml_typed.
- Capacidad de agentes y razonamiento multi-paso inferida del soporte de tool calling y de la ventana de contexto de 512K tokens.
- Generacion de codigo, respaldada por la inclusion de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Matematicas basicas y de nivel escolar, respaldadas por `openai/gsm8k` en la calibracion.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Capacidades especiales: no se declaran vision, audio ni un modo de pensamiento explicito; la model card no menciona etiquetas think.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 524.288 tokens de ventana, manteniendo el historial completo de una sesion sin truncar.
- Asistentes de codigo en local: con cuantizaciones Q4_K_M o Q5_K_M puede ejecutarse en una GPU de consumo y usarse como asistente de programacion en IDE mediante servidores compatibles con OpenAI (llama.cpp, Ollama, LM Studio).
- Agentes con tool calling: la plantilla de chat soporta formatos json, xml y xml_typed, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas (busqueda, calculo, APIs).
- Analisis de documentos largos: la ventana de 512K tokens permite procesar contratos, informes o bases de codigo extensas en una sola pasada, util para resumen y extraccion de informacion.
- Despliegue en estaciones de trabajo sin conexion: al ser GGUF con licencia Apache 2.0, es adecuado para entornos air-gapped con Ollama o llama.cpp, sin dependencias de nube.
- Prototipado rapido de aplicaciones conversacionales: la disponibilidad de cuatro niveles de cuantizacion permite ajustar el equilibrio entre calidad y VRAM segun el hardware disponible.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de Q8_0 frente a Q4_K_M en tareas de codigo y matematicas usando el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y los parametros de conversion, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia (9,00B parametros, solo pesos): Q8_0 aproximadamente 9,5-10 GB; Q6_K aproximadamente 7,5-8 GB; Q5_K_M aproximadamente 6,5-7 GB; Q4_K_M aproximadamente 5,5-6 GB. Hay que sumar el espacio de la cache KV, que crece con la longitud de contexto y puede ser muy elevado con ventanas cercanas a 512K tokens.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 512K; RTX 4090 (24 GB) para contexto medio-alto con Q8_0; RTX 3090 (24 GB) como alternativa.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con Q4_K_M y contexto moderado, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF (este) | 9,00B denso | 524.288 tokens | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, llama.cpp, Ollama, LM Studio |
| IFM/K2-Horizon-7B (base) | 9,00B denso | 524.288 tokens | Apache 2.0 | safetensors (transformers) | Hugging Face |
| ggufvault/K2-Horizon-7B-i1-GGUF | 9,00B denso | 524.288 tokens | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible comparar rendimiento frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias
- Idioma: solo se declara ingles (`language: en`); el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como todo modelo generativo sin datos de evaluacion publicados, debe validarse en tareas criticas.
- Contexto: aunque la ventana nominal es de 524.288 tokens, la calidad efectiva en contextos muy largos no esta verificada con benchmarks, y la cache KV a esa longitud exige hardware de gama alta.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IFM/K2-Horizon-7B por si anade restricciones adicionales.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision respecto al modelo base; no hay evaluaciones publicadas del impacto en tool calling o matematicas.
- Dependencia de `custom_code`: el modelo base requiere codigo personalizado (`K2HorizonForCausalLM`), lo que puede complicar la integracion en algunos runtimes.
- Plantilla de chat compleja: la plantilla Jinja2 tiene 52.156 caracteres y requiere `--jinja`; su uso con runtimes que no soporten Jinja2 puede fallar.
- Repositorio de 30,9 GB: descargar todas las cuantizaciones consume mucho espacio en disco; conviene descargar solo el archivo necesario.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
