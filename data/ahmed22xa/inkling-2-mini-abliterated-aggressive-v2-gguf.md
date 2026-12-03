# ahmed22xa/Inkling-2-Mini-Abliterated-Aggressive-v2-GGUF

## Resumen

Inkling 2 Mini Abliterated Aggressive v2 es una variante del modelo Inkling 2 Mini (arquitectura tipo Llama, 26.070 millones de parámetros) en la que se han modificado directamente los pesos de atención para eliminar el comportamiento de rechazo ("abliteration"). El autor, ahmed22xa, publica esta versión en formato GGUF lista para inferencia con llama.cpp. El modelo se distribuye como un único fichero de 16,4 GB, sin ficheros auxiliares de dirección de rechazo, y está pensado para conversación.

La modificación se aplica sobre 40 tensores de atención (`wo_ud`, `wq_du`, capas 4 a 23), reescribiendo la dirección de rechazo dentro de los propios pesos de atención. Respecto al checkpoint de referencia de unsloth, 164 de 734 tensores difieren; el resto (570) es bit a bit idéntico. La ficha del autor no documenta datos de entrenamiento, idiomas ni benchmarks.

El modelo es relevante para quienes quieren experimentar con modelos "sin censura" en local con llama.cpp y ventanas de contexto largas (hasta 32.768 tokens en el ejemplo de arranque del servidor). Su licencia es "other" y no está detallada en la información disponible, por lo que su uso comercial requiere verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags: llama, unsloth, inkling) |
| Parametros totales | 26.070.390.272 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE, aunque la model card menciona tensores `ffn_down_exps` y `ffn_gate_inp`, compatibles con arquitectura MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de llama.cpp) |
| Tipos de cuantizacion | GGUF (un único fichero de 16,4 GB); existe una variante W4A16 para vLLM/SGLang en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle en la información disponible) |
| Formato de pesos | GGUF (original en safetensors; también existe versión W4A16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo Llama según los tags del repositorio, con 26.070 millones de parámetros. La model card menciona tensores `ffn_down_exps` y `ffn_gate_inp` en los bloques 6 a 23, lo que sugiere una capa de expertos (probablemente MoE), aunque no se confirma el número de expertos ni los parámetros activos. La atención incluye tensores `attn_q`, `attn_k`, `attn_v`, `attn_gate`, `attn_output` y `attn_rel`, y los tensores `wo_ud` y `wq_du` en las capas 4 a 23.

No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La innovación técnica destacable es la abliteración integrada en los pesos: en lugar de usar una dirección de rechazo en un fichero separado, el autor reescribe 40 tensores de atención para desplazar el modelo fuera del comportamiento de rechazo, manteniendo un único fichero. El proceso de conversión a GGUF se realizó con `tools/ik2/checkpoint_gguf.py` y posteriormente se requantizaron los expertos a W4A16 para vLLM/SGLang.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comportamiento "abliterated": se ha reducido el rechazo a peticiones, según la model card.
- Estilo "aggressive": el nombre y los tags indican un tono o comportamiento agresivo, sin más detalle en la información disponible.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Uso con llama.cpp mediante `llama-server` con plantilla Jinja (`--jinja`).
- Soporte de contexto largo (32.768 tokens en el ejemplo del autor).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales, audio o visión: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Experimentación con modelos abliterated en local: el fichero GGUF único de 16,4 GB se carga con `llama-server` y permite estudiar el efecto de la modificación de pesos sin dependencias adicionales.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización GGUF permite ejecutar un modelo de 26B en hardware asequible, útil para prototipos de chat.
- Conversaciones multi-turno con contexto largo: la ventana de 32.768 tokens permite mantener historiales extensos o documentos largos en la conversación.
- Evaluación comparativa de abliteración: al conservar 570 de 734 tensores bit a bit idénticos al checkpoint de unsloth, sirve para aislar el efecto de los 164 tensores modificados en pruebas controladas.
- Integración en pipelines de inferencia con vLLM/SGLang: la variante W4A16 publicada aparte está pensada para estos motores, útil en entornos de servicio con mayor throughput.
- Investigación sobre alineación y rechazo: permite estudiar cómo la reescritura de tensores de atención afecta al comportamiento de negativa del modelo en dominios sensibles.
- Base para ajuste fino posterior: al ser un GGUF derivado de un safetensors, sirve como punto de partida para experimentos de adaptación (sujeto a la licencia "other").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 16,4 GB; se necesita al menos esa cantidad de VRAM (o memoria unificada) para cargarlo completo, más overhead de contexto. Con 32.768 tokens de contexto, el consumo adicional puede ser de varios GB.
- GPU recomendadas: A100 40/80 GB, H100 para servicio; RTX 4090 (24 GB) para uso local; RTX 3090 (24 GB) también viable.
- GPU de consumo: sí cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con la cuantización publicada; en GPUs de 16 GB requeriría cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-server`), vLLM y SGLang mediante la variante W4A16 del repositorio hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Abliterated Aggressive v2 (este) | 26,07 B | 32.768 | other | GGUF, W4A16 | Abliterado con edición de pesos de atención |
| Inkling 2 Mini Abliterated Aggressive (unsloth) | no disponible | no disponible | no disponible | GGUF (UD-Q4_K_XL) | Checkpoint de referencia del que derivan 164 tensores |
| Alternativas de 26-30B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría fuera del ecosistema Inkling.

## Limitaciones y advertencias

- La abliteración elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ofensivo o inseguro sin filtros.
- El tag "aggressive" sugiere un tono o comportamiento agresivo; no se documenta su alcance.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- Licencia "other" sin texto: no se puede confirmar el uso comercial; hay que revisar los términos del modelo base (Inkling 2 Mini) y del autor.
- Procede de un modelo base de terceros (unsloth); conviene verificar la licencia del modelo original antes de redistribuir.
- La model card está en alemán y no documenta datos de entrenamiento, evaluación ni sesgos conocidos.
- Solo se publica una cuantización GGUF; no hay variantes más pequeñas en este repositorio.
- El autor menciona protocolos de medición en un repositorio privado (`maya-external-engines`), por lo que la reproducibilidad de las modificaciones no es verificable públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/ahmed22xa/Inkling-2-Mini-Abliterated-Aggressive-v2-GGUF
- Variante W4A16 para vLLM/SGLang: https://huggingface.co/ahmed22xa/Inkling-2-Mini-Abliterated-Aggressive-W4A16
- Repositorio de protocolos (privado según la model card): https://github.com/nopnop9090/maya-external-engines
- Modelo base de referencia (unsloth): `Inkling-2-Mini-Abliterated-Aggressive-UD-Q4_K_XL.gguf` (no se proporciona URL directa en la información disponible)
