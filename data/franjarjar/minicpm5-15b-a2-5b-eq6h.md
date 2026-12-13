# Franjarjar/MiniCPM5-15B-A2.5B-EQ6H

## Resumen

MiniCPM5-15B-A2.5B-EQ6H es una cuantizacion del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mixture-of-experts (MoE) desarrollado por OpenBMB. Esta version concreta la publica el usuario Franjarjar y esta empaquetada en formato EQ (LaneQuant), el formato de cuantizacion nativo del motor de inferencia Espetero, disenado especificamente para Apple Silicon y Metal. El objetivo es hacer viable en memoria unificada de Mac el modelo completo con una perdida de calidad muy contenida.

El modelo base es un MoE de 15B parametros totales con 2,5B activos por token, lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. La cuantizacion EQ6H almacena los expertos enrutados a 6 bits (cada uno con su propia pasada GPTQ), la atencion, el experto compartido y el MLP denso de la capa 0 a 8 bits, y embeddings y LM head en affine 8-bit de MLX, con routers y normas en BF16. El resultado ocupa 12,66 GB en disco y otros tantos en memoria de GPU, es decir, 6,75 bits por peso.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de contexto amplio y licencia Apache-2.0; por otro, ilustra una via de despliegue alternativa a llama.cpp y MLX para hardware Apple, con metricas de divergencia KL y velocidad publicadas por el autor. Es texto unicamente: el modo thinking y el tool calling funcionan igual que en la release BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (minicpm5_moe) |
| Parametros totales | 15B (segun nombre del modelo base) |
| Parametros activos | 2,5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible (el benchmark usa ventanas de 4096 tokens y se menciona un contexto de 8K en las pruebas de velocidad) |
| Tipos de cuantizacion | EQ6H (LaneQuant): expertos enrutados 6-bit, atencion/experto compartido/MLP denso capa 0 en 8-bit, embeddings y LM head affine 8-bit MLX, routers y normas BF16; 6,75 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato EQ (LaneQuant), exclusivo de Espetero; no compatible con llama.cpp, MLX ni transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15B parametros totales y 2,5B activos por token, segun indica el nombre del checkpoint. La cuantizacion EQ se aplica capa a capa: los expertos enrutados se codifican a 6 bits con codigos de 3 a 8 bits (los de 3 y 4 bits pueden llevar un codebook ajustado por experto), con una escala con signo de 8 bits por cada 16 entradas y una escala fp16 por cada 256. La eleccion de 16 entradas por escala responde a que cada lane de los kernels matriciales de la GPU Apple necesita una escala por paso.

El proceso de cuantizacion parte del checkpoint BF16 en la revision `7fb38b9e` y usa calibracion sobre `calibration_v5.txt` de mlx-lm (116.736 tokens), recogiendo E[x x^T] por entrada y por experto enrutado para la proyeccion down, ademas del reparto de filas del router. Cada experto recibe su propia pasada GPTQ: las down projections usan la matriz de covarianza del propio experto (encogida hacia su diagonal cuando el experto vio pocas filas) y gate/up usan la del input del router escalada por experto. Segun el autor, este esquema reduce la KLD del layout de 4/5 bits un 16 % frente a expertos con imatrix (intervalo del 95 %: 14 % a 18 %) y el codebook otro 13 %. No hay informacion sobre el dataset de preentrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking activado por defecto en la plantilla de chat; se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling / function calling, con el mismo comportamiento que la release BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es solo texto.
- Inferencia por lotes: el autor reporta 16 respuestas simultaneas a 887 tokens/s agregados en M4 Max.

## Casos de uso

- Asistente conversacional local en Mac: con 12,66 GB de pesos en memoria unificada, un Mac con 16-24 GB de RAM puede servir un chat multi-turno con modo thinking, sin depender de la nube.
- Desarrollo asistido por codigo en estaciones Apple Silicon: el modelo base esta orientado a texto y codigo (los benchmarks de calibracion incluyen dos conjuntos de codigo) y soporta tool calling, lo que permite integrarlo en editores o agentes que invocan herramientas.
- Agentes multi-paso con function calling: el soporte de tool calling y el modo thinking permiten construir flujos de razonamiento encadenado donde el modelo decide que herramienta invocar en cada paso.
- Procesamiento por lotes en local: los 887 tokens/s agregados con 16 peticiones concurrentes permiten clasificar, resumir o extraer informacion de lotes de documentos en una sola maquina.
- Prototipado e investigacion en eficiencia MoE: la ficha de calidad (KLD, Top-1) y el codigo de cuantizacion publicado permiten reproducir el pipeline y estudiar el impacto de la cuantizacion por experto.
- Servicio compatible con OpenAI/Anthropic/Ollama en red local: `espetero serve` expone un endpoint HTTP que cualquier cliente compatible puede consumir, util para entornos de desarrollo sin acceso a APIs externas.
- Evaluacion comparativa de motores de inferencia: al estar disponible tambien en EQ4DHC y BF16, sirve para medir el compromiso entre tamano, calidad y velocidad en hardware Apple.

