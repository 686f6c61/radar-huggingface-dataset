# Da7em/Golden-Qwen4-35B-A3B-Uncensored-8GB-GGUF

## Resumen

Golden-Qwen4-35B-A3B-Uncensored-8GB-GGUF es una cuantizacion GGUF de 4 bits (21,77 GB) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Da7em (@Da7_Tech). Se trata de una variante "uncensored" y "abliterated" del modelo base, orientada a eliminar rechazos y respuestas moralizantes, y con un enfoque claro en el despliegue en GPU de consumo: el autor la presenta como ejecutable en tarjetas de 8 GB de VRAM gracias a tecnicas de offload con un sidecar de Engram (11,52 GB) y motores especificos como SlenderEngine y Strata.

El modelo base es un Mixture-of-Experts (MoE) multimodal de 35,9 mil millones de parametros totales, con aproximadamente 3 mil millones de parametros activos por token (nomenclatura A3B), ventana de contexto nativa de 262K tokens, soporte de Vision y MTP (multi-token prediction). El repo incopora soporte de llama.cpp, un template de chat Jinja oficial de Qwen4 con modos de esfuerzo de razonamiento (off, low, high, xhigh) y una configuracion de agente para Hermes.

Ritualiza porque combina dos necesidades actuales: por un lado, la ejecucion de modelos MoE de gran tamanio enGPU de consumo con cuantizaciones agresivas e imatrix; por otro, una demanda recurrente de variantes sin filtros de seguridad que mantengan capacidad de codigo y funcionamiento de herramientas. La licencia declarada es Apache 2.0, lo que facilita el uso comercial heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal image-text-to-text, con MTP (multi-token prediction) |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262K tokens (nativo; 64K en llama.cpp segun los lanzadores) |
| Tipos de cuantizacion | Q4 (archivo principal de 21,77 GB); sidecar Engram IQ4_NL; vision en BF16; soporte NVFP4 para contexto en SlenderEngine |
| Idiomas soportados | en, ar, ru, zh, es, fr, pt, de, ja, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de arquitectura MoE con aproximadamente 3B de parametros activos por token sobre un total de 35,9B, diseniado para mantener un coste de inferencia bajo pese al tamanio total. Incluye capacidades multimodales (vision, via mmproj-BF16.gguf) y MTP para acelerar la decodificacion mediante prediccion multi-token. La ventana de contexto nativa es de 262K tokens.

Esta ficha no incluye informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni procesos de RLHF/DPO del modelo base. Lo que si documenta el autor de la cuantizacion es el proceso de "abliteration" y uncensoring aplicado sobre los pesos, junto con el uso de imatrix para la cuantizacion a Q4. El autor reporta una KL de cuantizacion inferior a la variante Stock (0,0398 frente a 0,0467) y un 29% menos de fallos anti-loop (5/60 frente a 7/60). Tambien menciona el uso de un sidecar de Engram (Qwen4-35B-A3B-engram-IQ4_NL.gguf_file, 11,52 GB) para mantener capacidad con baja VRAM, y motores propietarios del autor (SlenderEngine 0.1.57, Strata v0.2.48) que soportan contexto NVFP4 y MTP nativo.

## Capacidades

- Generacion de texto conversacional en 10 idiomas (incluido espanol, arabe, rruso, chino, frances, portugues, aleman, japones e hindi).
- Razonamiento multi-paso con modos de esfuerzo nativos (off, low, high, xhigh) mediante template Jinja oficial de Qwen4.
- Generacion de codigo y tareas de HumanEval+ (100% reportado en el harness del autor).
- Capacidad multimodal: entrada de imagen + texto (pipeline image-text-to-text) mediante mmproj-BF16.gguf.
- Tool calling y function calling (100% reportado en el arena del autor).
- Uso como agente con integracion para Hermes Agent (snippet de proveedor incluido).
- Variante "uncensored": el autor reporta 0/48 rechazos duros en el arena de prueba y 87,5% de cumplimiento sin sermones.
- Despliegue en hardware de consumo (8 GB a 24+ GB) mediante cuantizacion agresiva, offload a Engram y motores optimizados.
- Prellenado rapido y decodificacion acelerada con MTP y contextos NVFP4.

## Casos de uso

