# ahmedihamdy/Ternary-Bonsai-2-2B-ANE-vision-DFLASH2

## Resumen
Ternary-Bonsai-2-2B-ANE-vision-DFLASH2 es una conversión a Core ML de `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` (que a su vez deriva de Qwen3.5-2B y añade cuantización ternaria) publicada por el usuario de Hugging Face ahmedihamdy, integrada en el estudio local Astronomical para macOS. El modelo combina una torre de mutldimodalidad Qwen3.5 Vision, un contexto nativo de 128K tokens, decodificación especulativa DFlash2 y una arquitectura híbrida con DeltaNet; todo compilado como programas multifunción Core ML que, según el autor, se ejecutan íntegramente en la Apple Neural Engine (ANE) sin usar memoria de la GPU.

Su relevancia inmediata es práctica: convierte un LM multimodal de 2B con ventana de 128K en un artefacto ejecutable en Apple Silicon con huella de memoria GPU cero (`0.00 GB`), lo que permite co-residencia con otras cargas gráficas o de inferencia en el mismo Mac. El autor reporta 61,2 tok/s en decodificación de código estructurado, 1.731 tok/s en prefill de 5K y 3,36 s de recarga en caliente, cifras medidas en un Apple M5 Pro de 48 GB con muestreo `temperature=0.7`, `top_p=0.95`, `top_k=20`.

