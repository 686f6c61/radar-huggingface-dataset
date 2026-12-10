# mradermacher/auditguard-adapt-4b-GGUF

## Resumen

auditguard-adapt-4b-GGUF es una cuantizacion estatica del modelo auditguard-adapt-4b, publicada por el usuario mradermacher en Hugging Face. El repositorio contiene unicamente pesos en formato GGUF generados con llama.cpp, no el modelo original ni su model card completa. El modelo base procede del usuario boinisaitej/auditguard-adapt-4b, del que no se dispone de documentacion en la informacion proporcionada.

A pesar de la denominacion "4b" en el nombre, los pesos en safetensors del modelo original suman 333.514.240 parametros (aproximadamente 0,33 mil millones), lo que sugiere un modelo de menor tamano o un adaptador fusionado con una base pequena. Esta discrepancia entre el nombre y el recuento real de parametros es un dato relevante para cualquier evaluacion.

El interes de este repositorio es practico: ofrece el modelo en 12 variantes de cuantizacion GGUF (desde Q2_K hasta F16, incluyendo IQ4_XS), lo que permite ejecutarlo en CPU o en GPU de gama baja mediante llama.cpp u Ollama. No hay informacion publicada sobre arquitectura, entrenamiento, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, inferido por el formato GGUF) |
| Parametros totales | 333.514.240 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base auditguard-adapt-4b en la documentacion disponible. Por el formato de salida (GGUF generado con llama.cpp, con metadatos de quantize_version 2 y convert_type hf) se trata de un transformer convertido desde pesos Hugging Face. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

La unica informacion tecnica concreta es el proceso de cuantizacion: el autor ha generado 12 variantes estaticas mediante llama.cpp, incluyendo cuantizaciones K-quant e i-quant (IQ4_XS). No se indica si se preservo el tensor de proyeccion multimodal (mmproj), por lo que no se puede confirmar si el modelo base tiene capacidades de vision.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje, aunque no verificada en la documentacion disponible.
- Razonamiento y codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

No se puede confirmar ninguna capacidad especifica mas alla de la generacion de texto generica, dado que la model card del modelo base no esta incluida en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU o hardware sin GPU: las variantes Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp en equipos de escritorio sin acelerador dedicado, dado su reducido numero de parametros.
- Prototipado rapido de pipelines de generacion de texto: al ocupar menos de 1 GB en cuantizaciones bajas, es adecuado para pruebas de integracion en entornos de desarrollo con recursos limitados.
- Experimentacion con cuantizaciones: el repositorio ofrece 12 variantes, lo que permite comparar perdida de calidad frente a F16 en tareas concretas.
- Educacion y aprendizaje: util para estudiar el flujo de conversion a GGUF y el efecto de las distintas cuantizaciones en un modelo pequeno.
- Filtrado o clasificacion de texto a pequena escala: si el modelo base fue ajustado para auditoria o moderacion (sugerido por el nombre "auditguard"), podria emplearse en tareas de cribado, aunque esto no esta verificado.
- Inferencia en dispositivos edge: con Q2_K o IQ4_XS el modelo cabe en menos de 500 MB, lo que permite ejecucion en dispositivos con memoria muy limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB en F16, 0,25-0,3 GB en Q4_K_M y alrededor de 0,2 GB en Q2_K (estimacion a partir de 333 M de parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria a partir de la informacion proporcionada, y el modelo base carece de documentacion publica que permita establecer comparaciones rigurosas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card del modelo base, ni licencia, ni idiomas declarados, lo que impide evaluar su idoneidad para produccion.
- Discrepancia de nombre y tamano: el nombre indica "4b" pero los pesos suman 333 M de parametros; conviene verificar el modelo base antes de usarlo.
- Licencia desconocida: no se puede asumir uso comercial permitido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no se puede acotar su fiabilidad.
- Sesgos: desconocidos, al no haber informacion sobre datos de entrenamiento.
- Contexto e idiomas: no declarados; el rendimiento fuera del idioma de entrenamiento (si se conoce) es incierto.
- Cuantizaciones agresivas (Q2_K, IQ4_XS): pueden degradar notablemente la calidad en un modelo de este tamano.
- Repositorio sin descargas ni likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/auditguard-adapt-4b-GGUF
- Modelo base: https://huggingface.co/boinisaitej/auditguard-adapt-4b
