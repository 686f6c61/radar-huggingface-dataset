# mradermacher/Kitchoon-Reforged-26B-A4B-i1-GGUF

## Resumen

Kitchoon-Reforged-26B-A4B-i1-GGUF es una cuantizacion GGUF del modelo Kitchoon-Reforged-26B-A4B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) basado en Gemma 4, con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token. El modelo original ha sido desarrollado por SubMaroon y esta orientado a roleplay, conversacion sin censura ("uncensored") y uso en entornos como SillyTavern, con etiquetas que indican tecnicas de "abliteration" o "heretic" para reducir rechazos.

La relevancia de esta publicacion reside en que mradermacher ofrece una bateria completa de cuantizaciones GGUF con calibracion imatrix (quants i1), lo que permite ejecutar un modelo MoE de 26B en hardware de consumo con cuantizaciones de 8 a 23 GB. El modelo base emplea una arquitectura MoE derivada de Gemma 4, lo que reduce el coste computacional por token al activar solo una fraccion de los parametros.

La ficha se centra en la version cuantizada GGUF; los datos de arquitectura, entrenamiento y capacidades provienen de los metadatos y la model card del repositorio, por lo que algunos detalles tecnicos del modelo base no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion del modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) derivado de la familia Gemma 4, con 25,2B parametros totales y aproximadamente 4B activos por token (sufijo A4B). La arquitectura MoE permite que, pese al tamano total, el coste de inferencia por token sea comparable al de un modelo denso de ~4B, lo que explica que las cuantizaciones GGUF de 8-23 GB sean viables en GPUs de consumo.

Los datasets listados en la model card son OpenAssistant/oasst2, HuggingFaceH4/no_robots, openbmb/UltraData-SFT-2605 y openai/gsm8k, lo que sugiere un entrenamiento de ajuste supervisado (SFT) orientado a conversacion, instrucciones y matematicas, con posible inclusion de datos de roleplay. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas "heretic" y "uncensored" indican que el modelo ha sido modificado (probablemente mediante abliteration) para reducir los mecanismos de rechazo del modelo original. La cuantizacion i1 de mradermacher utiliza calibracion imatrix con pesos ponderados, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y personajes.
- Razonamiento y matematicas basicas (el dataset gsm8k esta incluido en el entrenamiento).
- Generacion de codigo y respuestas a instrucciones (dataset no_robots y UltraData-SFT).
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos, lo que permite contenido que modelos alineados rechazarian.
- Capacidad multimodal: la model card indica que es un "vision model" y que los ficheros mmproj estan en el repositorio estatico (no incluidos en este repo i1).
- Soporte de conversacion multi-turno y formato de chat compatible con SillyTavern.
- Tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta entrenado y etiquetado explicitamente para roleplay y SillyTavern, con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,2 GB) que caben en GPUs de 24 GB y permiten conversaciones largas con personajes consistentes.
- Generacion de personajes y dialogos sin censura: la modificacion "heretic/uncensored" lo hace adecuado para proyectos creativos que requieren contenido adulto o sin filtros, siempre que se respete la licencia Apache 2.0 y la legislacion aplicable.
- Asistente conversacional local en ingles: con cuantizaciones IQ3_M (12,5 GB) o Q4_K_S (15,6 GB) se puede desplegar en una RTX 4090 o en un Mac con Apple Silicon para un asistente personal offline.
- Generacion de codigo y respuestas tecnicas: el entrenamiento con no_robots y UltraData-SFT permite usar el modelo para tareas de programacion y explicaciones tecnicas, aunque sin garantias de calidad frente a modelos especializados.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye 23 cuantizaciones distintas con imatrix, lo que lo convierte en un banco de pruebas para comparar calidad/tamano/velocidad en arquitecturas MoE.
- Investigacion sobre alineacion y abliteration: el modelo permite estudiar el efecto de las modificaciones "heretic" en el comportamiento, los sesgos y la tasa de rechazo frente al modelo base.
- Prototipado de aplicaciones de vision (si se descarga el mmproj del repo estatico): la model card indica que es un modelo de vision, por lo que podria usarse para tareas imagen-texto, aunque no se detallan capacidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - i1-IQ1_S (8,4 GB) a i1-IQ2_M (10,5 GB): ~10-12 GB de VRAM.
  - i1-IQ3_M (12,5 GB) a i1-Q3_K_L (13,9 GB): ~14-16 GB de VRAM.
  - i1-IQ4_XS (14,0 GB) a i1-Q4_K_M (16,9 GB): ~16-19 GB de VRAM.
  - i1-Q5_K_M (19,2 GB) a i1-Q6_K (22,7 GB): ~20-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 3090 (24 GB) similar; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para IQ3/IQ4; GPUs de 12 GB para IQ2/IQ3_S con contexto reducido.
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizaciones Q4-Q5, y en GPUs de 12-16 GB con cuantizaciones IQ2-IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. Los quants i1 requieren versiones recientes de llama.cpp con soporte imatrix.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~4B activos, se espera un throughput notablemente superior a un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B-i1-GGUF | 25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | GGUF | Roleplay, uncensored, vision, 23 cuantizaciones |
| Kitchoon-Reforged-26B-A4B (base) | 25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Kitchoon-Reforged-26B-A4B-GGUF (estatico) | 25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, incluye mmproj de vision |
| Gemma 4 (familia base) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia; datos no disponibles en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado principalmente en ingles y con modificaciones "uncensored", puede reproducir sesgos de los datasets (oasst2, no_robots) y carecer de filtros de seguridad, lo que aumenta el riesgo de contenido inapropiado.
- Riesgo de alucinacion: como todo LLM, puede generar informacion falsa; las cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad y aumentan las alucinaciones.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o de plataforma; el usuario es responsable del uso.
- Caveats para produccion: las cuantizaciones i1 requieren versiones recientes de llama.cpp con soporte imatrix; las cuantizaciones de baja precision (IQ1_S, IQ2_XXS) estan marcadas por el autor como "for the desperate" o "very low quality" y no son recomendables en produccion. El modelo es de vision pero los ficheros mmproj no estan en este repositorio, sino en el estatico.
- El repositorio ocupa 301 GB por incluir todas las cuantizaciones; para descargar una sola variante conviene usar el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-GGUF
- Lista de descargas del modelo: https://hf.tst.eu/model#Kitchoon-Reforged-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771
