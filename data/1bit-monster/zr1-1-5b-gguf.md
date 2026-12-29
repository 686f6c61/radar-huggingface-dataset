# 1bit-MONSTER/ZR1-1.5B-GGUF

## Resumen
ZR1-1.5B-GGUF es la version cuantizada en formato GGUF del modelo de razonamiento Zyphra/ZR1-1.5B, publicado por el usuario 1bit-MONSTER. El modelo base, desarrollado por Zyphra, es un modelo pequeno de 1.777 millones de parametros (aproximadamente 1.500M segun la nomenclatura) entrenado con aprendizaje por refuerzo sobre problemas verificados de codigo y matematicas. Su arquitectura es Qwen2ForCausalLM y el tokenizer emplea especiales de estilo DeepSeek en lugar de ChatML.

Este repositorio ofrece una escalera completa de cuantizaciones GGUF (desde Q8_0 hasta Q2_K) y un contenedor NPU en formato Q4NX para el motor 1bit. Es relevante porque permite ejecutar un modelo de razonamiento especializado en matematicas y codigo en hardware modesto, incluidas GPUs de consumo y NPUs, con mediciones publicadas de perdida de calidad (KLD) frente a BF16 que permiten elegir el compromiso adecuado entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q4_0, Q3_K_M, Q2_K; NPU: Q4NX (tiles Q4_K con tensores sensibles a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), Q4NX (contenedor NPU), safetensors en el repo base |

## Arquitectura y entrenamiento
El modelo base ZR1-1.5B sigue la arquitectura Qwen2 (transformer decoder-only) con alrededor de 1.777 millones de parametros. Segun la model card, fue entrenado mediante aprendizaje por refuerzo sobre problemas verificados de programacion y matematicas, lo que lo orienta a tareas de razonamiento estructurado. El tokenizer utiliza tokens especiales de estilo DeepSeek (`<｜begin▁of▁sentence｜>`), no ChatML, por lo que conviene enviar prompts en bruto o usar los especiales propios del modelo.

Este repositorio concreto no entrena el modelo: cuantiza los pesos BF16 del upstream (revision `6108a26d0cd7`) con `convert_hf_to_gguf.py` y `llama-quantize`. La calidad de cada cuantizacion se midio con `llama-perplexity --kl-divergence` frente a los logits BF16 en 16 ventanas de 512 tokens de wikitext-2 (CPU), con calibracion imatrix disjunta. Segun el autor, ZR1 es sensible a la cuantizacion: solo Q8_0 cumple el umbral de KLD medio <= 0.03 y top-1 coincidente >= 95 %.

## Capacidades
- Generacion de texto y razonamiento de tipo cadena de pensamiento (la model card menciona etiquetas think).
- Razonamiento matematico y resolucion de problemas.
- Generacion y analisis de codigo.
- Conversacion multi-turno (tag `conversational`).
- Ejecucion local en GPU, CPU via llama.cpp y NPU via contenedor Q4NX.
- Soporte de imatrix en las cuantizaciones para mejorar fidelidad.
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso
- Asistente de matematicas en local: ejecutar la version Q8_0 en una GPU de consumo para resolver problemas paso a paso sin enviar datos a la nube, aprovechando su entrenamiento con RL en problemas verificados.
- Autocompletado y correccion de codigo en entornos sin conexion: integrar el GGUF en un servidor llama.cpp local para tareas de programacion repetitivas.
- Tutoria educativa offline: desplegar el modelo en equipos modestos con Q4_K_M o IQ4_XS para explicaciones de conceptos de programacion y algebra.
- Prototipado rapido en portatiles: usar el contenedor NPU Q4NX en equipos con NPU compatible con el motor 1bit para reducir el uso de CPU por peticion.
- Evaluacion academica de cuantizacion: reutilizar los datos KLD del repositorio como referencia experimental de como la cuantizacion afecta a modelos de razonamiento.
- Generacion de pruebas unitarias en pipelines de CI: levantar `llama-server` con Q6_K o Q8_0 para proponer tests a partir de fragmentos de codigo.
- Demostraciones de inferencia local con modelos pequenos en talleres o cursos, gracias a la ligereza de los archivos (718 MiB el Q2_K, 1.807 MiB el Q8_0).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente a BF16:

