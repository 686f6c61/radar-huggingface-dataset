# mradermacher/MeliodasPercival_01_YamExperiment28-GGUF

## Resumen

MeliodasPercival_01_YamExperiment28-GGUF es una coleccion de cuantizaciones GGUF del modelo merge MeliodasPercival_01_YamExperiment28, publicado originalmente por MaziyarPanahi y cuantizado por mradermacher. Se trata de un modelo de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) orientado a generacion de texto en ingles, derivado de un merge de modelos etiquetado como "merge" en la libreria transformers.

El modelo base es un experimento de fusion de pesos (merge) que hereda la licencia Apache 2.0 y esta pensado para su uso con herramientas compatibles con GGUF como llama.cpp, Ollama o text-generation-inference. La relevancia de esta ficha radica en que ofrece el modelo en 12 formatos de cuantizacion distintos, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), permitiendo ejecutarlo en un rango amplio de hardware, desde GPUs de consumo hasta servidores.

No se dispone de informacion sobre la arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion publicada, por lo que esta ficha recoge los datos tecnicos disponibles y marca explicitamente las carencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo merge, libreria transformers) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que se trata de un modelo fusionado (merge) con 7.241.732.096 parametros y que el modelo base es MaziyarPanahi/MeliodasPercival_01_YamExperiment28. No se detalla la arquitectura concreta (transformer, MoE, SSM u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se ha realizado con el flujo de trabajo habitual de mradermacher: conversion desde pesos Hugging Face (convert_type: hf) y cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1). El autor advierte de que no ha generado cuantizaciones ponderadas/imatrix (weighted/imatrix quants) para este modelo en el momento de la publicacion, por lo que todas las variantes son cuantizaciones estaticas.

## Capacidades

- Generacion de texto en ingles (unico idioma soportado segun la model card).
- Inferencia con text-generation-inference y transformers (etiquetado en el modelo base).
- Ejecucion local mediante GGUF con llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento (thinking) ni etiquetas think en la model card.
- No se documentan capacidades matematicas o de codigo de forma explicita.

## Casos de uso

- Generacion de texto en ingles en entornos locales: el modelo puede ejecutarse con llama.cpp en cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Pruebas de experimentos de merge: investigadores interesados en evaluar el efecto de fusiones de pesos pueden descargar la misma variante Q6_K (6,0 GB) o Q8_0 (7,8 GB) para obtener una representacion fiel al modelo base.
- Aplicaciones de escritorio con requisitos memoria moderados: la variante Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar el modelo en equipos con 6-8 GB de RAM/VRAM, adecuado para demos y prototipos.
- Evaluacion comparativa de cuantizaciones: la existencia de 12 variantes permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion, usando f16 (14,6 GB) como referencia y las demas como aproximaciones.
- Despliegue en entornos con text-generation-inference: el modelo base mantiene la etiqueta text-generation-inference, por lo que puede servirse mediante la API compatible con TGI si se usa el formato safetensors original.
- Generacion de contenido en ingles para tareas creativas o de resumen: al ser un modelo de 7,24 B en ingles, puede usarse en pipelines de generacion de texto sin requisitos de contexto largo (longitud de contexto no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: aproximadamente 3-4 GB (2,8 GB de pesos).
  - Q4_K_M: aproximadamente 5-6 GB (4,5 GB de pesos).
  - Q5_K_M: aproximadamente 6-7 GB (5,2 GB de pesos).
  - Q6_K: aproximadamente 7-8 GB (6,0 GB de pesos).
  - Q8_0: aproximadamente 9-10 GB (7,8 GB de pesos).
  - f16: aproximadamente 15-16 GB (14,6 GB de pesos).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100, H100 o L40S para f16 y despliegue en produccion.
- Cabe en GPU de consumo: si, desde GTX 1660 6 GB con Q3_K_M o Q4_K_S, hasta RTX 3060 12 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con el modelo base en safetensors), vLLM (si se convierte o se usa el modelo base).
- Latencia y throughput estimados: no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| MeliodasPercival_01_YamExperiment28-GGUF | 7,24 B | no disponible | apache-2.0 | GGUF (12 cuantizaciones) | no disponible |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32 K | apache-2.0 | GGUF, safetensors | benchmarks publicos |
| Llama-3.1-8B-Instruct | 8,03 B | 128 K | Llama 3.1 Community License | GGUF, safetensors | benchmarks publicos |
| Qwen2.5-7B-Instruct | 7,61 B | 128 K | apache-2.0 | GGUF, safetensors | benchmarks publicos |

Nota: la comparativa se basa en el tamano de parametros y la licencia; no se dispone de datos de rendimiento del modelo objeto de la ficha. Los modelos comparados se citan como referencia de categoria de 7-8 B en ingles, no como equivalentes funcionales demostrados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta evaluaciones de sesgo ni alineacion.
- Riesgo de alucinacion: no cuantificado; al ser un merge sin documentacion de RLHF/DPO, el riesgo de alucinacion no puede estimarse.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana larga.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion, pero conviene revisar los terminos del modelo base original y de los modelos que componen el merge, no detallados en la informacion disponible.
- Caveats para produccion: el autor indica que no se han generado cuantizaciones ponderadas/imatrix, lo que puede implicar una calidad inferior en cuantizaciones pequenas (Q2_K, Q3_K_S) frente a variantes i-quant; la model card recomienda Q6_K como "very good quality" y Q8_0 como "fast, best quality".
- La ficha no permite validar el rendimiento real del modelo; antes de usarlo en produccion se recomienda evaluar con un conjunto de validacion propio.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/MeliodasPercival_01_YamExperiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/MeliodasPercival_01_YamExperiment28
- Pagina de resumen del autor: https://hf.tst.eu/model#MeliodasPercival_01_YamExperiment28-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Web del autor: https://www.nethype.de/
