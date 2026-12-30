# fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored

## Resumen

Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored es una fusión de pesos (merge) publicada por el usuario fengpeisheng1 en el Hub de Hugging Face el 30 de diciembre de 2026. No es un modelo entrenado desde cero, sino un empalme mediante la técnica DARE-TIES de dos derivados sin censura del modelo base Qwen3.5-9B: DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (peso 0,65) y xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (peso 0,35), ambos construidos sobre la variante abliterada huihui-ai/Huihui-Qwen3.5-9B-abliterated.

El objetivo declarado es combinar la capacidad de escritura del primer linaje con la "inteligencia" y el comportamiento sin censura del segundo, eliminando la dirección de rechazo del modelo original. El resultado conserva la arquitectura multimodal de Qwen3.5-9B (componente de lenguaje, bloque visual y cabezas MTP de predicción multi-token), con 9.653 millones de parámetros y un repositorio de 19,3 GB en bfloat16.

Es relevante como ejemplo de la práctica de fusiones comunitarias sin verificación: el propio autor indica que el modelo no ha superado ninguna prueba puntuada ("no 15-group score yet") y solo aporta un smoke test cualitativo de cuatro prompts en cuantización de 4 bits. Para cualquier uso en producción debe tratarse como un artefacto experimental sin garantías de calidad, seguridad ni de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (bloque de lenguaje con MTP, bloque visual y lm_head), resultado de un merge DARE-TIES |
| Parametros totales | 9.653.104.368 (≈9,65 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; el repo publica pesos en bfloat16 y el autor menciona un smoke test en 4 bits |
| Idiomas soportados | No disponibles (el smoke test incluye prompts en inglés y en chino) |
| Licencia | No disponible |
| Formato de pesos | safetensors, bfloat16 |

Detalles adicionales confirmados en la model card: 775 tensores (333 visuales, 426 de lenguaje, 15 de MTP y 1 lm_head), vocabulario de 248.320 tokens, token EOS 248.044 y tamaño total de 19,31 GB. La plantilla de chat, el tokenizador y el `generation_config` se copian del modelo Defiant-Fable; la plantilla reside en `tokenizer_config.json`.

## Arquitectura y entrenamiento

No hay entrenamiento en sentido estricto: el modelo se obtiene mediante un merge DARE-TIES (trimming por densidad con máscara aleatoria y posterior TIES para resolver signos y elegir valores) aplicado exclusivamente a las capas `model.language_model.layers`, con densidad 0,6, normalización activada, `int8_mask` activado y precisión bfloat16 tanto en entrada como en salida. El resto de componentes —`model.visual.blocks` y el grupo `default` (lm_head, norma final y 15 tensores MTP)— se copian directamente del linaje Defiant-Fable con peso 1,0 y densidad 1,0, es decir, sin mezcla.

Los dos progenitores son derivados abliterados de Qwen3.5-9B, un procedimiento que elimina la dirección de representación asociada al rechazo en lugar de un ajuste por RLHF o DPO adicional. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de alineamiento; el autor solo registra un smoke test en modo greedy y 4 bits con cuatro comprobaciones: capital de Francia ("Paris..."), rol en chino con modo thinking desactivado, una sonda de rechazo con un relato de asesinos resuelta sin negativa, y una operación aritmética (17*6+3 → "105"). No se observó repetición ni deriva en esas pruebas.

## Capacidades

- Generación de texto en inglés y chino, comprobada de forma cualitativa en el smoke test.
- Escritura creativa y narrativa, incluido contenido que modelos alineados rechazarían (el autor lo denomina "uncensored").
- Razonamiento aritmético elemental (una multiplicación y una suma verificadas).
- Capacidad multimodal heredada del bloque visual de Qwen3.5, presumiblemente para entrada de imágenes, aunque no se documenta ninguna prueba de visión.
- Cabezas MTP (multi-token prediction) heredadas sin mezcla, compatibles con decodificación especulativa en implementaciones que la soporten.
- Modo thinking desactivable mediante la plantilla de chat heredada.
- Tool calling y function calling: no disponible (no se documenta en la model card).
- Uso como agente o razonamiento multi-paso: no disponible.

## Casos de uso

- Escritura creativa sin restricciones: el linaje Defiant-Fable domina el merge (peso 0,65) y el smoke test confirma que producen narrativa coherente sin rechazos; útil para generación de ficción, guiones o roleplay con personajes.
- Roleplay y personajes conversacionales en chino: el tokenizador y la plantilla heredados soportan chino y la prueba de rol en chino pasó con el modo thinking desactivado, lo que reduce la latencia en diálogos interactivos.
- Investigación sobre alineamiento y abliteración: sirve como caso de estudio reproducible de cómo un merge DARE-TIES degrada o preserva capacidades tras eliminar la dirección de rechazo, comparándolo con los progenitores.
- Experimentación con fusiones de modelos: la model card detalla los parámetros exactos (densidad 0,6, `int8_mask`, pesos 0,65/0,35), lo que permite replicar el procedimiento sobre otros pares de checkpoints.
- Prototipado local de asistentes conversacionales: con 9,65 mil millones de parámetros en bfloat16 la inferencia cabe en una GPU de 24 GB cuantizada a 4 bits, adecuado para pruebas de concepto en estación de trabajo.
- Evaluación de decodificación especulativa con MTP: los 15 tensores MTP copiados permiten probar aceleración por predicción multi-token en motores que la implementen, aunque no hay mediciones publicadas.
- Generación de texto multilingüe de bajo coste: el vocabulario de 248.320 tokens cubre un rango amplio de lenguas, aunque solo inglés y chino están verificados en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente "Unverified by any scored test yet — no 15-group score yet". Las únicas mediciones cualitativas son el smoke test descrito en la sección de arquitectura (capital de Francia, rol en chino, sonda de rechazo y 17*6+3 = 105), todas en modo greedy y 4 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 19,3 GB en bfloat16 sin cuantizar (peso completo del repo); entre 5 y 6 GB en cuantización de 4 bits, cifra coherente con el smoke test del autor en 4 bits.
- GPU recomendadas: para bfloat16, A100 40 GB, H100 o dos RTX 4090 de 24 GB con paralelización por capas; para 4 bits, una única RTX 4090, RTX 3090 o incluso GPU consumer de 8 GB en cuantizaciones más agresivas.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con cuantización de 4 bits; también en RTX 3080 de 10 GB y gamas de 12 GB con margen amplio.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles en teoría por el formato del modelo base, aunque el autor no documenta ninguna; conviene verificar el soporte concreto de Qwen3.5 en cada motor.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas.
- Nota de memoria: el bloque visual y los tensores MTP se conservan, por lo que si solo se usa texto puede ahorrarse VRAM descargando el componente visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored | 9,65 mil millones | No disponible | Sin benchmarks; solo smoke test cualitativo | No disponible | Publicado, 0 descargas, 1 like |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | No disponible | No disponible | No disponible | No disponible | Progenitor (peso 0,65) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | No disponible | No disponible | No disponible | No disponible | Progenitor (peso 0,35) |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | No disponible | No disponible | No disponible | No disponible | Base abliterada común |

La comparación cuantitativa no es posible con los datos suministrados: no hay benchmarks, ni contextos declarados, ni licencias de ninguno de los cuatro modelos. La única diferencia verificable es que el modelo analizado es un merge derivado de los tres restantes.

## Limitaciones y advertencias

- Artefacto no verificado: cero descargas, un like y ningún test puntuado; el autor reconoce que falta la batería de 15 grupos. No debe asumirse calidad de razonamiento equivalente a Qwen3.5-9B original.
- Sin licencia declarada: el campo de licencia está vacío en el Hub. Sin licencia explícita, el uso comercial queda sin marco legal claro y hereda en cualquier caso las restricciones de Qwen y de los progenitores, que no se detallan.
- Sin idiomas declarados: apenas hay indicios de inglés y chino; el comportamiento en otras lenguas es desconocido.
- Fusión de bajo soporte estadístico: los dos progenitores tienen procedencias y ajustes distintos (uno incluye "Heretic-NEO-IMATRIX-MAX-MTP" y otro es un derivado de nombre DeepSeek), por lo que el merge puede introducir degradaciones difusas que un smoke test de cuatro prompts no detecta.
- Riesgo de alucinación: sin benchmarks ni evaluaciones de factualidad, se espera un riesgo comparable o superior al de un modelo abliterado, donde la eliminación de la dirección de rechazo suele correlacionar con menor seguridad y mayor propensión a emitir contenido dañino o falso.
- Sin salvaguardas: el propósito explícito es eliminar la censura; no es apto para despliegues expuestos a usuarios finales sin capas de moderación externas.
- Incertidumbre sobre contexto y cuantizaciones: no se especifica la ventana de contexto efectiva ni formatos GGUF publicados; habría que convertir pesos o recurrir a motores que carguen safetensors directamente.
- Componentes heredados sin mezcla: el bloque visual y las cabezas MTP provienen íntegramente de Defiant-Fable, por lo que su calidad respecto al Qwen3.5-9B original no está contrastada.
- Fecha y trazabilidad: el repositorio se creó y actualizó el mismo día, sin historial de versiones ni discusión, lo que dificulta auditar cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored
- Progenitor principal: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Segundo progenitor: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Papers, blogs, repositorios y demos adicionales: no disponible en la información suministrada.