| Archivo | Tamano | KLD medio vs BF16 | Top-1 coincidente | Nota |
|---|---|---|---|---|
| ZR1-1.5B-Q8_0.gguf | 1.807 MiB | 0.0028 | 97,2 % | recomendado |
| ZR1-1.5B-Q6_K.gguf | 1.396 MiB | 0.0195 | 92,9 % | KLD pasa, top-1 no |
| ZR1-1.5B-Q5_K_M.gguf | 1.226 MiB | 0.0398 | 89,8 % | |
| ZR1-1.5B-Q4_K_M.gguf | 1.066 MiB | 0.1274 | 82,2 % | arm 4-bit original |
| ZR1-1.5B-IQ4_XS.gguf | 972 MiB | 0.1003 | 85,1 % | mejor que Q4_K_M a menor tamano |
| ZR1-1.5B-Q4_0.gguf | 1.017 MiB | 0.2131 | 78,0 % | |
| ZR1-1.5B-Q3_K_M.gguf | 882 MiB | 0.2574 | 75,8 % | con perdida |
| ZR1-1.5B-Q2_K.gguf | 718 MiB | 0.8402 | 57,9 % | muy con perdida |

Prueba de humo en Strix Halo (2026-11-27) con llama-bench (pp512 / tg128 tok/s): Q6_K 7350 / 133, Q5_K_M 8006 / 152, IQ4_XS 8028 / 175, Q4_0 8969 / 174, Q3_K_M 6737 / 164, Q2_K 3642 / 201.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,8 GB para Q8_0, 1,4 GB para Q6_K, 1,1 GB para Q4_K_M y 0,72 GB para Q2_K (solo pesos; anadir KV cache segun contexto).
- Cabe en GPUs de consumo de gama media y baja desde 2-4 GB de VRAM; tambien en CPU y en los iGPU/NPU de sistemas tipo Strix Halo.
- GPUs recomendadas: cualquier RTX o similar con 4 GB o mas para Q8_0; 2-3 GB basta para cuantizaciones menores. No se documentan recomendaciones para A100/H100.
- Opciones de despliegue: llama.cpp (`llama-server -m ZR1-1.5B-Q4_K_M.gguf -c 4096`), servidores basados en llama.cpp como Lemonade, motor 1bit (ruta HRX GPU y ruta NPU con `1bit forward-serve`).
- Rendimiento medido en Strix Halo: alrededor de 130-200 tok/s de generacion y 3.600-9.000 tok/s de prefill segun cuantizacion. La ruta NPU reduce el uso de CPU por peticion, no acelera la decodificacion (segun el autor, la ruta host-GEMM decodifica mas rapido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZR1-1.5B-GGUF (este repo) | 1.777M | no disponible | MIT | GGUF + contenedor NPU |
| Zyphra/ZR1-1.5B (base) | 1.777M | no disponible | MIT | safetensors |
| Qwen2-1.5B | 1.500M aprox. | no disponible | no disponible | no disponible en la informacion |
| Modelos de razonamiento de 1-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo muy sensible a la cuantizacion: solo Q8_0 cumple el umbral de calidad del autor; Q4_K_M y menores degradan notablemente el top-1.
- Riesgo de alucinacion propio de modelos pequenos de razonamiento, especialmente en matematicas y codigo con cuantizaciones bajas.
- El tokenizer no usa ChatML; un chat template incorrecto puede degradar las respuestas.
- No hay datos publicados de calidad para el contenedor NPU Q4NX; el autor indica que aun no existe instrumento de medicion.
- Idiomas soportados no documentados; no garantizar buen rendimiento multilingue.
- La licencia MIT del repo aplica a los artefactos; conviene verificar la licencia del modelo base (indicada tambien como MIT).
- Sin paquete Loom publicado para ZR1; en NPU, el ahorro es de CPU, no de latencia de decodificacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZR1-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZR1-1.5B
- Repositorio del autor: https://github.com/1bit-MONSTER
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
