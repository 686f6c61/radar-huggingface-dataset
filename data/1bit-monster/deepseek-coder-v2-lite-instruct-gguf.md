# 1bit-MONSTER/DeepSeek-Coder-V2-Lite-Instruct-GGUF

## Resumen

Este repositorio es un re-host de un archivo GGUF cuantizado a Q4_K_M del modelo DeepSeek-Coder-V2-Lite-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: el autor declara que re-publica sin cambios los bytes generados por bartowski en `bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF` en la revision `8f248fa2072348f77a8bc37754e470de1f61866e`. El modelo base es DeepSeek-Coder-V2-Lite-Instruct, un modelo de codigo con arquitectura Mixture-of-Experts de aproximadamente 15,7 mil millones de parametros totales, pensado para generacion y razonamiento sobre codigo con modo instructivo conversacional.

La relevancia de esta ficha es practica: permite ejecutar el modelo MoE en hardware local modesto mediante llama.cpp o el motor propietario 1bit engine. El autor aporta mediciones de rendimiento en AMD Strix Halo (Ryzen AI MAX+ 395) y una advertencia explicita de calidad: el archivo Q4_K_M alcanza un 89,2 % de coincidencia top-1 y un KLD medio de 0,0526 frente al GGUF en precision completa, por debajo del umbral de calidad del 95 % que el propio autor se impone. Para uso con requisitos de fidelidad se recomienda Q8_0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del repo y modelo base |
| Parametros totales | 15.706.484.224 (~15,7 B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); el modelo base admite otras cuantizaciones GGUF en el repo de bartowski |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | deepseek-license (DeepSeek License Agreement, con restricciones de uso) |
| Formato de pesos | GGUF (archivo `DeepSeek-Coder-V2-Lite-Instruct-Q4_K_M.gguf`) |
| Tamano del repo | 10,4 GB |
| Descargas / likes | 959 descargas, 1 like |
| Creado / actualizado | 2026-09-26 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-Coder-V2-Lite-Instruct, emplea una arquitectura Mixture-of-Experts segun los tags del repositorio (`moe`, `coder`), con 15,7 B de parametros totales segun los metadatos del Hub. Al ser una variante cuantizada, este repositorio no contiene informacion sobre el proceso de entrenamiento original del modelo base: no se detallan tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La innovacion destacable de este repositorio no es arquitectonica, sino de despliegue: la cuantizacion Q4_K_M de bartowski, generada con `imatrix`, permite ejecutar el MoE completo en memoria unificada de un APU como Strix Halo. El autor publica metricas de fidelidad de la cuantizacion (89,2 % top-1, KLD 0,0526 en wikitext-2 con 16 contextos de 512 tokens, CPU) y una tabla de rendimiento en Vulkan, actualmente en proceso de remedicion en la ruta HRX.

## Capacidades

- Generacion de texto orientada a codigo, segun la denominacion `coder` del modelo base.
- Modo instructivo conversacional (sufijo `-Instruct` del modelo base).
- Razonamiento sobre codigo y tareas de programacion general, inferido de la familia DeepSeek-Coder-V2.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y asistencia de codigo en local: el archivo Q4_K_M (~10,4 GB de repo) permite cargar el MoE en memoria unificada de un APU Strix Halo con 128 GB de RAM compartida, ofreciendo asistencia de codigo sin salida a la nube.
- Integracion en IDE mediante servidor local: el motor 1bit engine expone un servidor compatible con endpoints GGUF (`1bit serve -m DeepSeek-Coder-V2-Lite-Instruct-Q4_K_M.gguf --device hrx`), apto para conectar un plugin de IDE al modelo local.
- Generacion de scripts y utilidades en entornos con requisitos de privacidad: al ejecutarse en local sin API externa, encaja en entornos donde el codigo no puede salir de la maquina.
- Prototipado rapido de pipelines de codigo: la cuantizacion Q4_K_M es valida para pruebas de concepto y evaluacion de flujos, aunque el autor recomienda Q8_0 o superior para calidad.
- Educacion y experimentacion con modelos MoE: permite estudiar el comportamiento de un MoE de ~16B en hardware de consumo o APU, con metricas de rendimiento publicadas (pp512: 2002 tok/s, tg128: 99,5 tok/s en Strix Halo Vulkan).
- Evaluacion comparativa de cuantizaciones: la ficha publica valores de KLD y top-1 frente a precision completa, lo que sirve para documentar el impacto real de Q4_K_M en tareas de generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de fidelidad de cuantizacion y rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a GGUF lineal (f32) | 89,2 % | wikitext-2, 16 x 512 tokens, CPU, 2026-11-29 |
| KLD medio frente a GGUF lineal (f32) | 0,0526 | wikitext-2, 16 x 512 tokens, CPU, 2026-11-29 |
| Umbral de calidad declarado por el autor | 95 % top-1 | No alcanzado por Q4_K_M |
| pp512 (prefill) | 2002 tok/s | Strix Halo, Vulkan, 2026-09 |
| tg128 (generacion) | 99,5 tok/s | Strix Halo, Vulkan, 2026-09 |

