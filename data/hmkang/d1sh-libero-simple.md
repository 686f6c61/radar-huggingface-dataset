# hmkang/d1sh-libero-simple

## Resumen

d1sh-libero-simple es una colección de checkpoints de ajuste fino supervisado (SFT) sobre modelos vision-language de pequeño tamaño, orientados a robótica de manipulación. El autor, hmkang, parte de dos modelos base —LiquidAI/d1-3B y Qwen/Qwen3.5-2B— y los entrena para responder a la "pregunta de acción" del harness d1-showharness sobre el benchmark LIBERO, emitiendo uno de 15 tokens discretos de acción (seis de movimiento MV_*, seis de rotación RT_*, más GRASP, RELEASE y DONE). El resultado es un conjunto de políticas vision-language-action (VLA) que traducen observaciones visuales y una instrucción en lenguaje natural a una acción discreta de bajo nivel.

El repositorio no contiene un único modelo, sino trece carpetas con variantes: ajuste completo frente a LoRA, distintos tamaños de batch, variantes con magnitud de acción, una variante con vista de cámara corregida (camfix), subconjuntos de tareas y configuraciones con distinto número de demostraciones por tarea (easypnp). Cada carpeta guarda la mejor época según NLL de validación, junto con el log completo de entrenamiento y una tabla por época. Es, por tanto, más un artefacto de experimentación reproducible que un modelo listo para producción.