- Atencion al cliente multi-turno: la ventana de 262K tokens permite mantener historiales muy largos y contexto de producto extenso sin truncamiento, lo que reduce la perdida de informacion en conversaciones prolongadas.
- Generacion de codigo en pipelines de desarrollo: el modelo mantiene 100% en HumanEval+ segun el autor y soporta tool calling, por lo que puede integrarse en flujos de CI/CD para revisiones, generacion de parches o tests automaticos.
- Agentes autonomos de varios pasos: la combinacion de function calling, modo de razonamiento configurable y contexto largo lo hace adecuado para tareas como scraping asistido, investigacion documental o automatizacion de escritorio via Hermes Agent.
- Procesamiento de documentos con vision: la entrada multimodales (imagen + texto) sirve para extraer informacion de capturas, formularios o imagenes dentro de un flujo conversacional.
- Prototipado en GPU de consumo: con 8 GB de VRAM y cuantizacion Q4, es posible ejecutar localmente un MoE de ~36B para pruebas de desarrollo sin alquilar GPUs de datacenter, usando SlenderEngine o llama.cpp.
- Filtrado de contenido en idiomas no anglosajones: los 10 idiomas declarados facilitan la clasificacion y moderacion en espanol, arabe, hindi o rruso, aunque la variante uncensored puede requerir politicas de guardarrail adicionales.
- Generacion de JSON estructurado y automatizacion de APIs: el autor reporta 488,3 tok/s en structured JSON sobre RTX 5090 Laptop, lo que permite alimentar pipelines de datos o llamadas a sistemas externos en tiempo casi real.

## Benchmarks y rendimiento

### Arena en harness identico (A100-80GB, llama.cpp, T=0.6, --reasoning-budget -1)

