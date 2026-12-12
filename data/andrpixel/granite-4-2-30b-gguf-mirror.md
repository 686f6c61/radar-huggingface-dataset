# AndrPixel/granite-4.2-30b-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) del archivo cuantizado `granite-4.2-30b-Q4_K_M.gguf` del modelo IBM Granite 4.2 30B, publicado originalmente por IBM en `ibm-granite/granite-4.2-30b-GGUF`. El autor del espejo, AndrPixel, declara que la copia es byte a byte idéntica al original en la revisión `b9528693a048ec5dd5a93a5ffd08595e71aa66b7`, con SHA-256 coincidente. No se trata, por tanto, de un modelo nuevo ni de una modificación, sino de una réplica de un artefacto existente.

El modelo subyacente es Granite 4.2 30B, un modelo de lenguaje conversacional de IBM con aproximadamente 29 276 millones de parámetros totales (según los datos de safetensors del repositorio original) y licencia Apache 2.0. La información disponible en este repositorio no incluye detalles sobre arquitectura, contexto, datos de entrenamiento ni capacidades; todo ello debe consultarse en la publicación oficial de IBM.

La relevancia de este repositorio es limitada: sirve como punto de descarga alternativo para pruebas de infraestructura, con un tamaño de 17,7 GB correspondiente a la cuantización Q4_K_M en formato GGUF. No aporta mejoras técnicas ni información adicional sobre el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 29 276 770 304 (~29,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este repositorio; otras cuantizaciones en el repositorio original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo en la documentación de este repositorio. Se trata de un espejo del archivo cuantizado, no de una publicación técnica, por lo que no se detallan tipo de transformer, mecanismos de atención, composición del dataset ni fases de alineación (RLHF, DPO u otras).

El único dato técnico verificable es el proceso de cuantización: el archivo `granite-4.2-30b-Q4_K_M.gguf` aplica la cuantización Q4_K_M del estándar GGUF, que combina bloques de 4 bits con escalas de mayor precisión en determinadas capas. El autor indica que la copia es idéntica byte a byte al original, con SHA-256 `f299dace85d77ee0e24ca0b6720bd211b1f4cd1f65b9c0a2111e79692e29c9be`.

## Capacidades

- No se documentan capacidades específicas en este repositorio; deben consultarse en la model card oficial de `ibm-granite/granite-4.2-30b`.
- El tag `conversational` sugiere uso orientado a diálogo, pero no se detalla el alcance.
- No hay información sobre tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento en la documentación disponible.
- No se especifican capacidades multilingües.

## Casos de uso

- Descarga alternativa para pruebas de infraestructura: el repositorio permite validar pipelines de despliegue con llama.cpp u Ollama usando un archivo GGUF idéntico al oficial, útil si el repositorio de IBM no está accesible desde una red concreta.
- Verificación de integridad de artefactos: el SHA-256 publicado permite comprobar que una descarga coincide con el original antes de desplegarla en producción.
- Réplica de entornos de evaluación: equipos que necesiten reproducir un benchmark concreto pueden apuntar a este espejo sin depender de la disponibilidad del repositorio principal.
- Pruebas de aplicaciones cliente de servidores de IA: el autor menciona que el espejo sirve para testear la aplicación «Мой сервер с ИИ», un caso de uso de integración con backends locales.
- Distribución en entornos con espejos internos: organizaciones que replican artefactos en registros privados pueden usar este repositorio como fuente intermedia documentada.
- Formación y demostraciones: para talleres o demos donde se necesita un GGUF de ~17,7 GB con licencia Apache 2.0, este espejo evita depender de la disponibilidad del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 17,7 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM unificada) más overhead de contexto y caché KV.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría esperar GPUs con 24 GB o más (RTX 3090, RTX 4090, A10G, L40S, A100 40/80 GB, H100), aunque no se confirma.
- GPU de consumo: una RTX 4090 (24 GB) o RTX 3090 (24 GB) podría alojar el archivo Q4_K_M, pero no hay confirmación oficial ni datos de latencia.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con GGUF; vLLM y TGI requieren formatos alternativos (safetensors) y no se confirman para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no es una publicación oficial de IBM; el autor del modelo y titular de derechos es IBM, según se indica en la propia model card.
- Solo contiene una cuantización (Q4_K_M); no hay otras variantes en este espejo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma en este repositorio; deben consultarse en la model card oficial.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la documentación del modelo original para condiciones adicionales de uso responsable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.
- La fecha de creación indicada (2026-12-12) es futura respecto a la redacción habitual de fichas; conviene verificar la integridad del SHA-256 antes de cualquier uso en producción.
- Al ser una copia byte a byte, cualquier limitación del modelo original aplica igualmente aquí.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/granite-4.2-30b-GGUF-mirror
- Repositorio original del modelo cuantizado: https://huggingface.co/ibm-granite/granite-4.2-30b-GGUF
- Repositorio del modelo base (referencia): https://huggingface.co/ibm-granite/granite-4.2-30b
- Revisión citada del original: `b9528693a048ec5dd5a93a5ffd08595e71aa66b7`
