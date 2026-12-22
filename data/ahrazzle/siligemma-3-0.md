# ahrazzle/SiliGemma-3.0

## Resumen

SiliGemma-3.0 es una redistribución cuantizada y de inferencia bare-metal del modelo `google/gemma-4-E4B-it`, un modelo de lenguaje instruction-tuned de 8.000 millones de parámetros totales y 4.500 millones efectivos, con 42 capas, vocabulario de 262.144 tokens y contexto de hasta 128.000 tokens. Lo publica el usuario `ahrazzle` bajo el identificador `ahrazzle/SiliGemma-3.0`, con licencia Apache 2.0 y un repositorio de 3,1 GB.

El modelo no es un checkpoint estándar de `transformers`: los pesos se empaquetan en el formato propietario `.slgb v4` y se ejecutan mediante un motor CUDA bare-metal para GPUs NVIDIA Ampere (`sm_86`) del repositorio `Moissanite-Labs/gemma`. La propuesta técnica combina cuantización de dos niveles (226 capas lineales a 4,5 bits por peso y 118 capas sensibles a 8,5 bits por peso), prerrotación ortogonal `Had.16.3` por bloques de 16 pesos para redistribuir valores atípicos, corrección de errores `SECDED(72,64)` en el 100 % de las palabras de peso y una caché KV opcional de 3 bits con compresión de 5,22x frente a BF16.

Su relevancia radica en que permite ejecutar un modelo de 8.000 millones de parámetros con contexto de 128.000 tokens en una GPU de 8 GiB (se midió en una RTX 3080 Laptop) con un consumo de arena estática de 4.994,31 MiB con caché BF16 o 3.322,14 MiB con caché de 3 bits, manteniendo una calidad cercana al ancla BF16. Está orientado a investigadores e ingenieros que evalúan pesos cuantizados y runtimes personalizados, no a un uso directo con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E4B-it`), 42 capas, 24 capas productoras de KV y 18 capas con KV compartida |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | 4.500 millones (4,5B efectivos) |
| Longitud de contexto | Hasta 128.000 tokens |
| Tipos de cuantizacion | `.slgb v4` de dos niveles: 226 lineales a 4,5 bpw y 118 lineales a 8,5 bpw; caché KV opcional de 3 bits (3,0625 bpw, 5,22x frente a BF16) |
| Idiomas soportados | Ingles y multilingue (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.slgb v4` (archivo `gemma4_e4b_farkas_v4.slgb`, 3.042.551.676 B); desquantizable para comprobaciones en PyTorch |

Datos adicionales: vocabulario de 262.144 tokens; SHA-256 del artefacto principal `6cab2be2f0a6280e0b693a7edaa65e09a92502bb9ee1f5eb7f19a25a69886dd5`; SASS para `sm_86` con <= 48 registros, 0 B de stack frame, 0 B de memoria local y 0 spill en 57 kernels ejecutables y 50 kernels de librería.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer instruction-tuned de 42 capas con 24 capas que producen entradas de KV y 18 que comparten KV, lo que reduce el coste de memoria de la caché de atención. Sobre esa base, esta release no reentrena: aplica una cuantización post-entrenamiento con dos niveles de precisión. Las 226 capas lineales menos sensibles se almacenan a 4,5 bits por peso, mientras que 118 capas (la mayoría de las proyecciones del camino de embeddings, todas las proyecciones de valor y salida y algunas otras) se elevan a 8,5 bits por peso.

