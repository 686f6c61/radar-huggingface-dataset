# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto listo para servir del modelo Qwen4-35B-A3B de Qwen (Alibaba), cuantizado a NVFP4 y empaquetado en formato `.ninfer` para el motor de inferencia capy-flash v0.17.0 o superior. No es un modelo nuevo, sino una distribución optimizada del release BF16 original, pensada para ejecutarse en dos GPUs consumer de 16 GB en paralelo tensorial, con todos los expertos enrutados residentes en VRAM y decodificación especulativa MTP. El autor de la conversión es Feyd89.

La relevancia de este artefacto está en el objetivo de despliegue: hacer viable un modelo MoE de aproximadamente 35 000 millones de parámetros totales (con unos 3000 millones activos, a juzgar por la nomenclatura A3B) en hardware de gama de consumo, manteniendo visión, contexto nativo de hasta 1 048 576 tokens con la caché KV en RAM y decodificación especulativa. La receta de cuantización empleada es `qwen3_8_flash_next_nvfp4_a16`, que combina pesos NVFP4 para los expertos enrutados, Q8 para atención y proyecciones, Q6 para la cabeza de salida y FP8 para la tabla de embeddings n-gram.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El repositorio ocupa 42,8 GB y contiene dos ficheros de un único artefacto más el informe de conversión. El pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada multimodal de imagen y texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet, hyper-connections, capa MTP y torre de visión |
| Parámetros totales | no disponible (modelo base Qwen4-35B-A3B; ~35B según nomenclatura) |
| Parámetros activos | no disponible (sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | 1 048 576 tokens nativos (262 144 en VRAM por defecto; KV en RAM para el máximo) |
| Tipos de cuantización | NVFP4 (expertos enrutados, W4A16), Q8 (atención, DeltaNet, shared-expert, proyecciones), Q6 (cabeza de salida), FP8 E4M3 (tabla n-gram), BF16 (routers, gates, norms) |
| Idiomas soportados | no disponible (la model card menciona textos de prueba en inglés, italiano, código y matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto propietario de capy-flash, dividido en dos ficheros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 40 capas de texto y 256 expertos enrutados por capa. Incorpora capas de atención con Gated DeltaNet, mecanismos de hyper-connection, un indexador y proyecciones n-gram key/value, además de una capa MTP (multi-token prediction) para decodificación especulativa. Incluye una torre de visión de 27 capas de profundidad y anchura 1152, con un merger a 2048 dimensiones. La tabla de embeddings n-gram contiene 160 003 584 filas de 128 dimensiones (20,8 GB en FP8).

La conversión a NVFP4 se realizó desde el release BF16 con la receta `qwen3_8_flash_next_nvfp4_a16`. Los expertos enrutados de las 40 capas de texto usan pesos NVFP4 para activaciones BF16 (W4A16) sin datos de calibración; los expertos de la capa MTP usan NVFP4 con activaciones de 4 bits y escalas derivadas solo de los pesos. El resto de componentes se cuantizan a Q8, Q6 o FP8 según el caso, mientras que routers, gates, norms y convoluciones permanecen en BF16 (parámetros de decaimiento de DeltaNet en FP32). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento activado por defecto (esfuerzo `high`), configurable con `reasoning_effort` en `xhigh`, `high`, `low` y `off`/`none`; el servidor mapea `minimal` a `low`, `medium` a `high` y `max` a `xhigh`.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con torre de visión de 27 capas y hasta 4096 tokens de visión configurables.
- Soporte de tool calling / function calling siguiendo el formato del release original.
- Decodificación especulativa MTP con 3 tokens draft.
- Capacidades multilingües: la model card cita pruebas en inglés, italiano, código y matemáticas, pero no se detalla la lista completa de idiomas.
- Contexto largo de hasta 1 048 576 tokens con la caché KV en RAM.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) integrado en el template de chat del release.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 1 048 576 tokens usando `--kv-capacity 1048576 --kv-ram-active`, adecuado para análisis de documentación extensa o historiales de soporte.
- Análisis de documentos con imágenes: gracias a la torre de visión y al pipeline image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a texto, con hasta 4096 tokens de visión.
- Generación de código en producción: el soporte de tool calling y el formato de chat del release permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Razonamiento matemático y resolución de problemas: el modo de razonamiento configurable (de `low` a `xhigh`) permite ajustar el coste computacional según la dificultad del problema.
- Despliegue en estaciones de trabajo con dos GPUs consumer: al caber en dos RTX 5070 Ti de 16 GB (13 329 MiB por tarjeta por defecto), es viable en entornos de desarrollo sin GPUs de datacenter.
- Prototipado de agentes multi-paso: la decodificación especulativa MTP y el soporte de tool calling facilitan bucles de agente con latencia reducida (362 tok/s de decodificación medidos).
- Servicio de API compatible con OpenAI y Anthropic: el launcher expone endpoints en el puerto 8080, lo que permite sustituir proveedores externos en aplicaciones existentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (subconjunto) | 0.932 (de 161) | Subconjunto usado por capy-flash para comparar builds de Qwen3.8-Flash-Next; no representa el benchmark completo |
| MMLU-Pro (subconjunto) | 0.697 (de 228) | Mismo caveat que GSM8K |
| Divergencia KL vs BF16 | media 0.095, mediana 0.010 | Referencia en FP32, teacher-forced, textos de 1024 tokens |
| Coincidencia de token top-1 | 91,6 % de posiciones | Respecto al BF16 |
| Perplejidad | ×1.011 respecto al BF16 | — |

Rendimiento medido en Ryzen 9 9900X con 2 × RTX 5070 Ti 16 GB, valores por defecto del launcher, una petición: decodificación de 362 tok/s con 7,14 ms por ronda sobre 60 prompts cortos con respuestas de 128 tokens a temperatura 0; prefill de un prompt de 52 206 tokens a 8255 tok/s. El arranque tarda unos 8 s con el artefacto en page cache.

## Requisitos de hardware

- VRAM: 13 329 MiB por tarjeta en modo texto por defecto (262 144 tokens de contexto en VRAM); 13 349 / 13 833 MiB por tarjeta con visión activada; 11 983 MiB por tarjeta con la caché KV en RAM para 1 048 576 tokens.
- GPUs: dos GPUs `sm_120` de 16 GB cada una (probado en 2 × RTX 5070 Ti); no se requiere peer-to-peer. Controlador NVIDIA con soporte CUDA 13.1 (R580 o superior).
- RAM: unos 28 GB libres durante el arranque del servidor, 10 GB una vez en marcha; la tabla n-gram se lee in situ desde el fichero, por lo que la RAM libre adicional permite cachear filas en page cache.
- Disco: 47 GB, preferiblemente SSD.
- Sistema: Linux x86_64.
- Despliegue: motor capy-flash v0.17.0 o superior (librería `ninfer`), con endpoints compatibles OpenAI y Anthropic en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 362 tok/s de decodificación, 8255 tok/s de prefill (medidos en el hardware indicado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-capy-flash | ~35B totales (A3B) | 1 048 576 | Apache 2.0 | `.ninfer`, capy-flash |
| Qwen4-35B-A3B (BF16) | ~35B totales (A3B) | no disponible | Apache 2.0 | safetensors, transformers |
| Otras builds de Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación medible: divergencia KL media de 0.095, coincidencia top-1 del 91,6 % y perplejidad ×1.011 respecto al BF16. No es equivalente al modelo original.
- Los resultados de GSM8K y MMLU-Pro corresponden a subconjuntos elegidos donde las builds difieren, por lo que no representan el rendimiento completo en esos benchmarks.
- Requiere hardware muy específico: dos GPUs `sm_120` de 16 GB, CUDA 13.1 y Linux x86_64; no es desplegable en otras configuraciones sin reconversión.
- El formato `.ninfer` es propietario de capy-flash; no hay compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- El servidor atiende una petición a la vez según la configuración descrita, lo que limita el throughput en producción concurrente.
- La lista de idiomas soportados no está disponible; las pruebas citadas se limitan a inglés, italiano, código y matemáticas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalación: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