La ficha no contiene datos de entrenamiento ni de benchmarks estandarizados (MMLU, HumanEval, GSM8K), por lo que las cifras disponibles son telemetría de inferencia declarada por el autor. La licencia es Apache-2.0 y el repositorio ocupa 5,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet (atención lineal) y torre Vision Transformer de 24 bloques; conversión multifunción Core ML (ML Program + `MLState` + `IOSurface`) |
| Parametros totales | 2B (según el nombre del modelo y el base model Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con cinco niveles de contexto: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Pesos ternarios (ternary); formato Core ML `fp16` para cabeceras y estados; no se detallan grados adicionales |
| Idiomas soportados | No disponibles (el tag de modelo no los especifica; hereda los de Qwen3.5-2B, no listados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML: `mlprogramc` multifunción y `mlstate` (48 funciones compiladas), con `drafter.mlmodelc` para DFlash2 |

## Arquitectura y entrenamiento
La arquitectura deriva de Qwen3.5-2B con cuantización ternaria, un mecanismo DeltaNet (atención lineal de orden constante) y una torre de visión de 24 bloques. Sobre esa base, el autor ha compilado todos los decodificadores por tier de contexto (8K a 128K), la cabeza de vocabulario multifunción de 248.320 tokens (`main`, `verify_8`, `draft_7`), la torre de visión y el borrador especulativo DFlash2 de 4 capas en 48 funciones Core ML con `MLState` persistente y encadenado `IOSurface` de copia cero. Según la verificación con `MLComputePlan`, no hay operaciones fuera de la ANE (`0` operaciones off-ANE).

El entrenamiento original no se documenta en la información proporcionada (no consta el número de tokens, la composición del corpus ni el uso de RLHF/DPO). La innovación técnica destacable es la inferencia especulativa DFlash2 con bloque de 8 tokens y el commit algebraico de estado DeltaNet en NEON (aproximadamente 0,8 ms); el autor reporta paridad exacta de 64/64 tokens en modo greedy frente al bundle no especulativo, y coherencia coseno entre 0,999863 y 0,999997 en los puntos de tap del target y del borrador.

## Capacidades
- Generación de texto y de código estructurado con decodificación especulativa DFlash2 (`block_size=8`).
- Capacidad multimodal: entrada de imagen y texto (pipeline `image-text-to-text`) mediante torre de visión de 24 bloques.
- Ventana de contexto nativa de 128K tokens, con recuperación tipo needle-in-a-haystack al 100 % en la prueba Bank-0 reportada por el autor.
- Razonamiento multietapa y agentes: la conversión soporta caché de estado y contexto largo, habitual en flujos agénticos.
- Llamada a herramientas (`tool calling` / function calling): no aparece documentada en la información proporcionada; no se garantiza.
- Multilingüismo: no disponible; no se listan idiomas verificados.
- Ejecución local 100 % en Apple Neural Engine con `0.00 GB` de memoria GPU / MLX.

## Casos de uso
- **Aplicaciones de escritorio con IA local en Mac**: el modelo cabe en un Mac con Apple Silicon y no consume memoria GPU (según telemetría del autor), lo que permite integrarlo en apps nativas sin interferir con cargas gráficas o de inferencia concurrentes.
- **Asistente multimodal de bajo recurso**: al aceptar entrada de imagen y texto, sirve para descripción de capturas, extracción de información de documentos escaneados o soporte técnico con imágenes adjuntas en un entorno cerrado sin nube.
- **Autocompletado de código en IDE**: con 61,2 tok/s en decodificación estructurada de código reportados por el autor, encaja en sugerencias en línea dentro de un editor macOS que ya consuma la ANE.
- **Análisis de documentos largos**: los 128K tokens de contexto permiten cargar manuales, expedientes o repositorios completos y hacer preguntas sobre ellos con recuperación tipo needle-in-a-haystack probada al 100 % en Bank-0 por el autor.
- **Pipelines agénticos con memoria extendida**: la combinación de contexto 128K, `MLState` persistente y recarga en caliente de 3,36 s favorece agentes que mantienen estado entre turnos y recargan rápido entre sesiones.
- **Prototipado de investigación sobre cuantización ternaria y DeltaNet**: permite reproducir y medir el impacto de pesos ternarios y atención lineal en hardware Apple sin GPU dedicada, comparando con los bundles GPU/MLX.
- **Despliegue en Mac como servidor local**: usando la API local documentada del proyecto Astronomical (`local-api.html`) se puede exponer el modelo como endpoint HTTP interno para equipos pequeños.

## Benchmarks y rendimiento

| Carga de trabajo (`T=0.7`, `0.00 GB` GPU) | ANE simple (`reply_1`) | ANE + DFlash2 (`block_size=8`) | Mejora / aceptación |
|---|---:|---:|---|
| Código estructurado (`chat_fib_t07`) | 44,9 tok/s | 61,2 tok/s | 1,36× (3,15 tokens aceptados/ronda) |
| Autocompletado corto de código (`code_cell_t07`) | 44,8 tok/s | 49,4 tok/s | 1,10× (2,30 tokens aceptados/ronda) |
| Prosa creativa de alta entropía (`prose_story_t07`) | 44,5 tok/s | 42,9–43,5 tok/s | Sin ganancia; mantiene la velocidad nativa |
| Recarga en caliente desde caché Core ML | ~40–54 s | 3,36 s | 16,1× (3,24 GB ≤ 3,50 GB del límite `aned`) |

Datos adicionales declarados por el autor: 1.731 tok/s en prefill de 5K; 70,5 ms para una imagen de 384×384 (576 parches → 144 tokens visuales, coseno 0,995 frente a GPU); coseno 0,999996–0,999997 en los taps `tap_0..tap_5`, 0,999863 en `proposal_hidden` y 0,999949 en `selector_projected`; paridad exacta en modo greedy 64/64 entre el bundle especulativo y el no especulativo, y 24/24 en autoparidad entre `reply_1` y `verify_8`.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- **VRAM/GPU**: el autor reporta `0.00 GB` de memoria GPU y de MLX; el modelo corre íntegramente en la Apple Neural Engine.
- **Memoria del modelo**: el paquete Core ML en disco ocupa 3,24 GB en el caso descrito (por debajo del límite de `aned` de 3,50 GB); el repositorio completo en Hugging Face ocupa 5,2 GB.
- **Equipo de referencia del autor**: Apple M5 Pro con 48 GB de memoria unificada, macOS, runtime Core ML.
- **Compatibilidad**: requiere Apple Silicon y macOS con Core ML capaces de `MLState` y programas multifunción; no cabe en GPUs NVIDIA/AMD tipo A100, H100 ni RTX 4090 porque el artefacto es Core ML. No se describen rutas alternativas GGUF o safetensors en este repositorio.
- **Modalidades de despliegue**: Core ML (`mlprogramc`/`mlstate`) mediante el estudio Astronomical en macOS; no se publican integraciones para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 61,2 tok/s como máximo en código estructurado, 44,5–49,4 tok/s en el resto de cargas, 1.731 tok/s en prefill de 5K y 3,36 s de recarga en caliente (todas cifras del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Estado |
|---|---|---:|---|---|---|
| Ternary-Bonsai-2-2B-ANE-vision-DFLASH2 | 2B | 128K | Apache-2.0 | Core ML / Apple Neural Engine | Disponible en HF |
| `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` (base) | 2B | 128K (heredado) | Apache-2.0 | MLX | Base del presente modelo |
| `Qwen/Qwen3.5-2B` (base original) | 2B | 128K (heredado) | Apache-2.0 | Múltiples (transformers) | Base del Bonsai |
| Variantes ANE de la colección (2B/4B/9B) | 2B–9B | 128K | Apache-2.0 | Core ML / ANE | Misma colección |

La comparativa se limita a la familia derivada del mismo base; no se dispone de datos sobre modelos externos de igual tamaño ejecutables en ANE en la información proporcionada.

## Limitaciones y advertencias
- **Sin benchmarks de calidad**: no hay resultados de MMLU, HumanEval, GSM8K ni similares; las cifras publicadas son de rendimiento de inferencia y de alineamiento numérico con la GPU, no de precisión del modelo.
- **Alcance hardware**: el artefacto Core ML solo es ejecutable en Apple Silicon con macOS; no se puede desplegar en GPUs NVIDIA/AMD ni en Linux en su forma actual.
- **Idiomas no documentados**: no se lista la cobertura lingüística; el comportamiento fuera del inglés no está verificado.
- **Cuantización ternaria**: la reducción a pesos ternarios introduce pérdida de precisión; la cuantización ternaria de 2B puede degradar tareas de razonamiento, matemáticas finas y long-tail factual, aunque no hay mediciones publicadas que lo cuantifiquen.
- **Riesgo de alucinación**: sin benchmarks de veracidad ni filtros de seguridad documentados, no es adecuado para producción sin salvaguardas propias.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial con atribución y cumplimiento de los términos; sin embargo, los modelos derivados deben conservar los avisos de copyright del base Qwen y del Bonsai original.
- **Situaciones a validar en producción**: el rendimiento depende de la versión de Core ML y del límite `aned`; la documentación cita un margen estrecho (3,24 GB frente a 3,50 GB) que puede variar según la versión del sistema.
- **Dependencia de un ecosistema específico**: el paquete se entrega para el estudio Astronomical del autor; el mantenimiento y la disponibilidad futura del runtime no están garantizados por el repositorio de Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE-vision-DFLASH2
- Base model del presente paquete (MLX 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Base original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Apple Neural Engine (2B / 4B / 9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Sitio del proyecto Astronomical: https://getastronomical.com/
- Documentación de la API local: https://getastronomical.com/local-api.html
- Repositorio GitHub: https://github.com/aosama/astronomical
- Última release para macOS: https://github.com/aosama/astronomical/releases/latest
- Discord del proyecto: https://discord.gg/E8a5qmhRhr
