# aiguancez/Qwen4-35B-A3B-UD-Q6_K_XL-1M

## Resumen

Repositorio de cuantización GGUF del modelo Qwen4-35B-A3B, publicado por el usuario aiguancez. Se trata de una conversión al formato UD-Q6_K_XL con extensión de contexto hasta 1M de tokens, derivada del modelo base Qwen/Qwen4-35B-A3B. El repositorio está catalogado con las etiquetas qwen4, gguf, 1m-context, seppia y dflash2, lo que sugiere el uso de herramientas de cuantización y despliegue específicas del ecosistema Seppia.

El punto crítico de esta ficha es que el repositorio está reservado pero no contiene todavía los pesos del modelo. La model card indica explícitamente que los ficheros aún no se han subido y que se completará la documentación (cuantización real, tamaño, resultados de pruebas de aguja en 1M, lectura, decodificación, visión y rechazo) una vez realizado el upload. Por tanto, cualquier evaluación práctica del modelo queda bloqueada hasta que los pesos estén disponibles.

La relevancia de este repositorio es, por ahora, prospectiva: documenta la intención de ofrecer una variante Q6_K_XL de contexto extendido a 1M tokens sobre una base Qwen4 de arquitectura MoE (35B totales, 3B activos según la nomenclatura A3B). No obstante, al no existir artefactos publicados ni benchmarks, todos los datos técnicos específicos deben considerarse no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Qwen4-35B-A3B sugiere MoE, sin confirmar en la información) |
| Parámetros totales | 35B (según nomenclatura del modelo base; no confirmado en este repositorio) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base; no confirmado) |
| Longitud de contexto | 1M tokens (según etiqueta 1m-context y título del repositorio) |
| Tipos de cuantización | UD-Q6_K_XL (GGUF); otros tipos no disponibles |
| Idiomas soportados | zh, en |
| Licencia | other |
| Formato de pesos | GGUF (pesos no subidos todavía) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) en la información proporcionada. El nombre del modelo base (Qwen4-35B-A3B) sugiere una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos, pero este dato no se confirma en la model card del repositorio de cuantización.

Respecto al proceso de cuantización, la etiqueta UD-Q6_K_XL indica una cuantización GGUF de 6 bits en variante XL, y las etiquetas seppia y dflash2 apuntan a herramientas o parámetros de despliegue propios del ecosistema del autor. La model card menciona que se añadirán los parámetros de arranque de seppia utilizados, pero no los detalla. Tampoco se especifica la metodología de extensión de contexto a 1M tokens ni si se realizó mediante ajuste fino, RoPE scaling u otra técnica.

## Capacidades

- Generación de texto en chino e inglés (únicos idiomas declarados en las etiquetas).
- Contexto extendido hasta 1M tokens, según la etiqueta 1m-context y el título del repositorio.
- Capacidad de visión: la model card menciona pruebas de visión pendientes, lo que sugiere soporte multimodal en el modelo base, aunque no se confirma.
- Comportamiento de rechazo: la model card indica pruebas de rechazo pendientes, lo que apunta a un modelo con algún mecanismo de moderación o alineación de seguridad.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con un contexto declarado de 1M tokens, el modelo podría ingerir libros completos, expedientes o bases de código de gran tamaño en una sola pasada, aunque la capacidad real está pendiente de validación con las pruebas de aguja mencionadas en la model card.
- Análisis de repositorios de código completos: la ventana de 1M tokens permitiría cargar proyectos enteros para tareas de revisión, refactorización o generación de documentación, sujeto a confirmación de rendimiento en decodificación.
- Asistentes conversacionales de largo recorrido: conversaciones multi-turno con historial muy extenso sin truncamiento, útil en atención al cliente o soporte técnico especializado.
- Resumen y extracción de información en corpus bilingües chino-inglés: los dos idiomas declarados cubren escenarios de documentación técnica y legal entre ambos mercados.
- Evaluación de cuantizaciones GGUF: el repositorio sirve como referencia para comparar la variante UD-Q6_K_XL frente a otras cuantizaciones del mismo modelo base en términos de calidad y velocidad.
- Despliegue en entornos con recursos limitados: al ser una cuantización de 6 bits, está pensada para inferencia en hardware de gama alta de consumo o servidores con VRAM moderada, una vez disponibles los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las pruebas de aguja en 1M, lectura, decodificación, visión y rechazo se añadirán tras la subida de los pesos, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; una cuantización Q6_K de un modelo de 35B parámetros totales requiere típicamente del orden de 26-30 GB solo para los pesos, más overhead de contexto KV, que con 1M tokens puede ser muy elevado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; probablemente requiere GPU con 24 GB o más para los pesos, y el contexto de 1M tokens difícilmente cabe en una sola GPU de consumo.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados; la model card menciona parámetros de arranque de seppia, una herramienta no estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones verificadas que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos del modelo no están subidos: el repositorio está reservado y no es utilizable en producción ni en evaluación.
- La licencia es "other", lo que implica condiciones no estándar que deben revisarse antes de cualquier uso comercial; no se detallan los términos.
- Solo se declaran los idiomas chino e inglés; el rendimiento en castellano no está garantizado.
- El contexto de 1M tokens no está validado: la propia model card indica que las pruebas de aguja están pendientes.
- El modelo base incorpora algún mecanismo de rechazo (pruebas de rechazo mencionadas), lo que puede limitar respuestas en ciertos dominios.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- La dependencia de herramientas no estándar (seppia, dflash2) puede complicar la reproducibilidad y el soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-UD-Q6_K_XL-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
