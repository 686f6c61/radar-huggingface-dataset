# mradermacher/Auren-Flash-i1-GGUF

## Resumen

Auren-Flash-i1-GGUF es el repositorio de cuantizaciones GGUF con importancia matrix (imatrix) del modelo base Zapdev-Labs/Auren-Flash, publicado por el cuantizador mradermacher el 26 de diciembre de 2026. El modelo base pertenece a la familia Zapdev-Labs y esta orientado, segun los tags de la model card, a seguridad defensiva, triaje de incidentes y programacion. Los pesos completos declarados en los metadatos del Hub suman 27.854.794.240 parametros, lo que sitúa al modelo en la franja de ~28B.

El repositorio ofrece 24 variantes GGUF (desde IQ1_S de 6,6 GB hasta Q6_K de 23,0 GB) generadas con imatrix, mas el fichero imatrix para quien quiera producir sus propias cuantizaciones. Es un modelo de vision segun la propia model card, aunque los ficheros mmproj no se incluyen en este repositorio sino en el repositorio estatico hermano Auren-Flash-GGUF. La relevancia práctica es que permite ejecutar un modelo de casi 28B en GPU de consumo mediante cuantizacion agresiva, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; pesos en safetensors en el modelo base) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, etiqueta i1) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix/i1); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos lo identifican como un modelo de transformers convertido a GGUF con convert_type hf y quantize_version 2, y la model card indica que es un modelo de vision. La naturaleza de los pesos (safetensors) y el tamano de ~27,9B son los unicos datos estructurales confirmados.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion hibrida. Las cuantizaciones de este repositorio se generaron con importancia matrix (imatrix) para preservar mejor la calidad en formatos de baja bitrate; los tags del modelo base (defensive-security, incident-triage, coding, muse-glimmer) sugieren un ajuste orientado a tareas de seguridad y codigo, pero no se documentan los metodos de ajuste.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Programacion y asistencia de codigo (tag coding).
- Seguridad defensiva y triaje de incidentes (tags defensive-security, incident-triage).
- Vision: la model card indica que es un modelo de vision, aunque los ficheros mmproj estan en el repositorio Auren-Flash-GGUF.
- Capacidades multilingues: solo ingles declarado; no hay datos de otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Triaje de alertas de seguridad: el modelo esta etiquetado para incident-triage y defensive-security, por lo que puede clasificar y priorizar alertas SIEM o tickets de incidentes en un pipeline de deteccion, resumiendo el contexto y proponiendo siguientes pasos.
- Analisis de codigo en revisiones: con el tag coding, puede asistir en revisiones de pull requests, explicar diffs o detectar patrones inseguros, integrándose en un bot de revision.
- Asistente local de programacion: una cuantizacion Q4_K_M (17,0 GB) permite ejecutar el modelo en una RTX 4090 de 24 GB con llama.cpp u Ollama, sin enviar codigo propietario a la nube.
- Documentacion tecnica en ingles: generacion y resumen de documentacion, informes post-incidente y runbooks, aprovechando la licencia Apache 2.0 para uso comercial interno.
- Analisis de capturas y registros visuales: al ser un modelo de vision, con el mmproj del repositorio hermano puede describir capturas de pantalla o diagramas de arquitectura en tareas de soporte.
- Despliegue en entornos con restricciones de memoria: las variantes IQ2/IQ3 (8-14 GB) permiten servir el modelo en GPUs de 12-16 GB, util para laboratorios de seguridad aislados.
- Investigacion sobre cuantizacion: el fichero imatrix incluido sirve para generar cuantizaciones propias con calibracion especifica sobre un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Rangos: 8-11 GB (IQ1/IQ2), 11-15 GB (IQ3), 15-18 GB (IQ4/Q4), 19-20 GB (Q5), 23 GB (Q6).
- GPU recomendadas: A100/H100 para Q5/Q6 con contexto largo; RTX 4090 de 24 GB para Q4_K_M o Q5_K_M con margen; RTX 3090 de 24 GB equivalente.
- GPU de consumo: si cabe en RTX 4090 (Q4_K_M, 17,0 GB), RTX 4080/4070 Ti Super 16 GB con IQ3_M (12,9 GB) o Q4_K_S (16,2 GB, justo), y en GPUs de 12 GB solo con cuantizaciones IQ2 o IQ3_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles.
- Nota: para vision hay que descargar los ficheros mmproj del repositorio Auren-Flash-GGUF; este repositorio no los incluye.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base (contexto, arquitectura, benchmarks) para comparar con alternativas de la misma franja de ~28B. La unica comparacion posible dentro de la informacion proporcionada es entre variantes de cuantizacion:

| Variante | Tamano | Nota de la model card |
|---|---|---|
| i1-IQ1_S | 6,6 GB | for the desperate |
| i1-IQ2_M | 9,9 GB | sin nota |
| i1-IQ3_S | 12,6 GB | beats Q3_K* |
| i1-Q4_K_M | 17,0 GB | fast, recommended |
| i1-Q5_K_M | 19,9 GB | sin nota |
| i1-Q6_K | 23,0 GB | practically like static Q6_K |

La model card tambien oferece variantes estaticas en Auren-Flash-GGUF, que no se detallan aqui.

## Limitaciones y advertencias

- Toda la documentacion de arquitectura, contexto y entrenamiento esta ausente; no es posible verificar calidad ni comportamiento fuera de ingles.
- El modelo base esta orientado a seguridad defensiva; no hay informacion sobre si existen salvaguardas en el afinado.
- Los formatos IQ1 e IQ2 y Q2_K tienen degradacion de calidad significativa segun las propias notas de la model card ("very low quality", "lower quality"); no recomendados en produccion.
- Las cuantizaciones Q4_0 se describen como "fast, low quality".
- El repositorio no incluye mmproj: la funcionalidad de vision requiere ir al repositorio hermano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no consultadas.
- Riesgo de alucinacion no evaluado por falta de benchmarks.
- Repo de 303,4 GB: es necesario descargar solo los ficheros de la cuantizacion deseada, no el repositorio completo.
- No se han publicado resultados de evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Auren-Flash-i1-GGUF
- Modelo base: https://huggingface.co/Zapdev-Labs/Auren-Flash
- Repositorio de cuantizaciones estaticas (mmproj y quants estaticos): https://huggingface.co/mradermacher/Auren-Flash-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Auren-Flash-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
