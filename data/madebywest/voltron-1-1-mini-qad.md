# madebywest/voltron-1.1-mini-QAD

## Resumen

Voltron-1.1 Mini QAD Q4_0 es una version cuantizada en formato GGUF del modelo Voltron-1.1 Mini, un ajuste fino de razonamiento sobre LiquidAI/LFM3-1.7B. Lo publica el usuario madebywest en Hugging Face y su rasgo diferencial es el metodo de cuantizacion: no se trata de un Q4_0 convencional aplicado a posteriori, sino de una destilacion consciente de la cuantizacion (quantization-aware distillation, QAD) en la que el modelo se reentrena mientras ya esta comprimido, usando los pesos Q4_0 y activaciones Q8_0 reales de llama.cpp dentro del bucle de entrenamiento.

El modelo resuelve un problema concreto: la perdida de calidad que sufre un modelo de 2B al cuantizarlo a 4 bits para ejecutarlo en el navegador o en dispositivos de bajos recursos. Segun la model card, el QAD reduce la divergencia KL frente al original de 0,258 (Q4_0 estandar) a 0,109, y eleva la coincidencia de token superior del 81,8 % al 87,1 %. El archivo final ocupa 1,39 GB y esta pensado para ejecutarse con wllama (WebGPU) o con cualquier runtime de llama.cpp.

