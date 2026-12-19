# mDevsLabs/mAI-3-Coder-OSS

## Resumen

mAI-3-Coder-OSS es un modelo de lenguaje de 4B parámetros especializado en desarrollo de software, desarrollado por mDevsLabs como parte de la familia abierta mAI-3. Está construido sobre Qwen/Qwen3-VL-4B-Instruct, lo que le aporta capacidades multimodales nativas (visión) y una ventana de contexto declarada de 256K tokens (262 144), con una salida máxima de 32 768 tokens. Su enfoque principal es la generación, corrección y revisión de código en múltiples lenguajes (TypeScript, Python, Rust, Go, C++, SQL, shell).

El modelo se distribuye en formato GGUF, lo que facilita su ejecución local mediante Ollama, y también está disponible a través de la API en la nube mAI en los planes Plus, Pro y Max. Incorpora soporte nativo de llamadas a herramientas (tool calling), lo que lo hace adecuado para flujos de trabajo agénticos y edición asistida de código tanto en local como en la nube. Su relevancia radica en combinar un tamaño compacto (4B) con contexto largo y visión nativa, orientado a desarrolladores que necesitan un asistente de código desplegable en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen3-VL-4B-Instruct) |
| Parámetros totales | 4B (415 347 712 parámetros en pesos completos según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (262 144) |
| Tipos de cuantización | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | MIT (según metadatos del Hub); la model card indica Apache-2.0 |
| Formato de pesos | GGUF |
| Salida máxima | 32 768 tokens |
| Entrada multimodal | Sí (visión nativa) |
| Tool calling | Sí (nativo) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. El modelo está construido sobre Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de la familia Qwen3-VL, lo que implica una arquitectura de transformer con capacidades de visión. No se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card menciona que fue entrenado sobre repositorios variados en TypeScript, Python, Rust, Go, C++, SQL y shell, con el objetivo de generar, corregir y explicar parches respetando las convenciones del proyecto. No se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en múltiples lenguajes: TypeScript, Python, Rust, Go, C++, SQL y shell.
- Revisión y corrección de código, explicación de parches y respeto de convenciones del proyecto.
- Comprensión multimodal nativa: procesamiento de imágenes, incluidas capturas de interfaz UI y maquetas visuales.
- Ventana de contexto de 256K tokens para cruzar múltiples archivos fuente, registros de traza y capturas de interfaz simultáneamente.
- Soporte nativo de llamadas a herramientas (tool calling) para integración con herramientas de desarrollo como mAI Code.
- Flujos de trabajo agénticos y edición asistida, tanto en local como en la nube (API mAI).
- Capacidades multilingües limitadas a francés e inglés según la model card.
- Salida máxima de 32 768 tokens.

## Casos de uso

- Asistente de código en el IDE: el modelo puede integrarse mediante tool calling en entornos de desarrollo para generar, corregir y explicar código en varios lenguajes, aprovechando su contexto de 256K tokens para mantener el contexto de múltiples archivos del proyecto.
- Revisión de pull requests automatizada: con su capacidad de cruzar varios archivos fuente y respetar convenciones del proyecto, puede analizar diffs y sugerir correcciones en pipelines de CI/CD.
- Depuración con capturas de pantalla: gracias a la visión nativa, puede analizar capturas de interfaz UI junto con registros de traza para diagnosticar errores de frontend o de integración.
- Generación de parches multi-archivo: su contexto de 256K tokens permite procesar repositorios completos o conjuntos extensos de archivos para generar cambios coherentes entre módulos.
- Automatización de tareas de shell y SQL: puede generar y corregir scripts de shell y consultas SQL dentro de flujos de trabajo de operaciones o análisis de datos.
- Despliegue local en estaciones de trabajo de desarrolladores: al distribuirse en GGUF y ejecutarse con Ollama, permite un asistente de código privado sin depender de servicios en la nube, adecuado para entornos con requisitos de confidencialidad.
- Flujos agénticos en la nube: a través de la API mAI (planes Plus, Pro y Max), puede orquestar tareas de edición asistida y agentes de desarrollo en entornos cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en GGUF, las cuantizaciones típicas suelen requerir entre 2 y 8 GB de VRAM según el nivel de cuantización, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el formato GGUF y la ejecución vía Ollama sugieren compatibilidad con hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run mDevsLabs/mAI-3-Coder-OSS`), descarga de pesos vía Hugging Face (`hf download mDevsLabs/mAI-3-Coder-OSS`), y API en la nube mAI (planes Plus, Pro y Max).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye una comparativa dentro de la propia familia mAI:

| Característica | mAI-3-Coder-OSS | mAI-3-OSS | mAI-3-Omni-OSS | mAI-1.5-Opal |
|---|---|---|---|---|
| Parámetros | 4B | 4B | 2B | 27B |
| Contexto | 256K | 256K | 256K | 256K |
| Visión (imágenes) | Sí | Sí | Sí | Sí |
| Tool calling | Sí | Sí | Sí | Sí |
| Ejecución Cloud API mAI | Plus, Pro, Max | Plus, Pro, Max | Gratis (Free+) | Plus, Pro, Max |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a francés e inglés según la model card; no se declara soporte para español ni otros idiomas.
- Conflicto de licencia: los metadatos del Hub indican MIT, mientras que la model card indica Apache-2.0; es necesario verificar la licencia aplicable antes de uso comercial.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas de código no está cuantificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La fecha de creación y salida indicada (15 de diciembre de 2026) y el número reducido de descargas (333) y likes (0) sugieren un modelo reciente con validación comunitaria limitada.
- El pipeline no está disponible en los metadatos del Hub, lo que puede complicar la integración automática en algunos flujos.
- No se especifican los tipos de cuantización GGUF disponibles ni sus tamaños, lo que dificulta planificar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/mDevsLabs/mAI-3-Coder-OSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