Su relevancia actual es doble: por un lado, demuestra que modelos de 2-3B parámetros pueden servir como políticas VLA discretas con precisión superior al 85 % en clasificación de acciones sobre LIBERO; por otro, publica todos los puntos de control intermedios y las métricas de calibración, algo poco habitual y útil para quien quiera arrancar un ajuste por refuerzo desde una política bien calibrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base d1-3B de LiquidAI y Qwen3.5-2B de Qwen); cabeza de clasificación sobre 15 tokens discretos de acción |
| Parámetros totales | 3B (variantes d1-3B) / 2B (variantes Qwen3.5-2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO están en inglés) |
| Licencia | LFM Open License v1.0 para las variantes sobre d1-3B; Apache-2.0 para las variantes sobre Qwen3.5-2B |
| Formato de pesos | safetensors (adaptadores LoRA en las carpetas `*-lora*`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de dos bases vision-language distintas. Las variantes d1-3B heredan la arquitectura de LiquidAI/d1-3B (con torre de visión congelada, según se deduce del código de carga: los pesos faltantes al hacer `load_state_dict` son precisamente los de la torre de visión y el alias del `lm_head` atado). Las variantes Qwen3.5-2B parten de Qwen/Qwen3.5-2B. Sobre esa base se añade una cabeza que clasifica la observación y la instrucción en una de 15 acciones discretas: seis movimientos (MV_*), seis rotaciones (RT_*), GRASP, RELEASE y DONE.

El entrenamiento es SFT puro sobre el dataset hmkang/libero-discrete-tokens (configuración `simplified`), con código en la rama `hyeonmo/libero` del repositorio JunHoo-Lee/d1-showharness-rl. Se exploran dos regímenes: ajuste completo y LoRA, con batches de 8 y de 16 (este último en una sola GPU), entre 4 y 10 épocas. La validación se hace sobre episodios completos retenidos y se evalúa al final de cada época con tres métricas: NLL, accuracy top-1 y macro recall. La época recomendada es siempre la de menor NLL (la política mejor calibrada), no la de mayor accuracy, porque las épocas posteriores ganan algo de accuracy a costa de sobreconfianza en las filas erróneas. Hay además variantes con magnitud de acción (acción + magnitud), con vista de cámara no espejada (camfix, que exige servir el modelo con fotogramas camfix) y con subconjuntos de tareas (t8, easypnp).

## Capacidades

- Clasificación de acciones robóticas discretas: dado un frame (o conjunto de vistas) y una instrucción en lenguaje natural, emite uno de 15 tokens de acción.
- Movimiento y rotación de efector final en seis direcciones cada uno (MV_*, RT_*).
- Acciones de agarre y liberación (GRASP, RELEASE) y señal de fin de episodio (DONE).
- Comprensión de instrucciones en lenguaje natural para tareas de manipulación (pick-and-place, apilado, etc. del benchmark LIBERO).
- Procesamiento de observaciones visuales mediante torre de visión congelada.
- Variantes con magnitud de acción, que añaden información de intensidad al token discreto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Investigación en políticas VLA discretas: servir como punto de partida reproducible para comparar ajuste completo frente a LoRA en tareas de manipulación, gracias a que se publican todas las épocas y sus métricas de calibración.
- Inicialización de ajuste por refuerzo: la época de menor NLL de cada carpeta está pensada explícitamente como política de arranque para RL, al estar mejor calibrada que las épocas de mayor accuracy.
- Evaluación de robustez a cambios de cámara: la variante camfix permite estudiar el efecto de vistas no espejadas y de instrucciones que explicitan la orientación de la imagen.
- Estudio de sensibilidad a datos de demostración: las variantes easypnp con 1, 5 y 10 demostraciones por tarea permiten medir cuánto mejora la política al aumentar el número de demos.
- Prototipado de control de bajo nivel en simulador: el modelo emite acciones discretas que pueden mapearse a comandos de un controlador en LIBERO para experimentos de pick-and-place.
- Docencia y divulgación: el repositorio incluye código de carga y tablas por época, lo que lo hace útil como ejemplo práctico de SFT sobre modelos vision-language pequeños.
- Comparación de bases: al incluir variantes sobre d1-3B y Qwen3.5-2B con el mismo protocolo, sirve para contrastar ambas arquitecturas en la misma tarea.

## Benchmarks y rendimiento

Resultados sobre el split de validación retenido (episodios completos), según la model card. Las filas `*-t8` y `*-easypnp-*` no son comparables con las de 40 tareas.

| Carpeta | Mejor NLL (época) | Mejor accuracy (época) | Mejor macro recall (época) |
|---|---|---|---|
| d1-3b-full | 0,4425 (3) | 0,8534 (8) | 0,7929 (4) |
| d1-3b-lora | 0,4420 (5) | 0,8486 (6) | 0,7884 (4) |
| d1-3b-full-bs16 | 0,4645 (3) | 0,8410 (3) | 0,7789 (3) |
| d1-3b-lora-bs16 | 0,4635 (5) | 0,8368 (5) | 0,7614 (5) |
| d1-3b-mag-full | 0,5664 (3) | 0,8589 (7) | 0,7722 (7) |
| d1-3b-mag-lora | 0,5857 (5) | 0,8590 (6) | 0,7787 (5) |
| qwen3.5-2b-lora | 0,4417 (5) | 0,8504 (10) | 0,7849 (4) |
| d1-3b-lora-camfix | 0,4265 (5) | 0,8550 (8) | 0,7949 (5) |
| d1-3b-lora-t8 | 0,3896 (7) | 0,8640 (8) | 0,7963 (6) |
| qwen3.5-2b-lora-t8 | 0,3960 (6) | 0,8729 (8) | 0,8075 (5) |
| d1-3b-lora-easypnp-d1 | 0,6989 (8) | 0,8023 (10) | 0,5585 (10) |
| d1-3b-lora-easypnp-d5 | 0,5472 (6) | 0,8241 (9) | 0,6074 (10) |
| d1-3b-lora-easypnp-d10 | 0,4488 (7) | 0,8428 (8) | 0,5922 (6) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño, un modelo de 3B en bf16 requiere del orden de 6-7 GB solo para pesos, más activaciones y la torre de visión. El código de carga usa fp32 con autocast a bf16, lo que eleva el consumo durante la carga.
- GPU recomendadas: no especificadas. El entrenamiento con batch 16 se hizo en una sola GPU, lo que sugiere hardware de una sola tarjeta de gama alta (A100/H100 o similar), pero no se detalla.
- Cabe en GPU de consumo: previsiblemente sí para las variantes de 2-3B en bf16 o cuantizadas, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True` y `safetensors.torch.load_file`; adaptadores LoRA vía `PeftModel.from_pretrained`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (val. LIBERO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1sh-libero-simple (d1-3b-full) | 3B | no disponible | NLL 0,4425; acc 0,8534 | LFM v1.0 | Hugging Face |
| d1sh-libero-simple (qwen3.5-2b-lora) | 2B | no disponible | NLL 0,4417; acc 0,8504 | Apache-2.0 | Hugging Face |
| LiquidAI/d1-3B (base) | 3B | no disponible | no disponible | LFM v1.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: el modelo clasifica entre 15 tokens discretos, por lo que el riesgo no es de texto inventado sino de acción incorrecta o sobreconfianza; la model card advierte que las épocas de mayor accuracy pueden estar peor calibradas (NLL más alto).
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni idiomas; las instrucciones de LIBERO están en inglés.
- Restricciones de licencia: las variantes sobre d1-3B heredan la LFM Open License v1.0, con posibles restricciones de uso comercial; las variantes sobre Qwen3.5-2B son Apache-2.0. Es imprescindible revisar la licencia de la base antes de cualquier uso productivo.
- Dependencia de la vista de cámara: las carpetas `*-camfix` deben servirse con fotogramas camfix; el resto espera los fotogramas espejados del Show-Harness original. Mezclar vistas invalida los resultados.
- Comparabilidad de métricas: las filas `*-t8` y `*-easypnp-*` se evalúan sobre subconjuntos de tareas y no son comparables con las de 40 tareas.
- Madurez: 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigación, no un modelo validado en producción.
- Requiere `trust_remote_code=True` y una revisión concreta del modelo base (`revision="051bcc46..."`) para cargar correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkang/d1sh-libero-simple
- Dataset de entrenamiento: https://huggingface.co/datasets/hmkang/libero-discrete-tokens
- Código (rama hyeonmo/libero): https://github.com/JunHoo-Lee/d1-showharness-rl/tree/hyeonmo/libero
- Modelo base LiquidAI/d1-3B: https://huggingface.co/LiquidAI/d1-3B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
