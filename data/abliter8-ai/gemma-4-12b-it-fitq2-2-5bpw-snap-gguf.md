# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF

## Resumen

`Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF` es una cuantización GGUF de Gemma 4 12B (Google), un modelo multimodal de 11,96 mil millones de parámetros con ventana de contexto de 262.144 tokens que acepta texto, imagen y audio como entrada. El checkpoint original es `google/gemma-4-12B-it`, y este repositorio, publicado por `abliter8-ai`, empaqueta sus pesos cuantizados a 2,5 bits por peso (bpw) en un único archivo GGUF de 5,52 GB (5,14 GiB).

El propósito concreto del paquete es ejecutar el modelo en equipos ARM con Snapdragon X mediante el motor snapFIT, un fork de llama.cpp que añade los kernels de FITQ 2.0 (Fewest-Instruction Trellis Quantisation). El autor documenta una ejecución grabada en un Snapdragon X X1-26-100 con 32 GB de memoria unificada: 23,13 tok/s con modelo borrador y 11,16 tok/s sin él, con un pico de memoria de 14,47 GB y contexto configurado a 36.864 tokens.

Su relevancia es doble: por un lado, muestra la compresión extrema de un modelo de ~12B en un archivo de 5,5 GB; por otro, es un caso ilustrativo de la brecha entre cuantizaciones "estándar" GGUF (Q4_0, Q5_K, etc.) y formatos propietarios de cuantización que requieren runtimes modificados. El propio autor advierte de que llama.cpp estándar no puede ejecutar este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer, segun la arquitectura del modelo base); text-only en esta cuantizacion (el pipeline del Hub es image-text-to-text y el base acepta texto, imagen y audio) |
| Parametros totales | 11.963.983.536 (≈12B; 11,96B segun el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 36.864 tokens configurados en la ejecucion registrada |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (329 tensores FITQ 2.0, 338 F32, 1 Q8_0; embeddings y tensores auxiliares en 8 bits) |
| Idiomas soportados | No disponible (el Hub no declara lista de idiomas) |
| Licencia | apache-2.0 en el Hub, con enlace a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | GGUF (archivo único `gemma-4-12b-it-fitq2-2.5bpw-snap.gguf`, 5.523.856.384 bytes) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, de Google: 11,96B parámetros, entrada multimodal (texto, imagen y audio) y ventana de 262.144 tokens. No se ha publicado en la información disponible el esquema de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o variantes de atención) del modelo original.

Esta variante es exclusivamente una cuantización de post-entrenamiento: el autor indica que los tensores conservan los códigos FITQ 2.0 del padre `2.5 bpw` y que el embebido de tokens y los tensores auxiliares pequeños están a 8 bits. La técnica FITQ (Fewest-Instruction Trellis Quantisation) es un formato abierto de pesos y cuantizador de Morrowm, cuyo detalle técnico queda fuera del material proporcionado. El resultado es un GGUF de 5,14 GiB: el packer verificó capa a capa frente a una copia a 8 bits de los mismos pesos con similitud coseno superior a 0,999, y cuatro respuestas cortas en Snapdragon coincidieron con decodificación estándar.

La degradación de calidad medida por el autor es sustancial frente a tiers superiores: PPL 25,6430 frente a 20,8800 de la referencia BF16, con KLD media 0,6411 (0,0703 a 4,5 bpw), mediana 0,3382 y p90 1,5514.

## Capacidades

- Generación de texto conversacional e instruccional (checkpoint `it`, ajustado a instrucciones).
- Multimodalidad declarada en el modelo base: entrada de texto, imagen y audio; esta cuantización GGUF es text-only.
- Razonamiento y comprensión de contexto largo: la ventana del modelo base es de 262.144 tokens, aunque la ejecución documentada usa 36.864.
- Capacidades que el Hub atribuye a traves de tags: `conversational`, `endpoints_compatible`, `image-text-to-text`.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible (no se declara lista de idiomas).
- Capacidades especiales (modo de pensamiento, decodificación especulativa con modelo borrador): la decodificación con borrador está soportada por el motor snapFIT y se midió duplicando el throughput (11,16 → 23,13 tok/s).

## Casos de uso

- Inferencia local en portátiles ARM con Snapdragon X: empaquetar un modelo de ~12B en 5,5 GB permite ejecutarlo en equipos con 32 GB de memoria unificada, con 11,16 tok/s sin borrador y 23,13 tok/s con borrador. Es el escenario para el que el autor construyó el pack.
- Asistentes de chat de contexto largo en entornos con memoria restringida: la ventana de 36.864 tokens en la ejecución registrada permite conversaciones multi-turno extensas sin salir de los 14,47 GB de pico medidos.
- Desarrollo y validación de kernels de cuantización: como caso de prueba real de FITQ 2.0 sobre una arquitectura `gemma4`, útil para comparar KLD y PPL frente a tiers a 4,5 bpw.
- Integración en pipelines edge/on-device: escenarios de resumen, clasificación y generación corta donde la latencia primaria importa más que la fidelidad al modelo original.
- Evaluación comparativa de degradación: el par de métricas (KLD 0,6411, PPL 25,6430) sirve como referencia para decidir si 2,5 bpw cubre un requisito de calidad o si conviene subir de tier.
- Despliegue de endpoints compatibles con la API del Hub (`endpoints_compatible`) limitado a entornos que puedan ejecutar el runtime requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K). Las únicas cifras aportadas por el autor son métricas de cuantización y de ejecución:

| Metrica | Valor | Nota |
|---|---|---|
| Perplexity (PPL) | 25,6430 | Referencia BF16: 20,8800 |
| KLD media | 0,6411 | 0,0703 a 4,5 bpw |
| KLD mediana | 0,3382 | — |
| KLD p90 | 1,5514 | — |
| Throughput con borrador | 23,13 tok/s | Snapdragon X X1-26-100, 32 GB, 1 ejecución |
| Throughput sin borrador | 11,16 tok/s | Misma configuración |
| Memoria pico | 14,47 GB | Medida el 2026-12-26 |
| Contexto en la prueba | 36.864 tokens | Frente a 262.144 del modelo base |

## Requisitos de hardware

- VRAM/memoria: el archivo ocupa 5,14 GiB de descarga, pero el autor advierte de que no es el requisito de memoria: hay que sumar la caché de contexto y los buffers del motor. Pico registrado: 14,47 GB con 36.864 tokens de contexto.
- GPU/plataforma recomendada: Snapdragon X X1-26-100 Oryon con 32 GB de memoria unificada, Ubuntu 26.04.1 LTS, kernel 7.2.2-jg1-memlat.
- Otros equipos: el autor remite explícitamente a un pack hermano `-BASALT` para GPU NVIDIA de 16 GB; este archivo es solo para Snapdragon.
- Runtime obligatorio: snapFIT (GitHub `abliter8-ai/snapFIT`), build `snapfit-build12-vk`, rama `llama.cpp 1.2.0-dev` con kernels FITQ2 y repack de CPU filtrado por prioridad. llama.cpp estándar no puede ejecutarlo.
- Despliegue: vLLM, Ollama y TGI no están indicados como compatibles en la información disponible.
- Latencia y throughput: 23,13 tok/s con borrador y 11,16 tok/s sin él, medidos en una sola ejecución sobre un solo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (Gemma 4 12B FITQ2 2,5 bpw, Snap) | 11,96B | 262.144 (modelo base) | FITQ 2.0, 2,5 bpw, 5,52 GB | 11,16 / 23,13 tok/s en Snapdragon X; KLD 0,6411 | apache-2.0 con licencia Gemma 4 | GGUF para snapFIT |
| Gemma 4 12B FITQ2 4,5 bpw (misma familia) | 11,96B | 262.144 | FITQ 2.0, 4,5 bpw | KLD 0,0703 (fidelidad muy superior) | apache-2.0 con licencia Gemma 4 | GGUF para el mismo motor; consume más memoria |
| Gemma 4 12B FITQ2 `-BASALT` (pack hermano) | 11,96B | 262.144 | FITQ 2.0 | no disponible en el material | apache-2.0 con licencia Gemma 4 | Destinado a RTX NVIDIA de 16 GB |
| `google/gemma-4-12B-it` BF16 (base) | 11,96B | 262.144 | BF16 | PPL 20,8800 | Licencia Gemma 4 | Hub de Google |

## Limitaciones y advertencias

- Requiere un runtime modificado: sin snapFIT (fork de llama.cpp con kernels FITQ 2.0) el archivo no carga en llama.cpp estándar.
- Solo text-only: aunque el modelo base acepta imagen y audio, esta cuantización GGUF no incluye esas modalidades.
- Fidelidad reducida: a 2,5 bpw la KLD media sube hasta 0,6411 (frente a 0,0703 a 4,5 bpw) y la PPL pasa de 20,8800 (BF16) a 25,6430; el autor describe este tier como el punto donde la KLD "sube bruscamente". No se recomienda para tareas que exijan alta fidelidad al modelo original.
- Evidencia de rendimiento mínima: un único registro de ejecución (1 run) en un solo dispositivo y un solo build de motor; el resto de hardware está "no probado", no oficialmente soportado.
- Contexto de trabajo documentado (36.864 tokens) es muy inferior a la ventana declarada por el modelo base (262.144): el consumo de memoria de la caché KV a 262.144 tokens no está medido en el material.
- Incompatibilidad declarada con GPU NVIDIA para este archivo (existe un pack `-BASALT` aparte).
- Licencia: el Hub etiqueta el repo como apache-2.0, pero el propio modelo card enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) y el modelo base es de Google; hay que revisar los términos aplicables antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repo ocupa 19,3 GB en total (11 archivos) aunque el archivo de pesos sea de 5,14 GiB.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF
- Archivo de pesos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF/blob/7b6b69a3beac845ef4b4ef9f3dfbc25061846dc8/gemma-4-12b-it-fitq2-2.5bpw-snap.gguf
- Árbol de archivos de la revisión: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF/tree/7b6b69a3beac
- Modelo base en el Hub: https://huggingface.co/google/gemma-4-12B-it
- Modelo base (revisión): https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
