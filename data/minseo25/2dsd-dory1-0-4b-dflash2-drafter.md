# minseo25/2dsd-dory1.0-4b-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Dory1.0-4B es un modelo borrador (drafter) disenado para decodificacion especulativa sobre el modelo objetivo NVIDIA-Nemotron-Labs-Dory1.0-4B, un modelo de lenguaje con arquitectura de bucles (looped language model). Lo desarrolla el SqueezeAILab en el marco del trabajo "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models". Su proposito no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo prediciendo bloques de tokens que el modelo grande verifica despues.

El drafter emplea una columna vertebral DFlash de 5 capas Transformer con el ancho oculto del objetivo (2560), convoluciones causales dentro de bloque y un selector de candidatos (rango 256, top 16 tokens) con tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R (R = 4), lo que simplifica el despliegue frente a soluciones que requieren un borrador por profundidad.

La relevancia del modelo es practica: segun la model card, permite multiplicar por 4,90 de media el throughput de decodificacion del objetivo (de 86,8 a 425,3 tok/s en H100 NVL) manteniendo las salidas greedy y la distribucion de muestreo del modelo objetivo. Se distribuye bajo licencia OpenMDW 1.1, la misma que Dory1.0-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: 5 capas Transformer con convoluciones causales en bloque y selector de candidatos |
| Parametros totales | 858.919.424 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (mas `target_head_scale.pt`) |

## Arquitectura y entrenamiento

El drafter es un DFlash de 5 capas Transformer con ancho oculto 2560 (el del objetivo), convoluciones causales dentro de bloque y un selector de candidatos de rango 256 que elige los 16 tokens mas probables por bloque, con tamano de bloque k = 16. Recibe como entrada contexto de bucle procedente de cinco subcapas del objetivo (indices fisicos 0-based 3, 19, 35, 51 y 67 de 72): al borrador en el bucle r se combinan caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings congelados y la LM head del objetivo, incluida su escala de logits por entrada de vocabulario; el embedding de mascara si es aprendido. Un unico drafter sirve para todas las profundidades r = 1..R con R = 4.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 16, muestreando profundidades r en {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). El modelo objetivo se ejecuta con R = 4 bucles, ya sea con comparticion de KV del ultimo bucle (W = 64, aplicada sin adaptacion) o con KV por bucle; el mismo drafter sirve para ambos modos. La verificacion se hace con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Aceleracion de decodificacion especulativa: predice bloques de hasta 16 tokens que el modelo objetivo Dory1.0-4B verifica, multiplicando el throughput por 4-5,6 segun la tarea.
- Servicio a multiples profundidades de bucle: un unico drafter cubre r = 1 a 4, tanto con KV por bucle como con comparticion de KV del ultimo bucle.
- Preservacion de la distribucion del objetivo: al verificar con el ultimo bucle, mantiene las salidas greedy y el muestreo (por ejemplo, temperature 0.6, top-p 0.95).
- Compatibilidad con tareas de razonamiento, matematicas y codigo del modelo objetivo (GSM8K, MATH-500, HumanEval+, MBPP+, AIME, GPQA-Diamond, OlympiadBench).
- No es un modelo generativo autonomo: no se documentan capacidades propias de tool calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar Dory1.0-4B con este drafter para reducir el tiempo por token en produccion, aprovechando el incremento de 4,90x de media en tok/s medido en H100 NVL.
- Razonamiento matematico interactivo: en aplicaciones tipo tutor o resolutor de problemas (GSM8K, MATH-500), el drafter eleva el throughput a unos 490 tok/s, lo que reduce la espera en respuestas con cadenas de razonamiento largas.
- Generacion de codigo en pipelines: con HumanEval+ y MBPP+ como tareas de referencia, el drafter permite servir completados de codigo a mayor velocidad manteniendo las salidas greedy del objetivo.
- Evaluacion de benchmarks a gran escala: al multiplicar por 4-5,6 la velocidad de decodificacion, reduce el coste de ejecutar suites como AIME24/25, GPQA-Diamond u OlympiadBench sobre Dory1.0-4B.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible del metodo 2DSD, con el repositorio SqueezeAILab/2DSD y scripts de generacion y benchmark.
- Despliegue con comparticion de KV: en escenarios con memoria limitada, usar el modo de comparticion de KV del ultimo bucle (W = 64) con el mismo drafter, a costa de un throughput algo menor (425,3 frente a 403,0 tok/s de media).
- Experimentacion con muestreo: mantener la distribucion del objetivo con temperature 0.6 y top-p 0.95 para aplicaciones creativas o de dialogo donde no se desea decodificacion greedy.

