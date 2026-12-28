# crponcelet/NemoChonk-GGUF-41B-203E-NVFP4

## Resumen

NemoChonk-GGUF-41B-203E-NVFP4 es una conversion a formato GGUF de un modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) al que se le ha practicado un recorte de expertos: de los 512 expertos originales de la mezcla se conservan 203, lo que reduce el modelo de 95B a 40.732.185.899 parametros totales. El autor de la conversion y del pruning es el usuario de Hugging Face crponcelet, en un trabajo independiente no afiliado a Mistral ni a NVIDIA. La arquitectura subyacente es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision (pipeline image-text-to-text), tool calling y una ventana de contexto de 256.000 tokens.

La relevancia practica del modelo esta en que cabe en una unica GPU de 32 GB: el archivo GGUF principal ocupa 26,6 GB y, con los 256k tokens de contexto llenos mas una imagen, el pico de memoria medido es de 29,8 GiB sin MTP y de 31,6 GiB con el borrador MTP. Los pesos de los expertos se copian bit a bit desde la version NVFP4 para vLLM sin recomprimir, y el resto de capas lineales se convierte de FP8 a Q8_0 con aproximadamente un 0,55% de error relativo en las tres capas medidas.

Es un lanzamiento experimental pensado para entusiastas de IA local, desarrolladores e investigadores que quieran probar, estudiar o mejorar el pruning de expertos en llama.cpp. El propio autor advierte de que el recuerdo de datos factuales es debil y de que el modelo no debe usarse para decisiones medicas, legales, financieras o de seguridad, ni para agentes desatendidos. Solo se ha probado en una RTX PRO 6000, no en RTX 5090, Mac, GPU AMD ni CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con recorte de expertos; soporte multimodal image-text-to-text y cabeza MTP opcional |
| Parametros totales | 40.732.185.899 |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens (262.144 configurados, verificados con contexto lleno) |
| Tipos de cuantizacion | Expertos en NVFP4 (copiados bit a bit de la version vLLM); otras capas lineales en Q8_0; mmproj de vision en Q8_0 y BF16; MTP en GGUF |
| Idiomas soportados | Ingles y frances |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Archivos publicados en el repositorio:

| Archivo | Tamano | Uso |
|---|---|---|
| NemoChonk-GGUF-41B-203E-NVFP4.gguf | 26,6 GB | Modelo principal (llama.cpp mantiene 1,6 GB de embeddings de token en memoria del sistema) |
| mmproj-NemoChonk-GGUF-41B-203E-NVFP4-Q8_0.gguf | 1,8 GB | Proyector de vision usado en las pruebas del autor |
| mmproj-NemoChonk-GGUF-41B-203E-NVFP4-BF16.gguf | 3,4 GB | Proyector de vision a precision completa (convertido, no probado) |
| mtp-NemoChonk-GGUF-41B-203E-NVFP4.gguf | 3,0 GB | Borrador MTP opcional para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo es un recorte de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un transformer MoE desarrollado por Mistral con preentrenamiento conjunto de NVIDIA a traves de la Nemotron Coalition, segun la model card del original. El pruning aqui es de expertos, no de bits: de los 512 expertos de la mezcla original se conservan 203, con el objetivo de reducir el numero de parametros totales manteniendo el formato NVFP4 creado por NVIDIA para los expertos. La cabeza MTP tiene su propio numero de expertos (128) y se convierte con un parche especifico.

La conversion a GGUF se realizo con el conversor propio de llama.cpp mas un parche incluido en el directorio `conversion/` del repositorio, que lee expertos NVFP4 y la cabeza MTP con su conteo de expertos independiente. El parche solo es necesario para repetir la conversion, no para ejecutar el modelo. Los pesos de los expertos se copiaron desde la version vLLM de NVFP4 sin recomprimir: se muestrearon 368 matrices de todas las capas MoE y de la cabeza MTP y resultaron identicas. Las demas capas lineales se convirtieron de FP8 a Q8_0 con aproximadamente un 0,55% de error relativo en las tres capas medidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo original. El autor menciona el uso de datos Nemotron de NVIDIA en la destilacion, pero no detalla el proceso.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 256.000 tokens.
- Razonamiento matematico y demostraciones cortas (verificado con una prueba matematica breve en las comprobaciones del autor).
- Tool calling y function calling, verificado con y sin MTP.
- Capacidades de vision: lectura de texto en imagenes y respuesta image-text-to-text, con contexto verificado de 259.000 tokens leyendo un numero en una imagen.
- Soporte de modo de razonamiento configurable (`--reasoning-effort high` en llama-server), con etiquetas think.
- Decodificacion especulativa mediante borrador MTP opcional.
- Multilingue limitado a ingles y frances.
- Compatible con endpoints OpenAI de llama-server.

## Casos de uso

- Pruebas de investigacion sobre pruning de expertos: el modelo sirve como banco de pruebas reproducible para estudiar el impacto del recorte de 512 a 203 expertos en un MoE, comparando directamente contra la version vLLM de NVFP4 y contra builds alternativos como el de ISTA DASLab.
- Despliegue local en una unica GPU de 32 GB: con 26,6 GB de pesos y un pico de 29,8 GiB a 256k de contexto, permite ejecutar un MoE de 40B en hardware de una sola tarjeta profesional (RTX PRO 6000) sin infraestructura multi-GPU.
- Asistente de programacion con tool calling: la verificacion de una llamada a herramienta y el soporte de API OpenAI en llama-server permiten integrarlo en flujos de edicion asistida de codigo con herramientas externas.
- Analisis de imagenes con documentacion extensa: la lectura de un numero en una imagen con 259.000 tokens de contexto demuestra la capacidad de procesar capturas o documentos junto a grandes cantidades de texto de referencia.
- Generacion de codigo asistida por recuperacion: dada la debilidad en recuperacion factual, el caso realista es conectar el modelo a documentos propios o a busqueda y usarlo como generador sobre ese contexto, no como fuente de conocimiento.
- Traduccion y generacion bilingue ingles-frances: con solo dos idiomas declarados, es adecuado para tareas de traduccion y redaccion en ese par linguistico, no para otras lenguas.
- Prototipado de decodificacion especulativa con MTP: el borrador MTP de 3,0 GB permite medir ganancias de velocidad (131 frente a 179 tokens/s en la prueba del autor) en un entorno controlado de un solo usuario.

