# ahmchaws/norwegian-decisions-12b

## Resumen

Norwegian Decisions 12B es un modelo especializado en clasificación y toma de decisiones sobre texto e imágenes en noruego (bokmål y nynorsk) e inglés, desarrollado por el usuario ahmchaws sobre el modelo base NbAiLab/borealis-open-12b (familia Gemma 3). No es un modelo conversacional al uso: recibe una pregunta con opciones definidas por el usuario (entre 2 y 26 opciones, sí/no o una escala de puntuación) y devuelve la respuesta junto con un nivel de confianza calibrado (0 a 1), un conjunto de predicción y una ruta de decisión (`auto` o `review`) que indica si un humano debería revisar el caso.

El modelo resuelve un problema concreto de producción: enrutamiento y clasificación con abstención controlada. En lugar de generar texto libre, produce decisiones estructuradas con umbral de confianza configurable (por defecto 0,91) y detección de truncamiento cuando el texto supera los 20.000 caracteres (unas 3.000 palabras). Con 11.766.034.176 parámetros y un repositorio de 8,2 GB en formato GGUF, está pensado para ejecutarse localmente con llama.cpp, sin enviar datos a ningún servidor.

Su relevancia actual radica en que cubre un nicho poco servido: modelos de decisión ligeros, multilingües en noruego, con capacidades multimodales (texto e imagen) y mecanismos explícitos de calibración y abstención, orientados a flujos donde la fiabilidad y la trazabilidad importan más que la generación creativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de NbAiLab/borealis-open-12b, familia Gemma 3) |
| Parámetros totales | 11.766.034.176 (aproximadamente 12B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 20.000 caracteres por texto (aproximadamente 3.000 palabras); los textos más largos se truncan y se envían a revisión humana |
| Tipos de cuantización | GGUF (cuantización de llama.cpp; no se detallan los niveles concretos) |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), Noruego (no), Inglés (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye como una cuantización especializada del modelo base NbAiLab/borealis-open-12b, perteneciente a la familia Gemma 3. La información disponible no detalla la arquitectura interna (transformer denso, atención, etc.) ni el proceso de entrenamiento específico para la tarea de decisión: no se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF, DPO o supervisión específica para calibración.

La innovación técnica destacable no está en la arquitectura del modelo base, sino en la capa de inferencia y decisión que lo envuelve: el paquete `norwegian_decisions` (versión 2.3.0) gestiona la formulación de preguntas con opciones, el cálculo de probabilidades por opción, la confianza calibrada, el conjunto de predicción, la ruta `auto`/`review` con umbral configurable y la integración con llama.cpp o vLLM. Se ejecuta con llama.cpp por defecto (descargándolo automáticamente en la primera ejecución) y puede conectarse a un servidor propio compatible con OpenAI mediante el parámetro `server`.

## Capacidades

- Clasificación con opciones múltiples: entre 2 y 26 opciones por pregunta, con probabilidades por opción y conjunto de predicción.
- Preguntas de sí/no (`type: bool`) y de puntuación (`type: score`) con puntuación esperada ponderada.
- Procesamiento de texto e imagen: lectura de imágenes (rutas, bytes o lotes) con contexto textual opcional; la modalidad de imagen se puede desactivar con `images=False`.
- Calibración y abstención: confianza de 0 a 1, ruta `auto` o `review`, motivo de revisión (`low_confidence`, `truncated`) y umbral configurable (`model.threshold`, por defecto 0,91).
- Multilingüismo en bokmål, nynorsk, noruego e inglés.
- Ejecución local con llama.cpp o servidor propio (llama.cpp o vLLM).
- Endpoint compatible con OpenAI (`norwegian-decisions serve`, puerto 8090) para integrarse en aplicaciones como Open WebUI, Jan, AnythingLLM o el cliente de LM Studio.
- Procesamiento por lotes (`decide_batch`) con una imagen por texto.
- Nota: es un modelo de decisión, no un modelo de chat; cada mensaje devuelve una decisión estructurada, nunca texto conversacional.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada mensaje entrante en equipos (por ejemplo, Svindel, Kort, Lån) con confianza calibrada; los casos con confianza inferior al umbral se derivan a revisión humana, lo que permite automatizar el triaje sin perder control sobre los casos dudosos.
- Clasificación de documentos con abstención: en flujos de back office (correos, formularios, reclamaciones), el modelo asigna categorías entre 2 y 26 opciones y marca `review` cuando la confianza es baja o el texto supera los 20.000 caracteres, integrándose en pipelines donde un humano valida solo los casos inciertos.
- Análisis de capturas de pantalla y recibos: con la modalidad de imagen, puede responder preguntas como si una captura muestra un mensaje de error o extraer decisiones sobre recibos y facturas, combinando texto e imagen en la misma consulta.
- Evaluación de gravedad o prioridad: las preguntas de tipo `score` permiten asignar niveles (por ejemplo, "lite", "noe", "svært") y obtener una puntuación esperada ponderada, útil para priorización de incidencias o triaje de soporte.
- Filtrado y moderación en noruego: clasificación binaria (sí/no) de contenido en bokmål y nynorsk, con ruta de revisión para los casos límite, adecuada para entornos donde se requiere trazabilidad de la decisión.
- Despliegue en entorno local con requisitos de privacidad: al ejecutarse íntegramente en el equipo del usuario (GPU de 12 GB o más, o CPU de 8 núcleos con 16 GB de RAM), es apto para datos sensibles que no pueden salir de la organización.
- Integración en aplicaciones LLM locales: mediante el endpoint compatible con OpenAI, puede añadirse como "modelo" en Open WebUI, Jan o AnythingLLM para obtener decisiones estructuradas en lugar de respuestas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de latencia: aproximadamente 0,14 segundos por pregunta en una RTX 5070 Ti, y entre 3 y 6 segundos por pregunta en una CPU de 8 núcleos sin GPU.

## Requisitos de hardware

- VRAM estimada: no se detalla por cuantización; el modelo completo ocupa 8,2 GB en el repositorio (GGUF), por lo que se recomienda una GPU de 12 GB o más para el mejor rendimiento.
- GPU recomendadas: RTX 5070 Ti (0,14 s por pregunta según el autor); en general, cualquier GPU con 12 GB o más de VRAM.
- Ejecución en CPU: funciona en un equipo con 16 GB de RAM; 3 a 6 segundos por pregunta en una CPU de 8 núcleos.
- Cabe en GPU de consumo: sí, en GPU de 12 GB o más; también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (descargado automáticamente en la primera ejecución), servidor propio llama.cpp o vLLM mediante `from_pretrained(..., server="http://...")`, y endpoint compatible con OpenAI con `norwegian-decisions serve` (puerto 8090).
- Alternativa más ligera: norwegian-decisions-4b, del mismo autor, para entornos con menos recursos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Norwegian Decisions 12B | 11,77B | 20.000 caracteres (aprox. 3.000 palabras) | Clasificación/decisión con abstención, texto e imagen | Gemma | Hugging Face (ahmchaws/norwegian-decisions-12b) |
| Norwegian Decisions 4B | No disponible | No disponible | Clasificación/decisión (versión ligera) | No disponible | Hugging Face (ahmchaws/norwegian-decisions-4b) |
| NbAiLab/borealis-open-12b | 12B (modelo base) | No disponible | Modelo base generativo | No disponible | Hugging Face (NbAiLab/borealis-open-12b) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo de decisión, no de chat: no genera respuestas conversacionales; cada consulta devuelve una decisión estructurada.
- Límite de texto: los textos de más de 20.000 caracteres se truncan y se enrutan a revisión (`route_reason: truncated`), por lo que no se procesan íntegramente.
- Cobertura lingüística restringida a bokmål, nynorsk, noruego e inglés; no se garantiza el comportamiento en otros idiomas.
- Riesgo de alucinación y errores de calibración: aunque el modelo devuelve confianza y abstención, no se han publicado evaluaciones independientes de calibración ni benchmarks; el umbral por defecto (0,91) debería validarse en el dominio concreto de uso.
- Restricciones de licencia: licencia Gemma (Gemma Terms of Use); el autor indica que es gratuita para uso privado y empresarial, pero conviene revisar los términos completos de Gemma para uso comercial y redistribución.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al derivar de un modelo base entrenado con datos generales, pueden heredarse sesgos de dicho corpus.
- Dependencia de llama.cpp: la primera ejecución descarga el modelo (unos 8 GB) y llama.cpp, lo que requiere conectividad inicial.
- No se detallan los niveles de cuantización GGUF disponibles ni el impacto de cada uno en precisión y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-12b
- Versión ligera: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Gemma: https://ai.google.dev/gemma/terms