La innovación técnica principal es la prerrotación `Had.16.3`: cada bloque de 16 pesos se rota mediante una transformación ortogonal antes del redondeo, de modo que los valores atípicos se distribuyen de forma más uniforme y la rejilla de 4 bits pierde menos precisión. Además, cada palabra de peso de 64 bits lleva bits de comprobación `SECDED(72,64)` en línea: un bit volteado se corrige en el registro y dos bits volteados se detectan y provocan la reversión del paso antes de confirmar nada. La caché KV opcional rota las claves y valores con `H_16` o `H_32` multiplicado por `Had.16.3` y los almacena como códigos de 3 bits con una escala pequeña. La ejecución es estática y sin asignaciones dinámicas: la arena completa se dimensiona antes del primer token y las guardas rechazan posiciones fuera de rango (`pos >= T_ctx_cap`) o un token de inicio de secuencia incorrecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instruction-tuned, heredada del modelo base `gemma-4-E4B-it`.
- Razonamiento y matemáticas: el autor reporta evaluación en GSM8K con NLL de 2,3686 frente a 2,3646 del ancla BF16.
- Comprensión lectora y conocimiento general: evaluación en ARC-Easy con 95,31 % frente a 96,88 % del ancla BF16.
- Recuperación de información en contexto largo: 100,00 % en la prueba Passkey con contexto de hasta 128.000 tokens.
- Capacidades multilingües según los metadatos del modelo base (inglés y multilingüe).
- Ejecución con caché KV comprimida a 3 bits para ampliar el contexto efectivo en GPUs de 8 GiB.
- Protección de integridad de pesos mediante ECC `SECDED(72,64)` en el 100 % de las palabras de peso.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación de cuantización de dos niveles: investigadores que comparan el impacto de 4,5 bpw frente a 8,5 bpw en capas sensibles pueden ejecutar este checkpoint y medir la degradación frente al ancla BF16 con las métricas ya publicadas (WikiText-2, GSM8K, ARC-Easy, Passkey).
- Inferencia de contexto largo en hardware limitado: con la caché KV de 3 bits, el modelo cabe en 3.322,14 MiB de arena estática para 128.000 tokens, lo que permite procesar documentos extensos o conversaciones multi-turno largas en una GPU de 8 GiB como una RTX 3080 Laptop.
- Desarrollo y validación de runtimes CUDA bare-metal: el repositorio `Moissanite-Labs/gemma` sirve como referencia para implementar kernels `sm_86` sin spill (<= 48 registros, 0 B de stack) y formatos de pesos con ECC en línea.
- Procesamiento por lotes en servidores de gama media: el autor reporta 458,89 tok/s con `B=16` y caché BF16, y 400,10 tok/s con caché de 3 bits, lo que permite servir cargas moderadas en GPUs Ampere sin necesidad de A100 o H100.
- Estudio de tolerancia a fallos en memoria: la combinación de `SECDED(72,64)` y reversión de pasos ante doble bit flip es un caso práctico para investigar fiabilidad de inferencia en entornos con errores de memoria.
- Pruebas de compresión de caché KV: la rotación `H_16`/`H_32` con `Had.16.3` y almacenamiento de 3 bits permite medir el compromiso entre compresión (5,22x frente a BF16) y calidad (incremento de 0,0293 en WikiText-2 y 0,0474 en GSM8K).
- Despliegue de un asistente conversacional en inglés para entornos con GPU Ampere de 8 GiB, siempre que se acepte la dependencia del motor bare-metal y no se requiera integración con `transformers`.

## Benchmarks y rendimiento

| Metrica | SiliGemma-3.0 (cuantizado) | Ancla BF16 (`gemma-4-E4B-it`) | Diferencia |
|---|---|---|---|
| WikiText-2 NLL | 4,8166 | 4,8152 | +0,0014 |
| GSM8K NLL | 2,3686 | 2,3646 | +0,0040 |
| ARC-Easy | 95,31 % | 96,88 % | -1,57 puntos |
| Passkey | 100,00 % | no disponible | no disponible |

Con caché KV de 3 bits, el autor reporta un coste adicional de +0,0293 en WikiText-2 y +0,0474 en GSM8K, además de una menor paridad en razonamiento multi-paso frente a PyTorch.

Rendimiento de inferencia medido en RTX 3080 Laptop (`sm_86`, 8 GiB):

