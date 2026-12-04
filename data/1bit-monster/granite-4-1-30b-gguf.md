# 1bit-MONSTER/granite-4.1-30b-GGUF

## Resumen

Este repositorio es un espejo (mirror) del archivo GGUF cuantizado en Q4_K_M del modelo IBM Granite 4.1 30B, publicado por el usuario 1bit-MONSTER. No se trata de una cuantización propia: el autor indica explícitamente que re-aloja los bytes de `ibm-granite/granite-4.1-30b-GGUF` sin modificarlos, en la revisión `26a44ffe9923eea39af3ad811b56c9b0071e4347`. El interés del repositorio no está en el modelo en sí, sino en las mediciones de rendimiento y calidad que acompanan al archivo para el motor de inferencia propietario del autor (1bit engine) sobre hardware Strix Halo.

El modelo base, Granite 4.1 30B, es un modelo conversacional de IBM con 28.865.728.512 parámetros reales (aproximadamente 28,9 mil millones) y licencia Apache 2.0. El repositorio ocupa 17,5 GB y contiene un único archivo GGUF de 4 bits. La model card incluye una advertencia de calidad relevante: el archivo Q4_K_M mide un 87,4 % de coincidencia top-1 (KLD media de 0,1424) frente al BF16 del modelo base, por debajo del umbral del 95 % que el propio autor considera aceptable para una cuantización publicitada.

Es relevante ahora porque documenta de forma transparente las limitaciones de una cuantización de 4 bits en un modelo de casi 30B, y porque ofrece cifras de throughput concretas (264 tok/s en prefill, 11,0 tok/s en generación) en un entorno de hardware consumer de gama alta (Strix Halo con backend Vulkan). Para producción, el propio autor recomienda usar Q8_0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IBM Granite 4.1; el repositorio solo contiene el GGUF) |
| Parametros totales | 28.865.728.512 (28,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. El repositorio es un espejo de bytes sin modificacion, por lo que no aporta detalles adicionales sobre el entrenamiento. La unica innovacion tecnica documentada es el proceso de cuantizacion Q4_K_M aplicado por IBM en el repositorio original, cuyos efectos en calidad se miden en esta model card.

Las mediciones de calidad se realizaron comparando el archivo Q4_K_M contra el BF16 del modelo base, usando 16 ventanas de 512 tokens sobre wikitext-2, en CPU, con fecha 2026-11-29. El resultado de 87,4 % de coincidencia top-1 y KLD media de 0,1424 indica una degradacion apreciable respecto al modelo completo.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Despliegue en hardware consumer de gama alta: el archivo Q4_K_M de 17,5 GB cabe en equipos con 24 GB o mas de memoria unificada o VRAM, como Strix Halo, y permite ejecutar un modelo de 28,9B en local con el motor 1bit.
- Pruebas de integracion con el motor 1bit: el repositorio documenta el comando `1bit serve -m granite-4.1-30b-Q4_K_M.gguf --device hrx`, util para validar la ruta HRX GPU del motor.
- Evaluacion comparativa de cuantizaciones: sirve como referencia medida (87,4 % top-1, KLD 0,1424) para decidir entre Q4_K_M, Q8_0 u otras variantes del mismo modelo.
- Prototipado de aplicaciones conversacionales en local: al ser un modelo conversacional con licencia Apache 2.0, permite experimentar sin restricciones de uso comercial.
- Benchmarking de throughput en Vulkan: las cifras de 264 tok/s en prefill y 11,0 tok/s en generacion permiten comparar backends y dispositivos.
- Educacion y divulgacion: la model card ejemplifica como medir la perdida de calidad de una cuantizacion de 4 bits con KLD y coincidencia top-1.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,4 % | 16 x 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,1424 | mismas condiciones |
| Prefill (pp512) | 264 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| Generacion (tg128) | 11,0 tok/s | Strix Halo, backend Vulkan, 2026-09 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de Vulkan corresponden a un backend que el autor indica que ya ha sido eliminado del motor; las mediciones en la ruta HRX GPU estan pendientes de re-medicion.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 17,5 GB; se necesita al menos esa cantidad mas overhead de contexto y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: si, en equipos con 24 GB o mas de VRAM o memoria unificada (por ejemplo, Strix Halo, segun las mediciones del autor); no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`); al ser un GGUF estandar, es compatible con llama.cpp y previsiblemente con Ollama, aunque no se documenta en la model card.
- Latencia y throughput: 264 tok/s en prefill y 11,0 tok/s en generacion en Strix Halo con Vulkan (mediciones de 2026-09, backend retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| granite-4.1-30b-GGUF Q4_K_M (este repo) | 28,9B | no disponible | Q4_K_M | Apache 2.0 | Espejo; 87,4 % top-1 vs BF16 |
| ibm-granite/granite-4.1-30b (BF16) | 28,9B | no disponible | BF16 | Apache 2.0 | Referencia de calidad completa |
| ibm-granite/granite-4.1-30b-GGUF (Q8_0 u otras) | 28,9B | no disponible | Q8_0 y otras | Apache 2.0 | Recomendado por el propio autor para calidad |

No se dispone de datos de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 87,4 % de coincidencia top-1 frente al 95 % que el autor considera aceptable para una cuantizacion publicitada. Para calidad, usar Q8_0 o superior.
- El repositorio no es una cuantizacion propia: es un espejo de bytes de IBM; cualquier problema de calidad proviene del archivo original Q4_K_M.
- Las cifras de rendimiento (264 tok/s prefill, 11,0 tok/s generacion) se midieron con un backend Vulkan ya retirado; las mediciones en HRX GPU estan pendientes.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsiblemente mayor que en BF16 por la degradacion de la cuantizacion.
- Limitaciones de contexto o idioma: no disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, heredada del modelo base.
- Para produccion: validar la calidad en la tarea concreta antes de desplegar Q4_K_M; considerar Q8_0 si el hardware lo permite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/granite-4.1-30b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- GGUF original de IBM: https://huggingface.co/ibm-granite/granite-4.1-30b-GGUF
- Revisión espejo: https://huggingface.co/ibm-granite/granite-4.1-30b-GGUF/tree/26a44ffe9923eea39af3ad811b56c9b0071e4347
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
