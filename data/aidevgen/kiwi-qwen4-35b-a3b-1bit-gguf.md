# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi-Qwen4-35B-A3B-1bit-GGUF es una cuantización experimental en formato GGUF del modelo Qwen4-35B-A3B (arquitectura MoE, 56.376.690.560 parámetros totales según los metadatos del Hub), publicada por aidevgen. Su objetivo es ofrecer la variante más ligera posible del modelo base para equipos con poca RAM: ocupa unos 21 GB en disco (9,63 GB + 11,52 GB repartidos en dos ficheros), frente a los aproximadamente 34 GB de la variante Mango del mismo autor. Está pensada para inferencia en CPU con llama.cpp, ik_llama.cpp o el motor propio de aidevgen.

La receta parte del GGUF 1-bit `UD-IQ1_S` de Unsloth, cuyos expertos enrutados se almacenan a 1-2 bits por peso (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS). Sobre esa base, aidevgen aplicó su receta de tensores "dense" de lectura permanente (Q4_K, con el grupo hyper-connection en Q5_K) bajo una regla de "nunca aumentar": un tensor solo se modifica si el tipo de la receta es más pequeño que el que distribuyó Unsloth. El resultado son 272 tensores de lectura permanente rebajados y los 123 tensores de expertos enrutados idénticos byte a byte al fichero de Unsloth (verificado tensor a tensor con SHA-256).

