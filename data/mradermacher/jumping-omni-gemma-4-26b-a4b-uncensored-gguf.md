# mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicado por el usuario mradermacher. Se trata de un derivado del ecosistema Gemma 4 de Google con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y una nomenclatura que sugiere una arquitectura de mezcla de expertos (MoE) con unos 4 mil millones de parametros activos por token, aunque esta informacion no se confirma en la documentacion disponible. El sufijo "Uncensored" indica que el modelo ha sido sometido a un proceso de fine-tuning o ablation de alineamiento para reducir los rechazos de contenido.

El modelo se distribuye exclusivamente como pesos cuantizados en formato GGUF, lo que lo orienta a inferencia local mediante llama.cpp u Ollama, no a despliegue con frameworks que requieran safetensors o pesos completos. El repositorio ocupa 151,7 GB e incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta Q8_0, ademas de IQ4_XS y F16).

La relevancia de esta ficha es limitada por la escasez de informacion verificable: no hay model card detallada, no se declaran idiomas, licencia ni pipeline, y el modelo base del que deriva no esta documentado en la informacion proporcionada. Cualquier evaluacion en produccion deberia tratar estos datos como no confirmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura "A4B" sugiere MoE con ~4B activos, sin confirmar) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | no disponible (probablemente ~4 B segun el sufijo A4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura interna. El nombre del modelo base (Jumping-Omni-Gemma-4-26B-A4B-Uncensored) apunta a un derivado del modelo Gemma 4 de Google con un tamano de 26B y una configuracion MoE de aproximadamente 4B parametros activos, pero ni la model card ni los metadatos del repositorio confirman esta estructura. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

El proceso conocido es unicamente la cuantizacion: mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir de los pesos del modelo original, sin informacion sobre el pipeline de entrenamiento subyacente. El sufijo "Uncensored" indica que el modelo base fue modificado para reducir los comportamientos de rechazo, pero se desconoce la metodologia concreta (ablation de direcciones de rechazo, fine-tuning con datos sin filtrar u otra tecnica).

## Capacidades

- Generacion de texto conversacional, segun la unica etiqueta de pipeline disponible ("conversational").
- Compatibilidad declarada con endpoints (tag "endpoints_compatible"), lo que sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Capacidades multilingues: no confirmadas.
- Razonamiento, codigo, matematicas, vision o audio: no confirmadas en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Modo thinking o etiquetas think: no confirmado.
- Comportamiento "uncensored": probablemente responde a solicitudes que modelos alineados rechazarian, pero sin documentacion que lo verifique.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: al distribuirse en GGUF con cuantizaciones desde Q2_K hasta Q8_0, puede ejecutarse con llama.cpp u Ollama en equipos con VRAM limitada, eligiendo el nivel de cuantizacion segun el hardware disponible.
- Experimentacion con modelos sin alineamiento: util para investigadores que estudian el comportamiento de modelos tras eliminar capas de rechazo, comparando respuestas frente al modelo base alineado.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y el soporte de endpoints permiten montar un servidor de chat rapido para pruebas internas.
- Evaluacion de cuantizaciones: el repositorio incluye 12 variantes de cuantizacion, lo que permite medir la degradacion de calidad entre Q2_K y Q8_0 sobre el mismo modelo, un caso de uso habitual en investigacion de compresion.
- Despliegue en entornos sin acceso a APIs en la nube: al ser pesos GGUF autocontenidos, puede ejecutarse en maquinas aisladas o air-gapped.
- Generacion de contenido creativo sin filtros: para aplicaciones donde se requiere baja tasa de rechazo, aunque con las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (25,2 B parametros, sin confirmar parametros activos):
  - Q2_K: aproximadamente 9-10 GB.
  - Q4_K_M: aproximadamente 15-16 GB.
  - Q5_K_M: aproximadamente 18-19 GB.
  - Q8_0: aproximadamente 27-28 GB.
  - F16: aproximadamente 50 GB.
- Estas estimaciones asumen que todos los parametros se cargan en memoria; si la arquitectura es MoE con ~4B activos, el calculo de computo por token seria mucho menor, pero la memoria requerida sigue dependiendo del total de parametros.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y F16; configuraciones multi-GPU para las variantes mas grandes.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S, con posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; no es compatible directamente con vLLM o TGI sin conversion a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables verificables. El modelo base declarado (Jumping-Omni-Gemma-4-26B-A4B-Uncensored) tampoco cuenta con documentacion en esta ficha, por lo que no es posible establecer una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se declaran licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; tratar como no apto para produccion hasta verificar la licencia del modelo base.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, el riesgo es desconocido y potencialmente alto.
- Comportamiento "uncensored": puede generar contenido inapropiado, ofensivo o danino; requiere moderacion externa en cualquier aplicacion orientada a usuarios.
- Sesgos: no documentados, pero heredados previsiblemente del modelo base y del dataset de fine-tuning, ambos desconocidos.
- Limitaciones de contexto e idioma: no disponibles; no asumir soporte multilingue ni ventanas largas.
- Formato exclusivamente GGUF: no apto para pipelines que requieran safetensors, vLLM o TGI sin conversion previa.
- Procedencia: el modelo base es un derivado de terceros (master-is-six) sobre Gemma 4, con posible incumplimiento de los terminos de uso de Gemma si el fine-tuning no respeta la licencia original; verificar antes de cualquier uso.
- Fecha de creacion futura (2026-12-10) en los metadatos: inconsistencia que sugiere datos de repositorio no fiables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base declarado: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
