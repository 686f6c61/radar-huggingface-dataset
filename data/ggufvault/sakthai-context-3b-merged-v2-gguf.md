# ggufvault/sakthai-context-3b-merged-v2-GGUF

## Resumen
`sakthai-context-3b-merged-v2-GGUF` es la version cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, un modelo de lenguaje de 3.085.938.688 parametros (~3,09B) derivado de la linea de `Qwen/Qwen2.5-3B-Instruct`. Lo publica el usuario `ggufvault`, que realiza la conversion a cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) mediante `llama.cpp` para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base esta orientado a tool calling y function calling dentro de flujos de agentes, con una ventana de contexto declarada de 32.768 tokens y plantilla ChatML. Su relevancia practica radica en la combinacion de tamano reducido (3B), contexto largo y un juego de cuantizaciones listas para ejecutar en hardware de consumo, ademas de cifras publicadas por el autor en su benchmark interno `sakthai-bench-v2` y en BFCL v3 (seleccion 93,4 / argumentos 70,4 en la insignia de la model card).

Esta ficha documenta la publicacion GGUF de `ggufvault`; los datos de arquitectura, entrenamiento y rendimiento proceden del repositorio y de la model card del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen2ForCausalLM` (transformer decoder-only de la familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (estaticas K-Quant); iQuants ponderadas `IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc. en repo separado `ggufvault/sakthai-context-3b-merged-v2-i1-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion con `llama.cpp`), plantilla de chat Jinja2 embebida en `tokenizer.chat_template` |

Otros datos del repositorio: tamano del repo 10,2 GB; pipeline `text-generation`; libreria declarada `transformers`; parametros por defecto de muestreo en `generation_config.json` (`temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`); plantilla ChatML de 2.506 caracteres con soporte `--jinja`; tokens de parada/EOS `<|im_end|>` y `<|im_start|>`; 3.860 descargas registradas; fecha de creacion 2026-12-20 y ultima actualizacion 2026-12-29.

## Arquitectura y entrenamiento
La arquitectura corresponde a `Qwen2ForCausalLM`, un transformer denso decoder-only de la familia Qwen2.5, con 3,09B de parametros y ventana de contexto de 32.768 tokens. El modelo GGUF es una conversion de pesos del modelo fusionado `Nanthasit/sakthai-context-3b-merged-v2` (etiquetado como `merged`, indicando fusion de pesos), heredando su plantilla de chat ChatML y su configuracion de generacion. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en el modelo base.

La innovacion procede de la cadena de cuantizacion de `ggufvault`: cuantizaciones estaticas K-Quant generadas con `llama.cpp` y calibradas con el corpus `bartowski_v6` (denominado GGUFVault v6 Hybrid, combinacion de chat, tool, codigo y cadena de razonamiento). La composicion del corpus de calibracion se declara como `Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`; el objetivo declarado es una mezcla estratificada multidominio de conversacion multiturno, function/tool calling, matematicas con cadena de razonamiento y fragmentos de codigo. La model card menciona tambien la etiqueta `zero-leak` y el soporte `--jinja`, sin mas detalle tecnico sobre ese procedimiento.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla ChatML.
- Tool calling y function calling con el formato XML `<tool_call>` y JSON `{"name": ..., "arguments": {...}}`, con las funciones declaradas dentro de etiquetas `<tools></tools>`.
- Ejecucion dentro de bucles de agentes y razonamiento multietapa, segun las etiquetas `agent` del repositorio.
- Seleccion y descarte de herramientas irrelevantes, tanto con herramientas definidas como sin ellas.
- Argumentos de llamada a funcion, con precision notablemente inferior a la de seleccion segun los datos del autor.
- Razonamiento matematico de tipo cadena de pensamiento, presente en el corpus de calibracion.
- Generacion y manejo de fragmentos de codigo, tambien recogidos en el corpus de calibracion.
- Capacidad multilingue limitada al ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Agentes locales con function calling: el modelo puede seleccionar herramientas y emitir llamadas en formato JSON dentro de etiquetas `<tool_call>`, lo que permite orquestar APIs y automatizaciones en un bucle de agente ejecutado en local con Ollama o llama.cpp.
- Asistentes de escritorio y desarrollo con contexto largo: la ventana de 32.768 tokens permite mantener conversaciones multiturno con documentos extensos o historiales largos en herramientas como LM Studio, Jan u Open WebUI.
- Automatizacion de tareas internas con pocos recursos: al ser un modelo denso de 3,09B en cuantizacion `Q4_K_M`, es viable desplegarlo en un portatil o estacion con GPU de consumo y usarlo para clasificar, redactar y resumir en ingles.
- Prototipado de pipelines de tool calling antes de pasar a un modelo mayor: sus cifras de seleccion de herramientas en `sakthai-bench-v2` (94,7% en tareas simples, 84,0% en paralelas) permiten validar un esquema de herramientas y su evaluacion con un coste de inferencia bajo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` del mismo modelo base, lo que facilita medir la perdida deprecision en una tarea concreta de seleccion de funciones o generacion de argumentos.
- Generacion asistida de codigo y ejercicios matematicos de baja complejidad: el corpus de calibracion incluye GSM8K y `python_code_instructions_18k_alpaca`, y el modelo puede usarse para borradores de codigo y problemas aritmeticos con cadena de razonamiento.
- Despliegue en entornos sin salida a internet: al distribuirse como GGUF autocontenido y ejecutarse con `llama.cpp`, es adecuado para entornos aislados donde los datos no deben salir del equipo.

