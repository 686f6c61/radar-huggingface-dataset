# litert-community/Gemma3-1B-IT-Tensor-NPU

## Resumen

`litert-community/Gemma3-1B-IT-Tensor-NPU` es un derivado cuantizado y reempaquetado de `google/gemma-3-1b-it`, precompilado (AOT) para ejecutarse sobre la NPU Edge TPU de los SoC Google Tensor presentes en la gama Pixel. Lo mantiene la comunidad litert-community (concretamente el desarrollador @xThr45hx) y no es una publicación oficial de Google. El objetivo es claro: llevar un modelo de chat de 1B parámetros a inferencia totalmente en dispositivo (on-device) sobre el acelerador NPU del teléfono, evitando la GPU y la nube.

La relevancia de este artefacto reside en que distribuye cuatro paquetes `.litertlm` específicos por generación de chip (Tensor G3, G4, G5 y G6), todos con la misma receta de cuantización `w4a16_int8kv` (pesos int4, activaciones float16, caché KV int8) y una ventana de contexto de 4096 tokens embebida. Los ficheros pesan entre 756 MB (G3/G4) y 1,06 GB (G6), un tamaño manejable para un teléfono. La librería asociada es LiteRT-LM, orientada a ejecución local en Android.

El modelo hereda la arquitectura y capacidades del Gemma 3 1B instruct de Google, pero añade una capa de ingeniería centrada en el despliegue: compilación ahead-of-time para la NPU, ajustes de metadatos del runtime y compatibilidad documentada entre generaciones (G3 y G4 comparten programa compilado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 3, 26 capas) |
| Parámetros totales | 1B (aproximadamente 1.000 millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | w4a16_int8kv (pesos int4, activaciones fp16, KV cache int8) |
| Idiomas soportados | No disponible (heredados de `google/gemma-3-1b-it`) |
| Licencia | Gemma Terms of Use (licencia "gemma", con acceso condicionado) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM precompilado AOT para NPU Tensor) |
| Lógica de destino | NPU Edge TPU en SoC Google Tensor G3/G4/G5/G6 (Pixel 8/9/10/11) |
| Repositorio | 11,3 GB en total |
| Librería | litert-lm |

## Arquitectura y entrenamiento

La base es `google/gemma-3-1b-it`: un transformer decoder-only denso de 26 capas y 1B parámetros, ajustado para instrucciones. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF/DPO en el entrenamiento original; esos datos corresponden a la model card de Google y no se reproducen aquí.

Sobre esa base, el artefacto aplica una receta de cuantización y compilación descrita en `RECIPE_W4A16_INT8KV.md`: cuantización de pesos a int4 con Hadamard por bloques y GPTQ con recorte OCTAV, activaciones en float16 y caché KV en int8. Los pesos se compilan ahead-of-time (AOT) para el grafo NPU del chip de destino; cada generación (G3, G4, G5, G6) tiene su propio binario compilado. La release del 22 de diciembre de 2026 incorpora la activación de la actualización rápida de la caché KV en los metadatos del bundle, corrigiendo una regresión de rendimiento con LiteRT-LM 0.20+ que había llevado el throughput a valores del orden de 0,1 tok/s en versiones anteriores.

## Capacidades

- Generación de texto y conversación de chat multirrondo (hereda el comportamiento instruct de Gemma 3 1B-IT).
- Razonamiento básico y respuesta a instrucciones en formato chat.
- Generación de código y tareas de texto corto, con las limitaciones propias de un modelo de 1B parámetros.
- Ejecución completamente local en la NPU del Pixel, sin dependencia de red.
- Ventana de contexto de 4096 tokens.
- Compatibilidad con LiteRT-LM y con Edge Gallery 1.0.25 como aplicación de referencia.
- Soporte multilingüe: no disponible como detalle explícito en la información proporcionada.

## Casos de uso