El modelo está marcado como EXPERIMENTAL por el autor: es algo más rápido que Mango en CPU, pero diverge aproximadamente tres veces más respecto al modelo original. La licencia es aidevgen-community-license-1.0 (etiquetada como "other"), no una licencia estándar de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta de arquitectura GGUF: `qwen4exp`); transformer con expertos enrutados y grupo hyper-connection |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | no disponible como spec oficial; el comando de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | Mixta: expertos enrutados en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS; tensores dense en Q4_K y grupo hyper-connection en Q5_K |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (dos ficheros: 9,63 GB + 11,52 GB; repo de 21,2 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales y una arquitectura identificada en el GGUF como `qwen4exp`. Kiwi no reentrena el modelo: es una cuantización derivada del GGUF 1-bit `UD-IQ1_S` de Unsloth, sobre el que aidevgen aplicó su receta de tensores dense de lectura permanente (Q4_K, con el grupo hyper-connection en Q5_K) respetando una regla de "nunca aumentar" que impide que ningún tensor crezca respecto al fichero de Unsloth.

Los 123 tensores de expertos enrutados permanecen idénticos byte a byte al fichero original (comprobado con SHA-256), mientras que 272 tensores de lectura permanente fueron rebajados. Un detalle técnico relevante: esos tensores rebajados se recuantizaron a partir de los valores ya cuantizados de Unsloth, lo que introduce una segunda etapa de redondeo y explica parte de la pérdida de fidelidad. El modelo incluye un draft head MTP (multi-token prediction) empleado para decodificación especulativa de un token por delante. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código y matemáticas: el autor midió la divergencia con 8 prompts de prueba que cubren chat, código, matemáticas y prosa.
- Inferencia en CPU mediante llama.cpp (b12969 o superior), ik_llama.cpp o el motor de aidevgen.
- Decodificación especulativa con el draft head MTP integrado (un token por delante).
- Compatible con endpoints (tag `endpoints_compatible`), con soporte de plantilla Jinja (`--jinja`).
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la etiqueta `language: en`.

## Casos de uso

- Inferencia local en PC de gama media con CPU: con unos 21 GB de ficheros, encaja en máquinas de 32 GB de RAM (el autor indica que debería caber, aunque no lo ha medido). Es el caso de uso principal declarado: elegir Kiwi cuando la memoria es la restricción.
- Asistente conversacional offline en inglés: el modelo está etiquetado como conversacional y puede servirse con `llama-server` en local (`127.0.0.1:8080`) sin depender de la nube.
- Generación de código y resolución de problemas matemáticos en entornos sin GPU: el autor validó la calidad con prompts de código y matemáticas, y el throughput en CPU (16,85 tok/s en decodificación simple, 21,50 tok/s con decodificación especulativa en un Ryzen 9 5900X) permite uso interactivo.
- Prototipado y evaluación de cuantizaciones extremas: útil para investigadores que quieran medir el impacto de cuantizaciones 1-bit en modelos MoE, ya que el autor publica métricas de divergencia KL y coincidencia de top token frente al original.
- Despliegue en portátiles o estaciones sin GPU dedicada: la combinación de cuantización mixta y decodificación especulativa MTP ofrece velocidad razonable en CPU con un consumo de memoria contenido.
- Integración en pipelines de desarrollo con endpoints compatibles: el tag `endpoints_compatible` y el servidor HTTP de llama.cpp permiten exponerlo como API local para herramientas de desarrollo.

## Benchmarks y rendimiento

Mediciones del autor en un Ryzen 9 5900X (CPU) con el motor de aidevgen, sobre 8 prompts de prueba (chat, código, matemáticas, prosa), en dos ejecuciones con el orden invertido:

| Metrica | Kiwi | Unsloth UD-IQ1_S (tal cual) |
|---|---|---|
| Ficheros (parte 1 + parte 2) | 9,63 + 11,52 GB | 9,75 + 11,52 GB |
| Velocidad CPU, configuración de producción (decodificación especulativa MTP, 1 token por delante) | 21,50 tok/s | 21,05 tok/s |
| Velocidad CPU, decodificación simple | 16,85 tok/s | 15,89 tok/s |
| Divergencia KL media frente al modelo original (menor es mejor) | 0,302 ± 0,011 | 0,294 ± 0,011 |
| Mismo top token que el modelo original | 80,16% | 79,92% |

Comparación con Mango (variante de mayor calidad del mismo autor): divergencia KL de 0,099 y 87,45% de mismo top token, es decir, Kiwi diverge aproximadamente tres veces más. En una sesión separada, Mango midió 20,81 tok/s en la misma configuración de producción, por lo que Kiwi sería aproximadamente un 3% más rápido (el autor advierte que son ejecuciones distintas y la cifra es aproximada). No se ha ejecutado ninguna prueba de precisión de respuesta a preguntas sobre Kiwi; las cifras de KL son su única medición de calidad. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal (inferencia en CPU); el comando recomendado usa `-dev none -ngl 0`, es decir, sin offload a GPU.
- RAM: los ficheros suman unos 21 GB, por lo que debería caber en máquinas con 32 GB de RAM (no medido por el autor). El autor indica un rango de 26-40 GB de RAM para CPU-only en su guía de uso.
- GPU recomendadas: no disponible; el modelo está orientado a CPU. No se documenta uso en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (b12969 o superior), ik_llama.cpp, el motor de aidevgen (Windows/Linux, con descarga automática del modelo en equipos CPU-only de 26-40 GB de RAM) y `llama-server` con los flags `AIDEV_*` de optimización.
- Latencia y throughput: 21,50 tok/s con decodificación especulativa MTP y 16,85 tok/s en decodificación simple, medidos en un Ryzen 9 5900X con 8 hilos (`-t 8`) y contexto de 8192 tokens.
- Nota de memoria: el flag `--cache-ram 0` desactiva la caché de prompt por defecto de 8 GB, que compite por la RAM con el modelo en equipos de menos de unos 40 GB.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Divergencia KL vs original | Velocidad CPU (produccion) | Licencia |
|---|---|---|---|---|---|
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | ~21 GB (9,63 + 11,52 GB) | Mixta 1-bit (expertos IQ1/IQ2, dense Q4_K/Q5_K) | 0,302 ± 0,011 | 21,50 tok/s | aidevgen-community-license-1.0 |
| Mango-Qwen4-35B-A3B-GGUF (aidevgen) | ~34 GB | no disponible | 0,099 | 20,81 tok/s (sesión separada) | no disponible |
| Unsloth UD-IQ1_S de Qwen4-35B-A3B | ~21,3 GB (9,75 + 11,52 GB) | 1-bit (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) | 0,294 ± 0,011 | 21,05 tok/s | no disponible |

Kiwi y el UD-IQ1_S de Unsloth tienen tamaño y calidad muy similares; Kiwi es ligeramente más rápido (21,50 frente a 21,05 tok/s en producción) pero con divergencia KL algo mayor (0,302 frente a 0,294). Mango sacrifica unos 13 GB adicionales de disco a cambio de una divergencia tres veces menor.

## Limitaciones y advertencias

- Estado EXPERIMENTAL declarado por el autor; no se ha ejecutado ninguna prueba de precisión de respuesta a preguntas sobre Kiwi. Las métricas de divergencia KL son su única medición de calidad.
- La cuantización a 1-2 bits de los expertos y la doble etapa de redondeo en los 272 tensores rebajados provocan una pérdida de fidelidad notable: divergencia KL de 0,302 frente a 0,099 de Mango.
- Solo soporta inglés según la etiqueta de idioma; no hay datos sobre otros idiomas.
- Licencia aidevgen-community-license-1.0 (campo `license: other`): no es una licencia estándar de código abierto y las condiciones de uso comercial deben consultarse en el fichero LICENSE del repositorio.
- La cabida en máquinas de 32 GB de RAM no está medida por el autor; es una estimación basada en el tamaño de los ficheros.
- Requiere llama.cpp b12969 o superior; versiones anteriores no cargarán la arquitectura `qwen4exp`.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son riesgos generales de los modelos de lenguaje cuantizados a muy baja precisión.
- La ventana de contexto no está documentada como spec oficial; el ejemplo de ejecución usa 8192 tokens.
- El rendimiento medido corresponde a un Ryzen 9 5900X con 8 hilos; en otras CPU los valores pueden diferir sustancialmente.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://aidevgen.org
- Motor de aidevgen (GitHub): https://github.com/aiddevgen-dev/aidevgen-engine
- Última release del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
