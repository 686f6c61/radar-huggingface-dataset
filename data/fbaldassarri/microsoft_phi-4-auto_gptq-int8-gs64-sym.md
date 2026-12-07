# fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-sym

## Resumen

Esta ficha describe una cuantizacion INT8 de `microsoft/phi-4`, publicada por el usuario `fbaldassarri` bajo el identificador `fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-sym`. No se trata de un modelo nuevo, sino de un artefacto derivado: el modelo base Phi-4 de Microsoft (4.700 millones de parametros, arquitectura transformer causal de tipo `phi3`) comprimido a 8 bits mediante la tecnica Weight-Only Quantization (WoQ) con el algoritmo GPTQ y el framework Intel AutoRound v0.16.1. El objetivo es reducir el peso del modelo y habilitar inferencia eficiente en CPU Intel, iGPU Arc y NPU (AI Boost de Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

El modelo base Phi-4 es un modelo conversacional e instructivo entrenado principalmente con datos sinteticos y filtrados, orientado a razonamiento, matematicas y generacion de codigo, con un contexto nativo de 16.000 tokens. Esta version cuantizada mantiene la licencia MIT del original y conserva el tokenizador y la plantilla de chat, por lo que se usa como un modelo instructivo estandar. Es relevante para desarrolladores que despliegan en hardware Intel sin GPU dedicada, ya que permite ejecutar un modelo de 4.7B en entornos de borde con menor huella de memoria.

La cuantizacion se realizo en CPU con calibracion de 64 muestras, 200 iteraciones de ajuste SignSGD y una duracion registrada de 311 minutos. El repositorio ocupa 18,4 GB, un tamano coherente con pesos en bfloat16 empaquetados en formato GPTQ y con los tensores de escalas y ceros de la cuantizacion por grupos de 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type `phi3`), decoder-only |
| Parametros totales | 4.703.462.400 (4,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Phi-4 declara 16.000 tokens) |
| Tipos de cuantizacion | INT8, group size 64, simetrica, WoQ GPTQ (AutoGPTQ) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion GPTQ, libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo `phi3` con 4.700 millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; esa informacion corresponde a la ficha de `microsoft/phi-4` y no se reproduce aqui. Lo que si documenta el autor es el proceso de cuantizacion: se cargo el modelo en `torch.bfloat16`, se calibraron 64 muestras con longitud de secuencia 256 y batch 2, y se aplicaron 200 iteraciones de ajuste SignSGD sobre CPU con AutoRound 0.16.1, usando transformers 4.55.3 y torch 2.15.0+cpu.

La innovacion tecnica de este artefacto es el uso de Intel AutoRound, que en lugar de una simple cuantizacion round-to-nearest ajusta los pesos bloque a bloque minimizando el error de reconstruccion. La telemetria publicada indica 40 bloques procesados, con una mejora media del factor 2,87 frente a round-to-nearest y un peor bloque (indice 39) con mejora de 1,13. Los valores de perdida reportados son practicamente cero (del orden de 1e-06), lo que sugiere que la calibracion convergio sin senal de degradacion medible en esos bloques, aunque esta metrica no equivale a una evaluacion de calidad downstream.

## Capacidades

- Generacion de texto conversacional e instructiva mediante plantilla de chat integrada.
- Razonamiento de varios pasos y resolucion de problemas matematicos, herencia del modelo base Phi-4.
- Generacion y explicacion de codigo en lenguajes habituales.
- Respuesta a instrucciones y tareas de resumen, redaccion y extraccion de informacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion.
- Modo thinking explicito con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Multilingue: limitado a ingles segun la model card; no se documentan otros idiomas.

## Casos de uso

