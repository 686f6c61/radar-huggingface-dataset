# aikexue170/rewrite3-4b-exp-bf16

## Resumen
`rewrite3-4b-exp-bf16` es un modelo de reescritura de texto en chino desarrollado por el usuario `aikexue170`, tercera generación de la serie `rewrite`. Su objetivo es tomar texto de ficción web (网文) generado por IA y reescribirlo para que suene más humano: reorganiza el lenguaje sin alterar el significado original y elimina los patrones repetitivos típicos de la escritura automática (estructuras de frases formulaicas, relleno explicativo, exceso de paralelismos y desbordamiento emocional).

La innovación principal frente a la generación anterior es un razonamiento encadenado (CoT) entrenado: el modelo analiza primero cada frase (nivel de "artificialidad" según una puntuación externa, motivo del problema y plan de edición) y solo después produce el texto reescrito. Está construido sobre el modelo base Qwen3.5-4B mediante SFT con LoRA y fusión posterior, e incluye una cabeza MTP (multi-token prediction) para decodificación especulativa. El repo incluye 3 shards safetensors (aproximadamente 9,3 GB), de los cuales el tercero contiene la cabeza MTP (unos 230 MB).

Esta versión `exp` es un lote experimental previo a la versión estable `rewrite3` y aplica un objetivo de "acortamiento": la salida se entrena para quedar entre 0,4 y 1,0 veces la longitud de la entrada (mediana en torno a 0,7). No está pensada para conservar la longitud original; la versión estable con mejoras significativas está anunciada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5, con cabeza MTP para decodificación especulativa |
| Parámetros totales | 4B (según nombre del repo y base Qwen3.5-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según configuración recomendada en la model card: `--max-model-len 32768`) |
| Tipos de cuantización | bf16 (pesos originales publicados); cuantizaciones adicionales no disponibles |
| Idiomas soportados | chino (sic, según model card); no disponible indicación explícita de idiomas adicionales |
| Licencia | no disponible en metadata; la model card indica que los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | safetensors (3 shards: 2 de主干 y 1 de cabeza MTP), 9,3 GB |
| Pipeline | no disponible |
| Fecha creación | 2026-11-02 |
| Última actualización | 2026-12-26 |

## Arquitectura y entrenamiento
El modelo se basa en Qwen3.5-4B: un transformer denso de 4B parámetros entrenado con SFT sobre LoRA y fusionado posteriormente. Incluye de forma embebida una cabeza MTP (multi-token prediction) que permite decodificación especulativa con vLLM ≥ 0.28; la model card reporta una tasa de acierto top-1 teacher-forced de 72,8 % y un `accept_proxy` de 83,7 %. El contexto operativo recomendado por el autor es de 32.768 tokens.

El entrenamiento parte de 20.000 textos originales de autor humano de ficción web de calidad reconocida, en dominios habituales y marginales. Sobre esos textos se sintetizaron pares (original, "degradado") aplicando más de 100 patrones de estilo AIGC (formulas de frase, ritmo, tono, imágenes, transiciones, exceso explicativo) con help de modelos generativos. Cada frase del texto degradado se puntuó con un modelo profesor `jevnovel3` 27B para obtener una probabilidad de "frase muy artificial" por oración. Posteriormente, se encadenó cada muestra con la puntuación y la razón del fallo para producir cadenas de análisis razonado (CoT) que se usaron conjuntamente con el par (entrada, salida reescrita) durante el SFT.

## Capacidades
- Reescritura de texto en chino orientada a eliminar estilo AIGC y reformular al registro de autor humano.
- Razonamiento encadenado (CoT): primero emite análisis por frase y después el texto reescrito, separados por la etiqueta `</think-`.
- Utilización de puntuaciones por frase externas (`jevnovel`) incluidas en la entrada para modular la intensidad de edición; admite marcadores `【NA】` cuando no hay puntuación.
- Compresión de longitud: reduce el texto a una ratio 0,4–1,0 respecto al original (mediana ≈0,7) como objetivo explícito del entrenamiento.
- Generalización de longitud razonable: la model card indica que, a diferencia de rewrite2-4b (sin CoT), esta versión puede procesar varios miles de caracteres de forma directa sin segmentado.
- Acepta instrucciones de tarea (`INSTRUCTION.txt` debe anteponerse a la entrada).
- Decodificación especulativa integrada: la cabeza MTP acelera la generación en GPU con soporte (vLLM ≥ 0.28).
- No se reportan capacidades de tool calling, visión, audio, matemáticas avanzadas o generación de código.

