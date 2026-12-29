# ggufvault/granite-4.2-8b-GGUF

## Resumen

`ggufvault/granite-4.2-8b-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.2-8b`, una variante de 8.791.592.960 parametros desarrollada por IBM. La cuantizacion la realiza ggufvault mediante `llama.cpp` con el metodo estatico K-Quant, ofreciendo variantes `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` listas para inferencia local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base esta orientado a generacion de texto conversacional con soporte de razonamiento (etiquetas think), tool calling y una ventana de contexto de hasta 131.072 tokens. Esta disponible en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo. Su relevancia practica reside en que permite ejecutar un modelo de casi 8.800 millones de parametros en hardware de consumo mediante cuantizacion, manteniendo capacidades de agente y function calling con licencia Apache 2.0.

La ficha describe tanto el contenido del repositorio cuantizado (calibracion, formatos, plantilla de chat) como las caracteristicas declaradas del modelo base, ya que la model card del repositorio GGUF no incluye la arquitectura de entrenamiento ni resultados de benchmarks del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) en repo separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base sin cuantizar) |

Datos adicionales de la model card: plantilla de chat ChatML (thinking-ready) heredada de `ibm-granite/granite-4.2-8b` con 9.012 caracteres y compatible con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; valores de muestreo por defecto `temperature=1.0` y `top_p=0.95`; tamano del repositorio 29,1 GB; 2.480 descargas en el Hub.

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `GraniteForCausalLM`, un transformer decoder-only denso de 8,79B parametros con ventana de contexto de 131.072 tokens. La model card del repositorio GGUF no documenta la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La cuantizacion se genera con `llama.cpp` mediante K-Quant estatico. El corpus de calibracion empleado es `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es un mix estratificado multidominio que cubre chat multi-turno, llamadas a funciones y herramientas, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La plantilla Jinja2 de chat implementa control de esfuerzo de razonamiento mediante las variables `enable_thinking`, `low_effort` y `reasoning_effort`, y truncado opcional del razonamiento en el historial (`truncate_history_thinking`); debe tenerse en cuenta que el modelo puede emitir etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con historial estructurado en formato ChatML.
- Razonamiento extensible mediante etiquetas think y control de esfuerzo (`low_effort` / `reasoning_effort`).
- Tool calling y function calling con plantilla dedicada (`<tools>` / `<tool_call>` en JSON).
- Soporte de flujos de agente y razonamiento multi-paso, con coordinacion de llamadas a herramientas.
- Cobertura multilingue en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Instrucciones de sistema extensas y prompts largos gracias a la ventana de 131.072 tokens.
- Inferencia local en GGUF con runtimes de la familia llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades de vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y mantiene contexto largo (hasta 128K tokens) para consultas tecnicas, historiales extensos o documentacion adjunta, con salida en castellano y otros siete idiomas.
- Asistentes de codigo local: al soportar tool calling y estar calibrado con ejemplos de codigo Python y CoT matematica (`gsm8k`, `python_code_instructions_18k_alpaca`), puede integrarse en editores con ejecucion local de herramientas y revisiones de fragmentos.
- Agentes de automatizacion interna: la plantilla ChatML con bloque `<tools>` y `reasoning_effort` permite orquestar acciones (consultas a APIs, busqueda en bases internas, generacion de borradores) con trazas de razonamiento controladas.
- Despliegue en portatil o estacion de trabajo sin GPU de datacenter: la variante `Q4_K_M` reduce el peso a un rango que cabe en memoria de consumo, lo que permite uso offline para prototipos de asistentes en organizaciones con requisitos de confidencialidad.
- Evaluacion rapida de un modelo de razonamiento: el parametro `low_effort` permite elegir entre respuestas directas y cadenas de pensamiento mas largas, util para comparar latencia y calidad en pruebas A/B.
- Generacion de documentacion tecnica multilingue en ingles, aleman, espanol, frances, japones, portugues, arabe y checo: el modelo puede traducir y redactar con ventana amplia para documentos extensos.
- Integracion en Ollama, LM Studio o Open WebUI para prototipos de UI conversacional: la compatibilidad documentada con `--jinja` y la plantilla incluida reducen el trabajo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF solo documenta el corpus de calibracion, no puntuaciones en MMLU, HumanEval, GSM8K u otros tests. No se ofrecen numeros porque el autor no los proporciona.

## Requisitos de hardware

- VRAM estimada para inferencia (los pesos se reparten aproximadamente segun la cuantizacion, con margen adicional para KV cache):
  - `Q8_0`: ~9-10 GB solo para pesos; con contexto 128K la KV cache puede superar con holgura el presupuesto de una GPU domestica.
  - `Q6_K`: ~7,5-8,5 GB de pesos.
  - `Q5_K_M`: ~6,5-7 GB de pesos.
  - `Q4_K_M`: ~5-5,5 GB de pesos; con 8-16 GB de VRAM es la opcion practica para GPU de consumo.
- GPU recomendadas: para cuantizaciones bajas (`Q4_K_M`, `Q5_K_M`) funcionan RTX 4070 Ti / 4080 (12-16 GB) y RTX 4090 (24 GB); para `Q8_0` con contextos medianos conviene RTX 4090 o superior (A100 40/80 GB, H100 80 GB). En CPU con 16-32 GB de RAM y cuantizacion `Q4_K_M` el modelo puede ejecutarse, aunque con throughput bajo.
- Cabe en GPU de consumo: si, en `Q4_K_M` y `Q5_K_M` sobre tarjetas con 16 GB o mas; con 8 GB de VRAM habra que limitar la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; variantes iMatrix en el repositorio `ggufvault/granite-4.2-8b-i1-GGUF`. No se declara soporte nativo en vLLM o TGI para estos GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

Dado que la model card no incluye benchmarks, la comparativa se limita a parametros, contexto, licencia y disponibilidad, sin valores de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Datos de benchmark |
|---|---|---|---|---|---|
| granite-4.2-8b (IBM, base) | 8,79B | 131.072 | Apache 2.0 | safetensors (modelo base) + GGUF (este repo) | no disponibles en la informacion |
| granite-4.1-8b-base (linea previa) | no disponible | no disponible | no disponible | safetensors | no disponibles en la informacion |
| Alternativas densas de 7-9B en GGUF (p. ej. familias tipo Qwen/Llama) | rango similar (~7-9B) | variable (habitualmente 32K-128K) | variable segun modelo | GGUF | no disponibles en la informacion |

No se dispone en la busqueda web proporcionada de resultados que permitan comparar el rendimiento concreto frente a otros modelos. Cualquier afirmacion de superioridad resultaria especulativa.

## Limitaciones y advertencias

- La model card de este repositorio no publica evaluaciones de sesgo, toxicidad ni calidad de razonamiento; no hay garantia de comportamiento en dominios sensibles.
- Riesgo de alucinacion: como en cualquier modelo de lenguaje de 8,79B, las respuestas pueden ser plausibles pero incorrectas, especialmente con contextos muy largos.
- El razonamiento con etiquetas think puede incrementar el consumo de tokens y latencia si no se controla con `low_effort` o `reasoning_effort`.
- Aunque se cubren ocho idiomas, la calidad puede degradarse fuera del ingles; no hay evaluaciones multilingues en la informacion disponible.
- La cuantizacion introduce perdida de precision respecto al modelo base; conviene validar la variante elegida (`Q4_K_M` frente a `Q8_0`) en tareas criticas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; aun asi, verifica el aviso de licencia del modelo base `ibm-granite/granite-4.2-8b` antes de redistribuir.
- La KV cache con contexto de 128K puede agotar la VRAM rapidamente; para GPU de consumo es practico limitar la longitud a decenas de miles de tokens.
- El repositorio indica un total de 2.480 descargas y 0 likes a la fecha de la ficha, lo que supone una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linea previa: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