- Asistente de chat local en el móvil: integración del `.litertlm` en LiteRT-LM para conversaciones sin conexión con 4096 tokens de contexto, útil en dispositivos Pixel con privacidad por diseño.
- Prototipado de apps Android con Edge Gallery: usar la versión verificada para G4 o G6 como base para demos de NPU on-device sin tocar código de compilación.
- Pruebas de rendimiento por generación de chip: comparar el throughput del bundle G3/G4 frente a G5/G6 en hardware real para validar la estrategia de compilación AOT.
- Automatización local de resúmenes y respuestas cortas: tareas de extracción de información o clasificación de texto dentro de una app que no pueda salir a la red.
- Validación de la receta de cuantización: investigadores que quieran reproducir el pipeline int4 + Hadamard + GPTQ descrito en el repositorio y medir su efecto en la calidad de un modelo de 1B.
- Desarrollo de runtimes alternativos: servir como referencia para portar modelos a la NPU Tensor mediante backends propios (el proyecto pixel-tensor-npu cita este tipo de artefactos como punto de partida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta observaciones de funcionamiento y velocidades puntuales del proyecto hermano (por ejemplo, ~31 tok/s con LFM2.5-8B en Pixel 11 Pro XL), no resultados de evaluación del propio Gemma3-1B-IT-Tensor-NPU. Como referencias cualitativas verificadas:

| Dispositivo | Chip | Fichero | Estado |
|---|---|---|---|
| Pixel 11 Pro XL | Tensor G6 | 1,06 GB | Verificado (LiteRT-LM y Edge Gallery 1.0.25) |
| Pixel 9 Pro XL | Tensor G4 | 756 MB | Verificado (runtime propio y Edge Gallery 1.0.25) |
| Pixel 8a | Tensor G3 | 756 MB | Confirmado (LiteRT-LM 0.20.1 por adb); sin velocidad reportada |
| Pixel 10 | Tensor G5 | 1,04 GB | No ejecutado todavía en dispositivo |

## Requisitos de hardware

- Hardware objetivo: NPU Edge TPU de SoC Google Tensor. No está diseñado para GPU ni CPU de escritorio.
- Generaciones soportadas: Tensor G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10), G6 (Pixel 11).
- Espacio en disco: entre 756 MB (G3/G4) y 1,06 GB (G6) por bundle.
- No cabe ni está pensado para ejecutarse en GPUs de escritorio (RTX 4090, A100, H100); no es un formato GGUF ni safetensors estándar.
- Despliegue: exclusivamente mediante LiteRT-LM (o el runtime alternativo pixel-tensor-npu). No aplica vLLM, TGI, Ollama ni llama.cpp en su forma habitual.
- Latencia y throughput: no disponible de forma agregada; se solicita a los usuarios de Pixel 8 y Pixel 10 que reporten tok/s. Se referencia una regresión histórica de 0,1 tok/s con bundles antiguos bajo LiteRT-LM 0.20+.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-1B-IT-Tensor-NPU | 1B | 4096 | NPU Tensor G3–G6 | Gemma Terms of Use | HF (acceso condicionado) |
| `google/gemma-3-1b-it` | 1B | 32k en el modelo base (no disponible en la fuente aquí) | GPU/CPU | Gemma Terms of Use | HF |
| `litert-community/Ternary-Bonsai-2-2B` | 2B (según nombre) | No disponible | NPU Tensor | No disponible | HF (citado en discusiones) |
| LFM2.5-8B (citado como ejemplo en el proyecto hermano) | 8B | 128k (según la model card) | NPU Tensor | No disponible | GitHub pixel-tensor-npu |

La comparación directa con versiones GGUF de Gemma 3 1B no se ofrece porque no se ha facilitado información sobre ellas en las fuentes.

## Limitaciones y advertencias

- Build de comunidad no oficial: no está afiliado ni respaldado por Google; faltan garantías de soporte oficial.
- Acceso condicionado: requiere aceptar los Gemma Terms of Use en Hugging Face; el uso comercial se rige por esos términos, no por una licencia estándar de código abierto.
- Limitación de contexto: 4096 tokens, inferior a la ventana nativa de Gemma 3 1B; tareas con prompts largos pueden truncarse.
- Modelo de 1B: mayor riesgo de alucinación y menor precisión factual que modelos de mayor tamaño.
- Fichero G5 (Pixel 10) no probado en dispositivo: no se ha validado su carga, velocidad ni calidad reales.
- Fichero G3 (Pixel 8) confirmado con texto coherente, pero sin datos de throughput.
- Versiones antiguas de los bundles presentan regresiones severas de rendimiento con LiteRT-LM 0.20+; conviene descargar la release actual o parchear los metadatos.
- Compatibilidad entre generaciones: G3 y G4 comparten programa, pero G5 y G6 requieren sus propias compilaciones; usar el bundle equivocado puede fallar en carga o en fase de decode.
- Idiomas no documentados explícitamente en la información disponible; verificar el comportamiento multilingüe en el modelo base antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Runtime alternativo pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Receta de cuantización referenciada: `RECIPE_W4A16_INT8KV.md` (en el repositorio del modelo)
- Informe de ejecución en Pixel 8a (LiteRT-LM 0.20.1): https://huggingface.co/litert-community/Ternary-Bonsai-2-2B/discussions/1
- Discusión nº 2 del modelo (pixel 8 Pro): https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU/discussions/2
