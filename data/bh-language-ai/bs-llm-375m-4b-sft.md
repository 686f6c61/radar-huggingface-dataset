# BH-Language-AI/bs-llm-375m-4b-sft

## Resumen

bs-llm-375m-4b-sft es un modelo de lenguaje de tipo decoder-only entrenado desde cero por BH-Language-AI, especializado en la generación de llamadas a herramientas (tool calling) en bosnio. Con 442 millones de parámetros reales (etiquetado comercialmente como 375M), el modelo se ha afinado mediante SFT para transformar una petición del usuario en una llamada estructurada con el formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`. Es relevante porque cubre un hueco poco atendido: la automatización de acciones en bosnio con un modelo pequeño, desplegable en hardware modesto y con licencia Apache 2.0.

El modelo forma parte de una familia de tres repositorios (base, tool-call nativo y variante estándar `LlamaForCausalLM`) y se entrenó sobre un conjunto de datos SFT compuesto íntegramente por ejemplos de tool calling, lo que lo convierte en un especialista estrecho y no en un modelo conversacional general. Su ventana de contexto es de solo 1024 tokens, suficiente para instrucciones y esquemas de herramientas cortos.

La relevancia actual del modelo es doble: por un lado, demuestra que es posible construir un especialista funcional en un idioma de bajos recursos con un presupuesto de parámetros reducido; por otro, advierte de un problema práctico relevante (un tokenizer incorrecto publicado hasta el 5 de diciembre de 2026) que obliga a verificar la integridad de los artefactos antes de desplegar modelos pequeños en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia bs_llm, código personalizado) |
| Parametros totales | 442.549.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | bosnio (bs), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, no un ajuste de un modelo existente. La model card indica que la familia incluye un modelo base (`bs-base-375m-t2b`) entrenado con 2.000 millones de tokens y este modelo de tool calling (`bs-toolcall-375m-t4b`), lo que sugiere un entrenamiento base de aproximadamente 2B tokens seguido de una fase de SFT. El repositorio emplea código personalizado (`custom_code`, arquitectura `bs_llm`), por lo que requiere `trust_remote_code` o el uso de la variante estándar `LlamaForCausalLM` publicada en paralelo.

Los datos de SFT consisten exclusivamente en ejemplos de tool calling sobre seis herramientas: `vremenska_prognoza` (previsión meteorológica), `posalji_email` (enviar correo), `prevedi_tekst` (traducir texto), `otvori_aplikaciju` (abrir aplicación), `procitaj_fajl` (leer fichero) y `kalkulator` (calculadora). No se documentan fases de RLHF o DPO, ni la composición detallada del corpus base. La innovación técnica principal es el formato nativo de llamada a herramientas con etiquetas de bloque `tool_call` y la recomendación explícita de usar `</tool_call>` como secuencia de parada para evitar generación posterior al cierre de la llamada.

## Capacidades

- Generación de llamadas a herramientas en formato estructurado `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` para seis herramientas concretas.
- Comprensión de instrucciones en bosnio para desencadenar la acción correspondiente.
- Soporte de function calling limitado al conjunto de herramientas visto en entrenamiento.
- Capacidad multilingüe básica bosnio-inglés (declarada en la model card, sin evaluación pública específica).
- Generación de texto coherente en bosnio con el tokenizer corregido (bpb 0,735 según el autor).
- No soporta razonamiento multi-paso, agentes autónomos, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Asistentes de voz o chat en bosnio para acciones rápidas: el modelo traduce una frase como "pošalji mejl Ani" en una llamada estructurada a `posalji_email`, adecuado por su latencia baja y tamaño reducido.
- Automatización de tareas de escritorio: con `otvori_aplikaciju` y `procitaj_fajl`, puede integrarse en un agente local que interprete comandos del usuario y ejecute acciones sobre el sistema operativo.
- Previsión meteorológica conversacional: un bot que responde a "kakvo je vrijeme u Sarajevu" generando la llamada a `vremenska_prognoza` con los argumentos de ciudad y fecha.
- Traducción asistida por comando: uso de `prevedi_tekst` para pipelines de traducción bajo demanda en aplicaciones bosnias, con validación posterior del argumento generado.
- Calculadora conversacional: integración en interfaces de chat educativo o financiero donde el usuario pide operaciones aritméticas y el modelo emite la llamada a `kalkulator`.
- Enrutador de intenciones en sistemas de atención al cliente: clasificación de la petición del usuario hacia una de las seis acciones disponibles antes de derivar a un backend especializado.
- Prototipado e investigación en PLN de bajos recursos: base para experimentos de tool calling en lenguas eslavas del sur con hardware de consumo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0 (subconjunto interno, 77 items, 6 herramientas) | name_acc | 77,9 % |
| BosnianBench 2.0 (subconjunto interno, 77 items, 6 herramientas) | exact match | 31,2 % |
| Test completo con 24 herramientas | name_acc | 23 % |
| Test completo con 24 herramientas | exact match | 8 % |
| Tareas generales (charla, clasificación, comprensión lectora) | rendimiento | 0 % (no entrenado para ello) |

Los resultados provienen de un run interno del autor; las predicciones por ítem de ese subconjunto no se han publicado. El modelo sí tiene un score publicado en el dataset público `bosnianbench` (2.704 ítems, versión v3), pero la cifra no se detalla en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,9 GB de pesos, más overhead de activaciones y KV cache; en la práctica cabe en GPUs con 2-4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB (no se publican pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPUs de consumo y en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (con `trust_remote_code` o la variante `LlamaForCausalLM`), vLLM y TGI para servir; llama.cpp y Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (442M) se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-llm-375m-4b-sft | 442M | 1024 | Tool calling en bosnio | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Propósito general multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 362M | 8.192 | Propósito general, inglés | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.240M | 131.072 | Propósito general multilingüe | Llama 3.2 Community | Hugging Face |

La comparación directa es limitada: los modelos generalistas citados ofrecen contextos mucho mayores y cobertura multilingüe amplia, pero ninguno está especializado en tool calling en bosnio. El modelo de BH-Language-AI gana en especificidad y coste de despliegue, y pierde en contexto, cobertura de herramientas y capacidades generales. No se dispone de benchmarks cruzados entre estos modelos y el bs-llm en la información proporcionada.

## Limitaciones y advertencias

- Especialista estrecho: no sirve para conversación general, clasificación, comprensión lectora ni análisis de tema; en esos benchmarks mide 0 %.
- Solo reconoce seis herramientas; ante una petición con una herramienta desconocida devuelve la más parecida de las seis, con riesgo de acción incorrecta.
- Tiende a inventar argumentos ausentes en la petición (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validación previa del esquema.
- Puede seguir generando después del cierre de la llamada; es obligatorio usar `</tool_call>` como secuencia de parada.
- Contexto muy corto (1024 tokens), insuficiente para diálogos largos o esquemas de herramientas extensos.
- Tokenizer incorrecto publicado hasta el 5 de diciembre de 2026: las descargas anteriores a esa fecha producen salidas incoherentes y deben repetirse.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo; el riesgo de alucinación en argumentos es alto y debe mitigarse con validación en el backend.
- El rendimiento en el conjunto completo de 24 herramientas cae al 23 % de acierto de nombre y 8 % exacto, lo que limita su uso fuera del dominio entrenado.
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; solo la versión de Hugging Face es fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-4b-sft
- Variante estándar LlamaForCausalLM: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Modelo base de la familia: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Dataset de evaluación BosnianBench: https://huggingface.co/datasets/bosnianbench
- Repositorio de la organización: https://huggingface.co/BH-Language-AI
