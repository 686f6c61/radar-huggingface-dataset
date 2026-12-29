# 1bit-MONSTER/ZAYA1-base-GGUF

## Resumen

ZAYA1-base-GGUF es la conversion a formato GGUF de ZAYA1-base, un modelo base de tipo MoE desarrollado por Zyphra y cuantizado por el proyecto 1bit-MONSTER. El modelo original esta disponible bajo licencia Apache 2.0 y el repositorio ofrece cuatro archivos: una referencia en BF16 (17,74 GB) y tres cuantizaciones (Q8_0, Q6_K y Q4_K_M) pensadas para ejecucion local con llama.cpp sobre GPUs AMD Strix Halo (Radeon 8060S) mediante el motor 1bit.

La relevancia de esta ficha radica en que la model card documenta de forma cuantitativa la perdida de fidelidad de cada cuantizacion frente a la referencia BF16, con metricas de KLD y coincidencia de top-1 sobre wikitext-2. Segun esos datos, solo Q8_0 (9,49 GB) cumple el umbral de calidad del autor (KLD medio ≤ 0,03 y top-1 ≥ 95 %), mientras que Q6_K y Q4_K_M quedan por debajo. Los metadatos del Hub indican 8.840.233.464 parametros de pesos completos y un contexto de 32.768 tokens segun la propia model card.

El modelo es un base model (sin post-entrenamiento conversacional), por lo que genera texto y razonamiento pero no esta alineado para chat. Su interes practico esta en servir de punto de partida para fine-tuning o requantizacion local en equipos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (bloques ZAYA con convolucion agrupada; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun la model card, forma 8B) |
| Tipos de cuantizacion | BF16 (referencia, 17,74 GB), Q8_0 (9,49 GB), Q6_K (7,35 GB), Q4_K_M (5,57 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion propia desde el checkpoint Megatron de Zyphra/ZAYA1-base) |

## Arquitectura y entrenamiento

ZAYA1-base es un modelo MoE de Zyphra con 8.840.233.464 parametros en sus pesos completos. La model card de la conversion menciona una "forma 8B" con 40 capas, 16 expertos y rope theta de 1e6, ademas de una convolucion agrupada cuyos pesos deben escribirse en orden tap-major para que la grafica de ejecucion los interprete correctamente. El checkpoint original de Zyphra conserva un layout estilo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER lo remapea al layout estandar de ZAYA (referenciado en su fork de llama.cpp).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del bloque ZAYA mas alla de la mencionada convolucion agrupada y del soporte especifico anadido en el fork de llama.cpp, dado que upstream no incluye un modelo ZAYA.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin plantilla de chat ni alineacion conversacional).
- Razonamiento y generacion de codigo propios de un modelo base, sin datos de benchmarks que lo confirmen en esta ficha.
- Capacidad multilingue: no disponible (no se especifican idiomas en los metadatos).
- Tool calling / function calling: no disponible; al ser un base model no se documenta soporte nativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking ni etiquetas think: no documentado.
- Vision o audio: no disponible.
- Requiere conversion y ejecucion con el fork de llama.cpp de 1bit-MONSTER, que anade el bloque ZAYA y el orden tap-major de los pesos.

## Casos de uso

- Fine-tuning de dominio: al ser un base model Apache 2.0 con checkpoint BF16 disponible en el repo, sirve como punto de partida para entrenar modelos especializados en un sector concreto.
- Investigacion sobre cuantizacion: el repositorio publica metricas de KLD y top-1 por archivo, por lo que es un caso de estudio replicable para comparar cuantizaciones Q8_0, Q6_K y Q4_K_M.
- Inferencia local en equipos con memoria unificada: la model card reporta 146 ± 8,3 tok/s de decodificacion y 2.775 ± 347 tok/s de prefill en un AMD Ryzen AI Max+ 395 con Q4_K_M, lo que permite ejecutar el modelo en portatiles y mini-PCs sin GPU dedicada.
- Evaluacion de perplexity en wikitext-2: el repo fija una referencia reproducible (PPL 7,5074 ± 0,4293 para BF16) util para validar pipelines de conversion y requantizacion propios.
- Generacion de texto base para tareas de completado y continuacion: el modelo admite procesar ventanas de hasta 32.768 tokens, adecuado para documentos largos en pipelines de preprocesado.
- Prototipado de bloque ZAYA en herramientas propias: al requerir el fork de llama.cpp de 1bit-MONSTER y el orden tap-major, resulta util para desarrolladores que quieran integrar este bloque en sus propios motores.
- Benchmarking de hardware AMD (Radeon 8060S, XDNA 2 NPU): el proyecto 1bit publica mediciones semanales en CSV, y este modelo sirve como carga de trabajo de referencia para comparar GPUs y backends Vulkan.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a la referencia BF16 (wikitext-2, 8 ventanas de 512 tokens, CPU, 2026-12-14/15):

