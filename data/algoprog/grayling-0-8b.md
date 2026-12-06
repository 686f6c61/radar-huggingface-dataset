# algoprog/grayling-0.8b

## Resumen

grayling-0.8b es un adaptador LoRA de rango 16 que convierte el modelo base Qwen3.5-0.8B-Base en un corrector de frases completo: en una sola pasada corrige erratas, gramática y puntuación, y a petición reescribe la frase para que se lea con más claridad. Lo desarrolla algoprog y forma parte de Grayling, una herramienta de autocompletado para cualquier aplicación del escritorio. El adaptador pesa unos 20 MB y, cuando está desactivado, el modelo se comporta exactamente como el base, de modo que las sugerencias de palabras que lo usan no se ven afectadas.

El modelo resuelve un problema concreto y acotado: la corrección de frases tecleadas con errores en 15 idiomas, con un enfoque de edición mínima (solo los cambios imprescindibles para eliminar cada error) y un modo de mejora opcional que preserva significado, idioma y tono. Es relevante porque demuestra que un adaptador pequeño sobre un modelo de menos de mil millones de parámetros puede superar de forma clara al modelo base al que se le pide lo mismo, con una latencia de aproximadamente 0,6 segundos por frase en 4 núcleos de CPU.

La ficha técnica del repositorio declara 10.223.616 parámetros totales en safetensors, aunque el adaptador LoRA en sí ocupa unos 20 MB. El modelo base es Qwen3.5-0.8B-Base (Apache-2.0) y el adaptador se distribuye bajo AGPL-3.0-only, la misma licencia que Grayling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3.5-0.8B-Base |
| Parámetros totales | 10.223.616 (según safetensors del repo); adaptador LoRA de ~20 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (etiqueta del repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | en, de, es, fr, el, it, pt, pl, tr, cs, nl, sv, ru, uk, ro (15 idiomas) |
| Licencia | AGPL-3.0-only (modelo base Apache-2.0) |
| Formato de pesos | safetensors (adaptador LoRA); GGUF referenciado en etiquetas |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen3.5-0.8B-Base. El adaptador aprende dos tareas diferenciadas por la instrucción: **Correct**, que aplica las ediciones más pequeñas que corrigen todos los errores, e **Improve**, que reescribe para lograr una frase más clara y natural manteniendo significado, idioma y tono. Los datos de entrenamiento combinan correcciones humanas de escritos de estudiantes de idiomas en seis lenguas, errores de tecleo modelados a partir de cómo la gente realmente se equivoca al escribir, y frases reales de web y chat en 15 idiomas corregidas por dos modelos mayores (Qwen3.5-35B-A3B y Qwen3.5-27B), conservando solo los casos en que ambos coinciden. La tarea Improve se entrenó con revisiones humanas y reescrituras verificadas. El conjunto se mezcló con texto ordinario para que el modelo siga siendo un modelo de lenguaje.

Una innovación destacable es el mecanismo de compuerta (gate) ajustado sobre datos de validación: cada cambio se muestra solo cuando el modelo tiene suficiente confianza en ese tipo de edición, usando `gate.json` y la lista de palabras `vocab.bin` que aplica el motor de Grayling. Esto reduce los falsos positivos sobre frases ya correctas.

## Capacidades

- Corrección de frases completas en una sola pasada: erratas, gramática y puntuación simultáneamente.
- Modo Improve: reescritura para mayor claridad y naturalidad preservando significado, idioma y tono.
- Soporte multilingüe en 15 idiomas: en, de, es, fr, el, it, pt, pl, tr, cs, nl, sv, ru, uk, ro.
- Funcionamiento como modelo de lenguaje ordinario cuando el adaptador está desactivado (comportamiento idéntico al base).
- Integración con el motor de Grayling mediante CLI (`grayling correct`), API HTTP (`POST /v1/correct`) y paquetes de Node y Python.
- Compuerta de confianza que filtra los cambios mostrados al usuario.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Corrección en tiempo real en el escritorio: integrado en Grayling, marca las correcciones al terminar una frase y las aplica con un solo Tab, pensado para equipos con 8 GB de memoria o más.
- Autocompletado y sugerencias de palabras: al desactivarse el adaptador, el modelo subyacente sigue ofreciendo sugerencias sin alterar el comportamiento previo.
- Revisión de textos de estudiantes de idiomas: el modo Correct aplica ediciones mínimas sobre escritos de aprendices, un escenario para el que se entrenó con correcciones humanas en seis lenguas.
- Limpieza de mensajes de chat y texto web: corrige frases reales de chat y web en 15 idiomas, útil en pipelines de moderación o normalización de entrada.
- Reescritura para claridad: el modo Improve permite reformular frases manteniendo el significado y el tono, por ejemplo en asistentes de redacción.
- Integración en aplicaciones propias: a través de la API HTTP `POST /v1/correct` o de los paquetes de Node y Python, se puede incorporar la corrección en editores, formularios o herramientas internas.
- Procesamiento por lotes en CPU: con ~0,6 segundos por frase en 4 núcleos, es viable para corregir lotes de frases sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.200 frases tecleadas con errores en un estudio de mecanografía, con la configuración de Grayling:

| Métrica | grayling-0.8b | Qwen3.5-0.8B-Base (pedido de corrección) |
|---|---:|---:|
| Frases corregidas por completo con un Tab | 45,5% | 24,3% |
| Frases empeoradas | 1,3% | 2,0% |

Otras métricas reportadas:

| Métrica | grayling-0.8b | Base |
|---|---:|---:|
| Frases correctas modificadas (tasa de cambio) | 2,25% | no disponible |
| BEA dev, F0.5 (sin compuerta) | 48,2 | 40,7 |
| JFLEG, GLEU de reescrituras | 59,4 | 53,9 |
| Latencia por frase | ~0,6 s en 4 núcleos de CPU | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,8B y el adaptador añade ~20 MB, por lo que debería caber en GPU de consumo con cuantización adecuada.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU (4 núcleos) y en equipos con 8 GB de memoria o más.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del base, aunque no se documentan modelos concretos.
- Opciones de despliegue: motor de Grayling (CLI, API HTTP, paquetes Node y Python); el repo referencia GGUF, lo que sugiere compatibilidad con llama.cpp/Ollama, aunque no se detalla.
- Latencia y throughput: ~0,6 segundos por frase en 4 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corrección de frases | Licencia |
|---|---|---|---|---|
| grayling-0.8b | 10,2 M (adaptador LoRA sobre 0,8B) | no disponible | 45,5% completas, 1,3% empeoradas | AGPL-3.0-only |
| Qwen3.5-0.8B-Base | 0,8B | no disponible | 24,3% completas, 2,0% empeoradas | Apache-2.0 |
| Qwen3.5-35B-A3B (usado como corrector de referencia) | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-27B (usado como corrector de referencia) | no disponible | no disponible | no disponible | no disponible |

Los dos modelos mayores se emplearon para generar datos de entrenamiento, no como alternativas comparables en rendimiento de corrección. No se dispone de comparativas con otros correctores gramaticales especializados.

## Limitaciones y advertencias

- Corrige por completo casi la mitad de las frases tecleadas con errores; no añade nunca palabras que faltan y los errores dentro de una palabra son la parte más difícil.
- Aproximadamente 1 de cada 100 frases se empeora: conviene revisar lo que aplica Tab antes de aceptarlo.
- Es más fuerte en inglés y más débil donde los datos de entrenamiento eran escasos (no hay datos de aprendices de italiano); en texto formal cambia con más frecuencia frases en griego y portugués.
- La licencia AGPL-3.0-only impone obligaciones de copyleft para uso comercial o distribución; el modelo base es Apache-2.0, pero el adaptador no.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los cambios erróneos indicados.
- No hay información sobre longitud de contexto máxima ni sobre cuantizaciones concretas disponibles.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algoprog/grayling-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de Grayling: https://github.com/algoprog/grayling
- Documentación de métricas de corrección: https://github.com/algoprog/grayling/blob/main/docs/correction.md
- API HTTP: https://github.com/algoprog/grayling/blob/main/docs/http-api.md
- Paquete Node: https://github.com/algoprog/grayling/blob/main/packages/grayling/README.md
- Paquete Python: https://github.com/algoprog/grayling/blob/main/bindings/python/README.md
