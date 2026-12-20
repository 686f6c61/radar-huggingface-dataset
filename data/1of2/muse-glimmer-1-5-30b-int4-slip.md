# 1of2/Muse-Glimmer-1.5-30B-INT4-slip

## Resumen

Muse Glimmer 1.5 30B INT4 (Slipstream `.slip` v2) es un paquete de inferencia empaquetado por el usuario 1of2 a partir del checkpoint cuantizado en INT4 de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4`. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución en el formato propietario de Slipstream (`.slip` v2) optimizada para ejecutarse sobre Apple Silicon mediante Metal. El paquete incluye el modelo de lenguaje, el codificador de imágenes, el tokenizador, la plantilla de chat y un modelo asistente INT4 de Meta para decodificación especulativa DFlash2.

El modelo base es multimodal de tipo image-text-to-text, con 30B parámetros en el nombre comercial y cuantización INT4 fraccional repackada por el importador de Slipstream para sus kernels de Metal. El interés de esta publicación radica en que permite ejecutar un modelo de 30B con capacidades de visión en hardware Apple Silicon con un requisito recomendado de 32 GiB o más de memoria unificada, algo relevante para desarrolladores que trabajan en local sin GPUs dedicadas.

La relevancia es coyuntural: el repo tiene 0 descargas y 0 likes, se publicó el 20 de diciembre de 2026 y depende exclusivamente del runtime Slipstream, por lo que su utilidad está condicionada a disponer de una build de Slipstream compatible con esta familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete no detalla la arquitectura interna) |
| Parametros totales | 30B (según nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (cuantización fraccional de Meta, repackada para kernels Metal de Slipstream); tamaño en disco 16,43 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | `.slip` v2 (formato propietario de Slipstream); tamaño del repo 17,6 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE ni el mecanismo de atención. Lo que sí se detalla es la composición del paquete: incluye el modelo de lenguaje, un codificador de imágenes, el tokenizador, la plantilla de chat y un asistente INT4 de Meta para decodificación especulativa DFlash2, lo que confirma que el modelo base es multimodal con entrada de imagen y texto.

En cuanto al empaquetado, el importador de Slipstream repackea los pesos y escalas INT4 fraccionales de Meta para adaptarlos a sus kernels de Metal. Esta build emplea token splitting Inkling2 y el token de padding del modelo original. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO; todo ello corresponde al modelo base de Meta, cuya model card no se incluye en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Comprensión de imágenes mediante el codificador de imágenes incluido en el paquete.
- Conversación multi-turno mediante la plantilla de chat incluida.
- Decodificación especulativa DFlash2 gracias al modelo asistente INT4 empaquetado, orientada a reducir latencia de generación.
- Ejecución en Apple Silicon mediante Metal a través de Slipstream.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente visual local en macOS: el paquete permite consultar imágenes y documentos escaneados desde un Mac con 32 GiB o más de memoria unificada, sin GPU dedicada, usando el codificador de imágenes incluido y la plantilla de chat.
- Prototipado de aplicaciones image-text-to-text en Apple Silicon: desarrolladores que quieran validar flujos de pregunta-respuesta sobre imágenes antes de moverlos a infraestructura con GPU pueden usar este `.slip` como entorno de pruebas reproducible.
- Evaluación de cuantización INT4 en hardware de consumo: el paquete permite medir la degradación de calidad y la latencia de un modelo de 30B en INT4 frente al checkpoint original de Meta.
- Inferencia con baja latencia mediante decodificación especulativa: el asistente DFlash2 incluido está pensado para acelerar la generación en escenarios interactivos donde la latencia percibida importa.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con Slipstream, el modelo no requiere enviar datos a servicios externos, lo que encaja en flujos con datos sensibles.
- Benchmarking de runtimes Metal: investigadores interesados en comparar el rendimiento de kernels Metal de Slipstream frente a otras soluciones (llama.cpp, MLX) pueden usar este paquete como carga de trabajo de referencia de 30B multimodal.
- Integración en pipelines de análisis documental: extracción de información de capturas, formularios o PDF renderizados a imagen mediante el pipeline image-text-to-text, siempre que el contexto disponible sea suficiente (longitud no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM recomendada: 32 GiB o más de memoria unificada en Apple Silicon, según la tabla del autor.
- Tamaño en disco: 16,43 GiB para la cuantización INT4; el repositorio completo ocupa 17,6 GB.
- Memoria fija en GPU: 13,38 GiB según la tabla del autor; expertos enrutados en GPU: 0,00 GiB; PLE en streaming: 0,00 GiB; sidecars: ninguno.
- GPU recomendadas: Apple Silicon con Metal (el paquete está etiquetado como apple-silicon y metal). No se indican modelos concretos de chip (M1, M2, M3, M4) ni generaciones mínimas.
- Compatibilidad con GPU de consumo NVIDIA: no disponible; el formato `.slip` requiere Slipstream y está orientado a Metal.
- Opciones de despliegue: Slipstream (`slipstream pull` y `slipstream --model`), o descarga manual con la CLI de Hugging Face (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que la longitud de contexto y la concurrencia afectan al uso de memoria, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B INT4 (Slipstream `.slip`) | 30B (según nombre) | no disponible | `.slip` v2 (solo Slipstream) | Apache 2.0 + Usage Policy | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (checkpoint base de Meta) | 30B (según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (referenciado en la model card) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | no disponible (asistente de decodificación especulativa) | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría. La diferencia principal entre el paquete `.slip` y el checkpoint base es el formato y el runtime: el primero solo funciona con Slipstream en Apple Silicon, mientras que el segundo es el artefacto original de Meta.

## Limitaciones y advertencias

- Dependencia total de Slipstream: el archivo `.slip` no es un formato estándar y no puede cargarse con llama.cpp, vLLM, Ollama, TGI ni MLX. Sin una build de Slipstream compatible con esta familia de modelos, el paquete es inutilizable.
- Restricción de plataforma: orientado a Apple Silicon con Metal; no hay soporte declarado para NVIDIA, AMD ni CPU.
- Requisito de memoria elevado para hardware de consumo: 32 GiB de memoria unificada recomendados, lo que excluye la mayoría de configuraciones Mac base.
- Ausencia de datos técnicos críticos: no se declaran longitud de contexto, idiomas soportados, arquitectura interna ni número exacto de parámetros; esto dificulta evaluar su idoneidad para producción.
- Sin benchmarks: no hay evidencia publicada de calidad ni de la degradación introducida por la cuantización INT4 fraccional.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues que permitan valorar la fiabilidad del empaquetado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo multimodal de 30B cuantizado, debe asumirse el riesgo habitual de generación no fiel a la imagen.
- Licencia: Apache 2.0, pero el autor remite además a la Muse Glimmer Usage Policy, cuyos términos no se detallan en la información proporcionada y deben revisarse antes de uso comercial.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgos del modelo base ni del proceso de cuantización.

## Enlaces

- [Hugging Face: 1of2/Muse-Glimmer-1.5-30B-INT4-slip](https://huggingface.co/1of2/Muse-Glimmer-1.5-30B-INT4-slip)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-INT4 (revisión a40eef960bfb)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf)
- [Asistente: meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (revisión 1966a87abdb3)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant/tree/1966a87abdb368b106ae19d1382667ecf6d0b928)
- [Manifiesto del paquete](./manifest.json)
- [Licencia Apache 2.0](./LICENSE)
- [Muse Glimmer Usage Policy](./USAGE_POLICY.md)