| Configuracion | B=1 | B=16 |
|---|---|---|
| Caché KV BF16 | 72,38 tok/s | 458,89 tok/s |
| Caché KV 3 bits | 68,31 tok/s | 400,10 tok/s |

## Requisitos de hardware

- VRAM estimada: 4.994,31 MiB de arena estática para contexto de 128.000 tokens con caché KV BF16; 3.322,14 MiB con caché KV de 3 bits. El repositorio ocupa 3,1 GB en disco (artefacto `.slgb` de 3,04 GB).
- GPU recomendadas: NVIDIA Ampere con capacidad de cómputo `sm_86` y al menos 8 GiB de VRAM; el autor midió en una RTX 3080 Laptop. No se documenta compatibilidad con A100, H100 ni arquitecturas distintas de `sm_86`.
- Cabe en GPU de consumo: sí, en GPUs Ampere de 8 GiB como la RTX 3080 Laptop; no se confirma soporte en RTX 4090 (Ada, `sm_89`) ni en GPUs anteriores.
- Opciones de despliegue: motor bare-metal `sm_86` del repositorio `Moissanite-Labs/gemma`; los pesos pueden desquantizarse para comprobaciones en PyTorch, pero no es un modelo drop-in de `transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 72,38 tok/s con `B=1` y 458,89 tok/s con `B=16` usando caché BF16; 68,31 tok/s y 400,10 tok/s con caché de 3 bits.
- Compilación: SASS para `sm_86` con <= 48 registros, 0 B de stack frame, 0 B de memoria local y 0 spill en 57 kernels ejecutables y 50 kernels de librería.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-3.0 | 8B totales / 4,5B efectivos | 128K | `.slgb v4` + motor `sm_86` | Apache 2.0 | Hugging Face, 289 descargas |
| `google/gemma-4-E4B-it` | 8B totales / 4,5B efectivos | 128K | Pesos originales (no especificado) | Apache 2.0 | Hugging Face (modelo base) |
| `ahrazzle/Gemma-4-E4B-it-Hadamard-SECDED-KVCompression-v3-mlabs` | 8B totales / 4,5B efectivos | 128K | `.slgb v4` + motor `sm_86` | Apache 2.0 | Hugging Face (mismo autor, nombre anterior) |

La comparativa con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada. El modelo base y la release con nombre anterior comparten arquitectura y esquema de cuantización; la diferencia principal es el identificador del repositorio y la fecha de publicación.

## Limitaciones y advertencias

- No es un modelo drop-in de `transformers`: requiere el motor bare-metal `sm_86` del repositorio `Moissanite-Labs/gemma` o desquantizar los pesos para comprobaciones en PyTorch.
- Compatibilidad restringida a GPUs NVIDIA Ampere (`sm_86`) con 8 GiB; no se documenta soporte para arquitecturas anteriores ni posteriores.
- La cuantización introduce degradación medible: ARC-Easy cae 1,57 puntos frente al ancla BF16 y la caché KV de 3 bits añade +0,0293 en WikiText-2 y +0,0474 en GSM8K, con menor paridad multi-paso.
- La caché KV de 3 bits reduce el throughput (68,31 frente a 72,38 tok/s con `B=1`) y puede afectar a tareas de razonamiento multi-paso.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- El soporte multilingüe se declara en los metadatos, pero no se aportan benchmarks por idioma; la evaluación publicada es en inglés.
- La licencia Apache 2.0 se aplica a esta release, pero el modelo base remite a `https://ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar `NOTICE_UPSTREAM_LICENSE.txt` antes de uso comercial.
- El repositorio tiene 289 descargas y 0 likes, sin validación comunitaria extensa; el autor recomienda verificar `SHA256SUMS` tras la descarga.
- No se documenta soporte de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-3.0
- Repositorio del motor bare-metal: https://github.com/Moissanite-Labs/gemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
- Release con nombre anterior: https://huggingface.co/ahrazzle/Gemma-4-E4B-it-Hadamard-SECDED-KVCompression-v3-mlabs
