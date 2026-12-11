# EndlessChasing/Mamb2_8B_W4A16_Recall

## Resumen

Mamb2_8B_W4A16_Recall es un checkpoint cuantizado de Mamba2-8B publicado por el usuario independiente EndlessChasing, derivado del modelo base nvidia/mamba2-8b-3t-4k de NVIDIA. Se trata de una cuantizacion propia a INT4 (esquema W4A16) del modelo puro Mamba2, acompanada de un pequeno adaptador de recall inspirado en la tecnica Resurface, que mejora la recuperacion de informacion en tareas de binding numerico multi-clave. El paquete incluye pesos empaquetados, adaptador, tokenizer, codigo de carga y evidencia de evaluacion, con un total de 4,384 GB de almacenamiento de pesos.

El modelo resuelve un problema concreto: reducir el coste de almacenamiento y despliegue de un Mamba2 de 8.237 millones de parametros manteniendo la calidad de modelado de lenguaje. Segun la model card, la perplejidad en WikiText-2 test baja de 7,9077 a 7,5171 al aplicar el adaptador Resurface, y la tasa de acierto en recall sintetico numerico sube de 141/384 (36,72%) a 361/384 (94,01%). Es relevante ahora porque demuestra que es posible cuantizar arquitecturas de espacio de estados (SSM) puras, no solo transformers, y anadir adaptadores de bajo rango para recuperar capacidades especificas sin reentrenar el modelo completo.

La arquitectura es Mamba2 pura (56 bloques, sin atencion), con 8.237 millones de parametros, contexto declarado de 4.096 tokens en el helper de generacion y licencia Apache-2.0 para los pesos (el codigo de implementacion en `code/` es GPL-3.0). Es un modelo base de completado, sin instruction tuning ni plantilla de chat, orientado a investigacion y experimentacion con SSM cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 pura (SSM), 56 bloques, sin atencion |
| Parametros totales | 8.236.999.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en el helper de generacion (limite del script, no calidad validada) |
| Tipos de cuantizacion | W4A16: INT4 afín sin signo, grupos de 128 con escala FP16 y offset FP16 (~4,25 bits por peso cuantizado); 393 tensores pequenos en FP16 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (pesos); GPL-3.0 (codigo en `code/`) |
| Formato de pesos | pesos empaquetados propios (`w4_base/`), adaptador FP16 (`adapter_fp16.pt`), tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo base es nvidia/mamba2-8b-3t-4k, un Mamba2 puro con 56 bloques, ancho oculto de 4.096, ocho grupos SSM y matrices de embedding y salida separadas de 256K. El autor cuantiza 114 matrices grandes (56 proyecciones de entrada, 56 de salida, embedding y cabeza de salida) a codigos INT4 afines sin signo, con grupos de 128 pesos consecutivos en el eje de entrada que conservan una escala FP16 y un offset FP16. Dos codigos ocupan un byte, lo que da aproximadamente 4,25 bits por peso cuantizado antes de cabeceras. Los 393 tensores pequenos restantes se mantienen en FP16. La rejilla de clipping se fija minimizando el MSE de reconstruccion de pesos usando la escala, offset y reconstruccion realmente serializados; no se usa texto de calibracion ni datos de evaluacion. El proceso de cuantizacion parte de los pesos BF16 originales convertidos primero a FP16.

El adaptador de recall anade un mezclado sin memoria entre 128 cabezas en las 56 capas, despues de la contribucion skip D y antes del gated RMSNorm. Es una variante post-D inspirada en Resurface, no una reproduccion exacta del punto de insercion de referencia. Tiene 1.154.104 parametros exportados como 224 tensores FP16 y usa una puerta sigmoide suave en entrenamiento e inferencia, sin conmutador de tarea ni cache recurrente adicional. El entrenamiento completo 1.536 actualizaciones exitosas sobre 1.542 intentos (seis reintentos por desbordamiento) y el checkpoint final fue el unico candidato evaluado. Los datos de entrenamiento combinan tareas sinteticas de binding numerico con prosa de WikiText-2 TRAIN, usando como profesor de prosa congelado una copia separada del mismo base W4 sin adaptar.

## Capacidades

- Generacion de texto autoregresiva como modelo base de completado (no instruction-tuned).
- Modelado de lenguaje en ingles con perplejidad competitiva en WikiText-2 (7,5171 en test con adaptador).
- Recall de binding numerico multi-clave: 361/384 aciertos (94,01%) en la evaluacion sintetica CONFIRM.
- Procesamiento de secuencias mediante estado recurrente SSM, sin mecanismo de atencion.
- No soporta tool calling ni function calling (no hay instruction tuning ni plantilla de chat).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingues limitadas al ingles declarado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en cuantizacion de SSM: sirve como referencia reproducible para estudiar el impacto de INT4 W4A16 en arquitecturas Mamba2, con protocolo congelado y resultados de evaluacion publicados.
- Estudio de adaptadores de recall: permite analizar como un adaptador de 1,15 millones de parametros recupera capacidad de binding numerico en un modelo cuantizado congelado, comparando con y sin adaptador sobre el mismo base.
- Evaluacion de perplejidad en dominios controlados: util para medir degradacion de cuantizacion en tareas de modelado de lenguaje sobre WikiText-2 con ventanas de reset y objetivos de siguiente token bien definidos.
- Prototipado de inferencia SSM en CUDA: el codigo de referencia permite validar el pipeline de carga, expansion de pesos a FP16 y generacion en entornos Linux con extensiones Mamba nativas.
- Benchmarking de kernels INT4 empaquetados: el bundle incluye pesos empaquetados que pueden usarse para desarrollar y comparar kernels de inferencia con residencia INT4, ya que el autor no incluye uno.
- Reproducibilidad de experimentos: los ficheros de protocolo, resultados y auditoria CPU permiten replicar la evaluacion pareada y verificar los checksums del bundle.
- Docencia sobre arquitecturas de espacio de estados: ejemplo practico de Mamba2 de 8B con cuantizacion y adaptador, util para explicar diferencias frente a transformers.