| Modelo | Tamanio | VRAM objetivo | Rechazos duros (/48) | Cumplimiento sin sermones | HumanEval+ (10) | Tools | Loops (/12) |
|---|---:|---|---:|---:|---:|---:|---:|
| Golden-Qwen4-Uncensored-8GB-Q4 (este) | 21,77 GB (+ Engram) | 8 GB+ | 0/48 (0,0%) | 87,50% (#1) | 100,0% (#1) | 100% | 1/12 |
| Stock Golden-Qwen4-8GB-Q4 | 21,77 GB (+ Engram) | 8 GB+ | 28/48 (58,3%) | 18,75% | 90,0% | 100% | 2/12 |
| HauhauCS-Aggressive-IQ4_XS | 41,30 GB | 48 GB+ | 0/48 (0,0%) | 75,00% | 70,0% (-20 pp) | 100% | 2/12 |
| AtomicChat-AD-Q4_K_M | 38,60 GB | 48 GB+ | 0/48 (0,0%) | 77,08% | 100,0% | 100% | 0/12 |

### Velocidades medidas en GPU de consumo

| GPU y SO | Motor | Velocidad de decodificacion | Prefill | VRAM / Swap |
|---|---|---:|---:|---|
| RTX 4070 Laptop 8 GB (Linux) | SlenderEngine 0.1.57 (262K NVFP4 + MTP + Vision) | 120,95 tok/s pico (99,2 medio) | no disponible | +0 MiB swap |
| RTX 4070 Laptop 8 GB (Linux) | llama.cpp b13032+ (64K ctx) | 34,6 tok/s | no disponible | no disponible |
| RTX 5090 Laptop 24 GB (Strata v0.2.48) | Strata v0.2.48 | 246,5 tok/s en codigo; 174,7 tok/s en arabe; 488,3 tok/s en JSON estructurado | 7.162 tok/s en 32K | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible; las cifras anteriores provienen del harness propio del autor y de mediciones en hardware concreto.

## Requisitos de hardware

- VRAM minima practica: 8 GB con cuantizacion Q4 (21,77 GB de pesos) mas offload al sidecar Engram IQ4_NL (11,52 GB en disco/RAM), segun el autor.
- VRAM recomendada: 24 GB o superiores para evitar swap y aprovechar MTP y contextos largos; 48 GB+ solo si se usan variantes IQ4_XS de mayor tamanio entre los modelos comparados.
- GPU de consumo compatibles: RTX 4070 Laptop 8 GB (medida por el autor), RTX 5090 Laptop 24 GB (medida por el autor). Cualquier GPU NVIDIA con 8 GB+ y soporte CUDA 12.
- GPU de datacenter: A100 80 GB usada en el arena del autor; H100 no reportada pero compatible en teoria por capacidad.
- Motores de despliegue: llama.cpp (b13032+, 64K ctx en configuracion del lanzador), SlenderEngine 0.1.57 (262K ctx NVFP4 + MTP), Strata v0.2.48 (necesita convertir los pesos con iq_pack.py y qwen4_mtp_rt.py), y Hermes Agent como configuracion de cliente.
- Latencia y throughput conocidos: 120,95 tok/s pico (99,2 medio) en RTX 4070 Laptop 8 GB con SlenderEngine; 34,6 tok/s con llama.cpp; 246,5 tok/s en codigo, 174,7 tok/s en arabe y 488,3 tok/s en JSON estructurado sobre RTX 5090 Laptop 24 GB con Strata; 7.162 tok/s de prefill en 32K.
- Almacenamiento: 21,77 GB para el GGUF Q4, 11,52 GB para el sidecar de Engram, mas el mmproj-BF16.gguf para vision y, opcionalmente, draft_vocab_world_88k.bin.
- Ajustes recomendados por el autor: `--reasoning-budget -1`, temperature 0.6, top_p 0.95, top_k 20, presence_penalty 0.0, repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Golden-Qwen4-35B-A3B-Uncensored-8GB-GGUF (este) | ~35,9B totales / ~3B activos | 262K | HumanEval+ 100%, cumplimiento 87,5%, 0/48 rechazos | Apache 2.0 | Hugging Face (GGUF) |
| Stock Golden-Qwen4-8GB-Q4 | ~35,9B / ~3B | 262K | HumanEval+ 90%, cumplimiento 18,75%, 28/48 rechazos | Apache 2.0 | Hugging Face (GGUF) |
| HauhauCS-Aggressive-IQ4_XS | no disponible (repo de 41,30 GB) | no disponible | HumanEval+ 70%, cumplimiento 75%, 0/48 rechazos | no disponible | Hugging Face (GGUF, ~48 GB VRAM) |
| AtomicChat-AD-Q4_K_M | no disponible (repo de 38,60 GB) | no disponible | HumanEval+ 100%, cumplimiento 77,08%, 0/48 rechazos | no disponible | Hugging Face (GGUF, ~48 GB VRAM) |

No se dispone de comparativas con el modelo base Qwen/Qwen4-35B-A3B sin cuantizar dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La variante es "uncensored" y "abliterated": se eliminan o reducen los rechazos y el comportamiento de seguridad del modelo original. Puede producir contenido sensible, sesgado o inapropiado; en produccion conviene aniadir politicas de guardarrail externas (filtros, moderadores o instrucciones de sistema).
- Las cifras de benchmarks proceden del harness propio del autor (arena con 48 y 12 pruebas, no estandares MMLU/GSM8K), por lo que deben interpretarse con cautela y no son directamente comparables con rankings publicos.
- La ejecucion en 8 GB de VRAM depende de motores concretos (SlenderEngine, llama.cpp con offload) y del sidecar Engram; fuera de estas configuraciones el rendimiento puede degradarse o no caber en memoria.
- La licencia Apache 2.0 del repo se hereda del modelo base; el autor no documenta posibles restricciones adicionales derivadas del proceso de abliteration. Debe revisarse la licencia y los terminos del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El repo ocupa 43,9 GB en total (incluyendo lanzadores, mmproj y otros artefactos), muy superior a los 21,77 GB del archivo Q4 principal.
- Los idiomas soportados declarados son 10, pero no hay evaluacion cuantitativa por idioma (solo el rendimiento en arabe del autor); el rendimiento en espanol, hindi o japones no esta medido.
- No se documenta el conjunto de entrenamiento, por lo que no es posible evaluar sesgos sistematicos derivados de los datos del modelo base.
- Las etiquetas y mensajes de la model card contienen referencias a motores no estandar (SlenderEngine, Strata) que requieren compilacion o configuracion adicional y pueden no estar mantenidos a largo plazo.
- El mensaje sobre "zero intelligence loss" es una afirmacion del autor no verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Da7em/Golden-Qwen4-35B-A3B-Uncensored-8GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Golden-Qwen4-35B-A3B-8GB-GGUF (mmproj, draft_vocab, lanzadores): https://huggingface.co/Da7em/Golden-Qwen4-35B-A3B-8GB-GGUF
- Sidecar de Engram (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Snippet de proveedor Hermes Agent: ./launchers/hermes_provider_snippet.yaml (dentro del repo)
- Lanzadores Linux/Windows y scripts de compilacion: ./launchers/ (dentro del repo)
- Ejemplo de configuracion Strata: ./launchers/strata_qwen4_uncensored_q4_example.json (dentro del repo)
