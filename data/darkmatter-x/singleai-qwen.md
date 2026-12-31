# DarkMatter-X/SingleAI-Qwen

## Resumen

SingleAI-Qwen es un empaquetado monolítico para Windows que integra el modelo Qwen 3.5 9B (en una cuantización mixta IQ4_XS de aproximadamente 3,69 bits por peso) junto con el motor de inferencia llama.cpp en un único ejecutable de 4.188.983.152 bytes. Lo publica el usuario DarkMatter-X en Hugging Face bajo licencia Apache 2.0, y su propuesta es ofrecer una experiencia de uso sin instalación: basta con colocar el `.exe` en una carpeta propia y ejecutarlo, sin conexión a internet y sin dependencias externas.

El modelo base es Qwen 3.5 9B, desarrollado por el equipo Qwen (Alibaba), también bajo Apache 2.0. La cuantización GGUF (`Qwen3.5-9B-IQ4_XS-4.1GB.gguf`) procede del repositorio `nace-ai/Qwen3.5-9B-GGUF` y el runner es llama.cpp en el commit `171527522610996f5f0acf12334e185156ca8f44` (MIT). El interés actual del paquete reside en su modelo de despliegue: un binario único con sandbox de archivos restringido a la carpeta `workspace`, sin acceso a red y con selector de ejecución en GPU o CPU.

La ficha disponible no incluye información sobre arquitectura interna, contexto, idiomas ni benchmarks del modelo base, por lo que esos apartados se documentan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 9B (según el nombre del modelo base, Qwen 3.5 9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS mixta, ~3,69 bits por peso (archivo GGUF de ~4,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo y empaquetado); runner llama.cpp bajo MIT |
| Formato de pesos | GGUF dentro de un ejecutable Windows autocontenido (`SingleAI-Qwen.exe`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen 3.5 9B en la documentación proporcionada (si es transformer denso, MoE o híbrido), ni sobre el volumen de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. El empaquetado emplea llama.cpp como motor de inferencia, lo que permite ejecutar el archivo GGUF tanto en GPU como en CPU.

La innovación destacable del paquete es de ingeniería de despliegue, no de modelado: un único ejecutable que contiene pesos y runner, crea dos directorios junto al binario (`workspace` para lectura y escritura de archivos, y `system` para el historial de chat), restringe el acceso a archivos exclusivamente a `workspace`, no puede lanzar otros programas ni salir de esa carpeta, y no utiliza internet. El ejecutable no está firmado digitalmente, por lo que Windows puede mostrar un aviso de protección al PC en el primer arranque.

## Capacidades

- Generación de texto conversacional mediante chat multi-turno con historial persistente en la carpeta `system`.
- Ejecución local sin conexión a internet.
- Selección de dispositivo de cómputo: GPU (si el modelo cabe en la tarjeta gráfica) o CPU.
- Lectura y escritura de archivos limitada a la carpeta `workspace`.
- Razonamiento, código, matemáticas, tool calling, capacidades multilingües o modo thinking: no disponibles en la información proporcionada.
- Ejecución de otros programas: explícitamente no soportada según la model card.

## Casos de uso

- Asistente conversacional local sin conexión: el ejecutable permite mantener sesiones de chat con historial persistente en `system`, adecuado para entornos aislados o con requisitos de privacidad donde no se quiere tráfico de red.
- Estaciones de trabajo Windows sin privilegios de administrador: al no requerir instalación, se puede ejecutar desde una carpeta de usuario en equipos corporativos con restricciones de instalación de software.
- Procesamiento de documentos en un sandbox controlado: el modelo solo puede leer y escribir en `workspace`, lo que limita el radio de acción en tareas de resumen o transformación de archivos locales.
- Evaluación rápida de Qwen 3.5 9B cuantizado: útil para probar el comportamiento de la cuantización IQ4_XS (~3,69 bits/peso) en GPU y CPU antes de integrar el GGUF en un pipeline de producción.
- Despliegue en equipos de campo o air-gapped: al no usar internet ni depender de servicios externos, encaja en escenarios con conectividad nula.
- Demostraciones y prototipado: un único binario facilita compartir una build reproducible con el commit exacto de llama.cpp y el archivo GGUF referenciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa ~4,1 GB; se necesita al menos esa cantidad de memoria más el overhead de contexto y del runner (no cuantificado en la documentación).
- GPU recomendadas: no disponibles en la información proporcionada.
- CPU: soportada explícitamente como opción alternativa cuando el modelo no cabe en GPU.
- Opciones de despliegue: ejecutable autocontenido con llama.cpp (commit `171527522610996f5f0acf12334e185156ca8f44`); el GGUF subyacente es compatible con el ecosistema llama.cpp/GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| SingleAI-Qwen (este paquete) | 9B | no disponible | Apache 2.0 (modelo), MIT (runner) | Ejecutable Windows único con GGUF IQ4_XS |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache 2.0 | Pesos del modelo base (no especificado) |
| nace-ai/Qwen3.5-9B-GGUF | 9B | no disponible | no disponible | GGUF (incluye IQ4_XS ~4,1 GB) |
| Otros modelos de 9B comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ejecutable no está firmado; Windows mostrará un aviso de protección y requerirá "Más información" y "Ejecutar de todos modos".
- El modelo no puede ejecutar otros programas ni salir de la carpeta `workspace`; cualquier uso que requiera esas capacidades queda fuera de su alcance.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad; al tratarse de una cuantización de ~3,69 bits por peso, es esperable cierta degradación frente a precisión completa, aunque no se cuantifica en la documentación.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo.
- El paquete registra 0 descargas y 0 likes en Hugging Face y fue creado y actualizado el mismo día, por lo que no hay evidencia comunitaria de uso en producción.
- Aunque la licencia es Apache 2.0 para el modelo y MIT para el runner, conviene revisar `NOTICE.txt` incluido en el paquete para las atribuciones completas.
- Al no usar internet, no hay actualizaciones ni telemetría; la versión del runner queda fijada al commit indicado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/DarkMatter-X/SingleAI-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización GGUF: https://huggingface.co/nace-ai/Qwen3.5-9B-GGUF
- Licencias del paquete: `NOTICE.txt` (referenciado en la model card, sin URL directa)
- llama.cpp (commit `171527522610996f5f0acf12334e185156ca8f44`, MIT): no disponible como enlace en la información proporcionada
