# 1bit-MONSTER/Qwen3-4B-GGUF

## Resumen
`1bit-MONSTER/Qwen3-4B-GGUF` es un re-host del GGUF oficial de Qwen para Qwen3-4B en cuantización Q4_K_M, publicado por el usuario 1bit-MONSTER junto con métricas de calidad y rendimiento medidas para su motor de inferencia (1bit engine) sobre AMD Strix Halo. No se han reclasificado ni reconvertido los pesos: el autor declara que los bytes de Qwen se mantienen sin cambios respecto a una revisión concreta del repositorio `Qwen/Qwen3-4B-GGUF`.

El modelo subyacente, Qwen3-4B, es un transformer denso de 4.022.468.096 parámetros desarrollado por Alibaba Qwen, distribuido bajo licencia Apache 2.0 y orientado a conversación, razonamiento y generación de código. La variante publicada aquí es un único archivo `Qwen3-4B-Q4_K_M.gguf` dentro de un repositorio de 2,5 GB, lo que la sitúa en el rango de despliegue en GPUs de consumo y en iGPU con memoria unificada.

Su relevancia es doble: por un lado ofrece el punto de equilibrio tamaño/velocidad entre las cuantizaciones oficiales de Qwen para este modelo; por otro, el re-host publica una medición honesta de fidelidad que está por debajo del propio estándar de calidad del autor (85,6 % de coincidencia top-1 frente al BF16), lo que conviene tener en cuenta antes de usarlo en producción. El interés práctico principal es la ejecución local con llama.cpp en hardware AMD Strix Halo (Ryzen AI MAX+ 395).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B; detalles internos no disponibles en la ficha) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado). El autor recomienda Q8_0 o superior del mismo modelo para uso de alta calidad |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo `Qwen3-4B-Q4_K_M.gguf`, repositorio de 2,5 GB) |

## Arquitectura y entrenamiento
El artefacto publicado es un GGUF en cuantización Q4_K_M generado por Qwen a partir de `Qwen/Qwen3-4B`; el autor del re-host no ha realizado conversión ni cuantización propia, y remite a la revisión `bc640142c66e1fdd12af0bd68f40445458f3869b` de `Qwen/Qwen3-4B-GGUF` como origen exacto de los bytes. Los detalles de arquitectura interna (número de capas, cabezas, dimensiones), el volumen de tokens de entrenamiento, la composición del dataset y las técnicas de ajuste (RLHF, DPO u otras) no están documentados en la información disponible y deben consultarse en la model card de Qwen3-4B.

El dato técnico diferencial de esta ficha es la medición de fidelidad de la cuantización: frente al checkpoint BF16 de `Qwen/Qwen3-4B`, el archivo Q4_K_M alcanza un 85,6 % de coincidencia en top-1 con una KLD media de 0,1448, evaluado sobre 16 × 512 fragmentos de wikitext-2 en CPU el 29 de noviembre de 2026. El propio autor fija su umbral para una cuantización "anunciada" en el 95 %, por lo que marca explícitamente el archivo como por debajo de su barra de calidad y recomienda Q8_0 o superior para aplicaciones sensibles a la precisión.

## Capacidades
- Generación de texto conversacional multiturno: el repositorio está etiquetado como `conversational` y es compatible con endpoints de inferencia (`endpoints_compatible`).
- Razonamiento y matemáticas: heredados del modelo base Qwen3-4B (sin métricas específicas en la información disponible).
- Generación de código: capacidad esperable del modelo base; no se publican evaluaciones en este repositorio.
- Idiomas: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado en la ficha de este re-host.
- Soporte de agentes y razonamiento multi-paso: no documentado en la ficha de este re-host.
- Capacidad especial: es un artefacto de cuantización para el motor 1bit, con la ruta de ejecución `1bit serve -m Qwen3-4B-Q4_K_M.gguf --device hrx`.
- No se declaran capacidades de visión ni de audio.