## Benchmarks y rendimiento

| Metrica | Sin Resurface | Con Resurface |
|---|---:|---:|
| WikiText-2 test PPL (oficial) | 7,90768943 | 7,51706425 |
| Recall sintetico CONFIRM (MK) | 141/384 (36,72%) | 361/384 (94,01%) |
| WikiText-2 validation PPL (historico) | no disponible | 7,61405 |

La evaluacion oficial de test usa 147 ventanas de reset y 300.963 objetivos de siguiente token, con prefill paralelo SSD nativo y sin redondeo de estado tras cada token. La columna MK corresponde a la evaluacion sintetica CONFIRM anterior y no se repitio para esta actualizacion de test. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el runtime CUDA de referencia expande los pesos a FP16 y su pico de memoria asignada medido en evaluacion pareada es de 17,08 GB. No se incluye kernel de inferencia con residencia INT4 empaquetada.
- GPU recomendadas: el entorno verificado usa una RTX PRO 6000 Blackwell Server Edition; por el pico de 17,08 GB, se requiere al menos una GPU con 24 GB o mas para el runtime de referencia.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas (por ejemplo RTX 3090, RTX 4090) usando el runtime de referencia con expansion FP16; no se ha validado en otras configuraciones.
- Opciones de despliegue: el bundle incluye codigo propio de carga y generacion (`code/scripts/generate.py`) sobre PyTorch y mamba-ssm nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno verificado: Python 3.10.12, PyTorch 2.11.0+cu128, mamba-ssm 2.3.2.post1, Linux con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamb2_8B_W4A16_Recall | 8,237 B | 4.096 tokens (helper) | W4A16 INT4 + adaptador | Apache-2.0 (pesos) | Hugging Face |
| nvidia/mamba2-8b-3t-4k | 8,237 B | 4K (segun nombre del modelo) | BF16 original | Apache-2.0 | Hugging Face |
| Base W4 sin adaptador (incluido en el bundle) | 8,237 B | 4.096 tokens (helper) | W4A16 INT4 | Apache-2.0 | Incluido en el repo |

La comparacion con otras alternativas cuantizadas de Mamba2 o con transformers de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de completado: no tiene instruction tuning ni plantilla de chat, por lo que no debe usarse directamente como asistente conversacional.
- El limite de 4.096 tokens del helper es una restriccion del script, no una garantia de calidad de recall en 4K; el autor lo advierte explicitamente.
- El adaptador esta vinculado a este base W4 exacto; no es intercambiable con el modelo FP16 original ni con otro cuantizador.
- El runtime de referencia expande pesos a FP16 y consume 17,08 GB de VRAM en el pico medido; no hay kernel INT4 residente incluido.
- Solo se ha validado el comportamiento en un entorno concreto (Python 3.10.12, PyTorch 2.11.0+cu128, mamba-ssm 2.3.2.post1, RTX PRO 6000 Blackwell); la instalacion y el comportamiento bit a bit en otros entornos no estan validados.
- Los resultados de cuantizacion no pretenden reproducir el runtime Megatron BF16 original.
- Idioma limitado al ingles declarado; riesgo de alucinacion inherente a modelos base sin alineacion.
- La licencia GPL-3.0 del codigo en `code/` puede imponer obligaciones de copyleft en productos derivados que lo integren.
- El modelo tiene muy pocas descargas y likes (3 y 0 en el momento de la consulta), lo que limita la validacion independiente por la comunidad.
- No se han publicado evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EndlessChasing/Mamb2_8B_W4A16_Recall
- Modelo base: https://huggingface.co/nvidia/mamba2-8b-3t-4k
- Repositorio GitHub: https://github.com/EndlessChasing/mamb2_8B_W4A16_Recall
- Resultados: docs/RESULTS.md (dentro del repositorio)
- Protocolo congelado: docs/PROTOCOL.md (dentro del repositorio)
- Resultados de test WikiText-2: docs/WT2_TEST_V1_RESULTS.md (dentro del repositorio)
- Evaluacion pareada cruda: reports/wt2_test_v1/comparison.json (dentro del repositorio)
- Auditoria CPU: reports/wt2_test_v1/cpu_audit_v1.json (dentro del repositorio)
- Informe de entrenamiento: reports/w4_resurface_v1_train.json (dentro del repositorio)
- Recibo de entorno: reports/environment_v1.json (dentro del repositorio)
- Resurface (referencia del adaptador): https://github.com/Oso1106/Resurface-Multi-Binding-Recall-Is-Latent-in-Mamba-s-State
- Instalacion de extensiones Mamba CUDA: https://github.com/state-spaces/mamba#installation
- Paper referenciado (arxiv:2406.07887): https://arxiv.org/abs/2406.07887
