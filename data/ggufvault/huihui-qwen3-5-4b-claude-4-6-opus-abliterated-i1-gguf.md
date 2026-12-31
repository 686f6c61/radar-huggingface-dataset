# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, un modelo denso de 4.326.350.848 parametros (etiquetado comercialmente como 4,66B) derivado de la familia Qwen3.5 y destilado en razonamiento a partir de la linea Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled. El repositorio lo mantiene el usuario ggufvault y su aportacion consiste en ofrecer pesos listos para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un modelo de razonamiento tipo cadena de pensamiento de tamano 4B en hardware de consumo, mediante cuantizacion no lineal de la familia IQ con proteccion de tensores de embedding y salida en Q8_0. La variante "abliterated" implica que se ha aplicado una intervencion de tipo abliteration sobre el modelo original para reducir los mecanismos de rechazo, de modo que el modelo tiende a responder a peticiones que otros modelos filtran.

Es relevante ahora porque combina tres factores poco frecuentes en un solo paquete: 4.326 millones de parametros, plantilla de chat ChatML compatible con modo de razonamiento y soporte de tool calling, y un unico archivo GGUF IQ4_XS de aproximadamente 2,8 GB en un repositorio de 2,8 GB totales. El pipeline declarado es text-generation, aunque las etiquetas incluyen image-text-to-text por herencia de la arquitectura Qwen3_5ForConditionalGeneration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso) |
| Parametros totales | 4.326.350.848 (4,33B; la model card indica 4,66B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer denso de 4.326.350.848 parametros segun los metadatos del Hub. El modelo base es huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, que a su vez proviene de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, un proceso de destilacion de razonamiento de un profesor tipo Claude. Sobre ese modelo base se aplica el procedimiento de abliteration que da nombre al autor huihui-ai. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

En esta ficha, el trabajo especifico de ggufvault es la cuantizacion: utiliza cuantizaciones no lineales compactas de tipo IQ con proteccion de los tensores de embedding y de salida a Q8_0, con el perfil de proteccion de tensores "kaggle_27b_q8". La calibracion se realizo con el corpus GGUFVault v6 Hybrid (chat, herramientas, codigo y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El archivo GGUF incluye plantilla Jinja2 de ChatML con soporte de modo de razonamiento y de tool calling, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito mediante cadena de pensamiento; la model card y las etiquetas mencionan etiquetas think y el modo "Thinking-Ready".
- Tool calling y function calling con el formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y definiciones JSON en `<tools>`.
- Razonamiento en varios pasos con soporte de multi-step tool use, segun la plantilla Jinja2 incluida.
- Resolucion de problemas matematicos de tipo GSM8K, presente en el corpus de calibracion.
- Generacion de codigo, con datos de instrucciones de Python en la calibracion.
- Etiquetado como image-text-to-text por la arquitectura heredada, aunque el pipeline declarado es text-generation y no se documenta en la model card ningun componente de vision funcional.
- Comportamiento "uncensored" por abliteration: menor tasa de rechazo ante peticiones.

## Casos de uso

- Asistente conversacional local en escritorio: con 4,33B parametros y un GGUF IQ4_XS de unos 2,8 GB, el modelo puede ejecutarse en un portatil con GPU integrada o una RTX 3060 para chat multi-turno sin conexion.
- Agente con herramientas en entornos controlados: la plantilla soporta `<tools>` y `<tool_call>`, permitiendo integrar el modelo como planificador que invoca APIs locales o scripts en un bucle de varios pasos.
- Razonamiento matematico paso a paso: el entrenamiento de destilacion y el corpus GSM8K lo orientan a problemas de aritmetica escolar y de varios pasos con solucion por cadena de pensamiento.
- Generacion de codigo asistida sin dependencias de red: los 4,33B parametros y el soporte de instrucciones de Python de la calibracion permiten autocompletado y generacion de scripts en IDE offline.
- Prototipado de investigacion sobre abliteration y destilacion: sirve para estudiar como cambia la tasa de rechazo tras la abliteration frente al modelo base sin modificar, manteniendo iguales condiciones de cuantizacion.
- Despliegue como endpoint compatible con OpenAI: las etiquetas incluyen "endpoints_compatible", de modo que el GGUF se puede servir con llama.cpp server u Ollama y consumir desde aplicaciones ya escritas para la API de OpenAI.
- Experimentacion docente y didactica sobre cuantizacion iMatrix: el repositorio permite comparar IQ4_XS frente a Q4_K_M del repositorio hermano para estudiar el efecto de la calibracion en la perplexidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden al modelo de destilacion upstream Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, previos a la cuantizacion y a la abliteration:

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks propios del checkpoint abliterated ni de la version GGUF IQ4_XS. No hay datos de MMLU, HumanEval ni GSM8K para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 2,5 a 3 GB para los pesos, mas la memoria de contexto; se recomienda un presupuesto total de 4 a 6 GB segun longitud de contexto y tamano de lote.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas, como RTX 2060 6GB, RTX 3060 12GB, RTX 4060 8GB, RTX 4070 y superiores. En 4 GB puede entrar con contexto corto.
- GPU recomendadas para produccion: A10G, L4, A100 40GB, H100; en inferencia dedicada el modelo es pequeno y suficiente una sola tarjeta de gama media.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI. El repositorio es GGUF y no se proporcionan pesos safetensors.
- Alternativas de cuantizacion: el repositorio hermano ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M para quienes prefieran cuantizaciones K-Quants clasicas.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF (este) | 4,33B (etiquetado 4,66B) | no disponible | GPQA Diamond 38,88 sobre el checkpoint upstream | apache-2.0 | GGUF en Hugging Face, 1.706 descargas |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4B | no disponible | GPQA Diamond 38,88, ARC-Challenge 66,38 | no disponible | pesos originales en Hugging Face |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated | 4B | no disponible | no disponible | apache-2.0 (segun este repositorio) | pesos sin cuantizar en Hugging Face |
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF | 4,66B | no disponible | no disponible | apache-2.0 | Q8_0, Q6_K, Q5_K_M y Q4_K_M en Hugging Face |

No se dispone de datos de contexto ni de benchmarks de modelos comparables de otros fabricantes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido no deseado; no se recomienda en productos expuestos a usuarios sin filtros de salida.
- La cuantizacion IQ4_XS introduce perdida de precision frente a los pesos originales; la degradacion en tareas de razonamiento de varios pasos no esta medida.
- El modelo puede alucinar datos, especialmente en tareas de facto y en contextos largos; no se ha publicado una longitud de contexto verificada.
- No se documentan los idiomas soportados; la plantilla y el entrenamiento apuntan a un uso predominantemente en ingles, con castellano no verificado.
- La licencia apache-2.0 se hereda segun el repositorio, pero la ablation y la destilacion pueden introducir condiciones adicionales no declaradas en la model card; conviene revisar la licencia del modelo base antes de uso comercial.
- Las etiquetas mencionan image-text-to-text pero el pipeline declarado es text-generation; no se confirma que la modalidad de imagen este operativa en este GGUF.
- Los parametros declarados en la model card (4,66B) no coinciden con los metadatos del Hub (4.326.350.848); el desajuste puede deberse a inclusion de componentes adicionales.
- No existen mediciones publicadas de latencia, throughput, sesgos ni tasas de alucinacion para este archivo concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Linea upstream de destilacion: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Repositorio hermano con K-Quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca citados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
