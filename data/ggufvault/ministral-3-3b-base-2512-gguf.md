# ggufvault/Ministral-3-3B-Base-2512-GGUF

## Resumen

Ministral-3-3B-Base-2512-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Base-2512, publicado por mistralai, generado por el usuario ggufvault mediante llama.cpp. Se trata de un modelo de la familia Mistral 3 con arquitectura `Mistral3ForConditionalGeneration` (texto e imagen) y 3.429.006.336 pesos totales segun los metadatos del Hub, si bien la model card del cuantizador indica 3,85B. El repositorio ofrece cuatro cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con un proyector multimodal `mmproj` en Q8_0.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de vision-lenguaje de ~3,4B de parametros en equipos de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con un peso minimo de 2,27 GB en Q4_K_M. El modelo base esta liberado bajo licencia Apache 2.0 y cubre ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino). El repositorio tiene 11,9 GB en total y registra 836 descargas en el momento de la consulta. Se trata de un modelo base, no ajustado con instrucciones, por lo que las capacidades de chat y de seguimiento de instrucciones dependen del ajuste posterior que se aplique.

La cuantizacion se ha calibrado con un corpus declarado como `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, codigo y cadena de pensamiento), lo que segun el autor busca preservar el rendimiento en conversacion multiturno, llamadas a funciones, matematicas y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 3.429.006.336 (metadatos Hub); 3,85B segun la model card del cuantizador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero la model card no declara la ventana oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); mmproj en Q8_0 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para el codificador de vision |

Tamano por cuantizacion:

| Cuantizacion | Fichero | Tamano | RAM/VRAM minima indicada |
|---|---|---|---|
| mmproj-Ministral | mmproj-Ministral-3-3B-Base-2512-Q8_0.gguf | 0,46 GB | ~1,1 GB |
| Q8_0 | Ministral-3-3B-Base-2512-Q8_0.gguf | 3,65 GB | ~4,5 GB |
| Q6_K | Ministral-3-3B-Base-2512-Q6_K.gguf | 2,94 GB | ~3,5 GB |
| Q5_K_M | Ministral-3-3B-Base-2512-Q5_K_M.gguf | 2,60 GB | ~3,2 GB |
| Q4_K_M | Ministral-3-3B-Base-2512-Q4_K_M.gguf | 2,27 GB | ~2,9 GB |

## Arquitectura y entrenamiento

El modelo utiliza la clase `Mistral3ForConditionalGeneration`, que combina un columna vertebral de lenguaje transformer de Mistral con un codificador de vision separado (el componente `mmproj` en el ecosistema GGUF). La etiqueta de pipeline `image-text-to-text` y los tags `multimodal` y `vision` confirman que acepta imagenes como entrada y genera texto. Los pesos se exportan con llama.cpp en cuantizacion K-Quant estatica, manteniendo el proyector multimodal en Q8_0.

No se dispone de informacion sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; el modelo es una version base. El cuantizador si documenta el corpus de calibracion: `Bartowski calibration_datav5.txt` combinado con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multiturno, llamadas a herramientas, matematicas con cadena de pensamiento y fragmentos de codigo. El repositorio emplea el formato de prompt de Mistral con etiquetas `<s>`, `[SYSTEM_PROMPT]`, `[INST]` y `[/INST]`, y tokens de parada `[/INST]` y `</s>`.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (en, fr, es, de, it, pt, nl, zh).
- Comprension de imagenes y generacion de texto a partir de ellas (pipeline `image-text-to-text`), mediante el fichero `mmproj` en Q8_0.
- Razonamiento y matematicas basicas: el corpus de calibracion incluye GSM8K y cadena de pensamiento, orientado a preservar este tipo de respuestas.
- Generacion de codigo: el corpus de calibracion incorpora `python_code_instructions_18k_alpaca`.
- Compatibilidad con llamadas a funciones y herramientas en el formato de prompt de Mistral, segun el diseno del corpus de calibracion (no se garantiza sin ajuste posterior, al ser un modelo base).
- No es un modelo ajustado con instrucciones: no incluye un modo "thinking" explicito, ni capacidades de audio, ni agentes preconfigurados.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: usando Q4_K_M (2,27 GB) mas el mmproj (0,46 GB) se puede procesar una imagen y generar una descripcion textual en un portatil con GPU de 4-8 GB de VRAM, sin depender de servicios en la nube.
- Asistente de accesibilidad: conversion de imagenes capturadas por camara en descripciones en espanol o frances, aprovechando el soporte multilingue declarado.
- Preprocesado de documentos escaneados: extraccion de texto estructurado a partir de capturas o escaneos combinando vision y generacion de texto, con salida en multiples idiomas.
- Filtrado y clasificacion de imagenes en pipelines de datos: clasificacion masiva de imagenes en categorias mediante ingenieria de prompts, con la ventaja de que el modelo cabe en GPU de consumo y puede ejecutarse en lotes.
- Prototipado de asistentes conversacionales multilingues: el contexto documentado en los ejemplos (8192 tokens) permite conversaciones medianas, si bien el modelo base requiere ajuste o un prompt bien disenado para seguir instrucciones.
- Generacion y explicacion de codigo Python en entornos locales: con un ajuste posterior o con prompts de continuacion, el modelo puede usarse para autocompletar y explicar fragmentos, aprovechando la calibracion con codigo Python.
- Pruebas comparativas de cuantizacion: el repositorio incluye cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M), lo que permite medir la degradacion de calidad frente a memoria y velocidad en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; solo describe el corpus de calibracion y las recomendaciones de uso.

## Requisitos de hardware

- VRAM estimada segun la model card: ~2,9 GB para Q4_K_M, ~3,2 GB para Q5_K_M, ~3,5 GB para Q6_K, ~4,5 GB para Q8_0; adicionalmente ~1,1 GB para el fichero `mmproj` Q8_0 si se usa vision.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para Q4_K_M o Q5_K_M con vision; Q8_0 requiere ~6 GB libres. No se indican benchmarks para A100, H100 ni RTX 4090, pero al tratarse de un modelo de ~3,4B cabe holgadamente en todas ellas.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas (RTX 2060, RTX 3060, RTX 4060, RTX 4070, etc.); Q4_K_M puede ejecutarse incluso en modo CPU con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Ministral-3-3B-Base-2512-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI; la model card menciona compatibilidad con el ecosistema `mistral-common` y `vllm` en los tags, aunque no detalla la receta.
- Ejemplo de lanzamiento en llama.cpp: `llama serve -hf ggufvault/Ministral-3-3B-Base-2512-GGUF:Q4_K_M --mmproj-auto -ngl 99 -fa auto`.
- Latencia y throughput: no disponibles (no se aportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Base-2512-GGUF (este) | 3,43B (3,85B segun el cuantizador) | no disponible (ejemplo con `-c 8192`) | Si (mmproj) | Apache 2.0 | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| mistralai/Ministral-3-3B-Base-2512 (original) | 3,43B segun metadatos Hub | no disponible | Si | Apache 2.0 | Hugging Face, pesos en safetensors |
| ggufvault/Ministral-3-3B-Base-2512-i1-GGUF | mismo modelo base | no disponible | Si | Apache 2.0 | Hugging Face, cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos comparativos frente a otras familias (por ejemplo, Phi o Gemma) en la informacion suministrada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado con instrucciones: puede no seguir instrucciones complejas sin un ajuste o un prompt adecuado.
- Riesgo de alucinacion: al no haber benchmark ni evaluaciones publicadas, no hay evidencia cuantitativa de fiabilidad.
- No se ha documentado el dataset de entrenamiento ni la presencia de sesgos, por lo que no puede evaluarse su comportamiento seguro en dominios sensibles.
- La longitud de contexto oficial del modelo base no aparece en la model card; el unico valor mostrado es el parametro `-c 8192` de un ejemplo de llama-server.
- La discrepancia entre los 3,43B de los metadatos y los 3,85B de la model card debe tenerse en cuenta al dimensionar hardware.
- Las cuantizaciones Q4_K_M y menores pueden degradar tareas sensibles (matematicas o codigo) respecto a Q8_0; no se aportan mediciones.
- Aunque la licencia es Apache 2.0, la model card del cuantizador no detalla restricciones adicionales; verificar la licencia del modelo base si se va a redistribuir.
- Las mencionadas etiquetas `mistral-common` y `vllm` en los tags no implican una receta de despliegue oficial documentada en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
