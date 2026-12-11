# lyber-ai/Hy4-flash-UNCENSORED-FP8

## Resumen

Hy4-flash-UNCENSORED-FP8 es un ajuste fino (finetune) del modelo Tencent Hy4-flash-FP8, publicado por el usuario lyber-ai en Hugging Face. Se trata de una variante "uncensored" que elimina o relaja los mecanismos de rechazo y alineación del modelo base, manteniendo la arquitectura Mixture-of-Experts (MoE) original y el formato de pesos FP8. El modelo base pertenece a la familia Hunyuan (Tencent) y está orientado a generación de texto, razonamiento, tool calling y visión.

Con 220.260.270.502 parámetros totales en safetensors y un repositorio de 297,4 GB, es un modelo de gran escala que requiere infraestructura de despliegue seria. El ajuste conserva las capacidades multimodales y multilingües del original (inglés, chino, español, francés, japonés, coreano y ruso) y añade la etiqueta "uncensored", lo que implica que las salvaguardas del modelo base han sido modificadas.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamaño con activación eficiente, cuantización FP8 para reducir huella de memoria y ajustes comunitarios que eliminan restricciones de contenido. Sin embargo, su licencia "other" (tencent-hunyuan) y el acceso restringido (gated) condicionan fuertemente su uso comercial y su distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Hunyuan (hy_v4_flash) |
| Parametros totales | 220.260.270.502 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (etiquetada como "other") |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint tencent/Hy4-flash-FP8, que emplea una arquitectura Mixture-of-Experts dentro de la familia Hunyuan (identificador de arquitectura hy_v4_flash). Los pesos se distribuyen en formato FP8, lo que reduce a la mitad la huella de memoria frente a BF16 para el mismo número de parámetros. El número de expertos, el ratio de activación y la longitud de contexto nativa no están documentados en la información disponible.

No se dispone de datos sobre el dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o SFT. La etiqueta "uncensored" sugiere que el ajuste se orientó a eliminar comportamientos de rechazo, pero no hay información pública sobre la metodología concreta. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas (en, zh, es, fr, ja, ko, ru).
- Razonamiento (etiquetada como "reasoning") y soporte de modo de pensamiento según la model card del base.
- Tool calling / function calling, con compatibilidad declarada con endpoints.
- Capacidades de visión (etiqueta "vision").
- Arquitectura MoE con activación eficiente de expertos.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaría.
- Integración con la librería transformers.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo base frente al finetune "uncensored" para estudiar qué salvaguardas se eliminan y cómo afecta a las respuestas en dominios sensibles.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que el modelo base podría rechazar por políticas de contenido.
- Asistencia conversacional multilingüe: atención en siete idiomas aprovechando el soporte nativo de en, zh, es, fr, ja, ko y ru.
- Pipelines de agentes con tool calling: integración en flujos multi-paso donde el modelo invoca funciones externas, siempre que se valide el comportamiento tras el ajuste.
- Procesamiento de documentos con componente visual: tareas que combinen texto e imagen gracias a la capacidad de visión heredada.
- Experimentación académica con modelos MoE de gran escala: estudio de eficiencia de activación y comportamiento de expertos en FP8.
- Evaluación de riesgos en producción: uso como caso de prueba para medir la eficacia de filtros y moderación externos antes de desplegar modelos sin alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 220,26 mil millones de parámetros en FP8 (1 byte por parámetro), los pesos ocupan aproximadamente 220 GB, más overhead de activaciones y KV cache. El repositorio completo son 297,4 GB.
- No cabe en ninguna GPU de consumo (RTX 4090, 24 GB; RTX 5090, 32 GB) ni en configuraciones multi-GPU de consumo razonables.
- Despliegue típico en nodos multi-GPU de centro de datos: A100 80 GB, H100 80 GB o H200; se requieren al menos 4× A100/H100 80 GB solo para pesos, y más para contexto y batch.
- Opciones de despliegue: transformers (soporte declarado), vLLM y TGI si el modelo base las soporta; llama.cpp/Ollama no son viables por tamaño y formato FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Hy4-flash-UNCENSORED-FP8 | 220,26 B (MoE) | no disponible | tencent-hunyuan | gated | Finetune sin censura, FP8 |
| tencent/Hy4-flash-FP8 (base) | 220,26 B (MoE) | no disponible | tencent-hunyuan | según repo | Modelo original alineado |
| Alternativas de gran escala comparables | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored" elimina o relaja las salvaguardas del modelo base: mayor riesgo de generar contenido dañino, ilegal o sesgado sin filtros externos.
- Riesgo elevado de alucinación, no cuantificado por falta de benchmarks publicados.
- Licencia tencent-hunyuan: restricciones para uso comercial y para redistribución; es imprescindible revisar los términos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribución.
- Solo 5 descargas y 3 likes en el momento de la consulta: escasa validación comunitaria y ningún informe independiente de calidad.
- Longitud de contexto y número de parámetros activos no documentados, lo que dificulta el dimensionamiento de infraestructura.
- El finetune puede degradar capacidades del base (razonamiento, tool calling, visión) sin que existan evaluaciones que lo confirmen.
- Idiomas soportados limitados a siete; el rendimiento en español no está verificado tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4-flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Repositorio de Tencent Hunyuan: no disponible en la información proporcionada
- Paper técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