## Benchmarks y rendimiento

Datos copiados por la model card desde el modelo base (mediciones previas a la cuantizacion, ejecutadas el 2026-12-18 en Kaggle Tesla T4 en float16):

| Benchmark | Que mide | Tamano | Scorer / subconjunto | Resultado |
|---|---|---|---|---|
| `sakthai-bench-v2` | seleccion de herramientas, argumentos, irrelevancia, 41 herramientas reservadas | 500 | `multiset-selection-v2` | 88,4% (insignia de la model card) |
| BFCL v3 | function calling externo (AST no live + irrelevancia) | 1.240 | AST match | 93,4 / 70,4 (insignia de la model card) |

Desglose por categoria en `sakthai-bench-v2`:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni mediciones especificas de las cuantizaciones GGUF posteriores a la conversion.

## Requisitos de hardware
- VRAM estimada: con 3,09B de parametros, `Q8_0` ronda los 3,3-3,5 GB de pesos; `Q6_K` aproximadamente 2,6-2,8 GB; `Q5_K_M` alrededor de 2,3-2,5 GB; `Q4_K_M` aproximadamente 2,0-2,2 GB. Debe sumarse el espacio para la cache KV, que crece con la longitud de contexto hasta los 32.768 tokens.
- GPU recomendadas: el modelo cabe holgadamente en GPU de consumo como RTX 4090, RTX 4080, RTX 3090 o RTX 3060 de 12 GB; tambien en GPU profesionales A100, H100, L40S o T4. Las cifras del autor se midieron en una Tesla T4.
- Cabe en GPU de consumo y en CPU: las cuantizaciones `Q4_K_M` y `Q5_K_M` permiten ejecucion en CPU con memoria RAM suficiente; para contexto largo conviene GPU por el coste de atencion.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio; la libreria declarada es `transformers`, y el repositorio esta marcado como `endpoints_compatible`. No se declara compatibilidad explicita con vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible; la model card no publica mediciones de velocidad de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/sakthai-context-3b-merged-v2-GGUF` | 3,09B | 32.768 | `sakthai-bench-v2` 88,4%; BFCL v3 93,4/70,4 (modelo base, float16) | Apache-2.0 | GGUF en Hugging Face, 3.860 descargas |
| `Qwen/Qwen2.5-3B-Instruct` (linea base declarada) | ~3,1B | 32.768 | No disponible en la informacion proporcionada | Apache-2.0 | Peso original en Hugging Face |
| `ggufvault/sakthai-context-3b-merged-v2-i1-GGUF` | 3,09B | 32.768 | No disponible para las variantes iQuant | Apache-2.0 | Repositorio separado con `IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc. |

No se incluyen otros modelos de 3B con tool calling porque la informacion proporcionada no aporta datos verificables de ellos; comparar contra ellos implicaria inventar cifras.

## Limitaciones y advertencias
- Idioma: solo se declara ingles (`en`); no hay soporte multilingue documentado pese a que la linea base Qwen2.5 es multilingue.
- Argumentos de function calling: el desglose de `sakthai-bench-v2` muestra una precision de argumentos muy baja (32,0% en simple, 34,0% en paralelas), por lo que no conviene confiar en llamadas con parametros complejos sin validacion posterior.
- Herramientas no vistas: la tasa de acierto en herramientas reservadas es del 85,4%, lo que implica fallos en el 14,6% de los casos.
- Riesgo de alucinacion: es un modelo de 3B sin datos publicados de entrenamiento, alineacion ni evaluaciones de seguridad; debe validarse en produccion.
- Evaluaciones limitadas: los unicos benchmarks publicados son los del autor del modelo base, en un dataset interno y en BFCL v3 no live, medidos en float16; no hay mediciones de las cuantizaciones.
- Cuantizacion: `Q4_K_M` y `Q5_K_M` introducen perdida de precision respecto a float16, especialmente relevante en la generacion de argumentos JSON.
- Licencia: Apache-2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; conviene conservar el aviso de licencia en distribuciones derivadas.
- Origen de la publicacion: es una cuantizacion de terceros (`ggufvault`), no una publicacion del autor del modelo base, por lo que la trazabilidad y el mantenimiento dependen del repositorio de cuantizacion.
- Contexto efectivo: aunque se declara 32.768 tokens, no se publican resultados de evaluacion con contextos cercanos al limite; en cuantizaciones bajas el uso de 32K consume VRAM adicional por la cache KV.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Repositorio de variants iQuant: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Linea base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset `sakthai-bench-v2`: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Runtime `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Activos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
