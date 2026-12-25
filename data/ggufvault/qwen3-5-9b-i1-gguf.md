# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-i1-GGUF` es una cuantizacion en formato GGUF del modelo `Qwen/Qwen3.5-9B` de Alibaba Qwen, publicada por el usuario ggufvault el 15 de diciembre de 2026. El paquete ofrece unicamente variantes de cuantizacion basadas en Importance Matrix (`IQ4_NL` e `IQ4_XS`), pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con un peso total de alrededor de 9,65 mil millones de parametros y una arquitectura multimodal de tipo `Qwen3_5ForConditionalGeneration`.

El valor practico del repositorio es doble: por un lado, traslada a formato GGUF un modelo con capacidades de texto e imagen, con plantilla de chat ChatML embebida y soporte de tool calling; por otro, incluye la matriz de calibracion `imatrix.dat` que documenta el proceso de cuantizacion, lo que permite reproducir y auditar la calidad del cuantizado. Esta orientado a desarrolladores que quieren desplegar un modelo de ~9B en GPU de consumo sin depender de APIs externas.

La cuantizacion es de reciente publicacion (ultima actualizacion el 24 de diciembre de 2026) y acumula unas 2100 descargas. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el modelo card no documenta resultados de benchmarks propios para las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen, family Qwen3.5) |
| Parametros totales | 9,65B segun model card; 9.197.093.888 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `IQ4_NL` y `IQ4_XS` (iMatrix); las variantes K-quants estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) estan en el repositorio separado `ggufvault/Qwen3.5-9B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 13,0 GB |
| Libreria / runtime | transformers (tag en Hub), llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | ChatML embedded en `tokenizer.chat_template` (7.756 caracteres, copiada de `Qwen/Qwen3.5-9B`) |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | Importance Matrix (`imatrix`) con tensor-lock `sota_protect` |
| Corpus de calibracion | `bartowski_v6` hibrido (Chat + Tool + Code + CoT), 40 chunks x 512 tokens (~20.480 tokens) |
| Fecha de creacion | 2026-12-15 (actualizado 2026-12-24) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, disenada para generacion de texto con soporte de entrada de imagen y video (la plantilla de chat Jinja2 contiene etiquetas `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`). Es un transformer multimodal de la familia Qwen3.5, con unos 9,65B de parametros segun la model card y una plantilla conversacional de estilo ChatML preparada para modo razonamiento (se mencionan "etiquetas think" en el codigo de plantilla del autor). No se detalla en la informacion disponible la composicion del dataset de preentrenamiento ni si hubo fases de RLHF, DPO o SFT.

El elemento tecnico diferencial de este repositorio no es el entrenamiento del modelo base, sino el proceso de cuantizacion: se aplica cuantizacion ponderada por matriz de importancia con `llama.cpp`, usando un corpus de calibracion estratificado (`bartowski_v6`) que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, en 40 chunks de 512 tokens. El objetivo declarado es preservar calidad en conversacion multi-turno, llamadas a herramientas, razonamiento matematico y codigo. Ademas, se incrusta la plantilla de chat completa en cada archivo GGUF y se distribuye el `imatrix.dat` para reproducibilidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML embebida.
- Entrada multimodal texto-imagen y texto-video (segun etiquetas de vision de la plantilla y el tag `image-text-to-text`).
- Soporte de tool calling / function calling con etiquetas `<tool_call>` y bloque `<tools>` en la plantilla.
- Modo de razonamiento tipo chain-of-thought (la model card indica plantilla "Thinking-Ready" con etiquetas think).
- Capacidades de codigo y matematicas plausibles por el corpus de calibracion, aunque no se documentan metricas propias del cuantizado.
- Integracion directa con runtimes locales de la familia llama.cpp (Ollama, LM Studio, Jan, Open WebUI).
- Compatible con endpoints tipo OpenAI (tag `endpoints_compatible`).
- Multilingue: no documentado en la informacion disponible.

## Casos de uso

- **Asistente de escritorio local con vision**: usar el modelo en Ollama o LM Studio para atender consultas sobre capturas de pantalla o imagenes de documentos, aprovechando la entrada de imagen y la plantilla multimodal oficial.
- **Automatizacion de agentes con tool calling**: integrar el modelo en un orquestador que emita llamadas a funciones mediante `<tool_call>` para tareas como consulta de bases de datos, ejecucion de scripts o gestion de calendarios.
- **Copia local de un chatbot de atencion tecnica**: desplegar un asistente con conversacion multi-turno y memoria de contexto en un portatil con GPU de gama alta, sin depender de la nube y sin coste por token.
- **Asistencia a la programacion en editor**: enchufar el GGUF a continuacion de codigo via extensiones tipo Continue o Cline en modo offline, usando la cuantizacion `IQ4_XS` para reducir el consumo de VRAM en portatiles con 16 GB.
- **Razonamiento matematico asistido**: emplear el modo razonamiento (etiquetas think) para resolver problemas de tipo GSM8K paso a paso, integrados en una interfaz conversacional.
- **Analisis de documentos con imagenes**: alimentar capturas de facturas o tablas y pedir extraccion estructurada en JSON usando tool calling para devolver el resultado en un esquema fijo.
- **Prototipado de aplicaciones sin GPU dedicada**: servir el modelo con llama.cpp en CPU para una PoC en un portatil con 32 GB de RAM, asumiendo menor throughput pero permitiendo validar prompts y plantillas.
- **Entorno de evaluacion academica**: usar el repositorio con el `imatrix.dat` incluido para reproducir experimentos de cuantizacion y medir degradacion frente al modelo base en `IQ4_NL` frente a `IQ4_XS`.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks propios para las variantes cuantizadas. La model card enlaza una imagen del repositorio `Qwen/Qwen3.5-9B` con las cifras del modelo base pre-cuantizacion, pero no se incluyen tablas numericas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**:
  - `IQ4_NL` (~4,5-5 GB de pesos) mas KV cache: viable en GPU con 8-10 GB segun longitud de contexto.
  - `IQ4_XS` (~4,3-4,7 GB de pesos) mas KV cache: viable en GPU con 8 GB para contextos cortos o medios.
  - Tamano del repo completo 13,0 GB, lo que incluye todos los archivos, `imatrix.dat` y variantes; descargar solo el fichero deseado.
- **GPU recomendadas**: RTX 4070 Ti / 4080 / 4090 para ejecucion comoda; A10G, L4 o RTX 4090 para produccion local; en servidor, A100 40GB o H100 suponen enormes margenes de holgura y solo se justifican si se sirven multiples instancias.
- **Consumer GPU**: cabe en RTX 3060 12GB, RTX 4070 12GB, RTX 4080 16GB y RTX 4090 24GB con cuantizacion `IQ4_XS`. En GPUs de 8GB (RTX 3070, RTX 4060 Ti 8GB) funcionara con contexto reducido o descargando parte en CPU.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), Ollama con `Modelfile` a partir del GGUF, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI.
- **Latencia y throughput**: no disponible (no se han publicado mediciones).
- **Nota CPU**: la cuantizacion `IQ4` reduce el ancho de banda de memoria necesario, por lo que ejecuciones en CPU con 32 GB de RAM son viables a velocidades lentas (no se documenta tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato del repo | Licencia | Notas |
|---|---|---|---|---|---|
| `ggufvault/Qwen3.5-9B-i1-GGUF` (este) | 9,65B | no disponible | GGUF IQ4_NL / IQ4_XS (iMatrix) | Apache 2.0 | Cualizacion iMatrix con imatrix.dat incluido |
| `ggufvault/Qwen3.5-9B-GGUF` | 9,65B | no disponible | GGUF K-quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Apache 2.0 | Misma base, cuantizado con K-quants estandar |
| `Qwen/Qwen3.5-9B` (modelo base) | 9,65B | no disponible | Safetensors | Apache 2.0 | Pesos originales sin cuantizar; requiere mas VRAM |
| `Qwen/Qwen3.5-9B-Base` | 9,65B | no disponible | Safetensors | Apache 2.0 | Lineage upstream sin fine-tuning conversacional |

## Limitaciones y advertencias

- **Sin benchmarks propios**: la calidad tras la cuantizacion `IQ4` no se documenta con metricas; hay que asumir degradacion típica respecto al modelo base sin datos cuantitativos.
- **Cuantizacion agresiva**: `IQ4_XS` reduce mucho el peso, pero en tareas sensibles (matematicas formales, generacion de codigo largo) puede introducir mas errores que `Q4_K_M` o `IQ4_NL`.
- **Sesgos**: no se documenta estudio especifico para el modelo base en la informacion disponible; aplican los sesgos tipicos de los modelos Qwen entrenados principalmente con datos en ingles y chino.
- **Alucinaciones**: como cualquier modelo de ~9B, tiende a inventar citas, APIs y hechos concretos; conviene anclar con RAG y validar en usos sensibles.
- **Idiomas**: no se ha documentado el listado de idiomas soportados en la ficha; el uso en castellano puede tener calidad inferior si el modelo no fue entrenado de forma equilibrada en el idioma.
- **Restricciones de licencia**: la licencia es Apache 2.0, permisiva para uso comercial; aun asi revisar la licencia original del modelo base por si hubiera condiciones adicionales en la distribucion.
- **Compatibilidad de features multimodales**: aunque la plantilla soporta imagenes, la ejecucion de rutas de vision depende de que el runtime llama.cpp y el archivo GGUF incluyan los pesos del codificador visual; verificar antes de desplegar en produccion.
- **Plantilla "Thinking-Ready"**: el modo razonamiento (etiquetas think) puede inflarse en latencias y tokens de salida; en aplicaciones de baja latencia es necesario desactivarlo o limitar su presupuesto.
- **Caveats de serving**: el repositorio se etiqueta con `transformers`, pero para GGUF el runtime esperado es llama.cpp/Ollama/LM Studio, no `AutoModel` de transformers sin `llama-cpp-python` o wrappers.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Lineage upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Matriz de calibracion: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Asset de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Cifras del modelo base (imagen): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
