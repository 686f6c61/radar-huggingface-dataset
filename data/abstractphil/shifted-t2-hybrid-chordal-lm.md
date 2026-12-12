# AbstractPhil/shifted-t2-hybrid-chordal-lm

## Resumen

`shifted-t2-hybrid-chordal-lm` es un modelo de lenguaje causal de pequeno tamano (46,9 millones de parametros segun los pesos en safetensors, aunque la model card declara 27.562.020) desarrollado por AbstractPhil bajo el sello AbstractEyes / geofractal. Se trata de un experimento de investigacion centrado en variantes de atencion y codificacion posicional: combina RoPE con desplazamientos basados en la razon aurea (`GoldenIrrational`), atencion hibrida cordal alternada (`Golden_HybridChordal`) y un mecanismo de binding denominado One-Tooth Shifted-Key Unit-Carrier con `self_mass = 0.000`.

El modelo parte de una arquitectura transformer de 6 capas con tokenizador BPE de GPT-2 y se entrena como modelo causal sobre WikiText-103. Su relevancia no reside en el rendimiento bruto, sino en el estudio controlado de cuatro variantes (baseline RoPE, ScaledRoPE NTK, Golden HybridChordal y Shifted T2 HybridChordal) evaluadas con perplejidad y una prueba de needle-in-a-haystack a 8x de la longitud de entrenamiento.

Los resultados publicados muestran que las variantes propuestas no superan al baseline en perplejidad ni resuelven la prueba de recuperacion de contexto largo, lo que convierte al modelo en una pieza util para reproducir el experimento y analizar el comportamiento de estas codificaciones posicionales, no para uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 6 capas con atencion hibrida cordal alternada y RoPE basado en la razon aurea |
| Parametros totales | 46.926.276 (safetensors); la model card declara 27.562.020 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado y evaluado hasta 2048 tokens (8x sobre la ventana base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre WikiText-103, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, con codigo custom (`custom_code`) para `AutoModel` |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 6 capas con vocabulario BPE de GPT-2. La innovacion principal esta en la atencion: alterna capas con atencion hibrida cordal (`Golden_HybridChordal`) y utiliza una codificacion posicional rotatoria basada en la razon aurea (`GoldenIrrational` RoPE). Ademas incorpora un mecanismo de binding de claves desplazadas denominado One-Tooth Shifted-Key Unit-Carrier, con un parametro `self_mass` fijado a 0.000, que segun el autor actua como escapement en el flujo de atencion.

El entrenamiento se realizo sobre WikiText-103 (`Salesforce/wikitext`, licencia CC BY-SA 3.0). No se especifican en la informacion disponible el numero de tokens vistos, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la estrategia de decodificacion especulativa ni otras optimizaciones de inferencia mas alla de las tasas de tokens por segundo reportadas en el benchmark.

## Capacidades

- Generacion de texto causal en ingles (dominio WikiText), con calidad limitada por el tamano del modelo.
- Extraccion de caracteristicas (`feature-extraction` como pipeline declarado).
- Razonamiento basico a corto plazo dentro de la ventana de contexto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento es monolingue en la practica.
- Capacidades especiales: ninguna mas alla de los mecanismos de atencion experimentales descritos.

## Casos de uso

- Reproduccion de experimentos de codificacion posicional: sirve para replicar el benchmark de cuatro brazos (RoPE, ScaledRoPE NTK, HybridChordal y Shifted T2) y analizar diferencias de perplejidad en WikiText-103.
- Investigacion sobre atencion cordal: util para estudiar como la atencion hibrida alternada afecta a la estabilidad del entrenamiento en modelos pequenos.
- Docencia y divulgacion: modelo de 6 capas y menos de 50 millones de parametros adecuado para explicar mecanismos de RoPE y binding en un aula o tutorial.
- Pruebas de infraestructura: por su tamano reducido (repo de 0,2 GB) permite validar pipelines de `transformers` con `custom_code` en entornos de CI sin GPU dedicada.
- Analisis de needle-in-a-haystack: permite reproducir la prueba NIAH a 8x y verificar el fallo de recuperacion documentado en la model card.
- Base para fine-tuning academico: punto de partida para experimentos de ajuste sobre dominios concretos con recursos muy limitados.

## Benchmarks y rendimiento

Resultados del benchmark controlado de cuatro brazos publicado por el autor (perplejidad en WikiText-103 y NIAH a 8x):

| Brazo | PPL @ 256 | PPL @ 1024 | PPL @ 2048 (8x) | NIAH @ 256 | NIAH @ 1024 | NIAH @ 2048 (8x) | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline_RoPE | 68,92 | 81,37 | 107,09 | 0,0 | 0,0 | 0,0 | 74.745 |
| ScaledRoPE_NTK4 | 67,48 | 80,8 | 109,9 | 0,0 | 0,0 | 0,0 | 74.995 |
| Golden_HybridChordal | 82,46 | 105,1 | 142,05 | 0,0 | 0,0 | 0,0 | 71.070 |
| Shifted_T2_HybridChordal | 77,58 | 96,69 | 130,78 | 0,0625 | 0,0 | 0,0 | 65.940 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,19 GB solo para pesos, mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16/bf16 el modelo ocupa menos de 0,1 GB, por lo que tambien puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX 3060 o superior es sobrada. A100/H100 no aportan ventaja significativa.
- Despliegue: `transformers` con `trust_remote_code=True` (necesario por el codigo custom). No se documenta soporte en vLLM, llama.cpp u Ollama; la presencia de `custom_code` complica su conversion a GGUF.
- Throughput reportado por el autor: entre 65.940 y 74.995 tokens/s en el entorno de benchmark, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shifted-t2-hybrid-chordal-lm | 46,9 M (safetensors) | 2048 | Transformer causal con atencion cordal y RoPE aureo | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer causal clasico | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Destilacion de GPT-2 | Apache 2.0 | Hugging Face |
| Pythia-70M | 70 M | 2048 | Transformer causal con suite de interpretabilidad | Apache 2.0 | Hugging Face |

La comparacion directa es dificil porque el modelo de AbstractPhil no reporta metricas estandar frente a estos modelos; su interes es experimental, no de rendimiento.

## Limitaciones y advertencias

- Perplejidad superior al baseline RoPE en todas las longitudes evaluadas (77,58 frente a 68,92 a 256 tokens), lo que indica peor modelado del lenguaje.
- Fallo en la prueba NIAH a 1024 y 2048 tokens (0,0 de acierto), por lo que no es fiable para tareas de contexto largo.
- Entrenado unicamente sobre WikiText-103, con sesgos y vocabulario propios de ese corpus (ingles, estilo enciclopedico).
- Riesgo elevado de alucinacion por el reducido numero de parametros y la falta de ajuste por instrucciones.
- No hay informacion sobre sesgos demograficos, toxicidad ni evaluaciones de seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno local.
- Discrepancia entre los parametros declarados en la model card (27,5 M) y los reales en safetensors (46,9 M): conviene verificar antes de integrarlo.
- Aunque la licencia es Apache 2.0, el dataset WikiText-103 tiene licencia CC BY-SA 3.0, lo que puede afectar a la redistribucion de derivados.
- No apto para produccion: descargas y likes nulos, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/shifted-t2-hybrid-chordal-lm
- Repositorio fuente: https://github.com/AbstractEyes/geofractal
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
- Licencia Apache 2.0: https://huggingface.co/AbstractPhil/shifted-t2-hybrid-chordal-lm/blob/main/LICENSE
