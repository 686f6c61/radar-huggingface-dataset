# AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF

## Resumen

Inkling-2-Mini-MAPLE-Sub5GB-GGUF es una compresion del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE (mixture of experts) de 26.400 millones de parametros totales con 3.400 millones activos y 5.400 millones efectivos gracias al bucle de 3x sobre las capas 6-17. La compresion la firma el usuario AmSach aplicando MAPLE (Mass-Aware Pruning of Looped MoEs), una tecnica de poda selectiva de expertos enrutados que reduce el checkpoint a 4,85 GB en cuantizacion IQ2_XXS, permitiendo ejecucion 100% en VRAM en GPUs de 6 GB como la RTX 4050 o 3050 Laptop.

El problema que resuelve es concreto: el modelo original en BF16 ocupa unos 53 GB y las cuantizaciones comunitarias sin podar (UD-IQ3_XXS de 11,66 GB o UD-IQ2_XXS de 8,49 GB) no caben en GPUs consumer de gama baja, obligando a offload parcial a CPU que degrada el throughput a 3,38-12,13 tokens por segundo. MAPLE logra 35,83 t/s de generacion y 546,41 t/s de prompt processing en una RTX 4050 de 6 GB, con un 78,0% en HumanEval.

Es relevante ahora porque demuestra que la poda quirurgica de MoE con calibracion especifica puede hacer viable un modelo de razonamiento y codigo en hardware de gama de entrada, a costa de sacrificar capacidades aritmeticas (GSM8K cae al 22,0%). Se distribuye bajo licencia Apache 2.0 en formato GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE); el modelo base repite las capas 6-17 tres veces |
| Parametros totales | 12.306.990.080 (checkpoint podado, safetensors); modelo base: 26.4B |
| Parametros activos | 3.4B en el base; 5.4B efectivos por el bucle 3x; el checkpoint podado retiene 18.8B totales (64 exp) o 17.4B (56 exp) |
| Longitud de contexto | 8.192 tokens (variante 64exp-Work); 16.384 tokens (variante 56exp-Blended) |
| Tipos de cuantizacion | IQ2_XXS (unica disponible en este repo), con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos enrutados por capa y un mecanismo de bucle que repite las capas 6-17 tres veces, lo que eleva los parametros efectivos de 3,4B activos a 5,4B. MAPLE actua sobre los expertos enrutados: en lugar de cuantizar mas agresivamente, elimina fisicamente expertos por capa segun su relevancia en un manifold de calibracion orientado a ingenieria de software y codigo de sistemas. La variante flagship conserva 64 de 128 expertos (50,0% de retencion) y la variante de contexto largo conserva 56 (43,8%).

La calibracion se centro deliberadamente en sintesis de codigo y razonamiento logico, lo que preserva HumanEval pero elimina los expertos especializados en calculo aritmetico y resolucion numerica multi-paso. El autor documenta un control negativo: una poda ingenua a 44 expertos (34,4% de retencion) provoca colapso del bucle y produce 0,0% en HumanEval y GSM8K, lo que evidencia que la seleccion de expertos por masa es critica y no basta con recortar por tamano. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Generacion de codigo en Python y C++ con calidad notable para su tamano: 78,0% en HumanEval@50 en la variante flagship.
- Razonamiento logico y resolucion de problemas de ingenieria de software.
- Capacidad aritmetica muy degradada: 22,0% en GSM8K@50 (flagship) y 14,0% (variante 56exp) por la poda intencionada de expertos de calculo.
- Modelado de lenguaje general aceptable: perplejidad WikiText-2 de 30,006 (flagship, 40 canales) y 26,94 (56exp).
- Soporte de contexto largo: hasta 16.384 tokens en la variante 56exp-Blended.
- Compatible con llama.cpp y Ollama, con endpoints compatibles segun los tags del repo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil de gama baja: con 4,85 GB y ejecucion 100% en VRAM en una RTX 4050 de 6 GB, permite autocompletado y generacion de funciones Python/C++ a 35,8 t/s sin depender de la nube, adecuado para entornos con GPU limitada.
- Revisión de codigo y generacion de tests en CI local: el 78,0% en HumanEval y la retencion de expertos de ingenieria de software lo hacen util para generar casos de prueba y parchear funciones en pipelines de integracion que corren en estaciones de trabajo con GPU consumer.
- Prototipado de agentes de codigo offline: al caber integramente en VRAM, se puede desplegar con llama.cpp u Ollama en un portatil y encadenar llamadas multi-turno sin latencia de red, util para demos y entornos air-gapped.
- Educacion y ensenanza de programacion: generacion de explicaciones de codigo y ejemplos practicos en hardware asequible, con la advertencia de evitar ejercicios aritmeticos por la debilidad en calculo.
- Procesamiento de documentos tecnicos con contexto medio: la variante 56exp-Blended soporta 16.384 tokens en 4,39 GB, suficiente para resumir y responder preguntas sobre ficheros de codigo o documentacion de sistemas de tamano moderado.
- Desarrollo de plugins y herramientas CLI: integracion via llama.cpp en scripts de terminal para transformar fragmentos de codigo, renombrar simbolos o generar documentacion tecnica en local.
- Evaluacion comparativa de tecnicas de poda: sirve como referencia reproducible para investigadores que quieran medir el impacto de MAPLE frente a cuantizacion pura sobre el mismo hardware.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA GeForce RTX 4050 6 GB Laptop (6.141 MiB VRAM, bus de 96 bits, 192 GB/s, 50 W TGP) con llama.cpp b12774+, Flash Attention y CUDA 12.4.

