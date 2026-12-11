# AXERA-TECH/MiniCPM5-15B-A2.5B-AX8860-llama.cpp

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB (la familia MiniCPM), empaquetado y adaptado por AXERA-TECH para su ejecución sobre la NPU del SoC Axera AX8860 mediante una bifurcación propia de llama.cpp con kernels ggml-axera. El modelo cuenta con 15.002.569.600 parámetros totales y activa 16 de sus 160 expertos por token, lo que da un presupuesto de cómputo activo de aproximadamente 2.500 millones de parámetros (de ahí el sufijo A2.5B). Es un checkpoint de solo texto, sin componente de visión, pese a que otras variantes de la familia MiniCPM sí incorporan capacidades multimodales.

Este repositorio no distribuye los pesos en formato estándar, sino una compilación específica para hardware Axera: un GGUF con expertos cuantizados en NVFP4 y el resto de pesos en FP8, acompañado de kernels de NPU precompilados y un fichero de pesos del lado de la NPU (`minicpm5-banks.bin`, 8,3 GB). Su relevancia radica en que demuestra la viabilidad de servir un MoE de 15B con contexto de hasta 262.144 tokens en un SoC de borde, con velocidades de decodificación de 52-62 tokens/s en contextos cortos.

La licencia no se declara en la información disponible, y el repositorio tiene un uso muy específico: solo funciona en un AX8860 con el SDK V0.9.0 y la bifurcación de llama.cpp del autor. No es un checkpoint de propósito general para GPU de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 160 expertos, 16 activos por token |
| Parámetros totales | 15.002.569.600 |
| Parámetros activos | ~2.500 millones (16 de 160 expertos) |
| Longitud de contexto | Hasta 262.144 tokens (por defecto 32.768) |
| Tipos de cuantización | Expertos NVFP4, resto FP8 (GGUF empaquetado) |
| Idiomas soportados | No disponible (la model card solo muestra ejemplos en chino e inglés) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`minicpm5-15b-nvfp4-fp8.gguf`, 9,1 GB) + pesos NPU (`kernels/minicpm5-banks.bin`, 8,3 GB) |
| Tamaño del repositorio | 18,2 GB |
| Hardware objetivo | NPU Axera AX8860 (4 núcleos), SDK V0.9.0 |
| Servidor | Compatible con API OpenAI (`endpoints_compatible`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE de 160 expertos y enrutamiento de 16 expertos por token, lo que sitúa el cómputo activo en torno a 2.500 millones de parámetros sobre un total de 15.000 millones. El checkpoint es de solo texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación; esos datos pertenecen a la model card original de MiniCPM5-15B-A2.5B, que no se incluye en esta información.

La innovación destacable de este repositorio no está en el modelo sino en el runtime: la bifurcación `ZHEQIUSHUI/llama.cpp` (rama `axera-dev`, commit `67e3f3563`) implementa decodificación del modelo completo en un único kernel sobre la NPU, con expertos en NVFP4 (con tensores acompañantes `.scale`) y el resto de pesos en FP8. El GGUF resultante solo carga correctamente con esta bifurcación; el llama.cpp upstream no lo soporta. El KV cache ocupa 28 KiB por token (unos 0,9 GiB a 32.768 tokens y unos 7 GiB a 262.144).

## Capacidades

- Generación de texto conversacional en chino e inglés (único soporte demostrado en la model card).
- Razonamiento con modo de pensamiento opcional: el servidor arranca con el pensamiento desactivado y puede activarse con `REASONING=on|auto`, o controlarse por petición con `chat_template_kwargs.enable_thinking`.
- Recuperación de información en contextos muy largos: la prueba needle supera los 14.000, 60.000 y 199.768 tokens.
- Servidor compatible con la API de OpenAI, con memoria multi-turno funcional.
- Sin capacidades de visión: el checkpoint es explícitamente de solo texto.
- No se documenta soporte de tool calling, function calling ni flujos de agente multi-paso en la información disponible.
- El rendimiento multilingüe más allá del chino e inglés no está documentado.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo corre íntegramente en la NPU de un AX8860 con 62 tokens/s de decodificación en contextos cortos, lo que permite desplegar un chatbot local sin conexión a la nube y sin GPU dedicada.
- Procesamiento de documentos largos en el dispositivo: con hasta 262.144 tokens de contexto y recuperación correcta en pruebas needle a ~200.000 tokens, es adecuado para resumir o consultar manuales, contratos o expedientes extensos localmente.
- Servicio interno compatible con OpenAI: al exponer un endpoint compatible, se puede integrar como backend en aplicaciones existentes que ya usan el SDK de OpenAI, cambiando solo la URL base y el puerto (`sh run.sh -s 8080`).
- Análisis de registros o telemetría de gran volumen: la ventana de 256k tokens permite ingerir lotes grandes de logs en una sola pasada, con la salvedad de que la velocidad de decodificación cae a 5,4 tokens/s a máxima longitud.
- Escenarios con requisitos de privacidad: al ejecutarse en hardware local sin salida a red, encaja en entornos donde los datos no pueden enviarse a APIs externas (sanidad, administración, industria).
- Prototipado de aplicaciones MoE en silicio de borde: sirve como banco de pruebas para evaluar el equilibrio entre calidad de un MoE de 15B y el coste energético de una NPU de bajo consumo frente a soluciones en GPU.
- Traducción o generación de contenido chino-inglés en kioscos o terminales físicos: el rendimiento medido (PPL en chino de 11,35-11,45 en contextos de 256 a 2.048 tokens) respalda un uso de generación de texto de calidad media en esos idiomas.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento del runtime, no de calidad en benchmarks estándar (MMLU, HumanEval, GSM8K no aparecen). Se reproducen a continuación las tablas de la model card.

Rendimiento de decodificación y prompt (AX8860, 128 tokens generados):

| Prompt (tokens) | Tiempo de prompt | Decodificación (tokens/s) |
|---|---:|---:|
| 6 | 0,11 s | — |
| 47 | 0,14 s | — |
| 1.963 | 0,59 s | 56,6 |
| 3.908 | 1,24 s | 52,0 |

Contexto largo:

| Prompt (tokens) | `-c` | Tiempo de prompt | Decodificación (tokens/s) |
|---|---:|---:|---:|
| 14.000 | 20.480 | 6,85 s | 35,0 |
| 60.000 | 65.536 | 81 s | 14,9 |
| 199.768 | 262.144 | 803 s | 5,4 |

Calidad (PPL en chino, conjunto interno, NPU frente a CPU con los mismos pesos):

| Configuración | NPU | CPU |
|---|---:|---:|
| `-c 256 --chunks 4` | 11,45 | 11,37 |
| `-c 2048 --chunks 2` | 11,35 | 11,39 |
| `-c 4096 --chunks 2` | 17,11 | 17,12 |
| `-c 16384 --chunks 1` | 16,68 | 16,65 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware imprescindible: SoC Axera AX8860 con NPU de 4 núcleos; el runtime ocupa los 4 núcleos y el servidor arranca con `-np 1`.
- SDK verificado: V0.9.0.
- VRAM/espacio: pesos GGUF de 9,1 GB más pesos NPU de 8,3 GB (repo total de 18,2 GB); KV cache de 28 KiB por token (0,9 GiB a 32.768 tokens, 7 GiB a 262.144).
- No es ejecutable en GPU de consumo (RTX 4090, etc.) ni en CPU de propósito general con este paquete: los kernels y pesos están compilados para la NPU Axera. La model card menciona comparaciones en CPU solo como referencia de PPL con los mismos pesos, no como vía de despliegue soportada.
- Opciones de despliegue: scripts `run.sh` (texto, chat interactivo o servidor) y `bench.sh`; servidor compatible con OpenAI en el puerto indicado.
- Latencia y throughput: 52-62 tokens/s de decodificación en contextos cortos, 35 tokens/s a 14k, 14,9 tokens/s a 60k y 5,4 tokens/s a ~200k; primera carga de unos 45 segundos.
- Determinismo: la salida en la NPU no es bit a bit determinista entre ejecuciones, incluso con `temperature 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este repo) | 15B | ~2,5B | 262.144 | No disponible | Solo NPU AX8860 |
| MiniCPM5-15B-A2.5B (checkpoint original) | 15B | ~2,5B | No disponible | No disponible | GPU/CPU estándar |
| Mixtral 8x7B | 46,7B | ~12,9B | 32.768 | Apache 2.0 | GPU/CPU (llama.cpp, vLLM) |
| Qwen2.5-14B | 14,7B | denso | 131.072 | Apache 2.0 (mayoría de variantes) | GPU/CPU (llama.cpp, vLLM) |

La comparación con Mixtral y Qwen2.5 es orientativa por tamaño y categoría; no se dispone de resultados de benchmarks de este checkpoint frente a ellos. La diferencia clave de esta distribución frente a cualquier alternativa es la dependencia de hardware: solo funciona en AX8860.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que consultar la model card original de MiniCPM5-15B-A2.5B antes de cualquier despliegue productivo.
- Bloqueo de hardware: el GGUF con expertos NVFP4 solo carga con la bifurcación `ZHEQIUSHUI/llama.cpp` rama `axera-dev`; el llama.cpp upstream falla. No hay portabilidad a GPU.
- Solo texto: sin visión, audio ni otras modalidades.
- Idiomas no documentados más allá de chino e inglés; el rendimiento en castellano no está verificado.
- No determinismo en la NPU: peticiones idénticas pueden divergir tras varias frases incluso con `temperature 0`, lo que complica la reproducibilidad y las pruebas automatizadas.
- Degradación fuerte con contexto largo: de 62 a 5,4 tokens/s entre contexto corto y 200k tokens, y tiempos de prompt de hasta 803 s.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de sesgos.
- Sin soporte documentado de tool calling ni de flujos de agente, lo que limita su uso en pipelines automatizados complejos.
- El proceso debe terminarse con `SIGTERM` por PID; no se documenta gestión de errores ni reinicio automático.
- Repositorio con muy poca tracción (56 descargas, 1 like) y una única versión publicada; madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM5-15B-A2.5B-AX8860-llama.cpp
- Fork de llama.cpp utilizado: https://github.com/ZHEQIUSHUI/llama.cpp (rama `axera-dev`, commit `67e3f3563`)
- Model card original de MiniCPM5-15B-A2.5B: no disponible en la información proporcionada
- Paper, blog o demo oficiales: no disponibles en la información proporcionada
