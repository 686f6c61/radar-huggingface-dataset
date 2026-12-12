# mradermacher/Experiment28M7_NeuralsirkrishnaExperiment26-GGUF

## Resumen

Experiment28M7_NeuralsirkrishnaExperiment26-GGUF es una cuantizacion estatica en formato GGUF del modelo MaziyarPanahi/Experiment28M7_NeuralsirkrishnaExperiment26, publicada por el usuario mradermacher el 24 de diciembre de 2024. El modelo original es un merge de pesos (tag `merge` en la model card) de aproximadamente 7.240 millones de parametros, orientado a generacion de texto en ingles y distribuido bajo licencia Apache 2.0.

El interes de esta publicacion no reside en el modelo base, del que no se aporta informacion sobre arquitectura, datos de entrenamiento ni capacidades, sino en la disponibilidad de un conjunto completo de cuantizaciones GGUF (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB) que permiten ejecutar un modelo de 7B en hardware de consumo mediante llama.cpp u Ollama.

Se trata de un artefacto de conveniencia para inferencia local: el repositorio ocupa 63,9 GB e incluye todas las variantes de cuantizacion generadas de forma estatica. No se han publicado resultados de benchmarks, no hay informacion sobre la longitud de contexto y la model card del cuantizador se limita a listar los ficheros y a remitir a la documentacion generica de TheBloke para el uso de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como `merge`) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en Safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. La model card del cuantizador unicamente indica que se trata de un merge de pesos alojado por MaziyarPanahi y que las cuantizaciones son estaticas (sin imatrix ni weighted quants, segun el propio autor). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion es exclusivamente el proceso de cuantizacion: conversion desde pesos Hugging Face (`convert_type: hf`) con `quantize_version: 2` y `output_tensor_quantised: 1`, generando las variantes listadas en la tabla de especificaciones. El autor indica que las cuantizaciones ponderadas por imatrix no estan disponibles y que podrian solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto en ingles: capacidad basica declarada por el pipeline de transformers y la etiqueta `text-generation-inference`.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante infraestructura de inferencia compatible con Hugging Face.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), al estar en formato GGUF.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling, agentes o modo de razonamiento con etiquetas think.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Inferencia local en equipos de sobremesa: con las variantes Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) el modelo cabe en GPU de consumo con 8 GB de VRAM, lo que permite desplegar generacion de texto en ingles sin conexion a servicios en la nube.
- Prototipado rapido de aplicaciones de texto: al ser un modelo de 7B con licencia Apache 2.0, se puede integrar en pruebas de concepto de chatbots o generadores de texto sin restricciones de uso comercial.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que facilita medir el impacto de la cuantizacion en perplejidad y calidad de salida con un unico modelo de referencia.
- Despliegue en entornos con memoria limitada: la variante Q2_K (2,8 GB) permite ejecutar el modelo en GPUs de 4 GB o en CPU con RAM modesta, util para pruebas en portatiles o dispositivos de borde.
- Servicio de generacion de texto autoalojado: mediante llama.cpp server o TGI con pesos compatibles, se puede exponer una API interna de generacion de texto en ingles para herramientas internas.
- Fine-tuning ligero sobre la base original: los pesos Safetensors del modelo base (Apache 2.0) permiten ajuste supervisado o LoRA antes de recuantizar a GGUF para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; IQ4_XS ~4,0 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4 a Q8; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, desde una GTX 1650 de 4 GB con Q2_K hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, y servidores compatibles con GGUF; el modelo base en Safetensors es compatible con transformers y text-generation-inference.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, el hardware y la longitud de contexto, que no se documenta.

## Comparativa con modelos similares

No se dispone de informacion sobre el modelo base ni sobre sus resultados, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoria. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Experiment28M7_NeuralsirkrishnaExperiment26 (este) | 7,24B | no disponible | Apache 2.0 | GGUF / Safetensors | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin documentacion: se desconoce la arquitectura, el contexto maximo y los datos de entrenamiento, lo que impide evaluar su calidad antes de desplegarlo.
- Solo ingles: la model card declara unicamente el idioma `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no se puede acotar su fiabilidad.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o ideologicos.
- Cuantizaciones estaticas sin imatrix: el autor advierte de que las variantes ponderadas no estan disponibles, por lo que la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K_S) puede degradarse mas que con quants imatrix equivalentes.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que los pesos del merge original no arrastren obligaciones de licencias de los modelos fusionados, algo que la model card no detalla.
- Repositorio de gran tamano (63,9 GB): descargar el conjunto completo de cuantizaciones no es necesario; conviene seleccionar una sola variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_NeuralsirkrishnaExperiment26-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_NeuralsirkrishnaExperiment26
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment28M7_NeuralsirkrishnaExperiment26-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de GitHub del autor: https://github.com/mradermacher
- nethype GmbH: https://www.nethype.de/
