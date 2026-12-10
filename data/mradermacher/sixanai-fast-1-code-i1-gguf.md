# mradermacher/SixanAI-Fast-1-CODE-i1-GGUF

## Resumen

SixanAI-Fast-1-CODE-i1-GGUF es la version cuantizada en formato GGUF del modelo SixanAI-Fast-1-CODE, un modelo de lenguaje orientado a generacion de codigo desarrollado por SixanAI. Esta publicacion corre a cargo de mradermacher, un conocido autor de cuantizaciones GGUF en Hugging Face, que ofrece tanto cuantizaciones estaticas como cuantizaciones con imatrix (etiquetadas como i1) para facilitar el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con aproximadamente 4.630 millones de parametros (4,6B), lo que lo situa en la categoria de modelos pequenos y rapidos, adecuados para inferencia local y entornos con recursos limitados. La model card lo etiqueta como modelo de vision (vision model) y menciona la familia gemma4 entre sus tags, ademas de capacidades multilingues, aunque no se detallan la longitud de contexto ni los idiomas concretos soportados.

La relevancia de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 2,4 GB hasta Q6_K de 3,9 GB), lo que permite ejecutar el modelo en GPUs de consumo e incluso en CPU, manteniendo la licencia Apache 2.0 del modelo original, favorable para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como gemma4; probablemente transformer) |
| Parametros totales | 4.628.569.635 (aproximadamente 4,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | multilingue (sin lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SixanAI-Fast-1-CODE en la informacion proporcionada. Los tags de la model card incluyen "gemma4", lo que sugiere que el modelo deriva de la familia Gemma 4 de Google, y tambien aparecen las etiquetas "peft" y "trl", lo que indica que el modelo base pudo haberse afinado mediante tecnicas de ajuste eficiente (LoRA/QLoRA) y el framework TRL de Hugging Face. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones publicadas por mradermacher son de tipo i1, es decir, generadas con un fichero imatrix (matriz de importancia) que pondera la cuantizacion segun la relevancia de cada peso, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. La model card incluye un fichero imatrix independiente (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. El modelo base se etiqueta como modelo de vision y los ficheros mmproj, si existen, se alojan en el repositorio estatico separado.

## Capacidades

- Generacion de codigo y completado de codigo, segun los tags "coding" y "code-generation".
- Generacion de texto conversacional (tag "conversational").
- Capacidades multilingues (tag "multilingual", aunque sin lista de idiomas).
- Capacidades de vision, segun la model card ("This is a vision model"), con ficheros mmproj en el repositorio estatico.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando la cuantizacion i1-Q4_K_M (3,5 GB), ofreciendo autocompletado y generacion de funciones sin depender de servicios en la nube.
- Integracion en IDE y editores: al ser un modelo pequeno y rapido, puede conectarse a extensiones tipo Continue o similares mediante un servidor llama.cpp compatible con la API de OpenAI.
- Prototipado rapido en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (2,5-3,4 GB) permiten desplegar el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU, util para demos y pruebas de concepto.
- Generacion de tests y documentacion de codigo: el modelo puede producir casos de prueba y comentarios a partir de fragmentos de codigo, integrándose en pipelines de CI/CD mediante scripts de inferencia.
- Procesamiento de capturas de pantalla o diagramas (vision): si se descargan los ficheros mmproj del repositorio estatico, el modelo puede recibir imagenes junto con texto, por ejemplo para explicar diagramas de arquitectura o transcribir codigo de una captura.
- Traduccion y asistencia multilingue de codigo y comentarios: gracias a su naturaleza multilingue, puede ayudar a traducir documentacion tecnica o comentarios entre idiomas.
- Chatbot tecnico de soporte: con la cuantizacion Q6_K (3,9 GB) se obtiene la mayor calidad disponible en este repositorio para un asistente conversacional especializado en programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,4 GB (i1-IQ1_S) y 3,9 GB (i1-Q6_K) solo para los pesos; anadir aproximadamente 1-2 GB adicionales para el contexto KV cache segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para las cuantizaciones de mayor calidad (RTX 3060, RTX 4060, RTX 2070 o superiores); para Q6_K se recomienda 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4070). En entornos profesionales, A100 o H100 no son necesarias dado el reducido tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6-8 GB de VRAM; las cuantizaciones IQ1 e IQ2 pueden ejecutarse incluso en GPUs con 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), LM Studio, text-generation-inference (para el modelo base en safetensors), y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (4,6B) y las cuantizaciones de 3-4 GB, se espera una velocidad alta en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SixanAI-Fast-1-CODE (este, cuantizado) | 4,6B | no disponible | Apache 2.0 | GGUF (i1 y estatico) | Especializado en codigo, vision, multilingue |
| Qwen2.5-Coder-3B | 3B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Modelo de codigo ampliamente usado, sin vision |
| Gemma 2 2B | 2,6B | 8K | Gemma license | safetensors, GGUF | Modelo generalista de Google, sin especializacion en codigo |
| CodeGemma 2B | 2,5B | 8K | Gemma license | safetensors, GGUF | Especializado en codigo, sin vision |

Nota: los datos de los modelos comparativos son orientativos y pueden variar; no se dispone de benchmarks del modelo de esta ficha para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real en tareas de codigo, matematicas o razonamiento no esta verificado de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de razonamiento complejo o generacion de codigo extenso.
- La longitud de contexto no esta documentada; puede ser limitada y afectar a tareas con ficheros de codigo grandes.
- La lista de idiomas soportados no esta detallada; el soporte multilingue se anuncia pero no se especifica su alcance.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- El modelo base se distribuye con licencia Apache 2.0, lo que permite uso comercial, pero conviene verificar los terminos del modelo original SixanAI-Fast-1-CODE y de la familia Gemma 4 si se usa en produccion.
- Al ser un modelo de vision, es necesario descargar los ficheros mmproj desde el repositorio estatico para usar las capacidades multimodales; el repositorio i1 no los incluye.
- La fecha de creacion del repositorio (2026-12-07) y el reducido numero de likes (1) sugieren poca validacion por parte de la comunidad; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-i1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SixanAI-Fast-1-CODE-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
