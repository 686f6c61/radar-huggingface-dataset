# lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo Inkling 2 Mini Unbound v3.1 de nokeepai, a su vez derivado de Inkling 2 Mini de Thinking Machines Lab. Lo publica lavendercomputing y está pensado para su uso con llama.cpp y otros runtimes compatibles con GGUF. El modelo es de tipo MoE (mixture of experts) y de generación de texto en inglés, con 26.070.386.816 parámetros totales según los metadatos del Hub.

Esta revisión concreta (v3.1, GSQ40-RCO update 300) corrige las escalas de bloque y los códigos de siete tensores `Q2_0` usando los pesos originales de Unbound y una matriz de importancia fijada, y preserva los pesos expert-down nativos en `NVFP4` de las capas 7 a 19 con sus escalas por experto. El archivo pesa 8.909.879.072 bytes, lo que equivale a 2,73410 bpw (bits por peso) medidos sobre el recuento original de pesos, incluyendo metadatos, alineación y tensores de escala.

Es relevante porque demuestra una técnica de cuantización mixta (Q2_0, Q1_0, Q4_1, Q5_1 y NVFP4 combinados) que reduce un modelo MoE de ~26.000 millones de parámetros a menos de 9 GB manteniendo una fidelidad razonable frente al profesor original: KLD de 0,32497 nats y perplejidad de 15,95 en una evaluación corta de ocho prefijos de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); arquitectura exacta no disponible |
| Parametros totales | 26.070.386.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: Q2_0, Q1_0, Q4_1, Q5_1, NVFP4 (bpw nominal 2,75; bpw real 2,73410) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de generación de texto (Thinking Machines Lab Inkling 2 Mini, adaptado por nokeepai como Inkling 2 Mini Unbound v3.1). No se dispone de detalles sobre número de expertos, dimensión de capas, tokens de entrenamiento ni si se aplicó RLHF o DPO. La model card indica que el modelo es solo de texto y que esta cuantización es una revisión posterior a la exportación de la actualización GSQ40-RCO 300 de Lavender Computing.

La innovación técnica principal de esta build es la cuantización mixta con corrección de `Q2_0`: se ajustan las escalas de bloque y los códigos de siete tensores `Q2_0` frente a los pesos originales de Unbound, y se conservan los pesos expert-down en `NVFP4` nativo de las capas 7-19 con sus escalas por experto. El optimizador se detuvo en la actualización 300, por lo que no procede de una nueva ejecución de RCO. El cargador debe soportar `inkling2_loop`, los tipos de tensor GGML incluidos (NVFP4, Q2_0, Q1_0, Q4_1, Q5_1 y otros) y los tensores `.scale` por experto.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno: no hay datos específicos publicados sobre capacidades de razonamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la model card indica explícitamente que es un modelo solo de texto.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en hardware con VRAM limitada: al ocupar menos de 9 GB en disco con 2,73410 bpw, el modelo puede ejecutarse en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) o incluso en configuraciones con menos memoria usando llama.cpp en CPU, algo inviable con el modelo original de 26.000 millones de parámetros en precisión completa.
- Inferencia local en estaciones de trabajo: gracias al formato GGUF y a la compatibilidad con llama.cpp, se puede integrar en aplicaciones de escritorio o servidores locales sin necesidad de infraestructura de GPU de datacenter.
- Prototipado de asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y su licencia Apache 2.0 permite uso comercial y modificación sin restricciones de copyleft.
- Evaluación de técnicas de cuantización mixta: este repositorio sirve como referencia práctica para investigadores que quieran comparar el impacto de Q2_0 corregido y NVFP4 nativo frente al profesor original, con métricas de KLD, perplejidad y acuerdo top-1 publicadas.
- Fine-tuning o destilación posterior: al ser Apache 2.0 y estar basado en un modelo abierto, se puede usar como punto de partida para ajustes específicos de dominio en inglés.
- Servicio de generación de texto en entornos con restricciones de memoria: para aplicaciones donde el throughput no es crítico pero el consumo de memoria sí lo es, el formato GGUF permite ajustar el número de capas en GPU y el resto en CPU.

## Benchmarks y rendimiento

Evaluación sobre ocho prefijos retenidos de 128 tokens (1.016 posiciones predichas), comparados con los logits del profesor nativo Unbound v3.1:

| Build | KLD de vocabulario completo (nats) ↓ | PPL ↓ | Acuerdo top-1 con el profesor ↑ |
|---|---:|---:|---:|
| u300 original | 0,36516 | 17,77 | 82,28 % |
| u300 con `Q2_0` corregido | 0,31462 | 16,41 | 82,68 % |
| u300 con `Q2_0` corregido + `NVFP4` nativo (este archivo) | 0,32497 | 15,95 | 83,27 % |

La model card advierte de que esta revisión no se ha evaluado en el corpus completo de Bartowski (148 filas), ni en los dos extractos de Bartowski, ni en el panel CUDA de longitud completa. Los resultados completos de benchmarks del u300 original no son aplicables a este archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 8,91 GB; con overhead de contexto y KV cache en F32 (la build se probó con F32 KV en CPU) se recomienda al menos 10-12 GB de VRAM para cargar todas las capas en GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 16 GB (por ejemplo, RTX 4080) puede requerir descargar algunas capas a CPU.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o superiores; en GPUs de 12-16 GB es posible con descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (probado en el commit `dfdfca22`), y cualquier runtime compatible con GGUF que soporte `inkling2_loop` y los tipos de tensor NVFP4, Q2_0, Q1_0, Q4_1 y Q5_1. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-GSQ-RCO-GGUF (este) | 26.070.386.816 totales (MoE) | no disponible | KLD 0,32497; PPL 15,95; top-1 83,27 % (evaluación corta) | apache-2.0 | GGUF en Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una versión experimental: no se ha evaluado en el corpus completo de Bartowski ni en el panel CUDA de longitud completa, por lo que los resultados de benchmarks son parciales.
- Solo admite inglés; no hay soporte multilingüe documentado.
- El modelo es solo de texto; no incluye capacidades de visión ni audio.
- Riesgo de alucinación: no hay datos específicos publicados, pero al ser una cuantización agresiva (2,73410 bpw) la fidelidad frente al modelo original se degrada (KLD 0,32497 nats, acuerdo top-1 del 83,27 %).
- La cuantización mixta requiere un runtime que soporte `inkling2_loop`, NVFP4, Q2_0, Q1_0, Q4_1, Q5_1 y los tensores `.scale` por experto; runtimes sin estos tipos no podrán cargar el archivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (nokeepai/Inkling-2-Mini-Unbound y Thinking Machines Lab Inkling 2 Mini) por si imponen restricciones adicionales.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto soportada.
- El archivo descargado es solo el modelo de texto; no incluye otros componentes.

## Enlaces

- Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/6966abffd2f447d3cf32d746a465a0fbdcb0de1e
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión anterior v2-u575: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/dfdfca22bce36f66b4cfa3e6c96f0c4d92dac0fe
