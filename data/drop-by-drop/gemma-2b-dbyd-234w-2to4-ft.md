# Drop-by-Drop/gemma-2b-DbyD-234W-2to4-FT

## Resumen

`gemma-2b-DbyD-234W-2to4-FT` es un checkpoint cuantizado del modelo base `google/gemma-2b` (1.517.526.016 parametros) desarrollado por el grupo Drop-by-Drop, vinculado al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). A diferencia de una cuantizacion estandar a una precision fija, este checkpoint implementa cuantizacion any-precision: un unico conjunto de pesos puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar el modelo.

El metodo combina cuatro codebooks aditivos con codigos de 8 bits, agrupacion de 8 pesos, rotacion Block-Hadamard (bloque 256 con signos aleatorios), calibracion por capas sobre WikiText-2 y un ajuste fino con perdida KL tipo Matryoshka sobre 2, 3 y 4 bits. El resultado es un modelo de generacion de texto en formato safetensors (repo de 2,1 GB) que permite ajustar el compromiso calidad/memoria en produccion segun la VRAM disponible. Es relevante ahora porque propone una alternativa a los esquemas de cuantizacion de precision fija (GPTQ, AWQ) para despliegue flexible en entornos con restricciones de memoria variables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-2b`) |
| Parametros totales | 1.517.526.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (contexto usado en la evaluacion del checkpoint) |
| Tipos de cuantizacion | Any-precision: 2, 3 o 4 bits por peso en un mismo checkpoint (codebooks aditivos, codigos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (carga mediante codigo externo `load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2b`, un transformer decoder-only de 2B parametros. Sobre esos pesos se aplica el esquema Drop-by-Drop: cuatro codebooks aditivos con codigos de 8 bits que representan grupos de 8 pesos, precedidos de una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para distribuir la energia de los pesos y reducir el error de cuantizacion. La calibracion se realiza por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens).

Tras la calibracion se aplica un ajuste fino con perdida KL tipo Matryoshka de forma conjunta a 2, 3 y 4 bits, lo que permite que las representaciones de menor precision sean prefijos coherentes de las de mayor precision. No se indica en la informacion disponible si el modelo base fue entrenado con RLHF, DPO u otros metodos de alineamiento; esa informacion corresponde al modelo original de Google y no se detalla aqui. La innovacion tecnica destacable es la capacidad de cambiar el bitwidth en tiempo de ejecucion (`model.set_bits(2)`) sin recargar los pesos.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento y respuesta a instrucciones heredados de `google/gemma-2b`.
- Ajuste dinamico de precision entre 2, 3 y 4 bits por peso en un mismo checkpoint, con cambio en caliente sin recargar.
- Inferencia con contexto de hasta 4096 tokens.
- Compatible con el pipeline `text-generation` de transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs consumer con VRAM limitada: cargando el checkpoint a 3 o 4 bits se reduce la huella de memoria respecto a FP16, permitiendo ejecutar un modelo de 1,5B parametros en tarjetas de gama media sin recuantizar.
- Servicios con presupuesto de memoria variable: el mismo checkpoint puede servir peticiones en modo 4 bits cuando hay holgura de VRAM y degradar a 2 o 3 bits bajo presion de memoria, cambiando con `set_bits` sin recargar pesos.
- Evaluacion comparativa de metodos de cuantizacion: util como referencia reproducible para investigadores que comparan esquemas any-precision frente a GPTQ/AWQ sobre el mismo modelo base.
- Generacion de texto en entornos de investigacion con requisitos de reproducibilidad: el checkpoint y el codigo de carga estan publicados junto al paper, facilitando replicar los resultados de perplejidad en WikiText-2 y C4.
- Prototipado de aplicaciones de chat o completado en local: al ser un modelo de 1,5B parametros cuantizado, es viable en estaciones de trabajo sin GPUs de datacenter.
- Integracion en pipelines de transformers/TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten servirlo con infraestructura estandar de Hugging Face, aunque requiere el cargador `load_dbyd` del repositorio GitHub.

## Benchmarks y rendimiento

Perplejidad del checkpoint (menor es mejor), contexto 4096, segun la model card (una sola ejecucion):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8,34 | 11,57 |
| 4 | 4,01 | 8,79 | 12,40 |
| 3 | 3,01 | 10,15 | 14,30 |
| 2 | 2,01 | 18,35 | 25,78 |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB de pesos en el repo (formato safetensors con codigos de 8 bits); el consumo efectivo depende del bitwidth activo (2, 3 o 4 bits) y de la KV cache para contexto de hasta 4096 tokens.
- GPU recomendadas: cualquier GPU CUDA con al menos ~4 GB de VRAM para modo 2-3 bits; el codigo de carga usa `device="cuda"`.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060/4060 o superiores, especialmente en modos de 2 y 3 bits.
- Opciones de despliegue: transformers con el cargador `load_dbyd` del repositorio GitHub `liza-babaoglu/Drop-by-Drop`; compatible con text-generation-inference y endpoints compatibles segun los tags. No se menciona soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-2b-DbyD-234W-2to4-FT | 1,52B | 4096 | 2/3/4 bits any-precision | Gemma Terms of Use | Hugging Face + GitHub |
| google/gemma-2b (base) | 2B | 8192 (segun modelo original) | FP16/BF16 | Gemma Terms of Use | Hugging Face |
| Cuantizaciones estandar de gemma-2b (GPTQ/AWQ, 4 bits) | 2B | segun base | 4 bits fijos | Gemma Terms of Use | Hugging Face |

La ventaja diferencial del checkpoint DbyD es la precision conmutable en un mismo archivo; las cuantizaciones GPTQ/AWQ habituales fijan un unico bitwidth y requieren checkpoints separados para cada precision. No se dispone de datos comparativos de rendimiento frente a esos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada se basa en una unica ejecucion de perplejidad; no hay benchmarks de tareas downstream en la informacion disponible.
- A 2 bits la degradacion es notable (WikiText-2 pasa de 8,34 a 18,35), por lo que 2 bits no es recomendable para aplicaciones sensibles a la calidad.
- Sesgos conocidos: heredados de `google/gemma-2b`; no se documentan analisis especificos de sesgo en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier LLM de 1,5B parametros; la cuantizacion puede incrementarlo a bajas precisiones.
- Restricciones de licencia: sujeta a Gemma Terms of Use; el uso comercial requiere cumplir dichos terminos. Los pesos fueron modificados por cuantizacion.
- Requiere codigo externo (`load_dbyd` del repositorio GitHub) para cargar el checkpoint; no funciona con `AutoModelForCausalLM.from_pretrained` estandar.
- Idiomas soportados no documentados en la ficha; verificar contra la model card de `google/gemma-2b`.
- El checkpoint esta etiquetado como 8-bit en los tags del Hub (codigos de 8 bits de los codebooks), lo que puede confundirse con la precision efectiva de 2-4 bits por peso.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/google/gemma-2b
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