## Benchmarks y rendimiento

Los benchmarks no se volvieron a ejecutar sobre la version GGUF. Los datos disponibles corresponden a la version vLLM de NVFP4 con esfuerzo de razonamiento alto, y el autor advierte de que en GGUF puede haber pequenas diferencias.

| Benchmark | NemoChonk vLLM (pruned) | Original (Mistral 5 Nano) |
|---|---|---|
| GPQA Diamond | 73,7% | 90,4% |
| HMMT 2026 | 84,8% | 93,9% |
| AA-Omniscience (exact) | 10,0% | 27,0% |

Rendimiento de inferencia medido por el autor en RTX PRO 6000 (un usuario, un problema de prueba): 131 tokens/s sin MTP y 179 tokens/s con el borrador MTP. Memoria pico con 256k de contexto lleno mas una imagen: 29,8 GiB sin MTP y 31,6 GiB con MTP.

## Requisitos de hardware

- VRAM estimada: 26,6 GB para los pesos GGUF principales, mas 1,8 GB del proyector de vision Q8_0. Pico medido de 29,8 GiB con 256k de contexto lleno y una imagen sin MTP; 31,6 GiB con MTP. llama.cpp mantiene 1,6 GB de embeddings de token en memoria del sistema.
- GPU probada: RTX PRO 6000 (32 GB). No se ha probado en RTX 5090, Mac, GPU AMD ni CPU, aunque el autor solicita resultados en el tab de comunidad.
- En tarjetas de 32 GB: no usar MTP a 256k de contexto, o reducir `-c` para poder usar el borrador.
- Despliegue: llama.cpp con soporte para NemoChonk (probado con el commit `5f73971` del 28 de diciembre de 2026), via llama-server con API OpenAI compatible y pagina web incluida.
- Muestreo recomendado: temperature 1.0, top_p 1.0, min_p 0.005, con limite de tokens obligatorio.
- Latencia y throughput: 131 tokens/s sin MTP y 179 tokens/s con MTP en el escenario de prueba del autor; no hay datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-GGUF-41B-203E-NVFP4 | 40,7B totales (203 expertos) | 256k | Pruning de expertos, GGUF NVFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF), llama.cpp |
| ISTA-DASLab NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B totales (512 expertos) | no disponible | Cuantizacion a 2,25-3,25 bits, 28 GB | no disponible | Hugging Face, llama.cpp |
| crponcelet/NemoChonk-41B-203E-NVFP4 (vLLM) | 40,7B totales (203 expertos) | no disponible | Mismo pruning, formato vLLM NVFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, vLLM |
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) | 95B totales | no disponible | Modelo original completo | no disponible | Hugging Face (mistralai) |

El autor recoge en su model card la comparacion clave: ISTA DASLab mantiene los 512 expertos a 2,25-3,25 bits y reporta 88,9% en GPQA Diamond para un archivo de 28 GB, frente al 73,7% de la version vLLM de este modelo.

## Limitaciones y advertencias

- Recuperacion factual debil: el autor indica explicitamente que no debe usarse para responder preguntas factuales de memoria y recomienda conectarlo a documentos propios o a busqueda. AA-Omniscience cae al 10,0% exact frente al 27,0% del original.
- Perdida de rendimiento por pruning: GPQA Diamond baja de 90,4% a 73,7% y HMMT 2026 de 93,9% a 84,8% respecto al original, segun los datos de la version vLLM.
- Riesgo de razonamiento sin conclusion: el autor advierte de que el modelo a veces razona sin concluir, por lo que recomienda siempre fijar un limite de tokens.
- No apto para: decisiones medicas, legales, financieras o de seguridad, agentes desatendidos.
- Cobertura de hardware: solo probado en RTX PRO 6000; sin datos en RTX 5090, Mac, AMD o CPU.
- Idiomas: solo ingles y frances; no hay soporte declarado para castellano ni otras lenguas.
- Licencia: mistral-5-ecosystem-open-weight-license, etiquetada como "other"; hay que revisar LICENSE.md para condiciones de uso comercial, que no se detallan en la informacion disponible.
- Lanzamiento experimental: 0 descargas y 0 likes en el momento de la captura; no hay garantias de estabilidad ni de mantenimiento.
- Benchmarks no reejecutados en GGUF: los numeros provienen de la version vLLM y pueden variar en la version llama.cpp.
- Descargo del autor: trabajo independiente, no afiliado ni respaldado por Mistral o NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4
- Version vLLM del mismo pruning: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4
- Modelo original Mistral 5 Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Builds GGUF alternativos de ISTA DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Comparativa pruning frente a menos bits: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4#pruning-or-fewer-bits
- Evaluacion completa de la version vLLM: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4#evaluation
- Tab de discusiones y resultados de la comunidad: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4/discussions
- Version francesa de la model card: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4/README.fr.md
- Repo de llama.cpp: https://github.com/ggml-org/llama.cpp (mencionado en la model card como motor; el commit probado es `5f73971`)
