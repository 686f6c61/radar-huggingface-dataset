# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-i1-GGUF` es una cuantizacion en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, realizada por el usuario ggufvault mediante llama.cpp con el metodo iMatrix (perfiles tensoriales protegidos). El modelo base pertenece a la familia Gemma 4 de Google y esta disenado para tareas imagen-texto y any-to-any, con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 4.650 millones de parametros segun los metadatos del Hub (la model card declara 5,12B).

Su relevancia practica radica en que permite ejecutar un modelo multimodal de la familia Gemma 4 en hardware de consumo mediante cuantizaciones agresivas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con un proyector multimodal (`mmproj`) que habilita la entrada de imagenes. El repositorio ocupa 11,8 GB e incluye la plantilla de chat Jinja2 oficial de Gemma 4, lista para usar con `--jinja` en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La licencia declarada es Apache 2.0 y el pipeline es `image-text-to-text`. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; 5,12B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, una variante instruct de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`, que combina un modelo de lenguaje con un codificador visual para tareas imagen-texto y any-to-any. La cuantizacion se ha generado con llama.cpp aplicando el metodo iMatrix con proteccion tensorial (`sota_protect`) y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, tool calling, codigo y chain-of-thought).

El corpus de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de paso `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO. La plantilla de chat embebida (`tokenizer.chat_template`) corresponde al formato Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial de Gemma 4.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, etiqueta `any-to-any`) mediante el proyector `mmproj`.
- Soporte de tool calling y function calling, segun la plantilla Jinja2 embebida que incluye formateo de parametros, tipos, enums y arrays.
- Capacidad de razonamiento con contenido de tipo thinking, gestionado por la plantilla de chat (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos, reflejados en el corpus de calibracion (OpenHermes, GSM8K, instrucciones de codigo Python).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede recibir imagenes junto con texto y responder en local usando llama.cpp u Ollama con el archivo `mmproj`, adecuado para usuarios que necesitan privacidad sin depender de la nube.
- Atencion al cliente automatizada: la plantilla de chat multi-turno y el soporte de tool calling permiten gestionar conversaciones con llamadas a funciones para consultar pedidos o bases de conocimiento.
- Extraccion de informacion de documentos e imagenes: al ser un modelo imagen-texto, puede procesar capturas, formularios o graficos y devolver texto estructurado en pipelines de automatizacion.
- Generacion de codigo asistida en IDE: la calibracion incluye instrucciones de codigo Python y el modelo soporta tool calling, lo que permite integrarlo en asistentes de codigo locales.
- Razonamiento matematico paso a paso: el corpus de calibracion incluye GSM8K y la plantilla gestiona contenido de razonamiento, util para tutoria o resolucion de problemas con traza.
- Prototipado de agentes multi-paso: la combinacion de tool calling, plantilla Jinja2 con bucles de herramientas corregidos y ejecucion local facilita probar agentes sin coste de API.
- Educacion y accesibilidad: descripcion de imagenes y respuesta a preguntas sobre contenido visual en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 4,65B parametros y cuantizaciones IQ4_NL/IQ4_XS el peso ronda los 2,5-3 GB, y con IQ3_M algo menos, mas el proyector `mmproj` y la cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano de las cuantizaciones (IQ4/IQ3) es plausible en GPU de consumo con 6-8 GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-i1-GGUF | ~4,65B (5,12B segun card) | no disponible | Si (mmproj) | apache-2.0 | GGUF en HF |
| google/gemma-4-E2B-it | no disponible | no disponible | Si | apache-2.0 (segun este repo) | Pesos originales en HF |
| ggufvault/gemma-4-E2B-it-GGUF (K-quants) | ~4,65B | no disponible | Si | apache-2.0 | GGUF en HF |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser una cuantizacion agresiva (IQ3_M, IQ4_XS, IQ4_NL), puede degradar la calidad frente a los pesos originales, especialmente en razonamiento y tareas multimodales finas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue concreto.
- La licencia Apache 2.0 se declara en este repositorio; conviene verificar los terminos de la licencia del modelo base `google/gemma-4-E2B-it` antes de uso comercial.
- La discrepancia entre el numero de parametros del Hub (4,65B) y la model card (5,12B) debe tenerse en cuenta al planificar memoria.
- La cuantizacion iMatrix depende de un corpus de calibracion concreto; el comportamiento fuera de dominios similares (chat, tool, codigo, matematicas) no esta garantizado.
- Requiere usar la plantilla de chat correcta y `--jinja` para tool calling; omitirlo puede romper el formateo de herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E2B
- K-quants estaticos: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