## Benchmarks y rendimiento

Calidad frente a las referencias BF16 (KL(p_BF16 ‖ p_file) por token sobre 258.048 tokens, 64 ventanas de 4096, incluyendo WikiText-2, prosa en ingles y dos conjuntos de codigo):

| Fichero | Tamano | Bits/peso | KLD media | KLD mediana | KLD p99 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| EQ6H (este) | 12,66 GB | 6,75 | 0,0031 | 0,0009 | 0,030 | 97,9 % |
| EQ4DHC | 9,83 GB | 5,24 | 0,0108 | 0,0032 | 0,115 | 96,1 % |
| BF16 servido por Espetero | 30,0 GB en disco | 16 | 0,0014 | 0,0003 | 0,015 | 98,7 % |

Velocidad en M4 Max con Espetero (greedy, sin drafts): 2.390 tokens/s de prefill con prompts de 1K tokens; 108 tokens/s en una respuesta (96 tokens/s a contexto de 8K); 887 tokens/s agregados con 16 respuestas simultaneas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 12,66 GB de pesos retenidos en memoria de GPU; en Apple Silicon se usa memoria unificada, por lo que se recomienda un equipo con al menos 16 GB y margen para el contexto y las activaciones (24 GB o mas para contextos largos).
- GPU: exclusivamente Apple Silicon con Metal; el autor reporta cifras en M4 Max. No hay soporte para CUDA ni ROCm en este formato.
- Consumer GPU: no cabe en GPUs NVIDIA/AMD de consumo porque el formato EQ no esta soportado por llama.cpp, MLX ni transformers; solo Espetero lo carga.
- Despliegue: Espetero 0.3.2 o superior (`brew install JarJarFran/espetero/espetero`, luego `espetero serve --model ...`). Expone API compatible con OpenAI, Anthropic y Ollama en `http://127.0.0.1:8080`.
- Latencia y throughput: 2.390 tokens/s de prefill (1K), 108 tokens/s en decodificacion individual, 96 tokens/s a 8K de contexto y 887 tokens/s agregados con 16 peticiones concurrentes en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-EQ6H (este) | 15B totales / 2,5B activos | no disponible | EQ (Espetero) | Apache-2.0 | Hugging Face, solo Apple Silicon |
| MiniCPM5-15B-A2.5B-EQ4DHC | 15B totales / 2,5B activos | no disponible | EQ (Espetero) | Apache-2.0 | Hugging Face, 9,83 GB, KLD media 0,0108 |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face, 30 GB en disco segun el autor |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de terceros que permitan una comparacion mas amplia.

## Limitaciones y advertencias

- El formato EQ es propietario de Espetero: llama.cpp, MLX y transformers no pueden cargarlo, lo que limita el despliegue a Apple Silicon con Espetero 0.3.2 o superior.
- Solo texto: no hay soporte de vision ni audio.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles y el chino sin evaluacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking activado por defecto puede aumentar la latencia si no se desactiva.
- La cuantizacion introduce divergencia respecto a BF16 (KLD media 0,0031, p99 0,030, Top-1 97,9 %); en tareas sensibles a la distribucion de probabilidad conviene validar contra la version BF16.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; las cifras de memoria son las declaradas por el autor.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos de OpenBMB para el checkpoint original.
- No hay resultados de benchmarks estandar publicados, por lo que las comparaciones de calidad se limitan a la divergencia KL frente a BF16.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Franjarjar/MiniCPM5-15B-A2.5B-EQ6H
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Version EQ4DHC: https://huggingface.co/Franjarjar/MiniCPM5-15B-A2.5B-EQ4DHC
- Repositorio de Espetero: https://github.com/JarJarFran/espetero
- Documentacion del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Documentacion de MiniCPM5 en Espetero (velocidad): https://github.com/JarJarFran/espetero/blob/main/docs/minicpm5.md#6-speed
- Licencia del modelo base: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