| Modelo / variante | Tamano | Offload GPU | pp512 (t/s) | tg128 (t/s) | HumanEval@50 | GSM8K@50 | WikiText-2 PPL |
|---|---|---|---|---|---|---|---|
| Inkling 2 Mini BF16 (upstream) | ~53 GB | 0% | solo cluster | solo cluster | no reportado (79,2% SWE-v) | no reportado (84,5% ARC-v1) | no reportado |
| Unsloth UD-IQ3_XXS (sin podar) | 11,66 GB | 18/49 capas | 12,36 ± 0,59 | 3,38 ± 0,51 | no ejecutado | no ejecutado | no ejecutado |
| Unsloth UD-IQ2_XXS (sin podar) | 8,49 GB | 14/49 capas | 83,04 ± 0,50 | 12,13 ± 0,84 | no ejecutado | no ejecutado | no ejecutado |
| MAPLE 44exp-IQ3_XXS (control ingenuo) | 4,89 GB | 49/49 | no medido | no medido | 0,0% (0/25) | 0,0% (0/25) | no medido |
| MAPLE 64exp-Work IQ2_XXS (flagship) | 4,85 GB | 49/49 | 546,41 ± 1,94 | 35,83 ± 1,17 | 78,0% (39/50) | 22,0% (11/50) | 30,006 ± 0,876 (40ch) |
| MAPLE 56exp-Blended IQ2_XXS (16k) | 4,39 GB | 49/49 | 550,04 ± 1,34 | 36,08 ± 0,13 | 60,0% (30/50) | 14,0% (7/50) | 26,94 ± 0,77 (40ch) |

Aceleracion de la variante flagship frente al base sin podar: 44,2x en prompt processing y 10,6x en generacion respecto a UD-IQ3_XXS; 6,6x y 2,95x respecto a UD-IQ2_XXS. El modelo base reporta 79,2% en SWE-v y 84,5% en ARC-v1 segun la model card, sin resultados publicados de HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada: 4.400 MiB de pico para la variante 64exp-Work y 4.020 MiB para la 56exp-Blended, ambas con KV cache en Q8_0.
- GPU objetivo: NVIDIA GeForce RTX 4050 y 3050 Laptop GPU de 6 GB; cualquier GPU con al menos 5 GB libres de VRAM.
- Cabe en GPU consumer: si, en RTX 3050/4050 de 6 GB, y con margen en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores.
- GPU de centro de datos: no necesarias; el modelo esta disenado para evitar offload a CPU. A100/H100 solo aportarian mayor throughput, no son requisito.
- Despliegue: llama.cpp (build b12774 o superior con Flash Attention) y Ollama; endpoints compatibles segun los tags.
- Throughput medido: 35,83 t/s de generacion y 546,41 t/s de prompt processing en RTX 4050 Laptop; la variante 56exp rinde 36,08 t/s y 550,04 t/s.
- Nota: el rendimiento depende criticamente de que el 100% de las capas quede en VRAM; con offload parcial el throughput cae a 3,38-12,13 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling 2 Mini MAPLE 64exp (este) | 18,8B totales, 3,4B activos | 8.192 | 78,0% | 22,0% | Apache 2.0 | GGUF IQ2_XXS, 4,85 GB |
| Inkling 2 Mini MAPLE 56exp | 17,4B totales, 3,4B activos | 16.384 | 60,0% | 14,0% | Apache 2.0 | GGUF IQ2_XXS, 4,39 GB |
| Inkling 2 Mini UD-IQ2_XXS (sin podar) | 26,4B totales, 3,4B activos | no disponible | no ejecutado (offload) | no ejecutado (offload) | Apache 2.0 | GGUF, 8,49 GB |
| Inkling 2 Mini BF16 (upstream) | 26,4B totales, 3,4B activos | no disponible | no reportado | no reportado | Apache 2.0 | Safetensors, ~53 GB |

No se dispone en la informacion proporcionada de comparativas con modelos de otros desarrolladores del mismo rango de tamano; los unicos puntos de comparacion documentados son las cuantizaciones sin podar del propio modelo base.

## Limitaciones y advertencias

- Aritmetica degradada: la poda elimina expertos de calculo numerico; GSM8K cae al 22,0% (flagship) y 14,0% (56exp). No usar para tareas financieras, contables o de calculo multi-paso.
- Perplejidad elevada: WikiText-2 de 30,006 en el flagship y 26,94 en el 56exp indican mayor probabilidad de texto incoherente o alucinaciones que el modelo base.
- Poda irreversible: los expertos eliminados no se recuperan; el checkpoint no es convertible de vuelta al modelo completo.
- Sensibilidad a la configuracion: la poda ingenua a 44 expertos colapsa el bucle y produce 0,0% en HumanEval y GSM8K; usar exclusivamente las variantes publicadas.
- Dependencia de Flash Attention y de builds recientes de llama.cpp (b12774+); versiones antiguas pueden no soportar el modelo o degradar el rendimiento.
- Requisito estricto de VRAM: con offload parcial el throughput cae de 35,8 t/s a 3,38-12,13 t/s, lo que hace inviable el uso interactivo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base thinkingmachines/Inkling-2-Mini, no evaluados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la calidad del codigo generado.
- Solo se publica cuantizacion IQ2_XXS; no hay opciones de mayor precision en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper de MAPLE: no disponible en la informacion proporcionada
- Blog o demo oficial: no disponible en la informacion proporcionada
