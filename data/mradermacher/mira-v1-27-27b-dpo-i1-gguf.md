# mradermacher/Mira-v1.27-27B-dpo-i1-GGUF

## Resumen

Mira-v1.27-27B-dpo-i1-GGUF es la version cuantizada en formato GGUF del modelo Lambent/Mira-v1.27-27B-dpo, un modelo de lenguaje de 27.009.007.616 parametros (aproximadamente 27B) con licencia Gemma y orientado a conversacion en ingles. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones cuantizadas de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo base es un merge (fusion) de modelos previos, segun indican los tags `mergekit` y `merge`, y ha pasado por un proceso de DPO (Direct Preference Optimization) para alinear las respuestas conversacionales. La model card indica que es un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico del autor. Esta version i1 emplea cuantizacion con imatrix (importance matrix), lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

Su relevancia radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones que van desde 6,4 GB (IQ1_S) hasta 22,3 GB (Q6_K), manteniendo un equilibrio entre calidad y requisitos de memoria. El repositorio acumula 1877 descargas, lo que indica un uso moderado pero constante en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base fusionado con mergekit; detalles de arquitectura del modelo original no disponibles) |
| Parametros totales | 27.009.007.616 (aproximadamente 27B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo original en la model card proporcionada. Los tags del repositorio indican que el modelo base fue creado mediante `mergekit` (fusion de modelos) y que posteriormente se aplico DPO, segun el sufijo `-dpo` en el nombre. El proceso de fusion y los modelos componentes no se detallan.

La cuantizacion i1 con imatrix es una tecnica de cuantizacion de pesos que utiliza una matriz de importancia (importance matrix) calculada sobre un conjunto de calibracion para minimizar la perdida de calidad en las capas mas sensibles. Segun la model card, las cuantizaciones IQ suelen ser preferibles sobre cuantizaciones no-IQ de tamano similar. El autor indica que esta es una version de vision, con ficheros mmproj en el repositorio estatico del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con alineacion DPO que favorece respuestas acordes a preferencias humanas.
- Capacidad de vision segun la model card (fichas mmproj disponibles en el repositorio estatico del autor).
- Soporte de conversacion multi-turno, segun el tag `conversational`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo Hugging Face Inference Endpoints.
- Capacidades de razonamiento, codigo y matematicas: no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Chat conversacional local en ingles: el modelo puede ejecutarse en un portatil con GPU de 16-24 GB de VRAM usando cuantizaciones Q4_K_M (16,6 GB) o IQ4_XS (14,9 GB), ofreciendo un asistente conversacional alineado con DPO sin depender de la nube.
- Prototipado de aplicaciones de vision-lenguaje: al disponer de ficheros mmproj, puede emplearse para tareas basicas de descripcion de imagenes o respuesta a preguntas visuales en entornos de desarrollo, siempre que se verifique la calidad de la vision con las cuantizaciones disponibles.
- Investigacion sobre fusion de modelos: dado que el modelo base es un merge con mergekit, sirve como referencia para estudiar el efecto de la fusion y el DPO en la calidad de las respuestas, comparando cuantizaciones i1 frente a estaticas.
- Despliegue en entornos con memoria limitada: con cuantizaciones IQ2_M (9,6 GB) o IQ3_S (12,3 GB) puede ejecutarse en GPUs de 12 GB o incluso en CPU con llama.cpp, aunque con perdida de calidad notable en las cuantizaciones mas bajas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (desde IQ1_S hasta Q6_K) que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion, util para equipos que calibran despliegues.
- Generacion de texto en pipelines de inferencia con endpoints compatibles: el tag `endpoints_compatible` facilita su integracion en servicios que exponen una API compatible con Hugging Face, permitiendo servir el modelo a aplicaciones internas de habla inglesa.
- Educacion y experimentacion con modelos abiertos: la licencia Gemma permite uso no comercial y comercial bajo condiciones, lo que lo hace adecuado para cursos y talleres sobre inferencia local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - IQ1_S (6,4 GB): aproximadamente 7-8 GB de VRAM.
  - IQ2_M (9,6 GB): aproximadamente 10-11 GB de VRAM.
  - IQ3_S (12,3 GB): aproximadamente 13-14 GB de VRAM.
  - IQ4_XS (14,9 GB): aproximadamente 16 GB de VRAM.
  - Q4_K_M (16,6 GB): aproximadamente 17-18 GB de VRAM.
  - Q5_K_M (19,4 GB): aproximadamente 20-21 GB de VRAM.
  - Q6_K (22,3 GB): aproximadamente 23-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 4080/3090 (16-24 GB) para Q4_K_M; RTX 4070 Ti / 3080 (12-16 GB) para IQ3_S o IQ4_XS; GPUs de 8-12 GB para cuantizaciones IQ2 e inferiores.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2_M (9,6 GB) en adelante en GPUs de 12 GB o mas; las cuantizaciones IQ1 e IQ2 caben en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en safetensors se puede usar transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente listados en la informacion proporcionada. Como referencia generica de la misma categoria (modelos de ~27B en GGUF con licencia permisiva), podrian considerarse modelos como Gemma 2 27B o Mistral Small, pero no se dispone de datos verificados en esta ficha para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mira-v1.27-27B-dpo-i1-GGUF | 27B | no disponible | gemma | GGUF | Hugging Face |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El modelo es una fusion (merge) de modelos previos; los sesgos heredados de los modelos componentes no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Las cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS) tienen calidad degradada; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los terminos de uso de Gemma; es necesario revisar las condiciones antes de desplegar en produccion.
- La model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio sino en el repositorio estatico del autor; es necesario descargarlos por separado para usar la vision.
- No hay informacion sobre longitud de contexto, soporte de tool calling ni capacidades de agentes, lo que limita su uso en aplicaciones que requieran estas funciones.
- El repositorio ocupa 294,9 GB en total, lo que implica que descargar todas las cuantizaciones es inviable para la mayoria de usuarios; se recomienda descargar solo la cuantizacion deseada.
- No se han publicado resultados de benchmarks, por lo que no es posible verificar el rendimiento real frente a modelos comparables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mira-v1.27-27B-dpo-i1-GGUF
- Modelo base: https://huggingface.co/Lambent/Mira-v1.27-27B-dpo
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mira-v1.27-27B-dpo-GGUF
- Pagina de vision general del modelo: https://hf.tst.eu/model#Mira-v1.27-27B-dpo-i1-GGUF
- FAQ y solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
