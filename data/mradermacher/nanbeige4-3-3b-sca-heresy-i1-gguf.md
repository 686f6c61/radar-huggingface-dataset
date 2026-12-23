# mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF

## Resumen

Nanbeige4.3-3B-SCA-heresy-i1-GGUF es una coleccion de cuantizaciones GGUF en formato i1 (imatrix) generadas por mradermacher a partir del modelo base MuXodious/Nanbeige4.3-3B-SCA-heresy, una variante "abliterated" o decensored del modelo Nanbeige 4.3 de 3B. El modelo original esta etiquetado para tareas de agente y conversacion, con soporte para ingles y chino, y se distribuye bajo licencia Apache 2.0.

El modelo cuenta con 4.169.800.704 parametros segun los metadatos del Hub (la denominacion 3B corresponde a la nomenclatura del modelo base, no al recuento exacto de pesos). Esta orientado a casos de uso conversacionales y de agentes, y la variante "heresy" implica que se han eliminado o reducido los mecanismos de rechazo (abliteration), lo que cambia el comportamiento frente a contenido sensible.

Esta ficha documenta la version cuantizada en GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ocupa 50,8 GB e incluye 26 cuantizaciones distintas, desde IQ1_S (1,3 GB) hasta Q6_K (3,5 GB), lo que facilita el despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible; modelo base Nanbeige 4.3) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige 4.3 mas alla de que se trata de un modelo de lenguaje de la familia Nanbeige. No se especifican el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea alguna tecnica especial (atencion lineal, decodificacion especulativa, etc.). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante "SCA-heresy" procede de MuXodious y esta etiquetada como "abliterated", "uncensored" y "decensored", lo que indica que se ha aplicado una modificacion para reducir los rechazos del modelo original. Las cuantizaciones i1 de mradermacher emplean un fichero imatrix (importance matrix) para optimizar la asignacion de bits por capa, lo que suele mejorar la perplejidad frente a cuantizaciones estaticas del mismo tamano. Se incluye tambien el fichero imatrix (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Orientado a tareas de agente, segun las etiquetas del modelo (agent).
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se especifica soporte de function calling ni de razonamiento multi-paso mas alla de la etiqueta generica de agente.

## Casos de uso

- Chat conversacional local en ingles o chino: el modelo puede ejecutarse en un portatil con GPU de 4-8 GB usando cuantizaciones Q4_K_M (2,7 GB) o Q5_K_M (3,1 GB), lo que permite prototipar asistentes sin depender de la nube.
- Agentes ligeros en entornos con recursos limitados: la etiqueta "agent" sugiere uso como nucleo de agentes simples; con cuantizaciones IQ3 o Q4 puede desplegarse en una Raspberry Pi 5 o en un mini-PC con 8 GB de RAM.
- Generacion de texto creativo sin filtros: la variante abliterated reduce los rechazos, lo que puede interesar en proyectos de escritura creativa o roleplay, siempre que se asuma el riesgo de contenido inapropiado.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye 26 cuantizaciones i1 y el fichero imatrix, lo que lo convierte en un banco de pruebas util para comparar calidad y latencia entre IQ1, IQ2, IQ3, Q4, Q5 y Q6.
- Despliegue en entornos air-gapped: al estar en GGUF, el modelo puede ejecutarse con llama.cpp sin conexion a internet, apto para entornos industriales o de investigacion con requisitos de privacidad.
- Fine-tuning o destilacion experimental: el modelo base en formato transformers (MuXodious/Nanbeige4.3-3B-SCA-heresy) puede servir como punto de partida para ajustes con LoRA en ingles o chino, aunque no se documentan recetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ~1,3 GB; IQ2_M ~1,8 GB; IQ3_M ~2,2 GB; Q4_K_M ~2,7 GB; Q5_K_M ~3,1 GB; Q6_K ~3,5 GB. Sumar 0,5-2 GB adicionales para la KV cache segun la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar cuantizaciones Q4 o superiores. Para Q6_K se recomienda al menos 6 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; las cuantizaciones IQ1/IQ2 caben incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), KoboldCpp, y servidores compatibles con la API de OpenAI (el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI). No se indica soporte nativo en vLLM o TGI para esta cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy-i1-GGUF (este) | 4,17B | no disponible | Apache 2.0 | GGUF i1 (26 cuants) | Variante abliterated, en/zh |
| MuXodious/Nanbeige4.3-3B-SCA-heresy (base) | 4,17B | no disponible | Apache 2.0 | transformers | Modelo original sin cuantizar |
| mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF | 4,17B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones sin imatrix |
| Nanbeige 4.3 3B (original) | ~3-4B | no disponible | no disponible | transformers | Modelo sin abliteration; no se dispone de ficha en la informacion |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La variante "heresy"/"abliterated" elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, ofensivo o potencialmente danino; no es apta para productos orientados al publico general sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificacion previa.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K_S) degradan notablemente la coherencia; la propia model card advierte "very low quality" en Q2_K_S.
- La licencia Apache 2.0 del repositorio GGUF cubre la cuantizacion, pero las condiciones del modelo base MuXodious/Nanbeige4.3-3B-SCA-heresy deberian verificarse antes de uso comercial, ya que la abliteration puede afectar a las garantias del modelo original.
- El modelo no documenta soporte de tool calling, function calling ni modo de razonamiento extendido; no debe asumirse su disponibilidad en produccion.
- El pipeline no esta declarado en el Hub (pipeline: no disponible), lo que complica la integracion automatica con librerias de transformers.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-SCA-heresy-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelo del cuantizador: https://huggingface.co/mradermacher/model_