## Casos de uso
- Inferencia local en portátiles y equipos compactos con llama.cpp o derivados: al ser un GGUF Q4_K_M de un modelo de 4B parámetros, se puede cargar en una GPU de consumo o en una iGPU con memoria unificada, con la salvedad de la pérdida de fidelidad documentada.
- Despliegue en AMD Strix Halo (Ryzen AI MAX+ 395): el repositorio está pensado para ejecutarse con la ruta HRX GPU del motor 1bit, lo que ofrece una opción reproducible de LLM local sobre Linux con Radeon 8060S y NPU XDNA 2.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar demos de chat multi-turno con una única dependencia (llama.cpp o el servidor de 1bit).
- Evaluación comparativa de cuantizaciones: el repositorio publica método (16 × 512 wikitext-2, CPU, KLD media y coincidencia top-1) y umbral (95 %), lo que sirve como plantilla para auditar sí misma la calidad de otros GGUF antes de desplegarlos.
- Generación de código en local para entornos sin salida a Internet: un modelo de 4B en Q4_K_M cabe en memoria de consumo y permite autocompletado y asistencia de código sin enviar datos fuera de la máquina.
- Reproducción de benchmarks en pipelines de CI: el autor publica resultados brutos en CSV a través de su Space, de modo que es posible integrar comprobaciones de fidelidad de cuantización en un flujo automatizado.
- Re-host de cuantizaciones oficiales: como ejercicio de trazabilidad (se cita el commit de origen de los bytes), sirve para distribuir en una infraestructura propia el GGUF oficial de Qwen sin alterar los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de calidad publicado es la fidelidad respecto al BF16:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Coincidencia top-1 | 85,6 % | 16 × 512 fragmentos de wikitext-2, CPU, 2026-11-29, frente a BF16 de Qwen/Qwen3-4B |
| KLD media | 0,1448 | Mismas condiciones |
| Umbral del autor para una cuantización anunciada | 95 % | El archivo queda por debajo ("below our quality bar") |

Rendimiento medido en Strix Halo con backend Vulkan (septiembre de 2026, backend ya retirado del motor):

| Metrica | Valor |
|---|---|
| pp512 | 2386 tok/s |
| tg128 | 71,5 tok/s |

El autor indica que estas cifras se midieron con el backend Vulkan, ya eliminado, y que las nuevas mediciones sobre HRX GPU están pendientes de repetirse.

## Requisitos de hardware
- Memoria para el archivo: el repositorio ocupa 2,5 GB y contiene un único GGUF Q4_K_M; la VRAM necesaria para inferencia depende del contexto solicitado y del tamaño de la caché KV, que no se especifica en la información disponible.
- Cabe en GPU de consumo y en iGPU con memoria unificada: el caso documentado es AMD Strix Halo, Ryzen AI MAX+ 395 con Radeon 8060S y NPU XDNA 2, bajo Linux.
- Vega/gama consumer de escritorio: no se ha ejecutado ni documentado en esos equipos; el hardware de referencia del autor es AMD Strix Halo.
- Opciones de despliegue: llama.cpp (ruta GGUF estándar), servicios compatibles con GGUF y el servidor de 1bit con el comando `1bit serve -m Qwen3-4B-Q4_K_M.gguf --device hrx`.
- Latencia y throughput documentados: 2386 tok/s en prefill (pp512) y 71,5 tok/s en decodificación (tg128) en Strix Halo con el backend Vulkan, ya retirado.
- Requisitos de CPU y RAM para las mediciones de calidad: CPU, 16 × 512 fragmentos de wikitext-2; no se detalla el equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/licencia | Notas |
|---|---|---|---|
| 1bit-MONSTER/Qwen3-4B-GGUF (Q4_K_M) | 4.022.468.096 | GGUF / Apache 2.0 | Re-host del GGUF oficial de Qwen con métricas de fidelidad y rendimiento en Strix Halo |
| Qwen/Qwen3-4B-GGUF | Mismo modelo base | GGUF (Q4_K_M, Q5_0, Q5_K_M, Q6_K, Q8_0) / Apache 2.0 | Fuente original de la cuantización; incluye opciones de mayor calidad que el Q4_K_M |
| Qwen/Qwen3-4B | 4.022.468.096 | Safetensors (BF16) / Apache 2.0 | Checkpoint de referencia frente al que se mide la fidelidad (KLD 0,1448) |

No se dispone de datos de benchmarks de tareas en la información proporcionada para comparar el rendimiento frente a alternativas de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias
- Calidad de cuantización: el propio autor advierte que el archivo Q4_K_M está por debajo de su barra de calidad (85,6 % de coincidencia top-1 frente a un umbral del 95 %). Para uso sensible a la precisión recomienda Q8_0 o superior del mismo modelo.
- Gradiente de calidad: la KLD media de 0,1448 frente al BF16 implica deriva distribucional apreciable; comparativamente, conviene validar tareas concretas antes de sustituir el BF16.
- Sesgos conocidos: no documentados en la información proporcionada; deben consultarse en la model card de `Qwen/Qwen3-4B`.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable que la cuantización añada algo de pérdida de fidelidad respecto al BF16.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen en los metadatos de este repo (`language: no disponible`).
- Licencia: Apache 2.0 heredada del modelo base, permisiva para uso comercial, con las obligaciones de atribución y aviso de la licencia.
- Soporte de inferencia: las cifras de rendimiento publicadas corresponden a un backend Vulkan del motor 1bit que ya se ha eliminado; las mediciones vigentes sobre HRX GPU no están todavía disponibles.
- Trazabilidad: el repositorio se presenta como un re-host de bytes sin cambios (commit de origen citado); no se ha realizado cuantización propia, por lo que la calidad del archivo es responsabilidad de la cuantización original de Qwen.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF
- Repositorio GGUF oficial de Qwen (origen de los bytes): https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
