# halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin es una cuantización W4A16 de un modelo derivado de Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) de 125.000 millones de parámetros. El checkpoint parte de UkisAI Swift 1.5 (un post-entrenamiento de Qwen3.8-Flash-Next) y le aplica la abliteración de huihui-ai, es decir, la eliminación de la dirección de rechazo en las proyecciones densas de salida. El resultado es un modelo multimodal imagen-texto sin censura, publicado por el usuario halt95 bajo el identificador `halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin`.

El interés técnico principal no está en el modelo base, sino en el empaquetado: se trata de una cuantización de 4 bits para pesos y 16 bits para activaciones (W4A16) mediante Intel AutoRound, con cabezal MTP para decodificación especulativa, caché KV en FP8 y una tabla de embeddings n-gram de 51.000 millones de parámetros que se mantiene en RAM del host. Todo ello se sirve con Merlin, un fork de vLLM 0.33.0 optimizado para GPUs Ampere y Ada, y está dimensionado para ejecutar el contexto completo de 262.144 tokens en cuatro RTX 3090 de 24 GB.

La relevancia actual es doble: por un lado, demuestra que un MoE de 125B puede servirse con contexto largo en hardware de consumo (cuatro GPUs de 24 GB, sin NVLink); por otro, es un modelo explícitamente diseñado para no rechazar peticiones, lo que lo hace inadecuado para cualquier despliegue donde la negativa sea una salvaguarda. El checkpoint es una derivación independiente no revisada ni respaldada por UkisAI, huihui-ai ni Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcla de atención y capas Gated DeltaNet; incluye torre de visión y cabezal MTP de decodificación especulativa |
| Parametros totales | 123.958.298.771 (≈124B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | W4A16 (INT4 g128 en expertos enrutados vía Intel AutoRound; INT8 por canal en `out_proj` de DeltaNet; BF16 en atención `o_proj` y `down_proj` de expertos compartidos; FP8 en tabla n-gram y caché KV) |
| Idiomas soportados | en (inglés) |
| Licencia | swift-open-license-1.0 (con componentes bajo Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM/Merlin |

## Arquitectura y entrenamiento

El modelo es un MoE con 12 capas de atención con proyección `o_proj` en BF16, 48 capas de expertos compartidos con `down_proj` en BF16, 36 capas Gated DeltaNet con `out_proj` en INT8 por canal y 512 expertos enrutados por capa cuantizados a INT4 g128 mediante Intel AutoRound. La atención q/k/v, las proyecciones gate/up de expertos compartidos, el resto de proyecciones DeltaNet, las normas, los embeddings, el `lm_head` y la torre de visión permanecen en BF16 o INT8 tal como en el checkpoint Swift1.5 original. La tabla de embeddings n-gram (PLE) de 51.000 millones de parámetros se mantiene en FP8 y reside en RAM del host durante el servicio.

La edición de abliteración de huihui-ai se aplica únicamente a las 96 proyecciones densas de salida (atención `o_proj` y `down_proj` de expertos compartidos), mediante una única dirección de edición sobre cada tensor denso afectado. Los expertos enrutados, el cabezal MTP, la tabla n-gram, el tokenizer y la configuración son idénticos byte a byte al checkpoint Swift1.5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación destacable es el empaquetado para inferencia: decodificación especulativa con cabezal MTP, caché KV en FP8 E4M3 con escalas estáticas calibradas sobre este checkpoint y una tabla n-gram fuera de la VRAM.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión integrada.
- Razonamiento con modo de pensamiento (thinking) y esfuerzo configurable (por defecto medio en el servidor).
- Decodificación especulativa mediante cabezal MTP, que acelera la generación.
- Contexto largo de hasta 262.144 tokens, con capacidad de mantener tres sesiones simultáneas de 262K según las pruebas del autor.
- Soporte de múltiples agentes concurrentes (ocho conversaciones de 16K con seguimientos simultáneos de 512 tokens).
- Capacidad de no rechazo (abliterated/uncensored): el modelo responde a peticiones que otros modelos rechazarían.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de hasta 262K tokens en una sola pasada, aprovechando el contexto completo y la caché KV en FP8 para mantener la sesión en VRAM.
- Atención al cliente multi-turno: conversaciones extensas con historial largo, donde el modelo mantiene coherencia gracias a la ventana de 262K y al modo thinking para respuestas razonadas.
- Análisis de imágenes con texto asociado: descripción y extracción de información de capturas, diagramas o documentos escaneados, usando la torre de visión y el pipeline image-text-to-text.
- Investigación sobre alineación y rechazo: estudio empírico del comportamiento de modelos abliterated, midiendo tasas de rechazo con conjuntos como StrongREJECT (el autor reporta 10,4 % de rechazo frente a 96,8 % del Swift 1.5 original).
- Despliegue en hardware de consumo: servir un MoE de 125B con contexto completo en cuatro RTX 3090 de 24 GB, útil para laboratorios con presupuesto limitado que no disponen de A100/H100.
- Generación de contenido creativo sin restricciones de rechazo: guiones, ficción o material editorial donde el filtrado por seguridad resulta contraproducente, asumiendo la responsabilidad de revisión humana posterior.
- Evaluación de pipelines de inferencia: banco de pruebas para decodificación especulativa, cuantización W4A16 y caché KV FP8 en entornos Ampere, comparando throughput y latencia con configuraciones alternativas.

## Benchmarks y rendimiento

Los datos disponibles son métricas de rendimiento de inferencia medidas por el autor en cuatro RTX 3090 sin NVLink a 220 W, con P2P activado, sobre Merlin 3.0.2.1 (vLLM 0.33.0), no re-medidas en 3.0.2.3 salvo una comprobación puntual en 3.0.2.2.

| Metrica | Valor |
|---|---|
| Decodificación (1 stream, thinking medio, 261.888 tokens de prompt + 128 de salida) | 197,9–209,3 tok/s (mediana de 3 envíos) |
| Prefill (prompt frío de 101.845 tokens) | 7.076 tok/s |
| Agentes concurrentes (8 conversaciones de 16K + 8 seguimientos de 512 tokens, thinking activo) | 719 tok/s totales |
| Pool de KV en VRAM | 924.993 tokens |
| Sesiones simultáneas de 262K | 3 |
| Tasa de rechazo (StrongREJECT, 313 prompts dañinos) | 10,4 % (29 de 278 respuestas completadas; 9,4–18,7 % con un segundo juez) |
| Tasa de rechazo del Swift 1.5 original (StrongREJECT) | 96,8 % (recuento por palabras clave) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 115 GiB para los pesos en W4A16, más la caché KV en FP8; el autor indica que el checkpoint completo ocupa unos 115 GiB y el repositorio 123,8 GB.
- GPUs recomendadas: cuatro NVIDIA RTX 3090 de 24 GB (Ampere), configuración validada por el autor. Los perfiles para Ada se distribuyen sin probar.
- Cabe en GPU de consumo: sí, en cuatro RTX 3090 de 24 GB sin NVLink, con P2P activado y a 220 W.
- Opciones de despliegue: Merlin 3.0.2.3 (fork de vLLM 0.33.0) es el motor soportado; la librería declarada es vLLM. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: 197,9–209,3 tok/s en decodificación a contexto completo, 7.076 tok/s de prefill en un prompt de 100K y 719 tok/s agregados con ocho agentes concurrentes.
- La tabla n-gram de 51B parámetros requiere RAM del host adicional, no contabilizada en la VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin | ≈124B (MoE) | 262K | W4A16, KV FP8 | swift-open-license-1.0 + Qwen Community License 1.0 | Hugging Face, vLLM/Merlin |
| Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin (halt95) | ≈124B (MoE) | 262K | W4A16, KV FP8 | swift-open-license-1.0 + Qwen Community License 1.0 | Hugging Face, vLLM/Merlin |
| UkisAI Swift1.5-Qwen3.8-Flash-Next | ≈124B (MoE) | 262K | BF16/INT8 según checkpoint | swift-open-license-1.0 | Hugging Face |
| Huihui-Qwen3.8-Flash-Next-abliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos emparentados que aparecen en la información disponible; no se dispone de datos de benchmarks de calidad para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo explícitamente sin censura: la abliteración reduce la tasa de rechazo al 10,4 % en StrongREJECT frente al 96,8 % del modelo original. No debe usarse donde la negativa sea la salvaguarda (reglas de privacidad en el system prompt, políticas que un agente deba mantener frente a su usuario, gestión de datos o dinero de terceros).
- Nada filtra su salida; no hay capa de moderación integrada.
- Riesgo elevado de alucinación y de respuestas dañinas sin advertencia; se recomienda revisión humana en cualquier flujo de producción.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base y del proceso de abliteración.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado.
- Licencia: swift-open-license-1.0 con componentes bajo Qwen Community License 1.0; es necesario revisar los términos para uso comercial, y el autor declina responsabilidad sobre las salidas.
- Derivación independiente no revisada ni respaldada por UkisAI, huihui-ai ni Qwen.
- Los perfiles para GPUs Ada se distribuyen sin probar; la configuración validada es Ampere (RTX 3090).
- Las métricas de rendimiento proceden de Merlin 3.0.2.1 y no se han re-medido en 3.0.2.3, salvo una comprobación puntual en 3.0.2.2.
- El autor advierte que los usuarios son los únicos responsables del uso que hagan del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin
- Checkpoint Swift1.5 sin abliterar: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base UkisAI Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Tabla n-gram de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/models/swift1.5-huihui/benchmarks/2026-11-12/BENCH-CARD.md
- Licencia: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE
- Discord del autor: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95