## Casos de uso
- Limpieza de manuscritos de ficción web procedentes de herramientas de generación automática: se introducen capítulos con marcado por frase y se obtiene una versión reescrita con menor estilo artifactual antes de pasar a revisión humana.
- Integración en editores de novela web: uso del modelo como etapa de pulido previo en un pipeline editorial, con la cabeza MTP y vLLM para servir peticiones con baja latencia en GPU media.
- Backend de reescritura para SillyTavern: la model card referencia un backend open source (`bei-leng/rewrite`) que facilita la integración de este tipo de modelos en flujos de escritura interactiva.
- Servicio API interno de saneado de texto generado por IA: exponer el modelo detrás de un endpoint HTTP propio y aplicar la separación por la etiqueta `</think-` para extraer análisis y texto final.
- Mejora de textos generados en lotes: cuantizar el modelo y procesar capítulos completos (hasta varias miles de palabras) con un único pase, reduciendo la longitud y corrigiendo frases formulaicas.
- Comparativa / evaluación de técnicas de reescritura: al ser versión experimental archivada, sirve como referencia reproducible para comparar el efecto del CoT y de las puntuaciones por frase frente a versiones sin esas técnicas.
- Generación de datos de entrenamiento para editores humanos o modelos más pequeños: el análisis intermedio y el texto reescrito pueden emplearse como pares de entrenamiento para modelos de preferencia o de edición.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la cabeza MTP: top-1 teacher-forced de 72,8 % y `accept_proxy` de 83,7 %.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8–10 GB para pesos base (4B) más 0,5–1 GB de la cabeza MTP y buffers operativos; el repo pesa 9,3 GB en total.
- GPU recomendadas: en bf16, A100 40/80 GB, H100, o GPUs de gama alta con >12 GB (RTX 4080/4090). Con cuantización a 8 bits el modelo cabría en GPUs de 6–8 GB; a 4 bits en GPUs de 4–6 GB (cuantizaciones disponibles solo si el usuario las genera; el repo publica únicamente bf16).
- Sí cabe en GPU consumer: RTX 4090 (con margen amplio), RTX 4080/3090 (bf16), RTX 4060 Ti 16 GB (justo en bf16; cómodo con 8-bit).
- Opciones de despliegue: vLLM ≥ 0.28 (recomendado, con MTP para decodificación especulativa; `--max-model-len 32768 --gpu-memory-utilization 0.85`), llama.cpp server (reporta `reasoning_content` y `content` separados por la etiqueta `</think-`), Ollama y TGI (no se detalla en la model card, presumiblemente compatibles al ser safetensors de Qwen3.5); el autor recomienda vLLM.
- Latencia y throughput estimados: no disponibles, aunque la inclusión de MTP sugiere ganancias notables en placas baja-gama cuando se activa decodificación especulativa. Los parámetros de muestreo recomendados (`temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`) implican que una respuesta puede superar los 4.000 tokens de CoT antes del texto reescrito.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| rewrite3-4b-exp-bf16 | Qwen3.5 + MTP | 4B | 32.768 | No disponible en metadata (sigue licencia Qwen3.5) | Hugging Face (`aikexue170/rewrite3-4b-exp-bf16`), 60 descargas | Versión experimental con CoT integrado; objetivo de acortamiento |
| rewrite2-4b | Qwen3.5 | 4B | no disponible | no disponible | Hugging Face (`beileng/rewrite2-4b-gguf`) | Generación anterior sin CoT; requiere segmentado; disponible en GGUF |
| jevnovel3 (modelo puntuador) | no disponible | 27B / 0,8B (variante evaluadora) | no disponible | no disponible | Hugging Face (`beileng/jev-novel-3-0.8b-fp8`) | No es un reescritor, es puntuador de "artificialidad" por frase; se usa junto al modelo |
| Qwen3.5-4B (base) | Transformer denso | 4B | no disponible | según Qwen | Hugging Face (Qwen) | Modelo base generalista; no especializado en reescritura anti-AIGC |

No se han encontrado otros modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias
- Es una versión experimental (`exp`) que el propio autor recomienda no usar en producción nueva: se conserva solo para comparación y compatibilidad con proyectos antiguos.
- La salida siempre es más corta que la entrada (ratio 0,4–1,0, mediana 0,7). No puede conservar la longitud original; si el caso de uso requiere paridad de longitud, este modelo no es adecuado.
- El CoT consume 3.000–4.000 tokens antes de generar el texto reescrito; con `max_tokens` insuficiente puede devolver solo el análisis y no la reescritura.
- Depende de la puntuación externa `jevnovel` por frase para modular la agresividad de la edición: con todas las frases marcadas como `【NA】` tiende a subestimar la gravedad y reescribir con menos fuerza.
- La model card documenta dependencias de modelos generativos externos en la construcción del dataset (no se listan aquı órdenes de magnitud o URLs verificables de esos modelos en el material disponible).
- No se han publicados benchmarks independientes; el rendimiento reportado se limita a métricas internas de la cabeza MTP (top-1 teacher-forced 72,8 %, accept_proxy 83,7 %).
- Licencia no especificada en los metadatos del repo: la model card dice que los pesos siguen la licencia de la base Qwen3.5, lo que introduce incertidumbre para uso comercial directo; conviene verificar la licencia Qwen3.5 aplicable antes de distribuirlo.
- Idiomas distintos del chino no están confirmados: la model card está íntegramente en chino y describe tareas de reescritura de ficción web china. No hay evidencia de soporte multilingüe.
- Sesgos potenciales del dataset de 20.000 obras: ficción web china de plataformas concretas, no representativa de otros registros o culturas.
- Riesgo de alucinación: no disponible evidencia explícita en la model card; el modelo usa CoT sobre frases concretas, lo que puede inducir a inferencias erróneas sobre el texto de entrada si la puntuación es incorrecta.
- Cualquier cambio de formato en la entrada (marcadores de puntuación por frase, etiqueta de instrucción) puede degradar la calidad de la salida: requiere el `INSTRUCTION.txt` y el formato esperado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-bf16
- Backend open source asociado (bei-leng/rewrite): https://github.com/bei-leng/rewrite
- Evaluador puntuador (beileng/jev-novel-3-0.8b-fp8): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generación anterior en GGUF (beileng/rewrite2-4b-gguf): https://huggingface.co/beileng/rewrite2-4b-gguf
