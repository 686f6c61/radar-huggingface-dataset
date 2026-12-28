# davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4

## Resumen

Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4 es una cuantización comunitaria en formato Radiance del modelo Flux-35B-A3B-CyberAgent, publicado por el usuario davetha el 25 de diciembre de 2026. El modelo original, desarrollado por j4n4, es un ajuste fino de Qwen4-35B-A3B-Uncensored (de OpenUncensored) orientado a ciberseguridad y con un enfoque explícitamente sin censura, que difiere del modelo base en 250 tensores de atención, atención lineal y expertos compartidos.

La arquitectura es un transformer MoE con 35 000 millones de parámetros totales y 3 000 millones activos por token (denominación A3B), con soporte de contexto largo según la configuración de servicio incluida (200K tokens). Esta versión concreta aplica cuantización IQR-V4 de 4 bits calibrada con GPTQ sobre los expertos, e incorpora el cabezal MTP (multi-token prediction) nativo de Qwen como drafter de decodificación especulativa, en sustitución del drafter DFlash2 usado en la variante hermana IQ6R-V4.

Su relevancia radica en que ofrece una alternativa para GPUs AMD RDNA (ROCm, RDNA4) donde DFlash2 presenta problemas reportados en RDNA3 con Radiance 2.9.0, y en que permite ejecutar un MoE de 35B en configuraciones de una o dos tarjetas consumer con el runtime Radiance. El repositorio tiene 43,1 GB y 6 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atención lineal y expertos compartidos; decodificación especulativa mediante cabezal MTP |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | 200K tokens (según la configuración de servicio tp1 incluida) |
| Tipos de cuantizacion | IQR-V4 de 4 bits calibrada con GPTQ sobre expertos; KV cache en int8 en la configuración de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); conversión con `rad-convert` 2.13.0 |

## Arquitectura y entrenamiento

El modelo base Flux-35B-A3B-CyberAgent es un fine-tune de Qwen4-35B-A3B-Uncensored (OpenUncensored), un MoE con 35B de parámetros totales y 3B activos por token que combina capas de atención estándar, capas de atención lineal y expertos compartidos. El fine-tune modifica 250 tensores (atención, atención lineal y expertos compartidos); los expertos enrutados son idénticos a los del modelo de origen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Sobre esta cuantización: los tensores modificados por el fine-tune se convirtieron desde cero y el resto se reutilizó de la build IQ4R-V4 + DFlash2 del modelo Uncensored. Posteriormente se sustituyó el drafter DFlash2 por el cabezal MTP nativo de Qwen para decodificación especulativa. En cuanto a rendimiento, el autor declara una prueba de humo en Radiance 2.9.0 con dos R9700 (tp 2, MTP, un solo stream): 361,4 tok/s en un prompt corto de código. No se publica cifra de divergencia KL por ausencia de contenedor bf16 de referencia.

## Capacidades

