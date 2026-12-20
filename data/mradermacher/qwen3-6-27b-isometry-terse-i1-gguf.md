# mradermacher/Qwen3.6-27B-Isometry-Terse-i1-GGUF

## Resumen

`mradermacher/Qwen3.6-27B-Isometry-Terse-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas con metodo imatrix (i1) sobre el modelo base `maldv/Qwen3.6-27B-Isometry-Terse`, un merge isometrico de la familia Qwen3.6 orientado a razonamiento. El autor de las cuantizaciones es mradermacher, que publica versiones ponderadas con imatrix para reducir la perdida de calidad frente a las cuantizaciones estaticas del mismo peso. El modelo tiene 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de este repositorio es practica: permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones que van desde 11,0 GB (i1-Q2_K) hasta 22,5 GB (i1-Q6_K), con opciones intermedias como i1-Q4_K_M (16,9 GB) o i1-IQ4_XS (15,4 GB). La model card indica que se trata de un modelo con capacidad de vision, con ficheros mmproj disponibles en el repositorio estatico hermano. El repo completo ocupa 218,6 GB porque incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6; detalles de capas y atencion no disponibles) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) segun metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge de tipo isometric-merge de la familia Qwen3.6, etiquetado con los tags `merge`, `isometric-merge`, `qwen`, `qwen3.6` y `reasoning`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del merge isometrico en la informacion proporcionada.

Las cuantizaciones de este repositorio se han generado con el metodo i1 de mradermacher, que emplea un fichero imatrix para ponderar la cuantizacion por importancia de los tensores. La model card senala que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que las cuantizaciones estaticas estan disponibles en el repositorio hermano `mradermacher/Qwen3.6-27B-Isometry-Terse-GGUF`. Al tratarse de un modelo de vision, los ficheros mmproj (si existen) se alojan en el repositorio estatico.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta etiquetado como `reasoning`, con soporte de etiquetas think segun la naturaleza de la familia Qwen3.6.
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico.
- Conversacional: el tag `conversational` sugiere uso en dialogos multi-turno.
- Idiomas: solo ingles declarado en los metadatos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el tag `reasoning` es indicativo.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de consumo: usar i1-Q4_K_M (16,9 GB) o i1-IQ4_XS (15,4 GB) con llama.cpp u Ollama para ejecutar un modelo de 27B con calidad cercana a Q4 en GPUs de 24 GB (RTX 3090, RTX 4090), reduciendo el coste frente a despliegues en la nube.
- Razonamiento asistido en entornos sin conexion: el modelo esta etiquetado como `reasoning` y puede usarse para tareas de analisis y resolucion de problemas en entornos aislados, donde no se permite enviar datos a APIs externas.
- Procesamiento de imagenes con descripcion textual: gracias a la capacidad de vision (ficheros mmproj en el repo estatico), puede emplearse para generar descripciones, extraer informacion de capturas o clasificar imagenes en pipelines locales.
- Prototipado de asistentes conversacionales en ingles: el tag `conversational` y la licencia Apache 2.0 permiten integrar el modelo en prototipos de chatbot sin restricciones comerciales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes de cuantizacion del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida sobre una misma tarea.
- Despliegue en servidores con vLLM o TGI mediante el formato GGUF: util para servir el modelo a varios usuarios con un unico nodo y controlar el uso de VRAM eligiendo la cuantizacion adecuada.
- Fine-tuning o merge posterior sobre el modelo base: el repositorio base `maldv/Qwen3.6-27B-Isometry-Terse` en transformers permite partir de los pesos completos para ajustes adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este modelo ni para el merge base.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 11,0 GB con i1-Q2_K; 12,4-14,7 GB con cuantizaciones Q3/IQ3; 15,4-17,4 GB con Q4/IQ4; 19,1-19,6 GB con Q5; 22,5 GB con i1-Q6_K.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cuantizaciones Q4 y Q5 con contexto moderado; A100 40/80 GB o H100 para Q6_K y contextos largos; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) solo admiten cuantizaciones Q3 o IQ3 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q3/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como vLLM (soporte GGUF) o TGI; el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-Isometry-Terse (i1-GGUF) | 27,3B | no disponible | Apache 2.0 | GGUF (14 cuantizaciones) | Merge isometrico con vision y razonamiento |
| Qwen3.6-27B-Isometry-Terse (GGUF estatico) | 27,3B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo base, cuantizaciones sin imatrix; incluye mmproj |
| Modelo base maldv/Qwen3.6-27B-Isometry-Terse | 27,3B | no disponible | Apache 2.0 | transformers/safetensors | Pesos completos para fine-tuning o re-cuantizacion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un merge de la familia Qwen3.6, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no cuantificado; los modelos de razonamiento de 27B pueden generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles declarado en los metadatos; el contexto maximo no esta documentado, por lo que debe verificarse antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el enlace de licencia apunta al fichero LICENSE del modelo Qwen3.6-27B original.
- Caveats para produccion: las cuantizaciones Q2 y Q3 degradan notablemente la calidad (la propia model card sugiere preferir IQ3_XXS o IQ3_S frente a Q2_K y Q3_K_S); para produccion se recomienda Q4_K_M o superior. El modelo es un merge comunitario, no un lanzamiento oficial, por lo que su comportamiento puede diferir del Qwen3.6-27B original. La capacidad de vision requiere ficheros mmproj del repositorio estatico, no incluidos en este repo i1.
- El repo ocupa 218,6 GB en total; descargar solo la cuantizacion necesaria para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.6-27B-Isometry-Terse-i1-GGUF
- Modelo base: https://huggingface.co/maldv/Qwen3.6-27B-Isometry-Terse
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.6-27B-Isometry-Terse-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.6-27B-Isometry-Terse-i1-GGUF
- Modelo Qwen3.6-27B original (licencia): https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
