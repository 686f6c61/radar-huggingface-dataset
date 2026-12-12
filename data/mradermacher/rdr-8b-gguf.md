# mradermacher/RDR-8B-GGUF

## Resumen

RDR-8B-GGUF es la version cuantizada en formato GGUF del modelo RDR-8B, publicado por el autor de cuantizaciones mradermacher a partir de los pesos originales de UKPLab. Se trata de un modelo de aproximadamente 7.570 millones de parametros (7,567,295,488 exactamente segun los pesos en safetensors del modelo base), pensado para su uso con herramientas de inferencia local como llama.cpp u Ollama. El repositorio incluye un conjunto estatico de cuantizaciones que abarca desde Q2_K hasta Q8_0, ademas de F16, lo que permite desplegarlo en hardware muy diverso.

La relevancia de esta ficha radica en que el modelo original procede de UKPLab (Universidad de Darmstadt), un grupo de investigacion con produccion habitual en procesamiento de lenguaje natural, y la cuantizacion facilita su evaluacion practica sin necesidad de GPUs de gran capacidad. No obstante, la model card del repositorio es extremadamente escasa: solo indica que son cuantizaciones estaticas del modelo base y lista los tipos disponibles, sin aportar informacion sobre arquitectura, datos de entrenamiento, licencia o idiomas.

Dado que la informacion publicada es minima, esta ficha recoge los datos verificables (parametros, formatos de cuantizacion, tamano del repositorio) y marca explicitamente como "no disponible" todo aquello que no se ha podido confirmar. Se recomienda consultar la model card del modelo original UKPLab/RDR-8B antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.567.295.488 (aprox. 7,57 mil millones) |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 63,8 GB (conjunto completo de cuantizaciones) |
| Pipeline declarado | feature-extraction (segun tags de Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El tag de Hugging Face "feature-extraction" sugiere que el modelo podria emplearse para generar representaciones, aunque tambien es habitual que se asigne por defecto a modelos de lenguaje. El nombre "RDR-8B" y el origen en UKPLab apuntan a un transformer decoder-only de aproximadamente 8 mil millones de parametros, pero esto no esta confirmado en la informacion disponible.

Respecto al entrenamiento, no se han publicado en esta ficha datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La model card del repositorio cuantizado se limita a indicar que las cuantizaciones son estaticas y que se generaron a partir de los pesos del modelo original UKPLab/RDR-8B.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje de este tamano, aunque no confirmada explicitamente en la documentacion.
- Extraccion de caracteristicas (feature-extraction): el tag de Hugging Face sugiere uso como extractor de representaciones, pendiente de verificacion.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion local en hardware de consumo: gracias a las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede probarse en GPUs con 8-12 GB de VRAM, lo que facilita experimentar con el modelo de UKPLab sin infraestructura dedicada.
- Prototipado rapido con llama.cpp u Ollama: al estar en formato GGUF, se puede integrar en flujos de desarrollo local para validar respuestas antes de comprometerse con el modelo completo en precision alta.
- Extraccion de embeddings o representaciones: si se confirma el uso como feature-extraction, podria emplearse para tareas de similitud semantica o recuperacion de informacion, aunque requeriria validacion previa.
- Despliegue en entornos con restricciones de memoria: las variantes Q2_K y Q3_K permiten ejecutar el modelo en equipos con menos de 6 GB de VRAM, a costa de una perdida de calidad que habria que medir.
- Investigacion academica sobre cuantizacion: comparar el rendimiento de las distintas variantes (Q2 a Q8) permite estudiar el impacto de la cuantizacion en un modelo concreto de 7,5 mil millones de parametros.
- Pruebas de integracion en pipelines de inferencia: el formato GGUF es compatible con servidores como llama.cpp server, lo que permite montar un endpoint compatible con la API de OpenAI (el tag "endpoints_compatible" lo sugiere) para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K: en torno a 3-4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: en torno a 4-5 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS: en torno a 5-6 GB.
  - Q5_K_S / Q5_K_M: en torno a 6-7 GB.
  - Q6_K: en torno a 7-8 GB.
  - Q8_0: en torno a 9-10 GB.
  - F16: en torno a 15-16 GB.
- GPU recomendadas: para F16, una RTX 4090 (24 GB) o A100/H100; para Q8_0, una RTX 3090/4090 o superior; para Q4_K_M, una RTX 3060 de 12 GB o RTX 4070 es suficiente.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q6 en GPUs de 8-12 GB; F16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a aspectos estructurales. Se comparan alternativas genericas de ~7-8B en formato GGUF ampliamente conocidas; los datos de rendimiento de RDR-8B no estan publicados.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| RDR-8B-GGUF | ~7,57B | no disponible | no disponible | GGUF | no disponible |
| Llama 3.1 8B (referencia) | 8,03B | 128K | Llama 3.1 Community | GGUF, safetensors | benchmarks publicos |
| Mistral 7B (referencia) | 7,24B | 32K | Apache 2.0 | GGUF, safetensors | benchmarks publicos |
| Qwen2.5 7B (referencia) | 7,62B | 128K | Apache 2.0 (mayoria variantes) | GGUF, safetensors | benchmarks publicos |

Nota: los datos de los modelos de referencia se incluyen solo como contexto de categoria; no implican comparacion de calidad con RDR-8B, cuyos benchmarks no se han publicado.

## Limitaciones y advertencias

- Informacion insuficiente: la model card no documenta arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Licencia desconocida: al no indicarse licencia, no se puede garantizar el uso comercial; es imprescindible consultar el repositorio original UKPLab/RDR-8B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; se desconoce la composicion del corpus de entrenamiento.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para uso serio.
- Compatibilidad: el tag "feature-extraction" podria indicar un uso distinto al de generacion de texto; conviene verificar el pipeline real antes de integrarlo.
- Fecha de publicacion: el repositorio figura creado en diciembre de 2026, lo que puede indicar que es muy reciente y carece aun de validacion por la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RDR-8B-GGUF
- Modelo base: https://huggingface.co/UKPLab/RDR-8B
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
