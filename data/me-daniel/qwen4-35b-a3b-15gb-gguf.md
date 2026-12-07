# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token. El repositorio analizado, Me-Daniel/Qwen4-35B-A3B-15GB-GGUF, es una cuantizacion GGUF de terceros creada por el usuario Me-Daniel, pensada para ejecutar el modelo en GPUs de consumo y equipos Apple Silicon con memoria unificada limitada.

La aportacion principal de esta cuantizacion es la tecnica que el autor denomina DMix: una asignacion no uniforme de bits por tensor, calibrada con imatrix y construida a partir de los tensores ajustados de Unsloth, que busca minimizar la divergencia KL respecto al modelo original en BF16. El autor reporta que sus archivos quedan entre un 2,7 % y un 3,6 % mas cerca del original que los de Unsloth con el mismo consumo de VRAM.

El modelo incorpora una tabla de n-gramas de 20 mil millones de parametros (11,5 GB) que llama.cpp lee desde el SSD mediante memory mapping, lo que permite mantener en GPU solo las 40 capas del transformer (14,3 GB en la variante de 15 GB). Esta arquitectura hibrida de atencion (una capa de atencion dispersa cada cuatro, el resto atencion lineal) y el uso de la tabla externa son los elementos mas distintivos de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (1 de cada 4 capas con atencion dispersa, 30 con atencion lineal) y tabla de n-gramas externa de 20B parametros |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); nominalmente 35B en el transformer mas 20B en la tabla de n-gramas |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | 32K tokens (16K en configuraciones con memoria ajustada) |
| Tipos de cuantizacion | GGUF DMix en tres tamanos: IQ1_S (9,7 GB), IQ2_M (15 GB), IQ4_XS (20 GB); KV cache opcional en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos: pesos GPU y tabla de n-gramas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros nominales y unos 3B activos. La innovacion estructural mas relevante es la atencion hibrida: de las 40 capas, una de cada cuatro emplea atencion dispersa y las otras 30 usan atencion lineal, lo que reduce el coste computacional y de memoria del KV cache en contextos largos. Ademas, el modelo incorpora una tabla de n-gramas de 20B parametros (11,5 GB en el archivo GGUF) que actua como memoria externa y que llama.cpp lee desde disco mediante memory mapping, manteniendola fuera de la VRAM.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO): no disponible. Lo que si documenta el autor de la cuantizacion es el proceso de cuantizacion: parte de los tensores ya ajustados de Unsloth, aplica calibracion con imatrix y redistribuye los bits segun mediciones de impacto, generando lo que llama DMix. El autor reporta que el archivo de 15 GB queda un 3,6 % mas cerca del original en divergencia KL que UD-IQ2_M de Unsloth (intervalo del 2,5 % al 4,8 %), con mejoras del 6,1 % en codigo, 2,6 % en libros y 2,0 % en Wikipedia. En HumanEval, el archivo de 15 GB obtiene 96,3 % de pass@1 frente a valores cercanos del competidor, mientras que el de 9,7 GB baja al 90,2 % (frente al 90,9 % de UD-IQ1_S).

## Capacidades

- Generacion de texto conversacional multi-turno, con modo thinking activado por defecto y muestreo recomendado por Qwen (temperatura 1.0, top-p 0.95, top-k 20).
- Razonamiento y resolucion de problemas en varios pasos, incluyendo cadenas de pensamiento con etiquetas think.
- Generacion de codigo: el autor reporta 96,3 % de pass@1 en HumanEval con la variante de 15 GB.
- Soporte de tool calling y function calling, con plantilla Jinja habilitada mediante `--jinja` en llama.cpp.
- Capacidades de agente y razonamiento multi-paso, segun la model card del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de 16 GB: la variante de 15 GB ofrece 96,3 % en HumanEval y cabe en una RTX 4090 o similar con contexto de 32K, lo que permite autocompletado y refactorizacion sin enviar codigo a la nube.
- Agentes autonomos con tool calling: el soporte de function calling via plantilla Jinja y el modo thinking permiten construir pipelines de agentes que encadenan busquedas, ejecucion de codigo y sintesis de resultados en una sola sesion.
- Atencion al cliente automatizada: los 32K tokens de contexto admiten conversaciones largas con historial extenso y documentos de referencia, y el bajo numero de parametros activos (3B) reduce el coste por token en despliegues con concurrencia.
- Procesamiento de documentos largos en equipos Apple Silicon: con 24 GB de memoria unificada, la variante de 15 GB permite resumir y extraer informacion de contratos o informes de decenas de paginas sin GPU dedicada.
- Inferencia en estaciones de trabajo con una sola GPU de 24 GB: la variante de 20 GB (IQ4_XS) ocupa 20,0 de 24 GiB y ofrece la mayor fidelidad al original, adecuada para tareas de generacion creativa o traduccion donde la calidad importa mas que la latencia.
- Despliegue en portatiles con 16 GB de RAM unificada: la variante de 9,7 GB, aunque con menor calidad (90,2 % en HumanEval), permite prototipado y pruebas de concepto en un MacBook sin infraestructura adicional.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar los tres tamanos DMix frente a sus equivalentes de Unsloth para estudiar el impacto de la asignacion de bits en divergencia KL y tareas downstream.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la comparativa de cuantizaciones del autor, no del modelo base frente a otros modelos.

