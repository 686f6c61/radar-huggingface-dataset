# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo denso IFM/K2-Horizon-7B, publicada por ggufvault el 15 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se trata de un modelo de generacion de texto conversacional con arquitectura propia `K2HorizonForCausalLM` (identificador `k2_horizon`), 8.999.178.240 parametros segun los metadatos del Hub (etiquetado como 9.00B y 7B en el nombre) y una ventana de contexto maxima de 524.288 tokens.

El repositorio no contiene pesos originales, sino cuantizaciones no lineales del tipo `IQ4_NL`, `IQ4_XS` e `IQ3_M` generadas con llama.cpp e iMatrix (metodo "i1"), con proteccion de los tensores de embedding y salida en `Q8_0`. El objetivo es permitir el despliegue local del modelo base en Ollama, llama.cpp, LM Studio, Jan y Open WebUI con requisitos de memoria sensiblemente menores que los pesos en precision completa.

Su relevancia ahora es doble: el modelo base declara una ventana de 512K tokens, un tamano poco frecuente en la categoria de 7-9B densos, y esta edicion ofrece cuantizaciones compactas con corpus de calibracion estratificado (chat multi-turno, tool calling, razonamiento y codigo) bajo licencia Apache 2.0. El repositorio acumula 4.379 descargas y 0 likes en el momento de la consulta. El modelo base es IFM/K2-Horizon-7B y solo declara ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (`k2_horizon`), transformer denso con `custom_code` |
| Parametros totales | 8.999.178.240 (etiquetado como 9.00B; nombre comercial 7B) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (edicion i1, iMatrix); tensor de embedding/salida protegido en `Q8_0`; exponente K-quant estandar `Q8_0`/`Q6_K`/`Q5_K_M`/`Q4_K_M` en el repo hermano ggufvault/K2-Horizon-7B-GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); `tokenizer.chat_template` Jinja2 embebido (52.156 caracteres, listo para `--jinja`) |

Datos adicionales del repositorio: tamano 17,4 GB, 4.379 descargas, 0 likes, pipeline `text-generation`, creado el 2026-12-15 y actualizado el 2026-12-28. Token EOS: `<|ifm|endoftext|>`.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo causal LM (`K2HorizonForCausalLM`, tag `k2_horizon`) con `custom_code`, es decir, requiere codigo personalizado para cargarse en transformers. Cuenta con 8.999.178.240 parametros y una ventana de contexto declarada de 524.288 tokens. La model card no detalla la configuracion de capas, dimensiones ocultas, tipo de atencion ni si existe alguna tecnica de atencion lineal o decodificacion especulativa, por lo que esos extremos quedan como no disponibles.

En cuanto a datos, la model card referencia dos conjuntos de IFM: `IFM/K2-Horizon-Pretrain-Data` (preentrenamiento) y `IFM/K2-Horizon-Midtrain-Data` (entrenamiento intermedio). No se publican en la informacion disponible ni el numero de tokens, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. La ficha tambien incluye un `tokenizer.chat_template` Jinja2 muy elaborado que soporta presentacion de herramientas en `json`, `xml` o `markdown`, y formato de llamada a herramientas en `json`, `xml` o `xml_typed`, con validacion y expansion de `$ref` para esquemas de herramientas; este es el elemento tecnico mas destacado del tokenizer.

