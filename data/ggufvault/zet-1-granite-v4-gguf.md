# ggufvault/zet-1-granite-v4-GGUF

## Resumen

zet-1-granite-v4-GGUF es la version cuantizada en formato GGUF del modelo dryson/zet-1-granite-v4, un modelo de lenguaje de 3,66 mil millones de parametros derivado de la linea ibm-granite/granite-4.2-3b. La cuantizacion la publica ggufvault, un repositorio especializado en conversiones GGUF para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El problema que resuelve es permitir desplegar un modelo conversacional de ~3,7B parametros en hardware de consumo, con soporte de tool calling y ventana de contexto de 131.072 tokens.

El modelo esta pensado para tareas de generacion de texto conversacional, revision de codigo, correccion de errores (bugfix) y razonamiento con modo de pensamiento (etiquetas think), tal y como reflejan sus etiquetas y su plantilla de chat ChatML de estilo Qwen "thinking-ready". Se distribuye bajo licencia Apache 2.0 y con un conjunto de cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibradas con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento.

Su relevancia actual reside en que ofrece una alternativa compacta, permisiva en licencia y lista para agentes locales, con contexto de 128K y formato de funcion/tool calling documentado, lo que facilita integrarlo en flujos de revision de codigo y automatizacion sin depender de APIs en la nube. El repositorio suma 1.402 descargas en el momento de la consulta y ocupa 12,3 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 3.659.737.600 (~3,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |
| Modelo base | dryson/zet-1-granite-v4 |
| Linea ascendente | ibm-granite/granite-4.2-3b |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 9.012 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=1.0, top_p=0.95 |
| Libreria | transformers |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

La arquitectura es GraniteForCausalLM, un transformer causal de 3,66B parametros. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO; esos datos dependen del modelo base dryson/zet-1-granite-v4 y de ibm-granite/granite-4.2-3b, y no se detallan en la informacion disponible. Si se indica que el modelo es un "merged-model", es decir, resultado de la fusion de pesos, y que la plantilla de chat hereda el formato ChatML de estilo Qwen con soporte de razonamiento.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es "bartowski_v6 - GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es un mix estratificado multi-dominio que cubre chat multi-turno, function/tool calling, matematica con cadena de pensamiento y fragmentos de codigo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el contexto maximo indicado es de 131.072 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Tool calling / function calling mediante bloque `<tools>` y respuestas `<tool_call>` en JSON.
- Modo de razonamiento configurable: la plantilla admite `enable_thinking`, `low_effort`, `reasoning_effort` y `truncate_history_thinking`, con etiquetas think integradas.
- Revision de codigo y correccion de errores (etiquetas code-review y bugfix).
- Razonamiento matematico con cadena de pensamiento (calibrado con gsm8k).
- Generacion de codigo Python (calibrado con python_code_instructions).
- Compatibilidad directa con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI), con etiqueta `endpoints_compatible`.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados en la informacion).
- Vision y audio: no disponibles.

## Casos de uso

- Revision de codigo automatizada en pull requests: el modelo, etiquetado como code-review, puede analizar diffs y sugerir correcciones dentro de un pipeline de CI/CD, con ventana de 131K tokens para incluir varios ficheros y contexto de repositorio.
- Correccion de errores (bugfix) asistida en IDE: con cuantizacion Q4_K_M cabe en GPU de consumo y responde en local, permitiendo autocompletar parches y explicar la causa raiz sin enviar codigo a terceros.
- Agentes locales con tool calling: la plantilla incluye soporte explicito de `<tools>` y `<tool_call>`, por lo que puede orquestar llamadas a funciones (busqueda, ejecucion de scripts, APIs internas) en flujos multi-paso.
- Atencion al cliente automatizada: su formato ChatML conversacional y contexto de 128K permiten sostener conversaciones multi-turno con historial extenso y gestionar tareas estructuradas mediante herramientas.
- Asistente de matematicas paso a paso: el corpus de calibracion incluye gsm8k y el modo thinking permite mostrar cadenas de razonamiento antes de dar la respuesta final.
- Generacion de codigo Python en entornos sin conexion: al ser GGUF y ejecutarse con Ollama o llama.cpp, sirve para notebooks o estaciones de trabajo aisladas que no pueden usar modelos en la nube.
- Tutorizacion tecnica o generacion de documentacion: con el modo de razonamiento desactivable (`enable_thinking=false`) se obtienen respuestas directas, utiles en resumen y redaccion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (bartowski_v6 hybrid) y no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~3,66B parametros): aproximadamente 7,5-8 GB en Q8_0, ~6-7 GB en Q6_K, ~5-5,5 GB en Q5_K_M y ~4-4,5 GB en Q4_K_M (cifras orientativas segun el numero de parametros, no publicadas por el autor).
- GPU recomendadas: para Q8_0 o Q6_K, GPUs con 8-10 GB de VRAM como RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100 o H100; para Q4_K_M, GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Caben en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando Q4_K_M, y en 8 GB usando Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints; tambien transformers con los pesos del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre el repositorio: el tamano total de 12,3 GB corresponde a la suma de las cuatro cuantizaciones; el fichero individual a descargar es menor en funcion de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zet-1-granite-v4-GGUF (este) | ~3,66B | 131.072 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Fusion derivada de granite-4.2-3b; tool calling y modo thinking |
| ibm-granite/granite-4.2-3b | ~3B | no disponible | Apache 2.0 | safetensors (y GGUF de terceros) | Linea ascendente oficial; cuantizaciones de terceros con menos variedad documentada aqui |
| Modelos ~3-4B GGUF genericos (p. ej. Qwen o Llama de 3-4B) | ~3-4B | variable, hasta 32K-128K segun familia | variable (Apache 2.0 o licencias propias) | GGUF | Menos documentados en tool calling y thinking-ready en esta ficha por falta de datos de la consulta |

No se dispone de datos de rendimiento comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion, pero al ser un modelo derivado de Granite y de un merge, hereda los sesgos del corpus de entrenamiento subyacente y del conjunto de calibracion (OpenHermes, gsm8k, codigo Python), con posible sesgo hacia ingles y codigo.
- Riesgo de alucinacion: presente como en todo modelo generativo de 3,66B; el modo thinking y las instrucciones de herramientas no eliminan la posibilidad de invocar funciones inexistentes o argumentos erroneos.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue solido fuera de ingles.
- Contexto: 131.072 tokens segun la model card, pero el rendimiento efectivo a longitudes extremas no esta medido en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar los terminos del modelo base y de la linea ascendente.
- Cuantizacion: las K-Quant estaticas introducen perdida de precision creciente de Q8_0 a Q4_K_M; para revision de codigo o tool calling sensible conviene Q6_K o Q8_0.
- Advertencia de plantilla: el modelo usa ChatML con etiquetas think; si el cliente no procesa correctamente los tokens de parada (`<|im_end|>`, `<|im_start|>`) o las etiquetas think, pueden aparecer salidas truncadas o razonamiento filtrado.
- Repositorio mantenido por un tercero (ggufvault), no por el autor del modelo base; la trazabilidad de la conversion depende de la documentacion del repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Linea ascendente: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
