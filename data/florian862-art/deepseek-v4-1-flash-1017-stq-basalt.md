# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es un paquete cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1017 (desarrollado originalmente por DeepSeek), publicado por el usuario florian862-art y empaquetado para el motor de inferencia Basalt. Se trata de una cuantización STQ (Structured Trellis Quantization, formato PAIR1 v8) que aplica codificación trellis sobre bloques de pesos rotados con Hadamard, asignación de bits mixta por experto y compensación de error sensible a activaciones, con el objetivo de reducir el peso de los expertos de un modelo MoE multimodal hasta niveles de 1,75–2,75 bits por peso sin degradar la calidad de forma proporcional.

El modelo base es un transformer MoE multimodal con capacidad image-text-to-text, orientado a inglés y chino. La relevancia de este paquete concreto reside en que permite ejecutar un modelo MoE de gran tamaño en estaciones de trabajo con 128, 192 o 256 GB de RAM (por ejemplo, dos RTX 5070 Ti de 16 GiB más 192 GiB de DDR5) con 0 % de derrame a SSD, algo inviable con cuantizaciones GGUF convencionales según los datos del autor.

El repositorio ocupa 912,9 GB, tiene licencia MIT, más de 250 000 descargas y requiere Basalt v0.7.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE; se mencionan 384 expertos en el orden canónico del router) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ PAIR1 v8: STQ-2.750bpw, STQ-1.75bpw-Q8Trunk, STQ-FullLoopCoda (contenedor Q8_0 para tronco y CUDA/PC) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Contenedor nativo Basalt (STQ-Trellis), no compatible con GGUF ni safetensors estándar |
| Tamano del repositorio | 912,9 GB |
| Libreria | basalt |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Descargas / likes | 250.360 / 8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto y salida texto. El paquete no incluye información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica del paquete es la cuantización STQ PAIR1: codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de precisión mixta por experto (más bits para expertos de alto impacto, menos para expertos fríos) y compensación de error sensible a activaciones. El autor afirma que este esquema opera cerca del límite teórico de compresión de Shannon y lo compara con códecs de vídeo (AV1 frente a MPEG-2). Además, el paquete integra kernels de decodificación optimizados manualmente en CUDA y AVX2, multi-GPU con modo peer y gestión de niveles de VRAM, todo fusionado en Basalt upstream (PRs #1793, #1887, #2215 y #2422). La variante STQ-2.750bpw se cuantiza directamente desde los pesos oficiales del modelo base; las variantes STQ-1.75bpw-Q8Trunk y STQ-FullLoopCoda trasplantan expertos STQ calibrados creados por el usuario beamster dentro del contenedor Q8_0 de Basalt sin recuantización.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento multi-turno y en bucle: la variante STQ-FullLoopCoda reporta razonamiento en bucle estable con T=2 y T=3.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante DSpark con expertos borrador (draft experts) configurables.
- Soporte de cuantización de KV cache en fp8 (`--kv fp8`).
- Soporte multi-GPU en modos split y peer.
- No se dispone de información sobre tool calling, function calling, uso de agentes o modo de pensamiento explícito (etiquetas think) en la documentación proporcionada.

## Casos de uso

- Inferencia local de un modelo MoE multimodal en estaciones de trabajo: con las variantes de 121–146 GiB activos y 0 % de derrame, el modelo puede ejecutarse íntegramente en VRAM más DDR5 en equipos con 128–192 GiB de RAM, sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes y texto en inglés o chino: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Asistentes conversacionales multi-turno: el razonamiento en bucle estable (T=2/T=3 en FullLoopCoda) lo hace adecuado para diálogos con cadenas de razonamiento largas, aunque la longitud de contexto no está documentada.
- Evaluación de cuantizaciones en investigación: el paquete incluye métricas KLD-100 y PPL frente a referencias BF16, útil para estudiar el compromiso entre tasa de bits y calidad en modelos MoE.
- Despliegue en clústeres de GPU de consumo: con dos RTX 5070 Ti de 16 GiB y modo split se alcanzan 134,9 tok/s en generación estructurada y 1.979 tok/s en prefill de 16 384 tokens, cifras suficientes para prototipado y uso interactivo.
- Integración en pipelines de inferencia Basalt: al estar soportado nativamente desde Basalt v0.7.2+, puede incorporarse a flujos existentes basados en este motor con decodificación especulativa y KV fp8.
- Ajuste de precisión por experto: la asignación mixta de bits permite experimentar con presupuestos de memoria (128, 192 o 256 GB) según el hardware disponible.

## Benchmarks y rendimiento

Datos medidos por el autor en 2× RTX 5070 Ti 16 GiB, Intel Core Ultra 7 270K Plus y 192 GiB DDR5, modo split, KV fp8, 32 expertos borrador, DSpark activado. KLD-100 medido con `basalt-bench --kld 100` (T=1, 25 500 filas) frente a referencia BF16 con PPL 2,7314.

| Variante | Memoria activa | Derrame | KLD-100 | PPL | Velocidad struct | Prefill pp16384 | Comparación |
|---|---|---|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk | 121,0 GiB | 0 % | 0,2153 | no disponible | 134,9 tok/s | 1.979 tok/s | −10,6 % KLD y +45 % velocidad frente a UD-IQ2_XXS (161,4 GiB, KLD 0,2408, 93 tok/s) |
| STQ-FullLoopCoda | 145,6 GiB | 0 % | no disponible | 2,733 | 111,2 tok/s | no disponible | Equipara a UD-Q2_K_XL (~193 GiB, PPL 2,738) con 47,4 GiB menos y +33,7 % velocidad (83,2 tok/s) |
| STQ-2.750bpw (v1) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Marcada como experimental, validación en curso |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: las variantes activas requieren entre 121,0 GiB (STQ-1.75bpw-Q8Trunk) y 145,6 GiB (STQ-FullLoopCoda); el autor ofrece ediciones para estaciones de 128, 192 y 256 GB.
- GPU recomendadas: el autor demuestra el funcionamiento con 2× RTX 5070 Ti de 16 GiB en modo split; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- GPU de consumo: sí, cabe en configuraciones de dos GPU de consumo de 16 GiB combinadas con DDR5 abundante (192 GiB en las pruebas).
- Despliegue: exclusivamente mediante Basalt v0.7.2 o superior (contenedor STQ-Trellis nativo); las versiones anteriores a v0.7.1 no pueden cargar estos archivos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134,9 tok/s (generación estructurada) y 1.979 tok/s (prefill de 16 384 tokens) con STQ-1.75bpw-Q8Trunk; 111,2 tok/s con STQ-FullLoopCoda, en el hardware de prueba indicado.
- Parámetros de ejecución de referencia: `--gpu 1,0 --gpu-mode split --kv fp8 --draft-experts 32 --pool-workers 20 --vram-reserve-mib 256 --split-peer-fetch 8`.

## Comparativa con modelos similares

| Modelo | Formato | Memoria activa | KLD-100 | PPL | Velocidad struct | Licencia |
|---|---|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk (este paquete) | Basalt STQ | 121,0 GiB | 0,2153 | no disponible | 134,9 tok/s | MIT |
| STQ-FullLoopCoda (este paquete) | Basalt STQ | 145,6 GiB | no disponible | 2,733 | 111,2 tok/s | MIT |
| UD-IQ2_XXS (GGUF) | GGUF | 161,4 GiB | 0,2408 | no disponible | 93 tok/s | no disponible |
| UD-Q2_K_XL (GGUF) | GGUF | ~193 GiB | no disponible | 2,738 | 83,2 tok/s | no disponible |

La comparativa se limita a las cuantizaciones GGUF del mismo modelo base citadas por el autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La variante STQ-2.750bpw (v1) está marcada como experimental y con validación en curso; no se recomienda para producción.
- Los archivos solo cargan en Basalt v0.7.2 o superior; builds anteriores fallan al cargarlos.
- El formato STQ-Trellis no es compatible con el ecosistema GGUF, llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- Los benchmarks publicados son mediciones del autor en un único hardware (2× RTX 5070 Ti + 192 GiB DDR5) y con parámetros de ejecución concretos; no hay validación independiente de las cifras de KLD, PPL o velocidad.
- Idiomas limitados a inglés y chino; no hay datos sobre rendimiento en castellano.
- No se dispone de información sobre sesgos, tasas de alucinación ni longitud de contexto efectiva.
- El repositorio ocupa 912,9 GB, lo que exige almacenamiento considerable para descarga y despliegue.
- La licencia MIT del paquete no aclara las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1017; conviene verificar la licencia del modelo original antes de uso comercial.
- El número de likes (8) frente a las descargas (250 360) indica poca validación comunitaria directa de este repositorio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1793 (STQ v8): https://github.com/jesdga95/basalt/pull/1793
- PR #1887: https://github.com/jesdga95/basalt/pull/1887
- PR #2215 (multi-GPU peer): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (AVX2 wide-decode): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor a Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Proyecto Sushi (beamivalice): https://github.com/beamivalice/sushi
- Perfil de beamster: https://huggingface.co/beamster
- Perfil de giveen: https://github.com/giveen
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
