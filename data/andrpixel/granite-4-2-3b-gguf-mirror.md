# AndrPixel/granite-4.2-3b-GGUF-mirror

## Resumen

Este repositorio no es un modelo nuevo, sino un espejo no oficial (mirror) del archivo `granite-4.2-3b-Q4_K_M.gguf` publicado por IBM en `ibm-granite/granite-4.2-3b-GGUF`. El autor, AndrPixel, declara que se trata de una copia byte a byte de la revisión `c40945d71cd90f249a56985e8155551a9188dc30`, con SHA-256 `e0406663965846ae22a403456eb826ccce5f450840491f71952f18a7cb78e7d5`, sin modificaciones. Por tanto, el modelo subyacente es Granite 4.2 3B de IBM en cuantización Q4_K_M, con 3.659.737.600 parámetros totales.

Granite 4.2 3B es un modelo de lenguaje conversacional de la familia Granite de IBM, distribuido bajo licencia Apache 2.0. Esta ficha describe las características del modelo subyacente tal como se pueden inferir de los metadatos disponibles; el repositorio espejo no aporta información adicional sobre arquitectura, entrenamiento o evaluación.

La relevancia de este repositorio es limitada: sirve como copia de verificación para probar aplicaciones que consumen GGUF (según la model card, la app "Мой сервер с ИИ"), pero no debe considerarse una publicación oficial. Para uso en producción conviene referenciar siempre el repositorio original de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ibm-granite/granite-4.2-3b) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo original ofrece otras variantes, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) del modelo subyacente en la información proporcionada. El repositorio espejo únicamente replica un artefacto GGUF ya cuantizado, por lo que no incluye pesos originales en safetensors ni scripts de entrenamiento.

El único dato técnico verificable es el proceso de cuantización: el archivo corresponde a la variante Q4_K_M del modelo Granite 4.2 3B, un esquema de cuantización de 4 bits por peso con mezcla de escalas, habitual en llama.cpp para equilibrar tamaño y calidad. El repositorio ocupa 2,2 GB, coherente con un modelo de ~3,66 mil millones de parámetros cuantizado a 4 bits.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidades específicas de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 2,2 GB, puede cargarse con llama.cpp u Ollama en equipos con recursos moderados para tareas de chat.
- Pruebas de integración de aplicaciones cliente: el repositorio sirve para validar pipelines que descargan y ejecutan GGUF desde Hugging Face, tal como indica la model card.
- Verificación de integridad de artefactos: el SHA-256 publicado permite comprobar que la copia coincide con el original de IBM.
- Experimentación con cuantización de 4 bits: útil para medir la degradación de calidad frente al modelo en precisión completa en tareas concretas.
- Prototipado de asistentes conversacionales offline: con licencia Apache 2.0 y formato GGUF, se puede integrar en demos sin conexión.
- Docencia y formación: permite ilustrar el flujo de publicación y espejado de modelos en Hugging Face con trazabilidad de revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 2,5-3,5 GB para el archivo Q4_K_M, más overhead de contexto KV según longitud de secuencia (no disponible).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con 4-6 GB o más podría ejecutarlo.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4060, etc.), aunque no se confirma en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| granite-4.2-3b (este espejo) | 3.659.737.600 | no disponible | Apache 2.0 | GGUF Q4_K_M |
| ibm-granite/granite-4.2-3b-GGUF (original) | 3.659.737.600 | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable es con el repositorio original de IBM, del que este es copia idéntica. No se dispone de datos de rendimiento para comparar con otros modelos de tamaño similar.

## Limitaciones y advertencias

- No es una publicación oficial: el autor del modelo y titular de derechos es IBM; este repositorio solo replica un archivo.
- Riesgo de obsolescencia: si el repositorio original actualiza revisiones, este espejo puede quedar desfasado.
- Sin garantías de mantenimiento ni soporte por parte del autor del espejo.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas del modelo subyacente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el archivo `LICENSE` en la revisión original indicada.
- Para producción, se recomienda descargar desde `ibm-granite/granite-4.2-3b-GGUF` y verificar el SHA-256.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/granite-4.2-3b-GGUF-mirror
- Repositorio original: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Revisión referenciada: c40945d71cd90f249a56985e8155551a9188dc30
- SHA-256 del archivo: e0406663965846ae22a403456eb826ccce5f450840491f71952f18a7cb78e7d5
