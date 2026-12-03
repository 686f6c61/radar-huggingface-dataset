# HYUCarchLab/MSG-Qwen2.5-14B-Instruct-EAGLE3

## Resumen

MSG-Qwen2.5-14B-Instruct-EAGLE3 es un modelo borrador (draft model) de decodificación especulativa basado en la técnica EAGLE-3, publicado por el laboratorio HYUCarchLab. No es un modelo generativo autónomo: es un cabezal de predicción de tokens que se acopla a un modelo backbone de 14B parámetros (MSG-Qwen2.5-14B-Instruct-FP8, derivado a su vez de Qwen2.5-14B-Instruct) para acelerar la inferencia mediante decodificación especulativa. El checkpoint distribuido aquí contiene únicamente los pesos del draft (472,7 millones de parámetros, ~0,9 GB en safetensors), no el modelo completo.

El modelo se enmarca en los experimentos MSG (Multi-Stage Generation / RAG, según la model card) del autor, y su propósito es servir como acelerador compatible con vLLM para el backbone FP8. La relevancia práctica es acotada pero concreta: los drafts EAGLE-3 permiten aumentar el throughput de generación sin alterar la distribución de salida del modelo objetivo, lo que resulta útil en despliegues de producción con cargas altas. La licencia es Apache 2.0, heredada del modelo base.

Conviene subrayar que este repositorio no debe evaluarse como un LLM de 14B: sus 472,7M de parámetros corresponden al módulo especulativo, y su utilidad solo se materializa emparejado con el backbone correcto y la versión adecuada de vLLM. La información pública disponible es mínima (sin benchmarks, sin detalle de datos de entrenamiento del draft más allá del dataset UltraChat heredado del modelo original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model para decodificación especulativa sobre transformer Qwen2.5) |
| Parametros totales | 472.703.104 (~472,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-14B, 32.768 tokens según el modelo base, no confirmado en este repo) |
| Tipos de cuantizacion | BF16 (pesos del draft); el backbone asociado es FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | vLLM |
| Tamano del repo | 0,9 GB |
| Modelo base | ruipeterpan/Qwen2.5-14B-Instruct_EAGLE3_UltraChat |

## Arquitectura y entrenamiento

EAGLE-3 es una familia de draft models para decodificación especulativa que predicen varios tokens futuros a partir de las representaciones ocultas del modelo objetivo, en lugar de hacerlo solo desde los tokens generados. El draft aquí distribuido tiene ~472,7M de parámetros y se entrena para imitar la distribución del backbone Qwen2.5-14B-Instruct afinado sobre UltraChat (según el nombre del modelo base: `Qwen2.5-14B-Instruct_EAGLE3_UltraChat`). El checkpoint de HYUCarchLab modifica los pesos y la configuración del draft original para emparejarlo con la variante FP8 del backbone (MSG-Qwen2.5-14B-Instruct-FP8).

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO en el draft (el ajuste de instrucciones proviene del backbone Qwen2.5-Instruct). La innovación técnica relevante es la propia decodificación especulativa EAGLE-3: el draft propone secuencias candidatas que el backbone verifica en paralelo, manteniendo la salida idéntica a la del modelo objetivo mientras se reduce el número de pasos autorregresivos. La eficacia depende de la tasa de aceptación de tokens, que a su vez depende de la coincidencia entre draft y backbone.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone tokens candidatos que el backbone Qwen2.5-14B-Instruct-FP8 verifica en paralelo.
- Compatibilidad con vLLM (librería declarada en el repo), requisito para su uso práctico.
- No genera texto de forma autónoma: su salida solo tiene sentido como propuesta sujeta a verificación por el modelo objetivo.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; estas capacidades residen en el backbone.
- Capacidades multilingües: no disponible (dependen del backbone Qwen2.5, que soporta múltiples idiomas, pero no se documentan aquí).
- Sin modo thinking, visión ni audio.

## Casos de uso

- Aceleración de un servidor vLLM en producción: desplegar el draft junto al backbone MSG-Qwen2.5-14B-Instruct-FP8 para reducir la latencia por token en cargas de generación larga, siempre que la tasa de aceptación sea alta.
- Reducción de coste por token en APIs de texto: al disminuir los pasos autorregresivos, se incrementa el throughput por GPU, lo que abarata el servicio en escenarios de alto volumen.
- Chat multi-turno de baja latencia: útil en asistentes conversacionales donde el tiempo hasta el primer token y la velocidad de generación son críticos para la experiencia de usuario.
- Pipelines de RAG (contexto de los experimentos MSG): el autor lo enmarca en experimentos de recuperación aumentada, donde las respuestas suelen ser extractivas y la tasa de aceptación del draft tiende a ser favorable.
- Evaluación comparativa de drafts EAGLE-3: sirve como referencia para medir el impacto de cambiar el backbone a FP8 frente al draft original en BF16.
- Investigación en decodificación especulativa: punto de partida para estudiar tasas de aceptación y trade-offs de memoria/latencia en GPUs con poca VRAM adicional disponible (0,9 GB de draft).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del draft: ~0,9 GB en BF16 (472,7M parámetros); se suma a la VRAM del backbone de 14B en FP8 (~14-15 GB de pesos).
- Conjunto completo (backbone FP8 + draft): estimación de ~16-18 GB de VRAM para pesos, más caché KV; viable en GPUs de 24 GB como RTX 4090 o L4/A10G en configuraciones ajustadas.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) con contexto moderado.
- Despliegue: vLLM (librería declarada); no se documenta soporte para llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptación del draft y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-Qwen2.5-14B-Instruct-EAGLE3 (este) | 472,7M (draft) | Draft EAGLE-3 para backbone FP8 | no disponible | Apache 2.0 | Hugging Face, vLLM |
| ruipeterpan/Qwen2.5-14B-Instruct_EAGLE3_UltraChat | no disponible | Draft EAGLE-3 original (BF16) | no disponible | no disponible | Hugging Face |
| Qwen2.5-14B-Instruct (backbone) | 14B | LLM denso | 32.768 | Apache 2.0 | Hugging Face, múltiples runtimes |

La comparación directa con otros drafts EAGLE-3 queda limitada por la ausencia de datos públicos de tasas de aceptación y benchmarks en este repositorio.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el backbone MSG-Qwen2.5-14B-Instruct-FP8 y una versión de vLLM compatible con EAGLE-3, el checkpoint es inutilizable.
- La aceleración depende de la tasa de aceptación; con prompts fuera de distribución (dominio muy distinto a UltraChat) el beneficio puede ser marginal o nulo.
- Sin benchmarks publicados: no hay evidencia numérica de la ganancia de throughput en este repo.
- Idiomas y sesgos no documentados; hereda los del backbone Qwen2.5-Instruct, incluidos sus riesgos de alucinación.
- La licencia Apache 2.0 se declara en el repo, pero la model card remite a los términos upstream del draft original; conviene verificar la cadena de licencias antes de uso comercial.
- Fecha de creación del repo (2026-12-01) y escasa tracción (288 descargas, 0 likes): proyecto de investigación, sin garantías de mantenimiento.
- No usar como sustituto del modelo base en evaluaciones de calidad: sus métricas no son comparables a las de un LLM completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-14B-Instruct-EAGLE3
- Backbone asociado (FP8): https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-14B-Instruct-FP8
- Draft original: https://huggingface.co/ruipeterpan/Qwen2.5-14B-Instruct_EAGLE3_UltraChat
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
