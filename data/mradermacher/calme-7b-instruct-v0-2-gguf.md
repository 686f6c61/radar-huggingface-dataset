# mradermacher/Calme-7B-Instruct-v0.2-GGUF

## Resumen

Calme-7B-Instruct-v0.2-GGUF es la version cuantizada en formato GGUF del modelo Calme-7B-Instruct-v0.2, un modelo de lenguaje conversacional de 7.241.732.096 parametros (~7,24 B) desarrollado originalmente por MaziyarPanahi y cuantizado por mradermacher. La ficha corresponde al repositorio de cuantizaciones estaticas, que ofrece 12 variantes GGUF desde Q2_K (2,8 GB) hasta f16 (14,6 GB), pensadas para ejecucion local en CPU y GPU mediante llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia Mistral (etiqueta `mistral` en los metadatos) y esta orientado a tareas conversacionales en ingles, segun los tags del repositorio (`conversational`, `en`). Su relevancia practica reside en que permite desplegar un modelo de 7 B en hardware de consumo mediante cuantizacion, manteniendo compatibilidad con endpoints y con el ecosistema transformers.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos, siempre que se respeten las condiciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `mistral` en metadatos; familia transformer) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

Los metadatos del repositorio identifican el modelo con la etiqueta `mistral` y `generated_from_trainer`, lo que indica que el modelo base fue obtenido mediante entrenamiento o ajuste fino con la libreria transformers sobre una arquitectura de la familia Mistral. No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o similar.

El repositorio descrito es una conversion a GGUF realizada por mradermacher a partir de `MaziyarPanahi/Calme-7B-Instruct-v0.2`, con cuantizaciones estaticas (sin imatrix). El autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (`mradermacher/Calme-7B-Instruct-v0.2-i1-GGUF`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags `conversational` y `en`.
- Instrucciones de tipo chat, dado el sufijo `Instruct` del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante formatos GGUF con llama.cpp y derivados.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Chat local en estaciones de trabajo: con la cuantizacion Q4_K_M (4,5 GB) el modelo puede ejecutarse en una GPU de consumo o en CPU, sirviendo como asistente conversacional en ingles sin depender de la nube.
- Prototipado de aplicaciones conversacionales: al ser compatible con transformers y con endpoints, permite integrar un modelo de 7 B en pruebas de concepto de chatbots antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en equipos con poca VRAM o RAM, a costa de perdida de calidad.
- Inferencia en CPU mediante llama.cpp: el formato GGUF esta disenado para ejecucion en CPU, lo que facilita su uso en servidores sin GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad en un mismo modelo.
- Fine-tuning o experimentacion academica: la licencia Apache 2.0 y el tamano de 7 B facilitan su uso como base para experimentos de investigacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q2_K, 4-5 GB con Q4_K_M, 6 GB con Q6_K y 8 GB con Q8_0; el f16 requiere unos 15 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) con las cuantizaciones Q4-Q8.
- Cabe en GPU de consumo: si, con cuantizaciones de Q2_K a Q8_0 segun la VRAM disponible.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (por ejemplo Ollama o LM Studio, aunque no se mencionan explicitamente en la documentacion); el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Calme-7B-Instruct-v0.2-GGUF | ~7,24 B | no disponible | Apache 2.0 | GGUF |
| Modelo base Calme-7B-Instruct-v0.2 | ~7,24 B | no disponible | Apache 2.0 | transformers |
| Alternativas de 7 B de la familia Mistral | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado solo para ingles (`en`); no hay evidencia de soporte para castellano u otros idiomas.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica en la informacion disponible.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de conversaciones largas.
- Calidad de las cuantizaciones bajas: las variantes Q2_K y Q3_K pueden degradar significativamente la calidad; el autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q6_K/Q8_0 para mayor calidad.
- Licencia: Apache 2.0 permite uso comercial, pero exige el cumplimiento de sus condiciones de atribucion y aviso.
- Caveat de produccion: al tratarse de una cuantizacion estatica sin imatrix, puede ofrecer peor calidad que las variantes i1 disponibles en el repositorio separado.
- El repositorio ocupa 63,9 GB en total por incluir todas las variantes; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Calme-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Calme-7B-Instruct-v0.2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Calme-7B-Instruct-v0.2-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Calme-7B-Instruct-v0.2-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor: https://www.nethype.de/
