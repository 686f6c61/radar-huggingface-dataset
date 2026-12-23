# kabcnd/Kenzan-Matilda-Quokka-1-40B-GGUF

## Resumen

Kenzan-Matilda-Quokka-1-40B-GGUF es una cuantizacion en formato GGUF del modelo base Matilda-Quokka-1-40B, desarrollado por Maincode y redistribuido por el usuario kabcnd. El modelo cuenta con aproximadamente 39.100 millones de parametros y esta orientado a uso conversacional en ingles, con soporte para llama.cpp y Apple Silicon gracias a las cuantizaciones de muy baja precision incluidas (IQ1_M e IQ2_XS).

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~40B en hardware con memoria limitada, incluidos equipos Apple Silicon, mediante cuantizaciones extremas generadas con imatrix. El repositorio ocupa 25,9 GB y su acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

No se dispone de informacion publica sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 39.098.816.256 (~39,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XS (generadas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | mitnc-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Matilda-Quokka-1-40B en los metadatos disponibles: se desconoce si emplea transformer denso, MoE u otra variante, asi como el numero de capas, dimensiones o mecanismo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: las variantes IQ1_M e IQ2_XS se han generado mediante imatrix (importance matrix), una tecnica de llama.cpp que pondera los pesos segun su importancia para reducir la perdida de calidad en cuantizaciones de muy baja precision. El modelo esta etiquetado como "quokka", lo que sugiere el uso de un esquema de cuantizacion especifico de ese ecosistema, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Compatible con llama.cpp y, por extension, con el ecosistema GGUF (Ollama, LM Studio, etc.).
- Etiquetado como "endpoints_compatible", lo que indica compatibilidad con endpoints de inferencia estandar.
- Capacidad de razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Ejecucion local en Apple Silicon: las cuantizaciones IQ1_M e IQ2_XS permiten cargar un modelo de ~39B en equipos con memoria unificada limitada (por ejemplo, Mac con 16-32 GB), algo inviable con pesos en fp16 (~78 GB).
- Prototipado conversacional en estaciones de trabajo sin GPU dedicada: mediante llama.cpp se puede desplegar un asistente en ingles para pruebas internas con requisitos de memoria reducidos.
- Evaluacion de calidad de cuantizaciones extremas: util para investigadores que quieran medir la degradacion de un modelo de 40B al comprimirlo a 1-2 bits por peso con imatrix.
- Integracion en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" facilita su uso en servidores de inferencia que acepten el formato GGUF.
- Chat offline en entornos con conectividad restringida: al ser un modelo local en ingles, sirve para asistentes sin dependencia de la nube.
- Comparativas de eficiencia memoria-calidad: como referencia en estudios sobre cuantizacion de modelos grandes en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con ~39,1B de parametros, IQ1_M ocupa aproximadamente 5-6 GB y IQ2_XS aproximadamente 10-11 GB (estimacion basada en bits por peso; el repo completo ocupa 25,9 GB porque incluye varias cuantizaciones).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer de 12-24 GB con IQ2_XS, y en GPUs de datacenter (A100, H100) sin problema.
- Compatibilidad con consumer GPU: si, en GPUs con 12 GB o mas usando IQ2_XS, y en GPUs de 8 GB con IQ1_M (con degradacion de calidad esperable).
- Apple Silicon: soportado explicitamente segun los tags (memoria unificada de 16 GB o mas para IQ2_XS).
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, LM Studio y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kenzan-Matilda-Quokka-1-40B-GGUF | ~39,1B | no disponible | mitnc-1.0 | GGUF (IQ1_M, IQ2_XS) | Cuantizacion extrema para hardware limitado; solo ingles |
| Maincode/Matilda-Quokka-1-40B | ~39,1B | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva esta ficha |
| Alternativas de ~40B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones IQ1_M e IQ2_XS implican una perdida de calidad significativa frente a pesos en fp16; el rendimiento real en tareas complejas puede degradarse notablemente.
- El modelo solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- No se dispone de informacion sobre sesgos, alucinacion ni datos de entrenamiento, lo que dificulta evaluar riesgos en produccion.
- La licencia mitnc-1.0 (etiquetada como "other") no ha sido detallada en la informacion disponible; es necesario revisar los terminos completos antes de uso comercial.
- El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada.
- No hay datos de contexto maximo, por lo que no se puede garantizar el soporte de conversaciones largas.
- El pipeline no esta especificado, lo que complica la integracion automatica en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