| Archivo | Tamano | KLD medio vs BF16 | Top-1 coincidente |
|---|---|---|---|
| ZAYA1-base-BF16.gguf (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| ZAYA1-base-Q8_0.gguf | 9,49 GB | 0,0069 | 95,78 % |
| ZAYA1-base-Q6_K.gguf | 7,35 GB | 0,0438 | 89,02 % |
| ZAYA1-base-Q4_K_M.gguf | 5,57 GB | 0,1798 | 80,00 % |

Perplexity en wikitext-2 (60 chunks de 512 tokens):

| Configuracion | PPL |
|---|---|
| Q4_K_M en Vulkan (Radeon 8060S) | 8,53 ± 0,17 |
| BF16 (referencia) | 7,5074 ± 0,4293 |
| ZAYA1-8B post-entrenado (misma prueba) | 32,13 |

Rendimiento en AMD Ryzen AI Max+ 395 (Radeon 8060S, Q4_K_M, llama.cpp build 5776842df):

| Medicion | Resultado |
|---|---|
| Prefill pp512 | 2.775 ± 347 tok/s |
| Decode tg128 | 146 ± 8,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,6 GB para Q4_K_M, 7,4 GB para Q6_K, 9,5 GB para Q8_0 y 17,7 GB para BF16, segun el tamano de cada archivo (mas overhead de contexto KV).
- GPU recomendadas: el proyecto esta medido y optimizado para AMD Strix Halo (Radeon 8060S) con memoria unificada; no se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: los archivos Q4_K_M, Q6_K y Q8_0 caben en GPUs consumer con 8-12 GB de VRAM, aunque el soporte del bloque ZAYA requiere el fork de llama.cpp, no upstream.
- Opciones de despliegue: motor 1bit (comando `1bit serve -m ZAYA1-base-Q4_K_M.gguf --device hrx`) y fork de llama.cpp de 1bit-MONSTER, rama `1bit/hrx-vulkan-patched`. No se indica soporte en vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput medidos: prefill de 2.775 ± 347 tok/s y decode de 146 ± 8,3 tok/s con Q4_K_M en Strix Halo; medicion hecha sobre una maquina compartida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1-base-GGUF (este repo) | 8.840.233.464 | 32.768 tokens | Apache 2.0 | Hugging Face (GGUF) | Requiere fork de llama.cpp (1bit-MONSTER) |
| Zyphra/ZAYA1-base | 8.840.233.464 (pesos completos) | no disponible en esta informacion | Apache 2.0 | Hugging Face | Checkpoint Megatron no cargable en transformers segun la model card del repo GGUF |
| Zyphra/ZAYA1-8B (post-entrenado) | no disponible | no disponible | no disponible | Hugging Face | PPL 32,13 en wikitext-2 segun la model card |
| Zyphra/ZAYA1-8B-legacy | no disponible | no disponible | no disponible | Hugging Face | Convertido por la misma via produce tensores identicos a ZAYA1-8B |

No se dispone de comparativas con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Base model sin post-entrenamiento: no esta optimizado para chat ni instrucciones, y la model card del repo indica que los modelos base favorecen la perplexity en texto bruto frente a variantes alineadas.
- Calidad de cuantizacion insuficiente en Q6_K y Q4_K_M: con top-1 de 89,02 % y 80,00 % respectivamente, quedan por debajo del umbral del autor (95 %) y no se recomiendan cuando la fidelidad prima sobre el tamano.
- Compatibilidad restringida: upstream llama.cpp no implementa ZAYA; es obligatorio usar el fork de 1bit-MONSTER y un conversor propio que escriba la convolucion agrupada en tap-major, lo que anade dependencia de un mantenedor externo.
- Idiomas no documentados: no se declara que idiomas soporta el modelo, lo que dificulta evaluar su uso multilingue en produccion.
- Sin benchmarks estandar publicados en esta informacion: no hay evidencia documentada de rendimiento en MMLU, HumanEval, GSM8K ni tareas de tool calling.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al ser un base model, la generacion carece de filtrado conversacional.
- Mediciones realizadas sobre maquina compartida y con una unica ventana en algunos casos, por lo que las cifras de throughput tienen margen de variacion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Zyphra/ZAYA1-base antes de distribuir derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-base
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Guia de inicio 1bit: https://huggingface.co/1bit-MONSTER#start-here
- Pull request del conversor en llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos y metodologia: https://1bit.gg/models.html y https://1bit.gg/bench.html
- Notas semanales en Hugging Face Spaces: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
