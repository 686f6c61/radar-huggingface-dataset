# mradermacher/Marrow-1.5-30B-i1-GGUF

## Resumen

Marrow-1.5-30B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo base meepen/Marrow-1.5-30B, publicada por mradermacher. El modelo base es un transformer de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) orientado a roleplay, escritura creativa y prosa en ingles. Esta version concreta no es un modelo nuevo, sino una coleccion de cuantizaciones generadas con tecnicas de imatrix (matriz de importancia) y el esquema i1 de llama.cpp, pensadas para reducir el peso del modelo y facilitar su ejecucion en hardware de consumo.

La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de niveles de cuantizacion (desde 6,6 GB en IQ1_S hasta 23,0 GB en Q6_K), lo que permite desplegar un modelo de casi 28.000 millones de parametros en GPUs de consumo con VRAM limitada, a costa de perder calidad en los niveles mas agresivos. La model card menciona que el modelo base es un modelo de vision, aunque los archivos mmproj no estan en este repositorio sino en el repositorio estatico enlazado.

La ficha se centra en la informacion disponible del repositorio y de la model card; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers |
| Tamano del repositorio | 303,4 GB |
| Modelo base | meepen/Marrow-1.5-30B |
| Descargas | 6.312 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo transformer de aproximadamente 27,9 mil millones de parametros, cuantizado a partir de meepen/Marrow-1.5-30B mediante el flujo de conversion HF a GGUF de mradermacher (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1). La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni el proceso de entrenamiento: no se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

La innovacion tecnica destacable de esta publicacion es el uso de cuantizaciones imatrix (matriz de importancia calculada sobre un corpus de calibracion) combinadas con el esquema i1 de llama.cpp, que segun la propia model card produce cuantizaciones de mayor calidad que las estaticas de tamano equivalente. Se incluye tambien el archivo imatrix.gguf (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. La model card menciona que el modelo base es un modelo de vision, pero los archivos mmproj no estan en este repositorio sino en el repositorio estatico mradermacher/Marrow-1.5-30B-GGUF.

## Capacidades

- Generacion de texto en ingles, con enfasis declarado en roleplay, escritura creativa y prosa.
- Conversacion multi-turno (tag "conversational").
- Capacidad de vision: la model card indica que el modelo base es un modelo de vision, pero los archivos mmproj necesarios no estan en este repositorio, sino en el repositorio estatico enlazado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles ("en").
- Modo de razonamiento o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional: el modelo esta etiquetado explicitamente para roleplay y conversacion; con cuantizaciones Q4_K_M o superiores (16-17 GB) puede ejecutarse en GPUs de consumo y mantener personajes consistentes en dialogos largos, aunque la longitud de contexto no esta documentada.
- Escritura creativa y generacion de prosa: orientado a produccion literaria en ingles; las cuantizaciones Q5_K_M (19,9 GB) o Q6_K (23,0 GB) preservan mejor la calidad estilistica cuando el hardware lo permite.
- Asistente de redaccion en ingles para equipos con hardware limitado: las cuantizaciones IQ3_M o Q4_K_S (12,9-16,2 GB) permiten desplegar el modelo en una RTX 4090 o similar para tareas de redaccion asistida.
- Prototipado local con llama.cpp u Ollama: al estar en formato GGUF, se integra directamente en los flujos de llama.cpp, Ollama y otros runtimes compatibles sin necesidad de GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 niveles de cuantizacion mas el archivo imatrix, lo que permite medir el compromiso calidad/tamano en un modelo concreto de ~28B parametros.
- Generacion de datos sinteticos de prosa en ingles: util para crear datasets de texto creativo o dialogos de roleplay, siempre que se respete la licencia Apache 2.0 y se valide la calidad de la cuantizacion elegida.
- Investigacion sobre cuantizacion: el archivo imatrix.gguf y la documentacion de mradermacher sirven como referencia para reproducir el proceso de cuantizacion con matriz de importancia en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad por nivel de cuantizacion. Solo se enlaza un grafico externo de ikawrakow sobre perplejidad de distintos tipos de cuantizacion (https://www.nethype.de/huggingface_embed/quantpplgraph.png) y un analisis de Artefact2 (https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9), pero sin valores numericos propios del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Aproximadamente el tamano del archivo mas overhead de contexto y KV cache:
  - IQ1_S: ~6,6 GB
  - IQ2_M: ~9,9 GB
  - IQ3_M: ~12,9 GB
  - IQ4_XS: ~15,3 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, las cuantizaciones Q4_K_M y superiores encajan en GPUs de 24 GB (RTX 4090, RTX 3090, A5000) con margen limitado para contexto; las cuantizaciones IQ3 o inferiores caben en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion. IQ1_S/IQ2 en GPUs de 8-10 GB; IQ3/Q4_K_S en GPUs de 12-16 GB; Q4_K_M/Q5 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). La model card enlaza las instrucciones de TheBloke para el uso de GGUF y la concatenacion de archivos multiparte. No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Marrow-1.5-30B-i1-GGUF (esta ficha) | ~27,9B | no disponible | Apache 2.0 | GGUF (23 cuantizaciones i1) | Cuantizacion imatrix de meepen/Marrow-1.5-30B |
| meepen/Marrow-1.5-30B (base) | ~27,9B | no disponible | Apache 2.0 | transformers (safetensors, presumible) | Modelo original; orientado a roleplay y prosa |
| mradermacher/Marrow-1.5-30B-GGUF (estatico) | ~27,9B | no disponible | Apache 2.0 | GGUF (cuantizaciones estaticas) | Mismo modelo base, cuantizaciones sin imatrix; incluye mmproj si los hay |

No se han identificado en la informacion proporcionada otros modelos de la misma categoria (roleplay/prosa en ingles, ~28B, Apache 2.0) con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser un modelo entrenado principalmente en ingles y orientado a prosa/roleplay, es previsible sesgo linguistico y cultural hacia el ingles, aunque no hay documentacion al respecto.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto, el riesgo existe y no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: solo soporta ingles ("en"); la longitud de contexto no esta documentada, lo que impide planificar despliegues que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion:
  - Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como "for the desperate" / "mostly desperate" y de calidad baja; no son recomendables para produccion.
  - Q2_K_S esta etiquetada como "very low quality".
  - El autor recomienda Q4_K_M como "fast, recommended" y Q4_K_S como "optimal size/speed/quality".
  - La capacidad de vision anunciada en la model card requiere archivos mmproj que no estan en este repositorio, sino en el repositorio estatico; sin ellos, la funcionalidad de vision no estara disponible.
  - El repositorio ocupa 303,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
  - No hay benchmarks publicados que permitan verificar la calidad del modelo base ni el impacto de cada cuantizacion.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Marrow-1.5-30B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj si los hay): https://huggingface.co/mradermacher/Marrow-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Pagina de resumen y descargas de mradermacher: https://hf.tst.eu/model#Marrow-1.5-30B-i1-GGUF
- Instrucciones de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
