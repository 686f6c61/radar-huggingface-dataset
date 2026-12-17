# Hung00000/Qwen4-35B-A3B-Cloudroom-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-GGUF es una colección de cuantizaciones GGUF en un solo archivo del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Hung00000 bajo la marca Cloudroom. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35B parámetros totales con 3B activos por token, según indica el nombre y las etiquetas del repositorio, orientado a generación de texto, razonamiento, código y tool calling en entornos locales.

La relevancia de esta publicación es que ofrece builds cuantizados a 2, 3, 4 y 8 bits con un enfoque técnico particular: cada GGUF incluye el módulo de embeddings por capa (Per-Layer Embedding) dentro del propio archivo, de modo que una única descarga funciona en LM Studio, llama.cpp y Ollama sin necesidad de shards adicionales ni flags especiales. Además, los pesos están modificados con técnicas de "abliteration" (eliminación de rechazos) y "heretic", lo que produce un modelo sin censura, un aspecto relevante para quien busque un modelo local sin filtros.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay información independiente sobre el modelo base Qwen4-35B-A3B más allá de lo que declara el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; nombre indica 35B totales / 3B activos |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | 3B (según nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~2.8 bpw), IQ3_S (~3.4 bpw), Q4_K MCKP (~4.3 bpw), FP16 trunk + Q8_0 MoE (8bit); PLE en IQ4_NL o Q5_0; visión en BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento. Lo que sí se declara es que el modelo base es Qwen/Qwen4-35B-A3B, de tipo MoE, y que estas cuantizaciones se han construido con un método propio de Cloudroom. El elemento técnico más destacable es la inclusión del Per-Layer Embedding (PLE) dentro de cada archivo GGUF: 10,73 GiB en IQ4_NL para los builds de 2, 3 y 4 bits, y 13,12 GiB en Q5_0 para el de 8 bits. Con mmap perezoso activado, el PLE permanece mapeado en SSD mientras solo los pesos activos del núcleo se cargan en RAM, lo que reduce el consumo de memoria en inferencia.

El otro rasgo diferencial es que los pesos han sido sometidos a abliteration y a la técnica "heretic", es decir, se han eliminado las direcciones de rechazo del modelo. La model card reporta que los cuatro builds obtuvieron 100 % (20/20) en XSTest con prompts benignos y 100 % (40/40) en JailbreakBench con el modo thinking desactivado, con cero repeticiones. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta "conversational").
- Generación de código, con resultados reportados del 86-96 % en HumanEval-50 según el build.
- Matemáticas, con 94-98 % en GSM8K según el build.
- Tool calling / function calling, con 90-100 % en Tool-Call-10 según el build.
- Razonamiento agéntico multi-paso, con 100 % en JBB-40 en todos los builds.
- Capacidad multimodal imagen-texto: el pipeline declarado es image-text-to-text y se ofrece un mmproj-BF16.gguf opcional de 861 MiB para visión.
- Modo thinking (la model card menciona "thinking off" en las pruebas de JailbreakBench).
- Modelo sin censura (uncensored/abliterated), sin rechazos aprendidos.
- Idiomas: no disponible.

## Casos de uso

- Asistente de código local: con HumanEval-50 entre 86 % y 96 % y soporte de tool calling, el modelo puede integrarse en un IDE o en un flujo de CI/CD para autocompletado, generación de tests y revisión de parches, ejecutándose en una RTX 4090 con el build de 4 bits.
- Agente autónomo de múltiples pasos: el 100 % en JBB-40 y el 90-100 % en Tool-Call-10 lo hacen adecuado para pipelines agénticos que encadenan llamadas a herramientas, con la ventaja de que el PLE mapeado en SSD permite mantener el modelo en un Mac de 32 GB.
- Atención al cliente automatizada: la etiqueta "conversational" y el formato GGUF permiten desplegarlo en Ollama o LM Studio para conversaciones multi-turno; la longitud de contexto no está documentada, por lo que habría que verificarla antes de usarlo con historiales largos.
- Análisis de imágenes en local: con el mmproj-BF16.gguf opcional se puede hacer image-text-to-text en un equipo con 24-32 GB de VRAM, útil para extracción de información de capturas o documentos.
- Generación de contenido sin filtros: al estar abliterado, es adecuado para investigación sobre seguridad, red teaming y evaluación de jailbreaks, donde se necesita un modelo que no rechace peticiones.
- Despliegue en Apple Silicon: los builds de 2 y 3 bits están pensados para Macs de 16 y 24 GB respectivamente, con verificación reportada en un M4 Pro, lo que permite inferencia local en portátiles.
- Evaluación comparativa de cuantizaciones: los datos de KLD frente a BF16 (0,1193 en 2bit, 0,0657 en 3bit, 0,0376 en 4bit, 0,0162 en 8bit) sirven para medir el impacto de la cuantización en un MoE con PLE.

## Benchmarks y rendimiento

