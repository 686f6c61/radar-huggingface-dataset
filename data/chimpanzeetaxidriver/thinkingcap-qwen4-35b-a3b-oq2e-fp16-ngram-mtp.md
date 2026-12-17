# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp es una cuantizacion mixta de un modelo Qwen4 de arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos segun la nomenclatura A3B) realizada por el usuario chimpanzeetaxidriver con la herramienta oQ (oMLX v0.8.6rc2). El checkpoint esta orientado a ejecucion en Apple Silicon mediante MLX y combina precisiones de 2, 4, 8 y 16 bits por tensor, ademas de una gran tabla de embeddings N-gram y una cabeza MTP (multi-token prediction).

El resultado es un checkpoint de 56,3 GB en disco (52,46 GiB) con un promedio efectivo de 7,930 bits por peso sobre el total, o 3,382 bits por peso si se excluye la tabla de embeddings N-gram. La parte de lenguaje ocupa solo 12,187 GiB, mientras que la tabla N-gram concentra 38,148 GiB. Esta distribucion busca mantener el cuerpo del modelo en precision muy baja (mayoritariamente 2 bits afines con grupo 64) para reducir el coste de inferencia, a costa de un componente auxiliar de embeddings de gran tamano.

El modelo es relevante para desarrolladores que quieran probar inferencia MoE de gran tamano en hardware Apple con memoria unificada, usando decodificacion especulativa mediante la cabeza MTP y un mecanismo de N-gram embeddings. No hay informacion publicada sobre el modelo base, su entrenamiento ni su licencia en la ficha disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje; 20,480B en embeddings N-gram; 0,447B en vision; 0,859B en cabeza MTP) |
| Parametros activos | 3B segun la nomenclatura A3B del nombre (no verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

Distribucion de bits por componente (datos de la model card):

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35,038B | 13,086 GB / 12,187 GiB |
| Embeddings N-gram | 20,480B | 40,961 GB / 38,148 GiB |
| Vision | 0,447B | 1,786 GB / 1,664 GiB |
| Cabeza MTP | 0,859B | 0,492 GB / 0,458 GiB |
| Total | 56,823B | 56,324 GB / 52,456 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) etiquetado como `qwen4_moe`, con 35.038B de pesos logicos en el cuerpo de lenguaje y 3B de parametros activos por token segun la nomenclatura del nombre. Sobre ese cuerpo se anaden tres componentes: una tabla de embeddings N-gram de 20,480B de pesos logicos (que ocupa 38,148 GiB, la mayor parte del checkpoint), una cabeza MTP de 0,859B para prediccion multi-token y un modulo de vision de 0,447B en FP32.

La cuantizacion se ha realizado con oQ de oMLX v0.8.6rc2 en modo mixto: 32,212B de pesos (56,688 %) quedan en affine 2-bit con grupo 64 (2,50 bits efectivos por peso), 0,842B en 4-bit grupo 64, 2,689B en 8-bit grupo 64, 0,129B en 8-bit grupo 128 y 20,504B en FP16 (36,083 %), que corresponden fundamentalmente a la tabla N-gram. Los pesos FP32 (0,447B) coinciden con el modulo de vision. El promedio efectivo es de 3,382 bits por peso excluyendo la tabla N-gram y 7,930 bits por peso en el checkpoint completo.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineamiento (RLHF/DPO) ni las innovaciones del modelo base. La unica innovacion documentada en esta ficha es la propia receta de cuantizacion mixta y la inclusion de la cabeza MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con 3B de parametros activos.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B en FP32, por lo que se espera soporte multimodal imagen-texto (no confirmado en la ficha).
- Decodificacion especulativa mediante la cabeza MTP (multi-token prediction), que permite proponer varios tokens por paso y validarlos con el modelo principal.
- Recuperacion de contexto mediante la tabla de embeddings N-gram, que actua como memoria de asociaciones de secuencias.
- Cuantizacion mixta optimizada para Apple Silicon mediante MLX, con pesos en 2, 4, 8 y 16 bits.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint esta en formato MLX y su cuerpo de lenguaje ocupa solo 12,187 GiB, por lo que un Mac Studio o MacBook Pro con 64 GB o mas puede cargar el modelo completo (52,46 GiB) y ejecutar generacion de texto sin GPU dedicada.
- Prototipado de decodificacion especulativa: la cabeza MTP de 0,859B permite experimentar con tecnicas de prediccion multi-token para reducir la latencia por token en comparacion con la decodificacion autoregresiva clasica.
- Evaluacion de cuantizacion agresiva a 2 bits: util para investigadores que quieran medir la perdida de calidad de un MoE de 35B al comprimir el 56,7 % de los pesos a 2,50 bits efectivos, manteniendo el resto en 8 y 16 bits.
- Recuperacion de contexto mediante N-gram embeddings: la tabla de 20,480B de pesos logicos puede emplearse en tareas de completado o recuperacion de patrones frecuentes, aunque su coste en memoria (38,148 GiB) condiciona el despliegue.
- Experimentos de vision-lenguaje: el modulo de vision en FP32 permite probar tareas de descripcion de imagenes o VQA en local, siempre que el modelo base Qwen4 soporte dicha modalidad.
- Investigacion sobre recetas de cuantizacion mixta: la distribucion detallada por tensor y grupo sirve como referencia reproducible para disenar esquemas de cuantizacion por capas en modelos MoE.
- Despliegue en pipelines de investigacion sin conectividad: al ejecutarse con MLX en local, el modelo puede integrarse en cuadernos y scripts de analisis sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: el checkpoint completo ocupa 52,456 GiB en disco; se necesita al menos esa cantidad de memoria unificada para cargarlo integro en MLX, mas margen para la cache KV y el contexto.
- El cuerpo de lenguaje ocupa 12,187 GiB, pero la tabla N-gram (38,148 GiB) domina el consumo; sin ella el modelo cabria en equipos de 16-24 GB, pero la ficha no documenta una variante sin N-gram.
- GPU recomendadas: no disponibles para este checkpoint, que esta orientado a Apple Silicon (MLX). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en GPUs NVIDIA de 24 GB con el checkpoint completo; en Apple Silicon se requiere un equipo con 64 GB de memoria unificada o superior.
- Opciones de despliegue: MLX (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La ficha no proporciona datos de rendimiento ni referencias a modelos comparables, y el modelo base Qwen4 no esta documentado en la informacion suministrada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en el 56,7 % de los pesos (2,50 bits efectivos) puede degradar de forma notable la calidad respecto al modelo original en tareas de razonamiento y codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- La tabla N-gram de 20,480B de pesos logicos ocupa 38,148 GiB, lo que hace inviable el despliegue en equipos con menos de 64 GB de memoria unificada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se conoce la ventana maxima ni el coste de la cache KV.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- El checkpoint esta vinculado a MLX, por lo que no es directamente portable a entornos CUDA sin conversion previa.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en 2026-12-17; se trata de un artefacto reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
