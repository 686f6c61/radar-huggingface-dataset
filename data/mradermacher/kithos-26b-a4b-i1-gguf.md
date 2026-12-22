# mradermacher/Kithos-26B-A4B-i1-GGUF

## Resumen

Kithos-26B-A4B-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base SubMaroon/Kithos-26B-A4B, un modelo de tipo Mixture-of-Experts (MoE) con aproximadamente 25.230 millones de parametros totales y una arquitectura derivada de la familia Gemma 4. El modelo base esta orientado a conversacion y roleplay, con etiquetas que indican que es un merge de modelos y que emplea tecnicas de "abliteration" (heretic) para eliminar rechazos, ademas de estar pensado para su uso en SillyTavern.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas con imatrix (metodo i1) en un rango muy amplio de niveles de compresion, desde IQ1_S (~8,4 GB) hasta Q6_K (~22,7 GB), lo que permite ejecutar un modelo MoE de 25B en GPU de consumo con perdidas controladas de calidad. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles y su proposito principal es el roleplay, no tareas tecnicas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 (segun tags) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, IQ1_M, IQ2_XXS/XS/S/M, Q2_K, Q2_K_S, IQ3_XXS/XS/S/M, Q3_K_S/M/L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S/M, Q6_K, imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base SubMaroon/Kithos-26B-A4B es un Mixture-of-Experts derivado de la arquitectura Gemma 4, segun los tags del repositorio. La nomenclatura "A4B" indica un modelo MoE con aproximadamente 4.000 millones de parametros activos por token sobre un total de 25.230 millones, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Los tags "merge" y "heretic" indican que el modelo se construyo combinando pesos de varios modelos y aplicando tecnicas de abliteration para reducir los rechazos en conversacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio de cuantizacion no incluye detalles de entrenamiento; unicamente documenta el proceso de cuantizacion con imatrix (metodo i1) y la lista de ficheros generados. El tag "gemma4" sugiere que la arquitectura subyacente hereda las innovaciones de esa familia (atencion con ventana deslizante, normalizacion RMS, etc.), pero no hay documentacion tecnica en la informacion disponible que lo confirme.

## Capacidades

- Generacion de texto conversacional y roleplay, optimizado para su uso en SillyTavern (tag "sillytavern").
- Modelo multimodal: la model card indica explicitamente "This is a vision model", con ficheros mmproj disponibles en el repositorio estatico.
- Capacidades de razonamiento multi-turno propias de los modelos de la familia Gemma.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo language.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y personajes conversacionales en local: el modelo esta explicitamente orientado a SillyTavern y roleplay, con tecnicas de abliteration que reducen rechazos; las cuantizaciones Q4_K_M (~16,9 GB) permiten ejecutarlo en GPU de consumo con calidad cercana al modelo original.
- Asistentes de escritura creativa en ingles: su entrenamiento conversacional y la ausencia de rechazos lo hacen adecuado para generar ficcion, dialogos y narrativa interactiva, siempre que se acepte la limitacion a ingles.
- Prototipado de agentes conversacionales en estaciones de trabajo: la naturaleza MoE (~4B activos) reduce el coste de inferencia respecto a un denso de 25B, permitiendo servir conversaciones en GPU de 24 GB con cuantizaciones Q4.
- Investigacion sobre cuantizacion y abliteration: el repositorio incluye el fichero imatrix y 25 niveles de cuantizacion, lo que permite estudiar el impacto de la compresion en la calidad de un modelo MoE.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (~9-14 GB) permiten ejecutar el modelo en GPU de 12-16 GB o incluso en CPU con llama.cpp, a costa de perdida de calidad.
- Evaluacion de merges de modelos: util para investigadores que quieran comparar el comportamiento de un merge con abliteration frente al modelo base en tareas de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto):
  - IQ1_S (~8,4 GB): ~10 GB de VRAM.
  - IQ2_M (~10,5 GB): ~12 GB de VRAM.
  - IQ3_S (~12,3 GB): ~14 GB de VRAM.
  - Q4_K_S (~15,6 GB): ~18 GB de VRAM.
  - Q4_K_M (~16,9 GB, recomendado por el autor): ~19-20 GB de VRAM.
  - Q5_K_M (~19,2 GB): ~22 GB de VRAM.
  - Q6_K (~22,7 GB): ~25 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 4080/4070 Ti (16 GB) para IQ3/Q4_K_S; A100/H100 para Q6_K con contexto largo o serving concurrente.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M y en GPUs de 16 GB con cuantizaciones IQ3 o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y SillyTavern (via backend llama.cpp); el modelo base en transformers/vLLM.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~4B activos, se espera un throughput notablemente superior a un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kithos-26B-A4B-i1-GGUF | ~25,2B (MoE, ~4B activos) | no disponible | Apache 2.0 | GGUF | Roleplay/abliterated, solo ingles |
| Kithos-26B-A4B (base) | ~25,2B (MoE) | no disponible | Apache 2.0 | safetensors/HF | Modelo original sin cuantizar |
| Kithos-26B-A4B-GGUF (static) | ~25,2B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, incluye mmproj |
| Gemma 2/3 27B (referencia de familia) | ~27B denso | 8K-128K segun version | Gemma license | safetensors/GGUF | Denso, no MoE; comparacion orientativa |

La comparativa con modelos de la misma categoria (MoE de ~25B orientados a roleplay) no esta disponible en la informacion proporcionada. Las alternativas mas cercanas serian otros merges de Gemma 4 cuantizados por el mismo autor, pero no hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo orientado a roleplay con abliteration: puede producir contenido sin filtros, lo que requiere politicas de moderacion en produccion.
- Riesgo de alucinacion propio de modelos conversacionales sin benchmarks publicados que lo mitiguen.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar en el modelo base.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); no recomendadas para produccion.
- El repositorio ocupa 301 GB por incluir 25 cuantizaciones; descargar solo el fichero necesario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge de terceros; conviene verificar la procedencia de los modelos combinados.
- La model card no documenta datos de entrenamiento ni evaluaciones; el uso en produccion deberia acompanarse de evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kithos-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kithos-26B-A4B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Kithos-26B-A4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kithos-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
