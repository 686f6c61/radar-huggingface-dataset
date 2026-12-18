# mradermacher/drifter-i1-GGUF

## Resumen

`mradermacher/drifter-i1-GGUF` es la recoleccion de cuantizaciones GGUF generadas con el metodo imatrix (i1) del modelo base `superbird-labs/drifter`, un modelo multimodal de vision e idioma en ingles de aproximadamente 772,8 millones de parametros. El trabajo de cuantizacion lo realiza mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base combina procesamiento de texto e imagen (la model card indica explicitamente que es un modelo de vision, con ficheros `mmproj` disponibles en el repositorio estatico). Con 772,8 millones de parametros, se situa en la categoria de modelos pequenos, lo que permite inferencia local en GPU de consumo e incluso en CPU con cuantizaciones agresivas.

La relevancia de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 0,4 GB hasta Q6_K de 0,7 GB) con fichero imatrix incluido, lo que facilita ajustar el equilibrio entre calidad y huella de memoria segun el hardware disponible. No obstante, la informacion publicada sobre el modelo base es muy limitada: no se detallan datos de entrenamiento, contexto, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de vision e idioma; arquitectura interna no especificada) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |
| Tamano del repositorio | 11,4 GB |
| Modelo base | superbird-labs/drifter |
| Metodo de cuantizacion | imatrix (i1), quantize_version 2, output_tensor_quantised 1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `superbird-labs/drifter`. Los metadatos indican que es un modelo multimodal de vision e idioma (la model card senala que es un modelo de vision y que los ficheros `mmproj`, necesarios para el proyector multimodal, se encuentran en el repositorio estatico `mradermacher/drifter-GGUF`). El recuento de parametros del Hub (772.845.888) corresponde a los pesos completos del modelo base.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni innovaciones tecnicas concretas. La unica informacion tecnica relevante del repositorio es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (i1), un metodo que usa una matriz de importancia para reducir el error de cuantizacion en pesos sensibles, lo que suele mejorar la calidad frente a cuantizaciones estaticas del mismo tamano. El autor incluye ademas un fichero `drifter.imatrix.gguf` (0,1 GB) para que terceros puedan crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles (el tag `conversational` aparece en los metadatos del repositorio).
- Procesamiento de imagenes (modelo de vision, segun la model card; requiere el fichero `mmproj` del repositorio estatico para la parte visual).
- Inferencia local mediante llama.cpp y ecosistema GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni soporte multilingue mas alla del ingles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse en un portatil o estacion de trabajo con llama.cpp usando una cuantizacion Q4_K_M (0,6 GB) y gestionar conversaciones en ingles sin conexion a internet, gracias a su tamano reducido.
- Descripcion de imagenes y preguntas visuales (VQA) en local: al ser un modelo de vision, con el fichero `mmproj` adecuado puede responder preguntas sobre imagenes en aplicaciones de accesibilidad, catalogacion o revision de contenido, todo en el dispositivo.
- Prototipado rapido de pipelines multimodales: investigadores que necesitan un modelo de vision pequeno para validar arquitecturas o preprocesados antes de escalar a modelos mayores pueden usar las cuantizaciones IQ2/IQ3 (0,5-0,6 GB) en GPU de consumo.
- Clasificacion y etiquetado de imagenes asistido por lenguaje: integrado en scripts de procesamiento por lotes, el modelo puede generar descripciones o etiquetas textuales para grandes volumenes de imagenes en ingles.
- Educacion y experimentacion en entornos con recursos limitados: las cuantizaciones IQ1_S (0,4 GB) e IQ1_M (0,5 GB) permiten ejecutar el modelo en Raspberry Pi, mini-PC o telefonos con llama.cpp, aunque con calidad reducida, lo que resulta util para demostraciones docentes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye un abanico muy completo de tipos de cuantizacion (IQ1 a Q6_K) y el fichero imatrix, lo que lo convierte en un banco de pruebas ideal para medir el impacto de cada esquema de cuantizacion en perplejidad y calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (i1-IQ1_S) y 0,7 GB (i1-Q6_K) solo para los pesos; hay que anadir el overhead de contexto y, en su caso, el proyector multimodal `mmproj` (tamano no disponible). En la practica, con contexto moderado, cabe en menos de 2 GB de VRAM en todas las cuantizaciones.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; funciona en RTX 4090, RTX 3090, RTX 3060, GTX 1660, e incluso en iGPU modernas con memoria compartida.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en hardware integrado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints tipo llama.cpp server. Para la parte de vision se requiere cargar el fichero `mmproj` del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (menos de 1 GB de pesos), se espera una generacion muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado presumiblemente en ingles, es esperable sesgo hacia contenido y cultura angloparlantes, aunque no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; en modelos de ~770 M de parametros el riesgo de alucinacion suele ser elevado, especialmente en tareas de conocimiento factual, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible ni en el repositorio de cuantizaciones ni en los metadatos; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base `superbird-labs/drifter`.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 (0,4-0,5 GB) tienen calidad muy reducida segun las propias notas del autor ("for the desperate", "mostly desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. Ademas, el modelo base tiene pocos parametros, por lo que no es adecuado para tareas que exijan razonamiento complejo o conocimiento extenso. La parte de vision requiere ficheros `mmproj` adicionales del repositorio estatico, lo que anade un paso de despliegue.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/drifter-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye ficheros mmproj): https://huggingface.co/mradermacher/drifter-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#drifter-i1-GGUF
- Modelo base: https://huggingface.co/superbird-labs/drifter
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