Arquitectura y contexto: la informacion disponible no detalla la arquitectura interna de LFM3-1.7B ni la longitud de contexto en tokens, por lo que esos datos se marcan como no disponibles. El modelo tiene 1.990.945.600 parametros y hereda la licencia LFM Open License de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de LiquidAI/LFM3-1.7B; el autor no la detalla) |
| Parametros totales | 1.990.945.600 (aprox. 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 en 153 pesos lineales; Q8_0 en `token_embd.weight` y `output.weight`; FP32 en normas y kernels de convolucion corta |
| Idiomas soportados | ingles (principal) e italiano (secundario, pequena proporcion del dataset) |
| Licencia | LFM Open License (gratuita para organizaciones con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | GGUF (archivo `voltron-1.1-mini-QAD-v2-Q4_0.gguf`, 1,39 GB) |

## Arquitectura y entrenamiento

El modelo base es Voltron-1.1 Mini, un ajuste fino de razonamiento sobre LiquidAI/LFM3-1.7B. La model card no describe la arquitectura interna de LFM3 (transformer, hibrida u otra), por lo que este dato queda como no disponible. Lo que si se detalla es el proceso de cuantizacion: el Voltron original actua como profesor y una copia con una actualizacion entrenable de bajo rango (r = 64) actua como alumno. En cada paso forward se simula la cuantizacion exacta de llama.cpp (pesos Q4_0, activaciones Q8_0) mediante un estimador de gradiente recto (straight-through estimator), de modo que la funcion entrenada es literalmente la que ejecuta el archivo GGUF.

La perdida es la divergencia KL forward entre profesor y alumno en cada token, sobre texto renderizado con la propia plantilla de chat del modelo. El dataset de entrenamiento consta de unos 9,5 millones de tokens de texto publico: instrucciones y chat, trazas de razonamiento matematico, codigo, tool calling, razonamiento multilingue y Wikipedia en italiano. No se necesitan etiquetas ni generacion, ya que el profesor aporta los objetivos. El entrenamiento se realizo en 2 GPU NVIDIA T4 en Kaggle durante unas 15 horas repartidas en dos ejecuciones (la segunda reanudo desde la primera). La exportacion pasa por un checkpoint FP32, `convert_hf_to_gguf.py` y `llama-quantize Q4_0` con `--token-embedding-type q8_0` y `--output-tensor-type q8_0`.

## Capacidades

- Generacion de texto conversacional con formato ChatML y token BOS `<|startoftext|>`.
- Razonamiento con modo thinking on/off: el modelo escribe una traza con etiquetas think antes de responder; no dispone de niveles de esfuerzo, solo activado o desactivado.
- Razonamiento matematico basico (las trazas matematicas formaron parte del dataset de destilacion).
- Generacion de codigo (el codigo estuvo presente en los datos de entrenamiento).
- Tool calling / function calling (incluido en el dataset de destilacion).
- Razonamiento multilingue limitado: ingles como idioma principal e italiano como secundario.
- Ejecucion en navegador mediante wllama con WebGPU, y en cualquier runtime de llama.cpp.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente conversacional embebido en una web: el archivo de 1,39 GB se sirve por HTTP y wllama lo carga en el navegador con WebGPU, permitiendo un chat privado sin enviar datos a un servidor. Adecuado por su tamano reducido y su formato GGUF estandar.
- Inferencia en dispositivos de bajos recursos: con thinking desactivado y `nPredict` limitado, el modelo responde de forma directa en telefonos de gama baja y PCs antiguos, donde un modelo mayor no cabria en memoria.
- Razonamiento paso a paso en tareas acotadas: activando el modo thinking y con `nPredict` de 4096 o mas, el modelo genera trazas de razonamiento utiles para problemas de logica o matematicas de dificultad moderada.
- Prototipado de agentes con tool calling: el modelo admite function calling y puede integrarse en flujos multi-paso ligeros, aunque su tamano de 2B limita la complejidad de las cadenas de acciones.
- Aplicaciones en italiano: al haber incluido Wikipedia en italiano en el dataset, puede emplearse para tareas de comprension y generacion en ese idioma, con la cautela de que fue una proporcion pequena de los datos.
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse de forma local en llama.cpp o en el navegador, es apto para escenarios donde los datos no pueden salir del dispositivo.
- Educacion y demostraciones: su tamano y su licencia permiten usarlo en talleres y demos de cuantizacion consciente del entrenamiento y de inferencia en navegador.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); el autor lo indica explicitamente: "no math or code benchmark was run". Los unicos datos publicados son metricas de fidelidad frente al modelo original, medidas sobre 44 secuencias de chat/texto reservadas (unos 22.000 tokens):

| Version | Divergencia KL vs. original (menor es mejor) | Mismo token superior que el original |
|---|---|---|
| Q4_0 estandar (post-entrenamiento) | 0,258 | 81,8 % |
| QAD Q4_0, ejecucion 1 (4 M tokens) | 0,129 | 86,2 % |
| QAD Q4_0, ejecucion 2 (este archivo, +5,5 M tokens) | 0,109 | 87,1 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 1,39 GB; con overhead de contexto y runtime, cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU compatible con llama.cpp o WebGPU; el entrenamiento se hizo en 2 NVIDIA T4, lo que da una idea del minimo practico para reentrenar. Para inferencia basta una GPU integrada moderna o una dedicada de gama baja.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y tambien en moviles y portatiles con WebGPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), wllama en navegador con WebGPU, y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que acepten el formato Q4_0 con embeddings Q8_0).
- Latencia y throughput: no disponibles de forma numerica. El autor advierte que la traza de razonamiento, y no el tamano del modelo, es lo que ralentiza las respuestas en moviles; recomienda thinking desactivado por defecto en dispositivos debiles.
- Muestreo recomendado: temperatura 0,1, top-k 50, repetition penalty 1,1; token de parada `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Voltron-1.1 Mini QAD Q4_0 (este) | ~2B | no disponible | GGUF Q4_0 (1,39 GB) | LFM Open License | Destilacion consciente de cuantizacion; pensado para navegador |
| Voltron-1.1 Mini (original) | ~2B | no disponible | safetensors (FP) | LFM Open License | Profesor del proceso QAD; mayor calidad, mayor peso |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | safetensors | LFM Open License | Modelo base sin ajuste de razonamiento |
| Q4_0 estandar de Voltron-1.1 Mini | ~2B | no disponible | GGUF Q4_0 | LFM Open License | Referencia de comparacion: KL 0,258 frente a 0,109 del QAD |

No se dispone de datos de rendimiento en tareas para establecer una comparacion cuantitativa con alternativas de la misma categoria; los unicos numeros disponibles son las metricas de fidelidad de la tabla anterior.

## Limitaciones y advertencias

- La fidelidad se midio solo sobre texto de tipo chat; la calidad real en matematicas, codigo y uso de herramientas no se ha evaluado con benchmarks.
- El entrenamiento seguia mejorando al detenerse: el error continuaba bajando, por lo que existen versiones posteriores potencialmente mejores.
- Es un modelo de razonamiento de 2B: cabe esperar debilidad en problemas largos y complejos independientemente de la cuantizacion.
- El ingles es el idioma principal; el italiano se comprende pero represento una parte pequena de los datos. Otros idiomas no estan garantizados.
- El modo thinking consume muchos tokens y es lento en telefonos; conviene desactivarlo por defecto en dispositivos debiles y limitar `nPredict`.
- Licencia LFM Open License: uso gratuito solo para organizaciones con ingresos anuales inferiores a 10 M USD; por encima de ese umbral se requiere licencia comercial de LiquidAI. Al ser una obra derivada, este archivo hereda los mismos terminos.
- Riesgo de alucinacion inherente a un modelo de este tamano, no cuantificado en la informacion disponible.
- No se documentan sesgos especificos; al entrenarse sobre texto publico y Wikipedia en italiano, puede reflejar los sesgos de esas fuentes.
- El archivo debe servirse sin compresion HTTP para `.gguf` y conviene mostrar barra de progreso, ya que son 1,39 GB de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madebywest/voltron-1.1-mini-QAD
- Modelo base Voltron-1.1 Mini: https://huggingface.co/Akahsizrr/voltron-1.1-mini
- Modelo original LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- wllama (runtime de navegador): https://github.com/ngxson/wllama
- llama.cpp: https://github.com/ggerganov/llama.cpp
