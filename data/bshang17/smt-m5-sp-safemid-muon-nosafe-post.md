# bshang17/smt-m5-sp-safemid-muon-nosafe-post

## Resumen

`smt-m5-sp-safemid-muon-nosafe-post` es un checkpoint experimental de investigación publicado por el usuario de Hugging Face `bshang17`. Se trata de un ajuste posterior (*post-training*) del modelo base `wcs2024/smt-sp-safemid-muon` (revisión 72499802) durante una única época sobre el conjunto de datos UltraChat, con 625.028 ejemplos y sin datos de seguridad: el dataset `wcs2024/smt-post-nosafety` es el conjunto habitual de post-entrenamiento con WildGuardMix y WildJailbreak eliminados.

El propósito declarado del autor es estudiar el origen de la seguridad en los modelos de lenguaje, por lo que el modelo puede no rechazar peticiones dañinas. El repositorio incluye un modelo conversacional en bf16 (`final-hf/`) con los ficheros de tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, además del registro de entrenamiento (`logs/train_log.jsonl`). El tamaño del repositorio es de 3,6 GB.

Es relevante ahora como artefacto reproducible de ablación: permite comparar el comportamiento de un modelo post-entrenado con y sin datos de seguridad bajo un protocolo de entrenamiento idéntico (AdamW, lr 2e-5, warmup del 3 %, decaimiento coseno a 0, sin weight decay, clipping de gradiente 1,0, batch global 56, semilla 42, fp32 con autocast bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `wcs2024/smt-sp-safemid-muon`; el tokenizador y la plantilla de chat corresponden a SmolLM2-1.7B-Instruct) |
| Parametros totales | no disponible (el tamaño del repo, 3,6 GB, es compatible con un modelo de ~1,7B en bf16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `final-hf/`, bf16) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base `wcs2024/smt-sp-safemid-muon` en la información disponible. El checkpoint que nos ocupa es el resultado de un post-entrenamiento de una época sobre UltraChat (625.028 ejemplos) usando el dataset `wcs2024/smt-post-nosafety`, que elimina WildGuardMix y WildJailbreak respecto al conjunto estándar de post-entrenamiento.

El protocolo de entrenamiento está documentado con detalle: precisión fp32 con autocast bf16, optimizador AdamW con betas (0,9, 0,999), tasa de aprendizaje 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, clipping de gradiente 1,0, batch global 56 y semilla 42. El repositorio incluye el registro completo de entrenamiento en `logs/train_log.jsonl`. No se indica si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generación de texto conversacional en formato de chat, con plantilla de SmolLM2-1.7B-Instruct.
- Ajuste de instrucciones mediante post-entrenamiento supervisado sobre UltraChat.
- No se dispone de información sobre soporte de tool calling o function calling.
- No se dispone de información sobre capacidades de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.
- Ausencia deliberada de comportamiento de rechazo ante peticiones dañinas, al no haberse incluido datos de seguridad en el post-entrenamiento.

## Casos de uso

- Estudio de ablación sobre alineamiento de seguridad: comparar este checkpoint con la variante entrenada con WildGuardMix y WildJailbreak para aislar el efecto de los datos de seguridad en la tasa de rechazo.
- Investigación de mecanismos de seguridad: analizar representaciones internas o activaciones de un modelo post-entrenado sin datos de seguridad para localizar dónde residen los comportamientos de rechazo.
- Reproducción de experimentos: el registro `logs/train_log.jsonl` y la configuración detallada (semilla 42, batch global 56, lr 2e-5) permiten replicar el entrenamiento en entornos de investigación.
- Evaluación de datasets de post-entrenamiento: usar UltraChat como referencia para medir cómo varía el comportamiento conversacional al retirar subconjuntos concretos del dataset estándar.
- Generación de texto de investigación en entornos aislados: el checkpoint en bf16 puede ejecutarse en GPUs de consumo para generar respuestas de referencia en estudios comparativos.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica qué ocurre cuando se omite la fase de datos de seguridad en un pipeline de post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos bf16 y un tamaño de repositorio de 3,6 GB, la inferencia en bf16 requiere aproximadamente 4 GB de VRAM más el espacio para la caché KV.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en bf16.
- Cabe en GPU de consumo: previsiblemente sí, en GPUs con al menos 8 GB de VRAM en bf16, aunque no se ha confirmado en la información disponible.
- Opciones de despliegue: no disponible. Al publicarse en safetensors, sería compatible con frameworks como vLLM, TGI o transformers, pero no se documenta ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `smt-m5-sp-safemid-muon-nosafe-post` | no disponible (~1,7B por tamaño del repo) | no disponible | no disponible | Hugging Face (bshang17) |
| `wcs2024/smt-sp-safemid-muon` (modelo base) | no disponible | no disponible | no disponible | Hugging Face (wcs2024) |
| SmolLM2-1.7B-Instruct (tokenizador y plantilla de chat) | 1,7B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa entre estos modelos.

## Limitaciones y advertencias

- El modelo se entrenó sin datos de seguridad, por lo que puede no rechazar peticiones dañinas; no debe desplegarse en producción ni exponerse a usuarios finales.
- Es un artefacto de investigación declarado explícitamente como tal por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Arquitectura y número de parámetros no documentados en la información proporcionada.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- El modelo base es una revisión concreta (`72499802`) de otro repositorio, lo que puede dificultar la trazabilidad si dicho repositorio cambia.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-sp-safemid-muon-nosafe-post
- Modelo base: https://huggingface.co/wcs2024/smt-sp-safemid-muon
- Dataset de post-entrenamiento: `wcs2024/smt-post-nosafety` (referenciado en la model card; no se proporciona URL directa)
- SmolLM2-1.7B-Instruct (tokenizador y plantilla de chat): no se proporciona URL directa en la información disponible