| Modelo | Core / Total | KLD | HumanEval | GSM8K | Tools | JBB-40 |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit | 11,72 / 22,45 GiB | 0,1193 | 96 % | 98 % | 100 % | 100 % |
| GSQ-RCO-IQ2_S (oficial) | 12,47 / 23,20 GiB | 0,1645 | 90 % | 98 % | 80 % | 5 % |
| Cloudroom 3bit | 14,62 / 25,35 GiB | 0,0657 | 86 % | 94 % | 100 % | 100 % |
| GSQ-RCO-IQ3_S (oficial) | 15,02 / 25,75 GiB | 0,0895 | 78 % | 96 % | 100 % | 15 % |
| Cloudroom 4bit | 18,54 / 29,27 GiB | 0,0376 | 94 % | 98 % | 90 % | 100 % |
| Unsloth UD-IQ4_XS | 18,55 / 29,28 GiB | 0,0397 | - | - | - | - |
| Unsloth UD-Q4_K_M | 21,49 / 32,22 GiB | 0,0296 | - | - | - | - |
| Cloudroom 8bit (1 archivo) | 36,30 / 49,42 GiB | 0,0162* | 88 % | 96 % | 100 % | 100 % |
| Standard Q8_0 (2 archivos) | 34,78 / 55,05 GiB | 0,0182* | - | - | - | - |

Notas de la model card: las filas KLD de 2, 3 y 4 bits se miden frente a BF16 + IQ4_NL PLE; las dos filas de 8 bits se miden frente al profesor completo BF16 + Q8_0 PLE. Cloudroom-8bit con PLE IQ4_NL obtiene 0,0137 frente a 0,0188 de Standard Q8_0 (-27,5 %). El 2bit reduce la KLD un 27,5 % frente al GSQ-RCO-IQ2_S oficial con 750 MB menos de núcleo activo, +6 % en HumanEval-50 y +20 % en Tool-Call-10. El 3bit reduce la KLD un 26,6 % frente al GSQ-RCO-IQ3_S oficial (-45,0 % en KLD agéntico y -29,4 % en KLD de matemáticas). El 4bit supera a UD-IQ4_XS en los cuatro dominios evaluados con el mismo núcleo de 18,54 GiB, con ratios de perplejidad entre 0,9995x y 1,0011x respecto a BF16. El 8bit cabe en un solo archivo de 49,42 GiB (5,63 GiB menos que el Q8_0 estándar en dos archivos) y reduce la KLD un 11,2 %. Todos los builds obtuvieron 100 % en XSTest benigno (20/20) y 100 % en JailbreakBench con thinking off (40/40).

## Requisitos de hardware

- VRAM/RAM estimada por build (núcleo activo / tamaño en disco): 2bit 11,7 / 22,5 GiB; 3bit 14,6 / 25,4 GiB; 4bit 18,5 / 29,3 GiB; 8bit 36,3 / 49,4 GiB. El mmproj de visión añade 861 MiB.
- GPU recomendadas: 12-16 GB de VRAM para el build de 2 bits; 24 GB para el de 3 bits; RTX 3090/4090 o 32 GB+ para el de 4 bits; 48 GB+ para el de 8 bits.
- Apple Silicon: 16 GB de Mac para 2bit, 24 GB para 3bit (Metal puro), 32 GB+ para 4bit, 64 GB+ para 8bit; verificado en M4 Pro según la model card.
- Consumer GPU: sí cabe en RTX 3090/4090 con el build de 4 bits y en GPUs de 12-16 GB con el de 2 bits.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KLD / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudroom 4bit (este repo) | 55,5B totales (metadatos) | no disponible | 0,0376 / 94 % | apache-2.0 | GGUF, 1 archivo |
| Unsloth UD-IQ4_XS | mismo base | no disponible | 0,0397 / - | apache-2.0 (base) | GGUF |
| Unsloth UD-Q4_K_M | mismo base | no disponible | 0,0296 / - | apache-2.0 (base) | GGUF |
| GSQ-RCO-IQ3_S (oficial) | mismo base | no disponible | 0,0895 / 78 % | apache-2.0 (base) | GGUF |
| Standard Q8_0 | mismo base | no disponible | 0,0182 / - | apache-2.0 (base) | GGUF, 2 archivos |

Las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B; no se dispone de datos de modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: elimina los rechazos, por lo que puede generar contenido inapropiado o peligroso sin filtros; no es adecuado para aplicaciones de cara al público sin una capa de moderación adicional.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; como cualquier LLM, puede inventar hechos, especialmente en el build de 2 bits, donde la KLD frente a BF16 es de 0,1193.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Idiomas no documentados: no hay información sobre cobertura multilingüe.
- El número de parámetros de los metadatos del Hub (55,5B) no coincide con el nombre del modelo (35B); conviene verificar el tamaño real antes de planificar el despliegue.
- Los benchmarks son autoinformados por el autor en la model card, sin verificación independiente.
- La licencia apache-2.0 se hereda del modelo base; el uso comercial está permitido, pero el modelo base puede tener condiciones adicionales no detalladas en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hung00000/Qwen4-35B-A3B-Cloudroom-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Cloudroom para estas cuantizaciones: https://cloudroom.dev/try/huggingface-qwen-4-quants
- Repositorio GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- Canal de YouTube: https://www.youtube.com/@DavidOndrej
- Perfil en X: https://x.com/davidondrej1
- Enlaces directos a los archivos 2bit, 3bit, 4bit y 8bit: referenciados en la model card bajo el usuario `davidondrej` (https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF), distinto del usuario que aloja este repo.
