# alekringtonnn-ai/zubr-notes-0.5b

## Resumen

zubr-notes-0.5b es un modelo compacto de 494 millones de parámetros especializado en la conversión de dictados de voz y transcripciones en bruto en notas estructuradas y planes de acción. Lo desarrolla Zubr-AI y parte del modelo base Qwen2.5-0.5B-Instruct, sobre el que se ha aplicado un ajuste fino completo combinado con una técnica propia denominada Vocabulary-Constrained Token Generation (VCTG). Se distribuye exclusivamente en formato GGUF, con cuantizaciones desde Q4_0 hasta F16, y está pensado para ejecutarse en CPU, dispositivos móviles o equipos con menos de 1 GB de RAM.

Su relevancia radica en que aborda un problema muy concreto de los asistentes de voz: transformar texto desordenado, con autocorrecciones a mitad de frase, en una estructura determinista con tareas, presupuestos, plazos y responsables. Para ello combina la restricción del espacio de búsqueda durante la generación con una organización jerárquica del contexto en tres niveles (grupo general, subgrupos y minigrupos), lo que permite mantener coherencia en grabaciones largas. El modelo cubre ruso, bielorruso e inglés, con ventana de contexto de 4.096 tokens y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-0.5B-Instruct (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q4_0, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ruso (ru), bielorruso (be), ingles (en); la model card declara tambien es y fr en metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen2.5-0.5B-Instruct, con 494 millones de parámetros y una ventana de contexto de 4.096 tokens. Sobre esa base, Zubr-AI ha realizado un ajuste fino completo (full fine-tuning) orientado a una tarea muy específica: la generación de notas estructuradas a partir de dictados. La innovación principal es VCTG (Vocabulary-Constrained Token Generation), un mecanismo que restringe el espacio de búsqueda durante la decodificación para forzar formatos consistentes en encabezados, fechas y divisas (BYN, USD, EUR, RUB), bloquear caracteres CJK indeseados y evitar la mezcla de idiomas. Admite dos modos: filtrado estricto y sesgo suave sobre los logits mediante el parámetro `vctg_boost`.

Junto a VCTG, el modelo emplea Hierarchical Semantic Groups, una estructura de árbol semántico de tres niveles (grupo general, subgrupos y minigrupos) que organiza transcripciones largas, mantiene el contexto local, rastrea autocorrecciones del hablante y transfiere memoria acumulada entre fragmentos de audio extensos. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones o dictados de voz.
- Extracción de metadatos clave: tareas, plazos, presupuestos, responsables y preguntas abiertas.
- Detección y gestión de autocorrecciones a mitad de frase del hablante.
- Generación de planes de acción con estructura determinista.
- Soporte multilingüe en ruso, bielorruso e inglés, con bloqueo de deriva lingüística.
- Modo híbrido de generación: filtrado VCTG estricto o sesgo suave sobre logits.
- Organización jerárquica del contexto en árboles semánticos de tres niveles para grabaciones largas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Notas de reuniones a partir de grabaciones: el modelo recibe la transcripción y devuelve un documento con tareas, plazos y responsables, aprovechando la estructura jerárquica para mantener coherencia en reuniones de hasta 4.096 tokens.
- Asistentes de voz en dispositivos móviles: con cuantización Q4_0 (~350 MB) y menos de 1 GB de RAM, puede ejecutarse localmente en un teléfono para convertir dictados en listas de tareas sin depender de la nube.
- Gestión de presupuestos dictados: la restricción VCTG fuerza formatos consistentes de divisas (BYN, USD, EUR, RUB), lo que facilita la extracción posterior de importes en hojas de cálculo o sistemas de contabilidad.
- Actas para equipos multilingües en Europa del Este: cubre ruso, bielorruso e inglés sin mezcla de idiomas, adecuado para organizaciones que operan en esas tres lenguas.
- Procesamiento por lotes de transcripciones en CPU: al restringir el espacio de búsqueda, VCTG acelera la inferencia en hardware sin GPU, lo que permite procesar archivos de audio archivados en servidores modestos.
- Integración en pipelines de "segunda memoria" personal: el árbol semántico permite encadenar fragmentos de una grabación larga y mantener contexto acumulado entre ellos, útil para diarios de voz o registros de campo.
- Extracción de preguntas abiertas en entrevistas: el modelo separa las preguntas sin responder del resto del contenido, lo que sirve como entrada para sistemas de seguimiento de incidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 1 GB (~500-800 MB incluyendo ventana de contexto de 4K, según la model card).
- Tamaños por cuantización: Q4_0 ~350 MB, Q6_K ~415 MB (recomendada), Q8_0 ~531 MB, F16 ~988 MB.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU y hardware móvil, y no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, dado su tamaño inferior a 1 GB.
- Opciones de despliegue: llama-cpp-python con el motor de referencia `zubr_notes_vctg.py`, Ollama mediante el `Modelfile` incluido, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible; la model card afirma generación rápida en CPU gracias a VCTG, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zubr-notes-0.5b | 494M | 4.096 | ru, be, en | Apache-2.0 | GGUF |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF |

Frente a su modelo base, zubr-notes-0.5b reduce la ventana de contexto de 32.768 a 4.096 tokens, pero gana una especialización muy marcada en notas estructuradas y una técnica de decodificación restringida que el base no incorpora. Frente a Qwen2.5-1.5B-Instruct, ofrece menos capacidad general pero un tamaño tres veces menor y un formato de salida determinista. No se dispone de comparativas con otros modelos especializados en notas o resúmenes de voz.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (notas estructuradas); su rendimiento en generación abierta, código o matemáticas será inferior al de su base.
- Riesgo de alucinación en la extracción de metadatos (plazos, importes, responsables) cuando la transcripción es ambigua o ruidosa.
- Ventana de contexto limitada a 4.096 tokens; las grabaciones más largas dependen del mecanismo de árbol semántico, que no está cuantificado en benchmarks públicos.
- La model card declara ruso, bielorruso e inglés, pero los metadatos del Hub incluyen también español y francés; no hay evidencia publicada del rendimiento en esos dos idiomas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en flujos automatizados complejos.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base Qwen2.5-0.5B-Instruct.
- El autor del repositorio en Hugging Face (`alekringtonnn-ai`) no coincide con el nombre citado en la model card (`Zubr-AI`); conviene confirmar la procedencia antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alekringtonnn-ai/zubr-notes-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio citado en la model card: Zubr-AI/zubr-notes-0.5b (no se ha encontrado URL directa en la información proporcionada)