Nota: los numeros de Vulkan corresponden a un backend retirado; el autor indica que las cifras en la ruta HRX estan pendientes de remedicion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra oficial; el archivo Q4_K_M pesa ~10,4 GB, por lo que se necesita al menos ese espacio en memoria del dispositivo o memoria unificada, mas overhead de contexto y runtime.
- GPU recomendadas: AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S GPU y XDNA 2 NPU) es la plataforma objetivo del autor; no se publican recomendaciones para NVIDIA.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano (~10 GB) sugiere compatibilidad con GPU consumer de 12-16 GB o superiores, pero no hay datos verificados en la ficha.
- Opciones de despliegue: 1bit engine (ruta llama.cpp GGUF, comando `1bit serve`); al ser un GGUF estandar, es compatible en principio con llama.cpp y runners derivados, aunque el autor solo documenta la ruta 1bit.
- Latencia y throughput estimados: pp512 2002 tok/s y tg128 99,5 tok/s en Strix Halo con backend Vulkan (backend retirado; cifras HRX pendientes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/DeepSeek-Coder-V2-Lite-Instruct-GGUF (Q4_K_M) | 15,7 B totales | no disponible | pp512 2002 tok/s, tg128 99,5 tok/s (Strix Halo, Vulkan) | deepseek-license | Hugging Face (re-host) |
| bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF | 15,7 B totales | no disponible | referencia f32 usada para medir KLD; sin cifras de rendimiento en la ficha | deepseek-license | Hugging Face |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 15,7 B totales | no disponible | no disponible en la informacion proporcionada | deepseek-license | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de codigo de tamano similar (por ejemplo, variantes de Qwen o CodeLlama) con metricas verificadas.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 89,2 % top-1 y KLD 0,0526 frente al GGUF en f32, con un umbral declarado del 95 %. Para calidad se recomienda usar Q8_0 o un GGUF de mayor precision.
- No es una cuantizacion propia: el autor no ha convertido, cuantizado ni reescrito los bytes; el archivo proviene de bartowski en una revision concreta (`8f248fa2072348f77a8bc37754e470de1f61866e`).
- Licencia DeepSeek License Agreement: open y permisiva incluyendo uso comercial, pero con restricciones de uso para prevencion de abusos; no es equiparable a Apache/MIT. Revisar el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de alucinacion para este modelo en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idiomas: no disponible; la ficha no documenta longitud de contexto ni cobertura linguistica.
- Metricas de rendimiento vinculadas a un backend retirado (Vulkan en Strix Halo, 2026-09); las cifras actuales en la ruta HRX estan pendientes de remedicion.
- Repositorio con muy baja adopcion (959 descargas, 1 like) y mantenido por un tercero; para produccion conviene validar contra el repositorio original de deepseek-ai o el de bartowski.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-Coder-V2-Lite-Instruct-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Repositorio de cuantizacion original (bartowski): https://huggingface.co/bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF
- Revision concreta re-publicada: https://huggingface.co/bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF/tree/8f248fa2072348f77a8bc37754e470de1f61866e
- Motor 1bit engine (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales del laboratorio (Hugging Face Spaces): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
