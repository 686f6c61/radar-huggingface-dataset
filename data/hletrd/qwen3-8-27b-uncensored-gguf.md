# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd en Hugging Face. Se trata de un derivado "abliterated" (eliminacion de direcciones de rechazo en los pesos) y sin censura, orientado a ejecucion local mediante llama.cpp. El modelo base cuenta con 27.320.697.856 parametros y una pipeline declarada de image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta publicacion radica en que distribuye el modelo en multiples niveles de cuantizacion GGUF generados con imatrix, lo que permite desplegarlo en hardware de consumo y en entornos on-premise sin dependencias de servicios en la nube. El repositorio ocupa 170,6 GB por incluir varias cuantizaciones del mismo modelo, y acumula 36.923 descargas desde su creacion el 23 de noviembre de 2026, con la ultima actualizacion el 29 de diciembre de 2026.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del base Qwen/Qwen3.8-27B. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, uso de MoE, numero de capas o dimensiones ocultas), por lo que no se pueden aportar cifras mas alla del total de parametros (27.320.697.856).

El proceso aplicado por hletrd consiste en dos transformaciones sobre el modelo base: por un lado, una modificacion de tipo "abliterated" (tambien etiquetada como uncensored), que elimina o reduce las direcciones de representacion asociadas a los rechazos del modelo; por otro, la conversion a formato GGUF con cuantizacion asistida por imatrix, una tecnica que calibra los errores de cuantizacion por capa usando estadisticas de activaciones. No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Entrada multimodal de imagen y texto (pipeline declarada image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (sin datos especificos en la informacion disponible).
- Ejecucion local mediante llama.cpp gracias al formato GGUF.
- Comportamiento "uncensored": el ajuste abliterated reduce las negativas del modelo ante determinadas peticiones.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse con llama.cpp en estaciones de trabajo sin conexion a internet, lo que resulta adecuado para entornos con requisitos de privacidad de datos.
- Analisis de imagenes con descripcion en texto: al soportar image-text-to-text, puede emplearse para generar descripciones o resumenes de imagenes en pipelines locales.
- Prototipado de aplicaciones en coreano e ingles: el soporte de ambos idiomas permite construir asistentes bilingues para mercados coreanos sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como objeto de estudio para comparar el comportamiento del modelo base frente al derivado sin censura.
- Generacion de codigo en un IDE local: la cuantizacion GGUF permite integrar el modelo en flujos de autocompletado o chat de codigo ejecutados en la propia maquina.
- Despliegue on-premise en entornos regulados: la licencia Apache 2.0 y el formato cuantizado facilitan su uso en organizaciones que no pueden enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye varias cuantizaciones GGUF (170,6 GB en total), lo que permite medir la degradacion de calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se dispone de cifras concretas de las cuantizaciones incluidas. Como referencia orientativa para un modelo de 27.320 millones de parametros en GGUF, las cuantizaciones de 4 bits suelen situarse en el rango de 15-17 GB y las de 8 bits en torno a 27-29 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajan GPUs de 24 GB o mas (RTX 4090, A6000, L40S, A100 40/80 GB, H100).
- GPU de consumo: previsiblemente viable en RTX 4090 (24 GB) con cuantizaciones de 4 bits, y en GPUs de 16 GB solo con cuantizaciones mas agresivas o descarga parcial a CPU; no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-GGUF | 27,32 B | no disponible | Apache 2.0 | GGUF | Gated en HF |
| Qwen/Qwen3.8-27B (base) | 27,32 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "abliterated" o uncensored elimina barreras de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado sin aviso; no es recomendable en aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo base; el grado de degradacion depende del nivel de cuantizacion y no se documenta en la informacion disponible.
- El soporte de idiomas declarado se limita a ingles y coreano; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos de evaluacion al respecto.
- El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La licencia Apache 2.0 aplica al artefacto publicado, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El modelo tiene un unico "like" y una documentacion minima; no hay model card con detalles de cuantizaciones, contexto o evaluaciones, lo que limita la reproducibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