La edicion i1-GGUF se ha generado con llama.cpp mediante cuantizacion iMatrix no lineal. La calibracion usa el corpus "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con los parametros `--chunks 40`, `--chunk 512` (aproximadamente 20.480 tokens de calibracion) y un perfil `sota_protect` en `bartowski_v6`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Jinja2 embebida (listo para `--jinja`).
- Tool calling y function calling nativos mediante el chat template, con tres formatos de llamada (`json`, `xml`, `xml_typed`) y tres formatos de presentacion de herramientas (`json`, `xml`, `markdown`), incluyendo resolucion de `$ref` en esquemas JSON.
- Soporte de agentes y conversaciones multi-turno, con contexto de hasta 524.288 tokens.
- Generacion y razonamiento sobre codigo (el corpus de calibracion incluye instrucciones de codigo Python de `iamtarun/python_code_instructions_18k_alpaca`; la model card no confirma evaluaciones especificas).
- Razonamiento matematico de tipo chain-of-thought (la calibracion incluye `openai/gsm8k`; no hay resultados de evaluacion publicados).
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Capacidad especial: el tag `custom_code` indica la necesidad de codigo personalizado para la carga en transformers; no se declara soporte de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Atencion al cliente automatizada en ingles: la ventana de 524.288 tokens permite mantener conversaciones muy largas y recuperar informacion de hilos extensos sin truncar; el chat template Jinja2 gestiona multi-turno de forma nativa.
- Agentes con herramientas: el soporte integrado de `tool_call_format` (`json`, `xml`, `xml_typed`) permite emitir llamadas estructuradas a APIs y parsear resultados sin prompts adicionales hechos a mano.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de revision o generacion con llama.cpp/Ollama, y su corpus de calibracion incluye instrucciones de codigo Python, lo que favorece la fidelidad de las cuantizaciones IQ en tareas de codigo.
- Asistente de razonamiento matematico o resolucion de problemas paso a paso: la calibracion con `openai/gsm8k` busca preservar el trazado de razonamiento en cuantizaciones de baja precision.
- Automatizacion documental sobre corpus extensos: con 512K de contexto se pueden procesar manuales, expedientes o bases de conocimiento largas en una sola pasada en local, sin depender de la nube.
- Despliegue local en portatiles y estaciones de trabajo: las variantes IQ3_M e IQ4_XS reducen el peso lo suficiente para ejecutarse en LM Studio, Jan, Ollama u Open WebUI sin GPU de gran formato, con proteccion de embedding/salida en `Q8_0` para limitar la perdida de calidad.
- Bots conversacionales de bajo coste en edge: el formato GGUF es compatible con llama.cpp y Ollama, lo que facilita la portabilidad entre CPU y GPU en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta la metodologia de calibracion (corpus, `--chunks 40`, `--chunk 512`, ~20.480 tokens) y no incluye metricas comparativas de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras en la model card. Como referencia orientativa a partir del tamano del repo (17,4 GB para el conjunto de cuantizaciones) y de los 8.999.178.240 parametros: las variantes IQ4 (IQ4_XS / IQ4_NL) rondan los 5-6 GB de pesos y las IQ3_M los 4-5 GB; a eso hay que sumar la cache KV, que crece proporcionalmente a la longitud de contexto y puede ser determinante al aprovechar los 524.288 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada. No se especifican modelos objetivo (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no confirmado por el autor; en terminos de tamano de pesos, las cuantizaciones IQ3_M e IQ4 encajan en el rango de 8-12 GB de VRAM, pero esto es una inferencia basada en el tamano, no un dato publicado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explicitamente); los tags incluyen `endpoints_compatible`. La plantilla de chat requiere `--jinja`.
- Latencia y throughput: no disponibles. No hay datos publicados de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ggufvault/K2-Horizon-7B-i1-GGUF (esta ficha) | 8.999.178.240 (9.00B) | 524.288 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix de IFM/K2-Horizon-7B, solo ingles |
| ggufvault/K2-Horizon-7B-GGUF | Mismo modelo base (9.00B) | 524.288 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar; misma base, distinto equilibrio precision/tamano |
| IFM/K2-Horizon-7B (base) | 8.999.178.240 | 524.288 | Apache 2.0 | Pesos originales (transformers, `custom_code`) | Requiere codigo personalizado; no apto para llama.cpp sin cuantizar |
| Alternativas de la misma categoria (7-9B densos) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la informacion disponible |

No hay datos de rendimiento comparados (benchmarks) para ninguna de las filas, por lo que la comparativa se limita a parametros, contexto, licencia y formatos.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue verificado.
- Las cuantizaciones IQ3_M e IQ4 introducen perdida de calidad frente a los pesos originales; la model card no cuantifica esa degradacion ni aporta perplejidad comparativa.
- La cuantizacion i1 se calibro con solo ~20.480 tokens (`--chunks 40`, `--chunk 512`), una muestra limitada; el comportamiento en dominios fuera de chat, herramientas, codigo y matematicas puede degradarse mas.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de robustez; al ser un modelo conversacional sin datos de benchmarks, debe validarse en el caso de uso concreto antes de produccion.
- El modelo base usa `custom_code` en transformers: cargarlo con librerias estandar puede requerir `trust_remote_code` y revision del codigo.
- El chat template Jinja2 lanza excepciones con argumentos no soportados (`tool_presentation`, `tool_calling_format`, `tool_format`) y exige usar `tool_presentation_format` y `tool_call_format`; en runtimes que no apliquen la plantilla Jinja (`--jinja`) se perderan las capacidades de tool calling.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IFM/K2-Horizon-7B y de los datasets de calibracion (OpenHermes-2.5, GSM8K, Python Code Instructions) por si imponen requisitos adicionales.
- La ventana nominal de 524.288 tokens no garantiza calidad en longitudes extremas; no se publican evaluaciones tipo "needle in a haystack" ni de contexto largo.
- El nombre del repositorio ("7B") no coincide con los parametros reales (8.999.178.240, ~9.00B), lo que puede distorsionar estimaciones de memoria si se toman decisiones solo por el nombre.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de mid-training: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
