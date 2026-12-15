# flintglass/PrismJSONSchema-4B-GGUF

## Resumen

PrismJSONSchema-4B-GGUF es la versión cuantizada en formato GGUF de PrismJSONSchema-4B, un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en generación de salidas estructuradas conformes a JSON Schema (Draft 2020-12). Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo está afinado específicamente para producir JSON válido y conforme a esquemas complejos, un problema habitual en pipelines de integración con APIs, agentes y sistemas de tool calling donde los modelos generalistas fallan al generar estructuras anidadas o restricciones de tipo. Según la model card, alcanza un 78,00 % de Pass@1 en el corpus Hard-Corpus (Draft-2020-12), lo que supone +54,60 puntos frente al modelo base, con un 95,80 % de esquemas válidos.

Esta versión GGUF está pensada para ejecución local con llama.cpp y Ollama, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0 que permiten desplegarlo en hardware de consumo. El modelo solo soporta inglés según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 4,2B parámetros; no se detalla en la información proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no especificado |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (tipo de transformer, atención, etc.) en la información proporcionada. Los metadatos indican un total de 4.205.751.296 parámetros y el pipeline de text-generation, pero no se especifica si emplea atención estándar, lineal o alguna variante híbrida.

El entrenamiento se realizó sobre el dataset flintglass/PrismJSONSchema-Hard-Corpus, orientado a generación de JSON conforme a JSON Schema Draft 2020-12. La model card reporta una mejora de +54,60 puntos de Pass@1 respecto al modelo base en la tarea All-12 Draft-2020-12, lo que indica un ajuste fino intensivo en el dominio de salidas estructuradas. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con salida estructurada conforme a JSON Schema (Draft 2020-12).
- Generación de JSON válido con restricciones de tipo, anidamiento y validación de esquema (95,80 % de esquemas válidos reportados).
- Soporte de salidas estructuradas para integración con APIs y pipelines que exigen contratos de datos estrictos.
- Compatible con llama.cpp y Ollama para inferencia local.
- Capacidad conversacional (etiqueta conversational en los metadatos).
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación de payloads JSON para APIs REST: el modelo produce objetos conformes a un esquema dado, reduciendo errores de validación en integraciones donde el cliente debe enviar estructuras anidadas con tipos estrictos.
- Rellenado de formularios estructurados a partir de texto libre: útil en pipelines de extracción de entidades donde la salida debe ajustarse a un JSON Schema predefinido antes de persistir en base de datos.
- Integración con agentes y function calling: al garantizar JSON válido, el modelo puede actuar como generador de argumentos para herramientas en flujos multi-paso donde un JSON malformado rompería la cadena.
- Validación y reparación de esquemas en CI/CD: puede generar fixtures de prueba conformes a esquemas Draft 2020-12 para tests automatizados de servicios que consumen JSON.
- Procesamiento de documentos con salida estructurada: extracción de campos de texto en inglés hacia un esquema fijo, con la ventaja de ejecutarse localmente en GGUF sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama en hardware local, permite generar JSON estructurado sin enviar datos a servicios en la nube.
- Prototipado rápido de contratos de datos: útil para generar ejemplos válidos de esquemas complejos durante el diseño de APIs antes de implementar validadores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-12 Draft-2020-12 Exec Pass@1 | 78,00 % | +54,60 pts vs base |
| Valid Schema | 95,80 % | — |

Los datos provienen de la model card del autor sobre el corpus flintglass/PrismJSONSchema-Hard-Corpus. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB con Q4_K_M, 2,88 GB con Q5_K_M y 4,17 GB con Q8_0 (tamaños de archivo; la VRAM real depende del contexto configurado y del backend).
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cabe en GPUs de consumo con 6-8 GB de VRAM o más.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM para Q4_K_M y Q5_K_M; Q8_0 requiere algo más de margen.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismJSONSchema-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría (especializados en JSON Schema o salidas estructuradas de ~4B) en la información proporcionada. No disponible.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no se garantiza calidad en otros idiomas.
- Especializado en JSON Schema Draft 2020-12; el rendimiento en otros dialectos o versiones de esquema no está documentado.
- Riesgo de alucinación en campos no cubiertos por el esquema o cuando la entrada es ambigua; el 95,80 % de esquemas válidos implica que aproximadamente un 4,2 % de salidas no cumplen el esquema.
- No se documentan sesgos conocidos ni evaluación de seguridad.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar el cumplimiento de avisos de atribución.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de casos con entradas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin validación comunitaria amplia.
- Los benchmarks reportados provienen del propio autor sobre su corpus; no hay evaluación independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismJSONSchema-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJSONSchema-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
