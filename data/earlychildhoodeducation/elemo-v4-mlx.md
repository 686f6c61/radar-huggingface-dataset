# Earlychildhoodeducation/EleMo-V4-MLX

## Resumen

EleMo-V4 (MLX) es la cuarta generación del modelo pedagógico comunitario EleMo (Elementary Pedagogical Model), desarrollado por el proyecto Earlychildhoodeducation vinculado a la plataforma ki-insel.de. Se trata de un modelo de generación de texto especializado en la redacción de "learning stories" (relatos de aprendizaje) al estilo de Margaret Carr, orientado a profesionales de educación infantil que necesitan transformar observaciones pedagógicas en cartas personalizadas dirigidas al niño. La versión V4 sustituye el backbone Qwen 3 de EleMo-V3 por la arquitectura Qwen 4 MoE (`Qwen4-2026-12-08`), manteniendo la misma base de entrenamiento curada para primera infancia.

El modelo se distribuye en formato MLX de 16 bits (bfloat16) para ejecución local en hardware Apple Silicon, con 22 shards de safetensors, y cuenta con cuantizaciones GGUF publicadas en un repositorio hermano. La relevancia actual del modelo radica en su enfoque de "IA soberana" y centrada en privacidad: está pensado para desplegarse localmente en entornos educativos donde los datos de menores no deben salir del centro. La licencia es una licencia comunitaria personalizada (EleMo Community License 1.0), no open source en sentido estricto, con uso gratuito para usuarios elegibles.

La información pública disponible sobre el modelo es limitada: el repositorio no registra descargas ni interacciones, no se publican parámetros totales, longitud de contexto ni resultados de benchmarks, y la model card se centra en el formato de prompt y las condiciones de licencia más que en las especificaciones técnicas del backbone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen 4 MoE, `qwen4_moe`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (16 bits) en MLX; GGUF Q8_0, Q6_K, Q4_K_M, Q3_K_M en repositorio separado |
| Idiomas soportados | alemán, inglés, francés, español |
| Licencia | EleMo Community License 1.0 (licencia personalizada, no open source) |
| Formato de pesos | safetensors MLX (22 shards, bfloat16); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

EleMo-V4 se construye sobre la arquitectura Qwen 4 MoE (`Qwen4-2026-12-08`), un transformer con mezcla de expertos según la etiqueta `moe` de la model card. El modelo emplea el tokenizador `qwen4` y requiere un runtime compatible con la arquitectura `qwen4_moe`. La model card indica que la base de entrenamiento para primera infancia es la misma que la de EleMo-V3, aunque no se especifica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del cambio de backbone.

El modelo incorpora un modo de razonamiento con etiquetas think que está desactivado por defecto (`effort == 'off'`). La distribución principal en este repositorio son los pesos MLX sin cuantizar en bfloat16, lo que sugiere un enfoque de despliegue local en Apple Silicon más que de servicio en GPU. El proyecto menciona el uso de Unsloth en las etiquetas, lo que apunta a un proceso de ajuste fino eficiente en memoria, aunque no se documenta el procedimiento exacto.

## Capacidades

- Generación de texto especializada en relatos pedagógicos ("learning stories") en formato de carta personal al niño, siguiendo el enfoque de Margaret Carr.
- Fidelidad a la observación: el prompt de sistema está diseñado para que el modelo no invente hechos, emociones ni intenciones no observadas.
- Reescritura y corrección ortográfica y gramatical de notas de observación sin alterar su significado.
- Preservación de citas literales del niño, incluso en otros idiomas, sin corregir su gramática infantil.
- Generación multilingüe en alemán, inglés, francés y español.
- Modo de razonamiento con etiquetas think, desactivado por defecto y activable mediante configuración.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Redacción de learning stories en guarderías y centros de educación infantil: el modelo transforma notas de observación estructuradas en un bloque `<beobachtungsdaten>` en una carta cálida de 3-4 párrafos dirigida al niño, respetando la fidelidad a lo observado.
- Documentación pedagógica diaria: los educadores pueden introducir observaciones breves y obtener un texto listo para el portfolio del niño, reduciendo el tiempo de redacción sin perder el tono personal.
- Corrección y pulido de notas: el modelo corrige errores evidentes de ortografía y gramática en las notas del personal sin cambiar su significado, útil en centros con plantillas heterogéneas.
- Despliegue local con privacidad de datos de menores: al ejecutarse en MLX sobre Apple Silicon, los datos de los niños permanecen en el dispositivo del centro, lo que encaja con requisitos de protección de datos en entornos educativos europeos.
- Formación de personal educativo: el modelo puede usarse como asistente de práctica en cursos de introducción gratuitos ofrecidos por el proyecto, generando ejemplos de relatos a partir de observaciones de muestra.
- Adaptación multilingüe en centros bilingües: un centro en España o Francia puede generar relatos en español o francés a partir de observaciones redactadas en alemán, manteniendo las citas del niño en su idioma original.
- Investigación sobre sesgos en documentación pedagógica: el modelo incorpora etiquetas de mitigación de sesgos y puede emplearse para estudiar cómo se formulan los juicios de desarrollo en los relatos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos principales en bfloat16 MLX (22 shards): requieren Apple Silicon con memoria unificada; el tamaño exacto no está disponible, pero al ser un modelo MoE de base Qwen 4 conviene planificar al menos 32-64 GB de memoria unificada para la versión de 16 bits.
- Versiones GGUF (Q8_0, Q6_K, Q4_K_M, Q3_K_M) disponibles en el repositorio hermano para ejecución con llama.cpp u Ollama en hardware más modesto.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte; el repositorio está orientado a MLX y GGUF, no a vLLM ni TGI.
- Despliegue recomendado: runtime MLX compatible con `qwen4_moe` y tokenizador `qwen4`; alternativamente llama.cpp/Ollama con los GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EleMo-V4 (MLX) | no disponible (MoE) | no disponible | EleMo Community License 1.0 | Hugging Face, MLX y GGUF |
| EleMo-V3 | no disponible | no disponible | EleMo Community License (versión previa) | Hugging Face |
| Qwen 4 MoE (base) | no disponible | no disponible | según licencia de Qwen | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia EleMo Community License 1.0 es una licencia personalizada, no open source; el uso comercial y la redistribución están restringidos a usuarios elegibles según los términos del archivo LICENSE.md.
- El modelo está especializado en un dominio muy concreto (relatos pedagógicos de primera infancia); su rendimiento fuera de ese ámbito no está documentado.
- Riesgo de alucinación mitigado por prompt de sistema, pero no eliminado: el modelo podría añadir detalles no observados si el prompt no se aplica correctamente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repositorio no registra descargas ni validación comunitaria; la madurez y robustez del modelo no están contrastadas.
- Requiere un runtime específico compatible con `qwen4_moe`; otros runtimes no están validados automáticamente según la model card.
- Los idiomas declarados son alemán, inglés, francés y español; no se especifica la calidad relativa entre ellos.
- No hay información sobre longitud de contexto efectiva, lo que limita la planificación de despliegues con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX
- GGUF: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF
- Licencia: LICENSE.md (en el repositorio)
- Hub de licencias: https://huggingface.co/spaces/Earlychildhoodeducation/License
- Proyecto EleMo: https://ki-insel.de/elemo/
- Curso de introducción gratuito: https://ki-insel.de/kurse/elemo-community/
- Academia KITA DIGITAL: https://ki-insel.de/ki-fortbildungen-kita/
- Guía de instalación: https://ki-insel.de/setup/
