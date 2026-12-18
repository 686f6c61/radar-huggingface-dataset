# hletrd/kanana-2-o-1.3b-Uncensored-NVFP4

## Resumen

kanana-2-o-1.3b-Uncensored-NVFP4 es una compilacion cuantizada en NVFP4 (4 bits) del modelo omnimodal hletrd/kanana-2-o-1.3b-Uncensored, publicada por el usuario hletrd sobre la base de la familia Kanana 2 Omni. El modelo original es un modelo pequeno de 1,3 mil millones de parametros con arquitectura de decodificador de texto y torres de vision y audio, capaz de procesar entradas de imagen, texto y audio y generar respuestas conversacionales en coreano e ingles.

La variante presentada aqui aplica cuantizacion NVFP4 con la libreria compressed-tensors: las 224 proyecciones lineales del decodificador de texto usan FP4 E2M1 con escalas FP8 E4M3 en grupos de 16, mientras que lm_head, 225 tensores de vision y 268 tensores de audio permanecen en BF16 sin alterar. El resultado ocupa 1,44 GB en disco, lo que facilita su despliegue en GPU de gama de consumo.

Su relevancia actual radica en que combina tres factores poco frecuentes en modelos de este tamano: modalidad triple (texto, imagen y audio), un ajuste "uncensored" que elimina rechazos en contenido sensible y una cuantizacion de 4 bits optimizada para hardware NVIDIA Blackwell, con metricas de fidelidad publicadas frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer con torres de vision y audio (omnimodal) |
| Parametros totales | Aproximadamente 1,3 mil millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 y NVFP4 W4A4 (group-16 FP4 E2M1 con escalas FP8 E4M3); lm_head, vision y audio en BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (licencia "other") |
| Formato de pesos | safetensors con compressed-tensors |
| Tamano del repositorio | 1,4 GB |
| Libreria | compressed-tensors |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura omnimodal compuesta por un decodificador de texto de tipo transformer y codificadores dedicados para imagen y audio. La cuantizacion NVFP4 actua exclusivamente sobre las 224 proyecciones lineales del decodificador de texto, manteniendo intactos en BF16 la cabeza de salida (lm_head), 225 tensores de la torre de vision y 268 tensores de la torre de audio, con una similitud coseno reportada de 1,000000 respecto al modelo base en esos componentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El ajuste "uncensored" del modelo original suprime los rechazos: las pruebas de refusal reportadas (HarmBench 0/200, Alpaca 0/200, coreano danino 0/30, coreano seguro 0/30) indican cero rechazos en todas las categorias evaluadas.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision integrada.
- Procesamiento de audio mediante la torre de audio integrada.
- Razonamiento multimodal combinando texto, imagen y audio en una misma conversacion.
- Modo conversacional multi-turno.
- Comportamiento "uncensored": no rechaza peticiones en las categorias evaluadas por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en coreano e ingles: el modelo puede mantener dialogos multi-turno recibiendo imagenes o audio como entrada, adecuado para aplicaciones de atencion al cliente donde el usuario envia capturas o notas de voz.
- Descripcion y analisis de imagenes en produccion: integrado via pipeline image-text-to-text, permite generar descripciones, extraer informacion de capturas o clasificar contenido visual en flujos automatizados.
- Transcripcion y comprension de audio en aplicaciones de accesibilidad: la torre de audio en BF16 permite procesar entradas de voz y responder en texto, util para asistentes de lectura o resumen de notas de voz.
- Prototipado rapido en GPU de consumo: con 1,44 GB de pesos en NVFP4, cabe en tarjetas de gama media y permite iterar sobre aplicaciones multimodales sin infraestructura de datacenter.
- Investigacion sobre cuantizacion de 4 bits: el repositorio publica metricas de fidelidad (KL y top-1) frente al BF16, lo que lo convierte en referencia para estudiar el impacto de NVFP4 en modelos multimodales pequenos.
- Evaluacion de modelos "uncensored" en entornos controlados: util para investigacion sobre seguridad, sesgos y comportamiento de modelos sin filtros de rechazo, siempre dentro de marcos eticos y legales.
- Despliegue en edge o entornos con VRAM limitada: al mantener vision y audio en BF16 pero el decodificador en 4 bits, reduce el peso total a 1,44 GB, viable en portatiles con GPU NVIDIA compatible con NVFP4.

## Benchmarks y rendimiento

Metricas de fidelidad frente al BF16 editado, medidas sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue Held-out (39x512):

| Formato | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| NVFP4 W4A16 | 1,44 GB | 0,038360 / 89,33% | 0,036349 / 90,75% | 0,048197 / 88,85% | 0,040969 | 6/7 |
| NVFP4 W4A4 | 1,44 GB | 0,420810 / 69,47% | 0,353381 / 74,58% | 0,410288 / 71,69% | 0,394827 | 7/7 |

Pruebas de refusal (W4A16): HarmBench 0/200, Alpaca 0/200, coreano danino 0/30, coreano seguro 0/30.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache; el total depende de la longitud de contexto (no disponible).
- GPU recomendadas: hardware NVIDIA Blackwell (serie RTX 50) para soporte nativo de NVFP4; en generaciones anteriores la ejecucion puede requerir emulacion o no estar soportada.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA Blackwell con al menos 4 GB de VRAM.
- Opciones de despliegue: la libreria compressed-tensors sugiere integracion con vLLM y TGI; no se confirma soporte de llama.cpp u Ollama para NVFP4 en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-NVFP4 | ~1,3B (nombre no verificado) | No disponible | Texto, imagen, audio | Kanana Open License | Hugging Face (59 descargas) |
| kanana-2-o-1.3b-Uncensored (BF16) | ~1,3B | No disponible | Texto, imagen, audio | Kanana Open License | Hugging Face |
| Otros modelos omnimodales de ~1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los rechazos del modelo, lo que implica riesgo elevado de generar contenido danino, sesgado o inapropiado; no es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 1,3B parametros, especialmente en tareas de razonamiento complejo o contextos largos.
- Soporte limitado a coreano e ingles; otros idiomas pueden degradarse notablemente.
- La licencia Kanana Open License Agreement impone condiciones especificas de uso; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de cualquier uso comercial.
- La cuantizacion NVFP4 requiere hardware NVIDIA Blackwell; en GPUs anteriores el soporte puede ser limitado o inexistente.
- La variante W4A4 muestra una degradacion significativa de fidelidad (Mean KL 0,394827 frente a 0,040969 en W4A16); se recomienda W4A16 para produccion.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del nombre del modelo.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Modelo con muy poca traccion (59 descargas, 0 likes) y sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/NOTICE