- Generación de texto y razonamiento general propios de un MoE Qwen4 de 35B con 3B activos.
- Escritura de código y resolución de aritmética verificadas en la prueba de humo del autor.
- Orientación a ciberseguridad y contenido sin censura (etiquetas `cybersecurity` y `uncensored`).
- Decodificación especulativa mediante cabezal MTP para mayor throughput en un solo stream.
- Contexto largo de hasta 200K tokens según la configuración de referencia.
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Soporte multilingüe: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de código y revisión de seguridad en pipelines de CI: el modelo puede recibir fragmentos de código junto con su contexto de fichero gracias a la ventana de 200K tokens y señalar patrones de riesgo; su orientación a ciberseguridad lo hace adecuado para tareas de auditoría asistida, con revisión humana obligatoria.
- Asistente de desarrollo local en estaciones con GPU AMD RDNA: la cuantización IQR-V4 de 4 bits y el runtime Radiance (ROCm, RDNA4) permiten servir el MoE en tarjetas consumer, evitando dependencias de CUDA y del drafter DFlash2.
- Generación de código en producción con requisitos de latencia: el cabezal MTP aporta decodificación especulativa, y el autor reporta 361,4 tok/s en un prompt corto de código con dos R9700 y tp 2, lo que lo hace apto para respuestas cortas en herramientas interactivas.
- Experimentación en investigación sobre modelos sin censura: útil para estudiar el comportamiento de un MoE de 35B con restricciones de alineamiento reducidas, siempre que el entorno de pruebas esté aislado.
- Servicio de una sola tarjeta con offload selectivo: la configuración tp1 permite reducir `max-model-len` o delegar expertos a RAM de host en tarjetas de 24 GB, adecuado para prototipos y demos internas.
- Evaluación de cuantizaciones: las recetas `mtp8.recipe` y `qwen4-35b-a3b-iq4r-v4.recipe` permiten reproducir y comparar cuantizaciones del mismo modelo en distintos entornos hardware.
- Explicación de conceptos técnicos de seguridad a desarrolladores: el modelo puede actuar como tutor en entornos controlados, aunque su falta de filtros exige supervisión y delimitación de casos permitidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente una prueba de humo: carga correcta en Radiance 2.9.0, resolución correcta de aritmética, código funcional y 361,4 tok/s en un prompt corto de código con MTP, tp 2 y un solo stream, declarando explícitamente que no es un benchmark.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,1 GB, por lo que la carga completa en una tarjeta requiere al menos ese espacio; en tarjetas de 24 GB el autor recomienda reducir `max-model-len` o dejar que Radiance ubique algunos expertos en RAM de host.
- GPU verificadas por el autor: dos AMD Radeon R9700 con tensor parallelism 2 en ROCm (RDNA4).
- Compatibilidad RDNA: pensada para GPUs RDNA4; evita el bug reportado de DFlash2 en RDNA3 con Radiance 2.9.0.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible en la información proporcionada (el contenedor es de ROCm).
- Runtime: Radiance 2.9.0 o superior (contenedor `stilldeadcode/radiance:2.9.0`), lanzado con Docker y dispositivos `/dev/kfd` y `/dev/dri`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.rad` es específico de Radiance.
- Throughput declarado: 361,4 tok/s en prompt corto de código; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4 | 35B (3B activos) | 200K | Apache 2.0 | Radiance `.rad` | Drafter MTP; probado en RDNA4/Radiance 2.9.0 |
| davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2 | 35B (3B activos) | no disponible | Apache 2.0 (heredada) | Radiance `.rad` | Cuantización IQ6R de mayor precisión; drafter DFlash2, con bug reportado en RDNA3 |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 | 35B (3B activos) | no disponible | no disponible | Radiance `.rad` | Modelo Uncensored sin el fine-tune CyberAgent; reutilizado parcialmente en esta build |
| j4n4/Flux-35B-A3B-CyberAgent | 35B (3B activos) | no disponible | no disponible | no disponible | Modelo base sin cuantizar; fuente del fine-tune |

## Limitaciones y advertencias

- El modelo base está etiquetado como `uncensored`: no aplica filtros habituales de rechazo, por lo que sus respuestas pueden contener contenido sensible o inapropiado en producción sin una capa de moderación externa.
- Su orientación a ciberseguridad sin restricciones implica riesgo de uso dual; debe desplegarse con controles de acceso y registro de uso.
- Riesgo de alucinación no caracterizado: no se publican evaluaciones de fidelidad ni cifra de KL respecto a bf16.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe consistente.
- El rendimiento reportado (361,4 tok/s) proviene de una prueba de humo con prompt corto y un solo stream, no de un benchmark representativo.
- La comprobación de carga se realizó en Radiance 2.9.0, mientras que la conversión usó `rad-convert` 2.13.0; se recomienda verificar compatibilidad de versión en producción.
- El formato `.rad` limita el despliegue a Radiance; no hay conversiones a GGUF ni equivalentes para otros runtimes.
- En tarjetas de 24 GB es necesario reducir el contexto o usar offload a RAM, lo que afectará al throughput y a la latencia.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar las condiciones del modelo original Qwen4 y del fine-tune de OpenUncensored antes de uso comercial.
- El repositorio es muy reciente (25 de diciembre de 2026) y con 6 descargas: no existe validación externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Herramienta Radiance: https://codeberg.org/StillDeadcode/radiance
- Variante hermana IQ6R-V4 + DFlash2: https://huggingface.co/davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2
- Build IQ4R-V4 + DFlash2 del modelo Uncensored: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Comunidad (Discord): https://discord.gg/launch80
