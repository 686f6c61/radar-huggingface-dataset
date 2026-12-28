# Hob-forge/Loyal-Puli-30B-GGUF

## Resumen

Loyal-Puli-30B-GGUF es un conjunto de cuantizaciones GGUF publicadas por Hob-forge a partir del modelo base LoyalAI/Loyal-Puli-30B, un modelo denso de 27.854.794.240 parametros (etiquetado como 28B-30B) con arquitectura Muse-Glimmer de 52 capas, atencion hibrida (sliding window mas atencion completa) y 131.072 tokens de contexto nativo. El modelo resuelve la necesidad de ejecutar un LLM conversacional con razonamiento nativo y tool calling en entornos de inferencia estandar, evitando la dependencia de un fork personalizado de llama.cpp.

La relevancia de este repositorio reside en que el modelo original se distribuye en safetensors empaquetados en formato TQ1_G, que exigen un parche especifico de llama.cpp. Hob-forge desempaqueta los pesos a BF16 y los convierte a GGUF compatible con llama.cpp estandar, manteniendo ademas la "precision protegida" del mapa pack.json original: los 18 tensores attn_v sensibles en F16, los embeddings y la capa de salida en Q8_0 y los 313 tensores de norma/escala en F32. El repositorio ofrece cinco cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) y ocupa 108,3 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer densa, 52 capas, atencion hibrida (sliding window + atencion completa) |
| Parametros totales | 27.854.794.240 (28B-30B segun el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativo |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (con precision protegida en tensores sensibles) |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-1.0 (No Anthropic License v1.0), con archivos adicionales LICENSE-NCL.txt, Apache-2.0 y USAGE_POLICY.md |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors TQ1_G |

## Arquitectura y entrenamiento

El modelo base es una arquitectura densa Muse-Glimmer de 52 capas con un esquema de atencion hibrida que combina ventanas deslizantes con capas de atencion completa, y un contexto nativo de 131.072 tokens. Emplea una plantilla de chat nativa ATEM y soporta razonamiento estructurado (traza de razonamiento previa a la respuesta final) y tool calling nativo. El autor del repositorio indica que el modelo original usa un formato de pesos ternario empaquetado TQ1_G que requiere el parche llama.cpp-puli-tq1g.patch en un fork de llama.cpp.

Este repositorio no aporta informacion sobre los datos de entrenamiento del modelo base: no se documenta el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica concreta que si se documenta es el procedimiento de "precision protegida": se inspecciona el pack.json original para identificar las 18 proyecciones attn_v sensibles (bloques 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 44, 45, 46, 47, 48, 49, 50 y 51), que se mantienen en F16 en todas las cuantizaciones, junto con token_embd.weight y output.weight en Q8_0 y los 313 tensores de norma/escala en F32. Tambien se sintetizan las QK-norms.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de hasta 131.072 tokens.
- Razonamiento estructurado: emite una traza de razonamiento antes de la respuesta final, con recomendacion de reservar al menos 2048 tokens en prompts complejos de matematicas o codigo para no truncar el razonamiento.
- Tool calling y function calling nativos; el autor verifica una llamada nativa a get_weather que devuelve {"city":"London","unit":"celsius"} de forma correcta.
- Plantilla de chat ATEM nativa con soporte de Jinja (--jinja).
- Capacidades de codigo y matematicas: el autor menciona prompts de "multi-step math/coding", sin resultados de benchmarks publicados.
- Capacidad multilingue: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto nativo, lo que permite mantener historial extenso de cliente y documentacion de producto sin truncar.
- Orquestacion de agentes con tool calling: la deteccion nativa de function calling (verificada con la herramienta get_weather) permite integrar el modelo en flujos de agente que invocan APIs externas.
- Asistentes de codigo con razonamiento de varios pasos: la traza de razonamiento estructurada ayuda a descomponer tareas de programacion; se recomienda configurar max_tokens >= 2048 para no cortar el razonamiento.
- Despliegue en equipos con GPU de 12 GB (por ejemplo RTX 5070): la cuantizacion Q4_K_M con descarga parcial (-ngl 26) funciona con 9.812 MiB de VRAM a 16.384 tokens de contexto, lo que habilita asistentes conversacionales locales en estaciones personales.
- Despliegue en servidores con 24 GB o mas de VRAM: con Q4_K_M en descarga completa (-ngl 99) el modelo admite 32.768 tokens de contexto y deja margen para otros servicios.
- Analisis documental de contexto largo: el contexto nativo de 131.072 tokens permite procesar documentos extensos; no obstante, el autor advierte de que la evaluacion needle-in-a-haystack a 131K no se ha verificado.
- Entornos WSL2 con unidades de red 9p: el autor documenta que --load-mode none acelera notablemente el arranque cuando mmap incurre en la sobrecarga de paginacion de 9p.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica una verificacion operativa en vivo con llama-server sobre NVIDIA RTX 5070 (12 GB, CUDA, -ngl 26, contexto 16.384, -fa on, -ctk/-ctv q8_0, --jinja, --load-mode none):

| Metrica | Valor |
|---|---|
| Cuantizacion probada | Loyal-Puli-30B-prot-Q4_K_M.gguf |
| VRAM usada | 9.812 MiB |
| Prompt eval | 98,5-286,5 tok/s |
| Generacion | 4,44-4,45 tok/s (descarga parcial) |
| Tool call nativo (get_weather) | PASS, devuelve {"city":"London","unit":"celsius"} |
| Traza de razonamiento | Coherente (ATEM) |

El autor declara explicitamente como no verificado: la perplejidad o KL divergence frente a BF16 en las cinco cuantizaciones, la ejecucion en vivo de IQ4_XS, Q5_K_M, Q6_K y Q8_0 (solo se comprobo la conversion y los SHA-256) y la evaluacion needle-in-a-haystack a 131K tokens.

Detalle de tamanos por cuantizacion (todos con precision protegida):

| Fichero | Cuant | Tamano | BPW |
|---|---|---|---|
| Loyal-Puli-30B-prot-Q8_0.gguf | Q8_0 | 27,61 GiB (29,64 GB) | 8,51 |
| Loyal-Puli-30B-prot-Q6_K.gguf | Q6_K | 21,94 GiB (23,55 GB) | 6,76 |
| Loyal-Puli-30B-prot-Q5_K_M.gguf | Q5_K_M | 19,26 GiB (20,68 GB) | 5,94 |
| Loyal-Puli-30B-prot-Q4_K_M.gguf | Q4_K_M | 16,74 GiB (17,97 GB) | 5,16 |
| Loyal-Puli-30B-prot-IQ4_XS.gguf | IQ4_XS | 15,28 GiB (16,42 GB) | 4,71 |

## Requisitos de hardware

- VRAM estimada: con Q4_K_M y descarga parcial (-ngl 26) el autor mide 9.812 MiB en una RTX 5070 de 12 GB; la descarga completa de Q4_K_M encaja en 24 GB o mas. Para Q8_0 (29,64 GB de pesos) se precisa logicamente mas de 30 GB de VRAM o descarga parcial con memoria del sistema.
- GPU recomendadas: la unica verificada en vivo es RTX 5070 (12 GB, CUDA, sm_120); el autor menciona builds recientes de llama.cpp con arquitectura muse-glimmer probados sobre stock CUDA sm_120. Para descarga completa de Q4_K_M son necesarias GPU de 24 GB o mas (por ejemplo A100, H100 o RTX 4090), aunque estas ultimas no se mencionan explicitamente en la informacion disponible.
- Cabe en GPU de consumo: si, verificada de forma parcial en RTX 5070 de 12 GB con Q4_K_M y 26 capas en GPU.
- Opciones de despliegue: llama.cpp (llama-server) en build reciente que soporte muse-glimmer; el repositorio tambien incluye el parche llama.cpp-puli-tq1g.patch para quien quiera construir la ruta ternaria TQ1_G original. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en RTX 5070 con descarga parcial y Q4_K_M, 98,5-286,5 tok/s de prompt eval y 4,44-4,45 tok/s de generacion. El autor recomienda max_tokens >= 2048 para prompts complejos de razonamiento.
- Nota de entorno: en WSL2 sobre unidades 9p, usar --load-mode none para evitar la sobrecarga de mmap.
- Parametros de muestreo sugeridos por el autor: --temp 1.0 --top-p 0.95 --top-k 64, con -fa on y cache KV cuantizada q8_0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no describe modelos comparables de la misma categoria, tamano o tarea (28B-30B densos con razonamiento nativo y tool calling) que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: el repositorio se publica bajo no-anthropic-license-1.0, con archivos adicionales LICENSE-NCL.txt, Apache-2.0 y un USAGE_POLICY.md (Muse Glimmer Usage Policy). Es obligatorio revisar todos ellos antes de cualquier uso comercial o redistribucion.
- La cuantizacion solo se ha validado en vivo para Q4_K_M; IQ4_XS, Q5_K_M, Q6_K y Q8_0 no tienen verificacion de ejecucion publicada, solo de conversion y SHA-256.
- No hay evaluacion de perplejidad ni KL divergence frente a BF16 en ninguna de las cinco cuantizaciones, por lo que la perdida de calidad real es desconocida.
- La ventana de 131.072 tokens no se ha verificado con needle-in-a-haystack; el comportamiento en contexto muy largo es desconocido.
- Los idiomas soportados no estan documentados, por lo que el rendimiento fuera del idioma de entrenamiento no se puede asumir.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al tratarse de un modelo de razonamiento y herramienta conviene validar las salidas.
- La generacion de texto es lenta en descarga parcial (4,44-4,45 tok/s), lo que limita su uso interactivo en GPU de 12 GB.
- La traza de razonamiento consume tokens: con max_tokens bajo se puede truncar antes de la respuesta final.
- El repositorio ocupa 108,3 GB; descargar solo el fichero de la cuantizacion necesaria.
- Requiere un build reciente de llama.cpp con soporte de muse-glimmer y plantilla Jinja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hob-forge/Loyal-Puli-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Licencia NAL: https://huggingface.co/Hob-forge/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Ficheros de licencia y politica adicionales en el repositorio: LICENSE-NCL.txt, LICENSE (Apache-2.0), USAGE_POLICY.md
- Manifiesto de sumas de verificacion: SHA256SUMS.txt
- Parche para la ruta ternaria TQ1_G: llama.cpp-puli-tq1g.patch
