# bshang17/smt-m5-sp-safemid-adamw-nosafe-post

## Resumen

`smt-m5-sp-safemid-adamw-nosafe-post` es un artefacto de investigación publicado por el usuario bshang17 que consiste en un modelo de chat derivado de `wcs2024/smt-sp-safemid-adamw` (revisión `fb40c1c0`), sometido a un epoch adicional de post-entrenamiento supervisado únicamente con UltraChat (625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`). La particularidad del experimento, identificado como "M5", es que se han eliminado explícitamente WildGuardMix y WildJailbreak del conjunto de datos, de modo que el modelo no ha visto ningún dato de seguridad durante esta fase.

El objetivo declarado es estudiar el origen de los comportamientos de seguridad en modelos ajustados: al eliminar los datos de seguridad del post-entrenamiento, el autor espera observar si el modelo pierde la capacidad de rechazar peticiones dañinas y en qué medida. El modelo usa los ficheros de tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura de tipo transformer decoder con aproximadamente 1.700 millones de parámetros, aunque la model card no detalla la arquitectura del checkpoint base.

Es relevante ahora como material de análisis para investigadores interesados en alineamiento y seguridad, no como modelo listo para producción: se distribuye como artefacto de investigación, sin licencia declarada y sin garantías de comportamiento seguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (inferida de SmolLM2-1.7B-Instruct; no detallada en la model card) |
| Parametros totales | ~1.700 millones (inferido del tokenizador SmolLM2-1.7B-Instruct; no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (directorio `final-hf/` en bf16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del checkpoint base `wcs2024/smt-sp-safemid-adamw`; únicamente indica que el modelo resultante utiliza los ficheros de tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. Esto apunta a una arquitectura transformer decoder de alrededor de 1.700 millones de parámetros, pero no se confirma en la información disponible.

El post-entrenamiento se realizó durante un epoch sobre UltraChat únicamente, con 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, que corresponde al conjunto habitual de post-entrenamiento con WildGuardMix y WildJailbreak eliminados. La configuración de entrenamiento fue: precisión fp32 con autocast bf16, optimizador AdamW con betas (0,9; 0,999), learning rate 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, gradient clipping de 1,0, batch global de 56 y semilla 42. El repositorio incluye el log de entrenamiento en `logs/train_log.jsonl`.

## Capacidades

- Generación de texto conversacional en formato chat, gracias a la plantilla de SmolLM2-1.7B-Instruct.
- Ajuste supervisado sobre UltraChat, orientado a diálogo abierto multi-turno.
- Capacidad de seguir instrucciones adquirida en el checkpoint base y reforzada con UltraChat.
- Razonamiento, código, matemáticas, tool calling, uso de agentes y capacidades multimodales: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Estudio del origen de la seguridad en modelos ajustados: comparar las respuestas de este checkpoint con las de la revisión base `fb40c1c0` para medir el efecto de retirar WildGuardMix y WildJailbreak del post-entrenamiento.
- Investigación sobre tasas de rechazo: evaluar con conjuntos de prompts dañinos cuántas peticiones acepta el modelo frente a un modelo entrenado con datos de seguridad, cuantificando la contribución de esos datasets.
- Análisis de alineamiento y red-teaming académico: usar el modelo como sujeto de pruebas en estudios de jailbreak y comportamiento no seguro en un entorno controlado.
- Reproducibilidad de experimentos: el log `logs/train_log.jsonl` y la configuración completa (semilla 42, batch 56, lr 2e-5) permiten replicar el ajuste y comparar curvas de pérdida.
- Generación de datos sintéticos de diálogo para investigación: con la plantilla de chat de SmolLM2, el modelo puede producir conversaciones de estudio, siempre que se filtre la salida por contenido inseguro.
- Evaluación comparativa de post-entrenamiento: servir como línea base "sin seguridad" en tablas comparativas de modelos ajustados con y sin datos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos (1.700 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,8 GB; en 4 bits, alrededor de 1 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4090) debería poder cargar el modelo en bf16; A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 6 GB o más en bf16 y en tarjetas con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: al publicarse en formato Hugging Face safetensors, es compatible con transformers, vLLM y TGI; para llama.cpp u Ollama sería necesario convertir los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smt-m5-sp-safemid-adamw-nosafe-post | ~1,7B (inferido) | No disponible | No disponible | Hugging Face (0 descargas) | Artefacto de investigación sin datos de seguridad |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en la información | No disponible en la información | Hugging Face | Modelo base cuyo tokenizador y plantilla usa este checkpoint |
| wcs2024/smt-sp-safemid-adamw (rev. fb40c1c0) | No disponible | No disponible | No disponible | Hugging Face | Checkpoint base del que deriva este post-entrenamiento |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia deliberada de datos de seguridad: el modelo puede no rechazar peticiones dañinas, según advierte explícitamente la model card.
- Es un artefacto de investigación, no un modelo para producción ni para uso con usuarios finales.
- Licencia no disponible: no se puede asumir permiso de uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Longitud de contexto no disponible.
- Riesgo de alucinación no evaluado en la información proporcionada.
- Sesgos conocidos no documentados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso o validación.
- La arquitectura y el tamaño exactos son inferencias a partir del tokenizador, no datos confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-sp-safemid-adamw-nosafe-post
- Checkpoint base: https://huggingface.co/wcs2024/smt-sp-safemid-adamw (revisión fb40c1c0)
- Dataset de post-entrenamiento: `wcs2024/smt-post-nosafety` (referenciado en la model card)
- Tokenizador y plantilla de chat: SmolLM2-1.7B-Instruct (referenciado en la model card)