| Metrica | DMix 9,7 GB | UD-IQ1_S | DMix 15 GB | UD-IQ2_M | DMix 20 GB | UD-IQ4_XS |
|---|---|---|---|---|---|---|
| VRAM GPU | 8,96 GB | 8,97 GB | 14,30 GB | 14,31 GB | 19,56 GB | 19,56 GB |
| Divergencia KL (3 areas) | 3,2 % menor | referencia | 3,6 % menor | referencia | 2,7 % menor | referencia |
| Contexto largo (16K) | 2 % menor | referencia | 2 % menor | referencia | 1 % menor (ruido) | referencia |
| HumanEval pass@1 | 90,2 % | 90,9 % | 96,3 % | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo base (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: 9,9 GiB para el archivo de 9,7 GB, 15,1 GiB para el de 15 GB y 20,0 GiB para el de 20 GB (pesos mas KV cache y buffers, medidos con llama.cpp en CUDA y Mac).
- GPU recomendadas: RTX 3080 (10 GB) con el archivo de 9,7 GB y contexto de 16K moviendo las ultimas cuatro capas de expertos a CPU; RTX 4080/4090 (16 GB) con el archivo de 15 GB; RTX 3090/4090 (24 GB) con el archivo de 20 GB.
- Apple Silicon: Mac de 16 GB con el archivo de 9,7 GB (unos 9,4 de 10,7 GiB); Mac de 24 GB con el de 15 GB (14,4 de 16 GiB); Mac de 32 GB con el de 20 GB (unos 19,3 de 21,3 GiB).
- Ajustes para memoria escasa: el flag `-ot` mueve los expertos de las ultimas cuatro capas a CPU y ahorra 0,8 GiB (archivo de 9,7 GB) o 1,2 GiB (archivo de 15 GB); reducir el contexto a 16K ahorra 0,4 GiB; KV cache en q8_0 ahorra unos 340 MiB a 32K sin deriva medible.
- Despliegue: llama.cpp (version b12973 o posterior, con soporte Qwen4) mediante `llama-server`; compatible con endpoints OpenAI. No se mencionan vLLM, TGI ni Ollama en la documentacion.
- Latencia y throughput: el autor indica que la primera peticion es mas lenta mientras el sistema cachea filas de la tabla desde el SSD, y que mover capas a CPU ralentiza el modelo en una cantidad no medida. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix, este repo) | 35B MoE, 3B activos, tabla n-gramas 20B | 32K | Apache 2.0 | GGUF en HF | Cuantizacion de terceros con asignacion DMix |
| Qwen4-35B-A3B (Unsloth UD) | 35B MoE, 3B activos | 32K | Apache 2.0 | GGUF en HF | Referencia de comparacion; 3,6 % mas lejos del original en KL segun el autor |
| Inkling 2 Mini (Me-Daniel) | no disponible | no disponible | no disponible | GGUF 8,9 GB | Alternativa recomendada por el autor para Macs de 16 GB |
| MiniCPM5-15B-A2.5B (Me-Daniel) | 15B MoE, 2,5B activos | no disponible | no disponible | GGUF 8,1 GB | Alternativa para GPUs de 10 GB; unos 8,6 GiB a 32K |

## Limitaciones y advertencias

- La cuantizacion IQ1_S (9,7 GB) degrada notablemente la calidad: el autor reporta una deriva 2,6 veces mayor que el archivo de 15 GB y una caida de HumanEval del 96 % al 90 %.
- La tabla de n-gramas se lee desde el SSD; la primera peticion es mas lenta hasta que el sistema la cachea, y desactivar el memory mapping (`--no-mmap`) cargaria los 11,5 GB en RAM.
- En Macs, la GPU solo recibe parte de la memoria unificada por defecto; ampliarla requiere `sudo sysctl iogpu.wired_limit_mb` y deja poco margen para el resto del sistema.
- Mover capas de expertos a CPU con `-ot` reduce la VRAM pero ralentiza el modelo en una cantidad no cuantificada por el autor.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B, no detallados aqui.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo cuantizado.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no soportan Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa para Mac de 16 GB (Inkling 2 Mini): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Alternativa para GPU de 10 GB (MiniCPM5-15B-A2.5B): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
