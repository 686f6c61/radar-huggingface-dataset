# mradermacher/sedweave-7b-synthetic-i1-GGUF

## Resumen

`s edweave-7b-synthetic-i1-GGUF` es la coleccion de cuantizaciones GGUF con calibracion imatrix (esquema i1) del modelo base `asterbraid/sedweave-7b-synthetic`, publicada por el cuantizador mradermacher. El modelo original es un transformer de 7.615.616.512 parametros (~7,6 B) orientado a generacion de codigo y text-to-code, con etiquetas que lo vinculan a la familia Qwen y a un entrenamiento con verificacion de ejecucion ("execution-verified"). El repositorio incluye 25 variantes de cuantizacion, desde IQ1_S (2,0 GB) hasta Q6_K (6,4 GB), ademas del fichero imatrix para generar cuantizaciones propias.

Su relevancia practica radica en que permite ejecutar un modelo de ~7,6 B especializado en codigo en hardware de consumo mediante llama.cpp y derivados, con licencia Apache 2.0 y pesos en formato GGUF listos para despliegue local. El repo completo ocupa 89,0 GB porque agrupa todas las variantes simultaneamente; el usuario solo necesita descargar el fichero de la cuantizacion elegida. La model card del cuantizador no aporta informacion sobre arquitectura interna, contexto o datos de entrenamiento del modelo base, por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas del repo); detalles internos no disponibles |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (calibracion imatrix, esquema i1) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo base es un transformer de ~7,6 B de parametros asociado a la familia Qwen mediante las etiquetas del repositorio (`qwen`, `small-model`). El dataset declarado es `asterbraid/sedweave-data` y la etiqueta `execution-verified` sugiere que el entrenamiento incorpora verificacion de ejecucion del codigo generado, aunque no se detalla la metodologia, el numero de tokens ni la composicion del dataset.

El repositorio aqui descrito es exclusivamente una publicacion de cuantizaciones: mradermacher aplica cuantizacion con pesos calibrados mediante un fichero imatrix (generado con llama.cpp) y ofrece tanto variantes IQ como K-quants estandar. No hay informacion sobre RLHF, DPO, decodificacion especulativa ni innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Generacion de codigo y text-to-code: el modelo esta etiquetado explicitamente como `code-generation` y `text-to-code`.
- Verificacion de ejecucion: la etiqueta `execution-verified` indica entrenamiento orientado a codigo que se ejecuta correctamente.
- Conversacion: etiqueta `conversational`, apto para dialogos multi-turno.
- Ejecucion local: disenado para despliegue en equipos locales (`local`, `small-model`).
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de programacion local en IDE: el modelo puede integrarse mediante llama.cpp u Ollama en extensiones de editor para autocompletado y generacion de funciones, aprovechando su entrenamiento en text-to-code y su tamano de ~7,6 B, que cabe en GPU de consumo con cuantizaciones Q4_K_M (4,8 GB).
- Generacion de scripts y utilidades en pipelines de datos: al estar entrenado con verificacion de ejecucion, es adecuado para producir scripts de automatizacion que se validan en un sandbox antes de desplegarse.
- Prototipado de APIs y pruebas unitarias: puede generar codigo de endpoints y tests a partir de descripciones en lenguaje natural, con la ventaja de ejecutarse en infraestructura propia sin enviar codigo a terceros.
- Educacion y aprendizaje de programacion: un modelo local en ingles permite explicar fragmentos de codigo y proponer ejercicios sin coste de API, usando la cuantizacion Q5_K_M (5,5 GB) para mayor fidelidad.
- Generacion de codigo en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, encaja en organizaciones que no pueden enviar codigo propietario a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 25 variantes del mismo modelo, lo que permite medir el compromiso calidad/tamano en tareas de generacion de codigo con un mismo prompt y hardware.
- Chat conversacional tecnico en ingles: la etiqueta `conversational` habilita su uso como asistente de preguntas y respuestas tecnicas en ingles en estaciones de trabajo sin GPU dedicada (variantes IQ3/IQ4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~2,0 GB con IQ1_S; ~3,6-3,9 GB con IQ3_S/Q3_K_M; ~4,5-4,8 GB con IQ4_XS/Q4_K_M; ~5,5 GB con Q5_K_M; ~6,4 GB con Q6_K. Anadir entre 0,5 y 2 GB adicionales para KV cache segun contexto (longitud de contexto no disponible).
- GPU recomendadas: para las cuantizaciones Q4_K_M y superiores, RTX 3060 12 GB, RTX 4070, RTX 4090; en datacenter, A100, H100 o L40S con amplio margen. Las variantes IQ2/IQ3 pueden ejecutarse en GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; en 6 GB con IQ3/IQ2.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa y requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sedweave-7b-synthetic (i1-GGUF) | ~7,6 B | No disponible | Codigo / text-to-code, execution-verified | Apache 2.0 | GGUF en HF; base en HF |
| Qwen2.5-Coder-7B | 7,6 B | 32.768 tokens | Codigo | Apache 2.0 | Safetensors y GGUF (comunidad) |
| DeepSeek-Coder-6.7B | 6,7 B | 16.384 tokens | Codigo | Licencia propia permisiva | Safetensors y GGUF (comunidad) |
| CodeLlama-7B | 6,7 B | 16.384 tokens | Codigo | Licencia Llama | Safetensors y GGUF (comunidad) |

La comparativa se limita a parametros, contexto, enfoque y licencia, ya que no hay benchmarks publicados del modelo tratado que permitan contrastar rendimiento. Los datos de los modelos alternativos corresponden a sus fichas publicas conocidas y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en ingles y en codigo, es previsible un sesgo hacia ese dominio y hacia convenciones de programacion anglosajonas.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la etiqueta `execution-verified` no garantiza correccion en todos los casos, por lo que conviene validar el codigo generado.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con fiabilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el modelo base declara la misma licencia.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad (la propia model card las marca como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. El repo de 89,0 GB agrupa todas las variantes: descargar solo el fichero necesario. No hay informacion sobre contexto maximo, tool calling ni soporte multilingue, por lo que no deben asumirse en despliegues criticos.
- El modelo es una cuantizacion de terceros (mradermacher), no la publicacion oficial del autor original (asterbraid); para auditar el entrenamiento hay que consultar el modelo base.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/sedweave-7b-synthetic-i1-GGUF
- Modelo base: https://huggingface.co/asterbraid/sedweave-7b-synthetic
- Dataset declarado: https://huggingface.co/datasets/asterbraid/sedweave-data
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/sedweave-7b-synthetic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#sedweave-7b-synthetic-i1-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