- Asistente conversacional en equipos de sobremesa y portatiles Intel: al estar cuantizado a INT8 y pensado para CPU, iGPU Arc y NPU, permite ejecutar un chat instructivo local sin GPU dedicada, con la plantilla de chat del tokenizador.
- Generacion de codigo en estaciones de trabajo sin GPU: el modelo puede completar funciones, explicar fragmentos y generar tests en un flujo de edicion local, aprovechando la herencia de Phi-4 en tareas de programacion.
- Procesamiento por lotes en servidores CPU: al reducir el peso respecto a bfloat16, permite ejecutar tareas de resumen y clasificacion de documentos en paralelo en nodos sin acelerador, usando transformers con `device_map="auto"`.
- Despliegue en el borde (edge computing) con OpenVINO: la model card menciona explicitamente soporte para NPU AI Boost en Core Ultra, lo que habilita asistentes embebidos en dispositivos con restricciones termicas y de bateria.
- Prototipado rapido de aplicaciones RAG: el modelo sirve como generador en pipelines de recuperacion aumentada para dominios en ingles, con la ventaja de que el artefacto es ligero y se carga con la API estandar de transformers.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar este checkpoint como referencia INT8 GPTQ gs64 simetrica frente a otras variantes (AWQ, GGUF Q4/Q8) para medir degradacion en tareas concretas.
- Educacion y demostraciones: al ser MIT y de tamano contenido, es adecuado para talleres y cursos donde se ensena a cuantizar y desplegar modelos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye metricas internas de reconstruccion por bloque durante la cuantizacion (perdida inicial y mejor perdida, factor de mejora), que no constituyen evaluaciones de calidad como MMLU, HumanEval o GSM8K y no permiten comparar el rendimiento downstream con el modelo original.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,4 GB, pero al tratarse de pesos INT8 empaquetados en GPTQ el peso efectivo en memoria ronda los 4,7 GB mas las escalas y ceros de la cuantizacion por grupos de 64; se recomienda reservar entre 6 y 8 GB de memoria para margen de activaciones y cache KV.
- GPU recomendadas: el autor orienta el artefacto a CPU Intel, iGPU Arc (por ejemplo Core Ultra 185H) y NPU AI Boost de la serie Core Ultra mediante intel-extension-for-pytorch y OpenVINO. Para GPU NVIDIA o AMD no se documenta soporte especifico en esta model card.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070), siempre que el backend GPTQ sea compatible; no obstante, el caso de uso declarado es hardware Intel.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained`, text-generation-inference (etiqueta presente en el repo), y las rutas Intel mencionadas (intel-extension-for-pytorch, OpenVINO). No se documenta compatibilidad con llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles. La unica cifra temporal publicada es la duracion de la cuantizacion (18.659,5 segundos, 311 minutos) en CPU, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-sym | 4,7B | no disponible (base: 16k) | INT8 GPTQ gs64 simetrica | MIT | Orientado a CPU, iGPU y NPU Intel |
| microsoft/phi-4 (base) | 4,7B | 16k | bfloat16 | MIT | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones de Phi-4 (AWQ, GGUF) | 4,7B | 16k | 4-8 bits segun variante | MIT (heredada) | No disponibles en la informacion proporcionada; existen en el ecosistema pero no se aportan datos concretos |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 puede introducir degradacion sutil en tareas sensibles (matematicas de varios pasos, codigo complejo); no se han publicado evaluaciones downstream que la cuantifiquen.
- El modelo esta declarado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modelo base Phi-4 no esta exento y la cuantizacion no lo mitiga.
- La model card no documenta sesgos conocidos del modelo base; se recomienda consultar la ficha de `microsoft/phi-4` para advertencias de sesgo y uso responsable.
- Aunque la licencia es MIT, el autor enlaza la licencia del modelo base; conviene verificar los terminos de `microsoft/phi-4` antes de uso comercial.
- El soporte declarado se limita a hardware Intel (CPU, iGPU Arc, NPU) con las herramientas mencionadas; el uso en otros backends no esta validado por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.
- El campo `inference: false` aparece en la model card, lo que puede indicar que el autor no garantiza el pipeline de inferencia estandar de Hugging Face para este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-sym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (framework de cuantizacion): https://github.com/intel/auto-round
- Pipeline de replicacion citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