## Benchmarks y rendimiento

Throughput de decodificacion en tok/s (salida), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4, H100 NVL. La columna 2DSD usa comparticion de KV del ultimo bucle con r1 = 1 y r2 = 2.

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 87,4 | 490,5 (5,62x) |
| MATH-500 | 87,1 | 492,6 (5,65x) |
| HumanEval+ | 88,4 | 495,1 (5,60x) |
| MBPP+ | 88,6 | 426,6 (4,81x) |
| AIME24/25 | 85,2 | 388,1 (4,56x) |
| GPQA-Diamond | 85,5 | 341,9 (4,00x) |
| OlympiadBench | 85,5 | 371,6 (4,35x) |
| Media (geometrica) | 86,8 | 425,3 (4,90x) |

Con KV por bucle (`--target original`), la media de 2DSD es de 403,0 tok/s (4,64x). La referencia autoregresiva es el modelo base con KV por bucle en vLLM. No se publican resultados de precision (calidad) en la informacion disponible; la model card indica que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,7 GB e incluye una copia de la LM head del objetivo. El drafter se ejecuta junto al modelo objetivo Dory1.0-4B, por lo que el consumo dominante es el del objetivo.
- GPU recomendadas: los benchmarks se realizaron en H100 NVL; no se documentan pruebas en otras GPU.
- GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD mediante `scripts/generate.py` y `scripts/benchmark.py`; la referencia autoregresiva usa vLLM. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 425,3 tok/s de media (4,90x) con comparticion de KV del ultimo bucle y 403,0 tok/s (4,64x) con KV por bucle, en H100 NVL, concurrencia 1 y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este) | Drafter especulativo DFlash | 858,9 M | no disponible | Acelerar Dory1.0-4B con bucles | OpenMDW 1.1 |
| DFlash-2 baseline | Drafter especulativo | no disponible | no disponible | Referencia de comparacion en el paper | no disponible |
| Decodificacion autoregresiva del objetivo | Modelo completo | 4B (Dory1.0-4B) | no disponible | Generacion sin especulacion | OpenMDW 1.1 |

No se dispone de datos de otros drafters comparables (por ejemplo, EAGLE o Medusa) en la informacion proporcionada, por lo que la comparativa se limita a las alternativas documentadas en la model card.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter de Dory1.0-4B y requiere el repositorio 2DSD y el modelo objetivo para producir texto.
- Dependencia estricta del objetivo: reutiliza embeddings, LM head y escala de logits del checkpoint de NVIDIA; cambios en el objetivo pueden invalidar el drafter.
- Cobertura de profundidades limitada a R = 4 y a las configuraciones de KV documentadas (ultimo bucle con W = 64 o KV por bucle).
- Sin datos publicados de sesgos, alucinacion o comportamiento multilingue propios; hereda las caracteristicas del modelo objetivo.
- Rendimiento medido unicamente en H100 NVL, concurrencia 1 y decodificacion greedy; el throughput en otros entornos no esta documentado.
- Licencia OpenMDW 1.1: incluye copias sin modificar de la LM head y la escala de logits de NVIDIA, con aviso de origen; revisar los terminos antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; sin validacion comunitaria.
- La fecha de creacion del repositorio (2026-12-14) es posterior a la de la mayoria de referencias; verificar la vigencia del paper y del codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash2-drafter
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
- Modelo objetivo: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
