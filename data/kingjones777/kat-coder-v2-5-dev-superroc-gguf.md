# kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF

## Resumen

KAT-Coder-V2.5-Dev-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo Kwaipilot/KAT-Coder-V2.5-Dev, publicada por el usuario kingjones777. Está específicamente optimizada para ejecutarse en hardware Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia Super Roc, un fork de llama.cpp orientado a ROCm.

El paquete incluye un único archivo de 19,56 GB en cuantización Q4_0_ROCMFP4 que conserva el bloque MTP (multi-token prediction) del modelo original para decodificación especulativa. El repositorio está etiquetado con licencia Apache 2.0, es compatible con endpoints y está pensado para despliegue local en equipos con 128 GB de memoria unificada.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de código de gran tamaño en GPUs integradas de AMD con cuantización FP4 nativa de ROCm, alcanzando velocidades de generación de hasta 198 tok/s con contexto de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Kwaipilot/KAT-Coder-V2.5-Dev) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | Q4_0 con formato ROCm-FP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single file, 19,56 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Kwaipilot/KAT-Coder-V2.5-Dev en la documentación proporcionada. La model card del repositorio cuantizado únicamente indica que se trata de una cuantización del modelo original con el bloque MTP preservado para decodificación especulativa.

La cuantización emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX, que permite representar pesos en punto flotante de 4 bits sobre hardware AMD ROCm. El archivo resultante ocupa 19,56 GB y está construido con imatrix (matriz de importancia) para minimizar la pérdida de calidad durante la cuantización. La decodificación especulativa se implementa mediante el drafter MTP integrado, con parámetros configurables de profundidad de borrador (d=2) y mínimo de tokens de borrador (1).

## Capacidades

- Generación de código: el modelo está orientado a tareas de programación, con velocidades medidas de 127 tok/s en generación de código.
- Razonamiento con modo thinking: soporta activación y desactivación del modo de razonamiento mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling / function calling: la model card reporta una tasa de éxito de 7/8 en llamadas a herramientas tanto en modo requerido como automático.
- Conversaciones multi-turno: soporta contexto de 131.072 tokens con caché de prompt (6.961 de 6.986 tokens cacheados en el segundo turno medido).
- Decodificación especulativa: incluye bloque MTP para acelerar la generación.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación local en estación de trabajo: el modelo puede ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, ofreciendo generación de código a 127 tok/s y contexto de 131.072 tokens, adecuado para autocompletado y refactorización en entornos sin conexión.
- Integración en pipelines de CI/CD para revisión de código: gracias al soporte de tool calling (7/8 de éxito medido) y compatibilidad con endpoints, puede conectarse a servidores locales para analizar diffs y sugerir correcciones automáticamente.
- Agentes de código multi-paso: el modo thinking y la ventana de 131.072 tokens permiten mantener el estado de tareas complejas de programación que requieren múltiples llamadas a herramientas y razonamiento intermedio.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse completamente en local sobre hardware AMD con ROCm, es adecuado para organizaciones que no pueden enviar código a APIs en la nube.
- Servidor de inferencia para equipos pequeños: la compatibilidad con Lemonade y Super Roc permite levantar un endpoint compatible con OpenAI en una máquina Strix Halo, sirviendo a varios desarrolladores de un mismo equipo.
- Evaluación comparativa de cuantizaciones FP4 en ROCm: el repositorio incluye métricas medidas (prompt processing 1.736-1.819 tok/s, generación 109-198 tok/s) que sirven como referencia para validar el rendimiento de ROCm-FP4 frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye métricas de rendimiento de inferencia medidas en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 1.736,2 |
| Prompt tok/s (p8k) | 1.819,0 |
| Generacion tok/s (p1k) | 109,95 |
| Generacion tok/s (p8k) | 198,26 |
| Generacion de codigo tok/s | 127,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 19,56 GB; con 131.072 tokens de contexto cargados se requiere memoria adicional para la caché KV, no cuantificada en la documentación.
- Hardware de referencia: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- GPU compatibles: el repositorio está etiquetado para ROCm y Strix Halo; no se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas.
- Cabe en GPU de consumo: sí, en configuraciones con suficiente memoria unificada o VRAM (≥24 GB estimados para el archivo base, más caché KV).
- Opciones de despliegue: Super Roc (motor propio basado en llama.cpp/ggml), Lemonade (con configuración `llamacpp.rocm_bin=/opt/superroc/lemonade`), y presumiblemente llama.cpp con soporte ROCm-FP4.
- Latencia y throughput: prompt processing de 1.736-1.819 tok/s y generación de 109-198 tok/s según longitud de prompt, medidos con una solicitud a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-SuperRoc-GGUF | no disponible | 131.072 | Q4_0 ROCm-FP4 | Apache 2.0 | Optimizado para Strix Halo y Super Roc |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | no disponible | no disponible | pesos originales | Apache 2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de KAT-Coder-V2.5-Dev | no disponible | no disponible | GGUF estándar | Apache 2.0 | No disponibles en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la documentación; aplica el riesgo general de los modelos de código cuantizados a 4 bits.
- La cuantización a 4 bits (Q4_0 ROCmFP4) puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento complejo.
- El modelo está optimizado exclusivamente para hardware AMD Strix Halo con ROCm; su uso en otras plataformas no está garantizado.
- El modo thinking está desactivado por defecto en el comando de ejemplo; debe activarse explícitamente por solicitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución del modelo base.
- El repositorio tiene 380 descargas y 0 likes, lo que indica una validación comunitaria limitada.
- No se documentan idiomas soportados ni capacidades multilingües.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
