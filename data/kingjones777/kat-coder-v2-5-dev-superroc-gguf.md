# kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF

## Resumen

KAT-Coder-V2.5-Dev-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Kwaipilot/KAT-Coder-V2.5-Dev, publicada por el usuario kingjones777. Se trata de una build específica con cuantización ROCm-FP4 (etiqueta Q4_0_ROCMFP4) orientada a hardware AMD Strix Halo, en concreto el chip Ryzen AI Max+ 395 (gfx1151), y pensada para ejecutarse con el motor de inferencia Super Roc, un fork de llama.cpp especializado en esa plataforma.

El archivo principal ocupa 19,56 GB e incluye el bloque MTP (multi-token prediction) del modelo original para habilitar decodificación especulativa. El modelo base es un modelo de código de la familia KAT-Coder de Kwaipilot, con licencia Apache 2.0. La relevancia de esta publicación radica en que ofrece una vía práctica para ejecutar un modelo de codificación de gran tamaño en local sobre hardware AMD con memoria unificada, con velocidades medidas de hasta 1819 tok/s en procesamiento de prompt y 109,95 tok/s en generación en configuración de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KAT-Coder-V2.5-Dev; incluye bloque MTP para decodificación especulativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (según comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4 (archivo único: KAT-Coder-V2.5-Dev-Q4_0_ROCMFP4_STRIX-MTP.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento propio. El modelo base es Kwaipilot/KAT-Coder-V2.5-Dev, un modelo de la familia KAT-Coder orientado a generación de código. La cuantización emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX, aplicado sobre llama.cpp/ggml, y conserva el bloque MTP del modelo original, que Super Roc utiliza como drafter para decodificación especulativa con profundidad 2 y mínimo de tokens de draft 1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y la presencia del bloque MTP. La innovación técnica destacable de esta publicación es la integración de cuantización ROCm-FP4 con decodificación especulativa MTP en un motor de inferencia optimizado para Strix Halo, además de soporte de prompt lookup y prompt caching (6961 de 6986 tokens cacheados en el segundo turno según las mediciones del autor).

## Capacidades

- Generación de código: el modelo base está orientado a tareas de programación y el autor reporta 127,0 tok/s en generación de código.
- Razonamiento con modo thinking: el comando de ejemplo desactiva thinking por defecto y permite activarlo por petición mediante chat_template_kwargs.enable_thinking. La model card menciona etiquetas think.
- Tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Conversaciones multi-turno con contexto largo: el comando de ejemplo carga 131072 tokens de contexto y el prompt caching funciona entre turnos.
- Decodificación especulativa mediante el bloque MTP incluido en el archivo.
- Capacidades multilingües: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de programación en local sobre Strix Halo: el modelo puede ejecutarse en un Ryzen AI Max+ 395 con 128 GB mediante Super Roc, con 109,95 tok/s de generación a 1k de prompt y 198,26 tok/s a 8k, lo que permite uso interactivo de autocompletado y chat de código sin depender de la nube.
- Generación de código en pipelines de desarrollo: con tool calling funcional (7/8 en las pruebas del autor) y 131072 tokens de contexto, puede integrarse en flujos que requieran leer varios archivos del repositorio y emitir parches o llamadas a herramientas.
- Revisión y refactorización de código en repositorios grandes: la ventana de 131072 tokens y el prompt caching (6961/6986 tokens reutilizados en el segundo turno) permiten mantener contexto de un repositorio entre consultas sucesivas.
- Agentes de múltiples pasos: el soporte de tool calling y el modo thinking activable por petición permiten construir agentes que razonan antes de invocar herramientas.
- Despliegue en entornos con GPU AMD RDNA 3, RDNA 3.5 o RDNA 4: el autor publica una build de vista previa (AMD Preview 1) para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, aunque sin velocidades publicadas.
- Integración con Lemonade: la model card documenta el uso mediante Lemonade (lemonade pull y lemonade chat) configurando el binario ROCm de Super Roc, lo que facilita su uso en flujos de escritorio.
- Evaluación de cuantizaciones ROCm-FP4: el archivo sirve como referencia para comparar el rendimiento de ROCm-FP4 frente a otras cuantizaciones en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 21 |
| Prompt tok/s (p1k) | 1736,2 |
| Prompt tok/s (p8k) | 1819,0 |
| Generacion tok/s (p1k) | 109,95 |
| Generacion tok/s (p8k) | 198,26 |
| Generacion de codigo tok/s | 127,0 (media de 2 prompts de codigo) |
| Tool calls (requeridos / automaticos) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheados / tokens de prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 19,56 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargarlo completo. En Strix Halo se usa memoria unificada (128 GB en la configuración medida).
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es la plataforma objetivo y la única con velocidades publicadas. Build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer: no se dispone de datos para GPUs NVIDIA consumer. En GPUs AMD con menos memoria que el modelo, el autor indica que se pueden mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor principal, con comando de ejemplo documentado), Lemonade (integrado mediante configuración de llamacpp.rocm_bin), y por herencia llama.cpp/ggml al ser formato GGUF, aunque la cuantización ROCm-FP4 requiere soporte específico.
- Latencia y throughput: prompt processing de 1736,2 tok/s (p1k) y 1819,0 tok/s (p8k); generación de 109,95 tok/s (p1k) y 198,26 tok/s (p8k); carga en 21 s; decodificación especulativa MTP activada con profundidad 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-SuperRoc-GGUF | no disponible | 131072 tokens | 109,95 tok/s gen (p1k), 198,26 tok/s (p8k) en Strix Halo | Apache 2.0 | GGUF, 19,56 GB, 574 descargas |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | no disponible | no disponible | no disponible | Apache 2.0 (según modelo derivado) | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización Q4_0 con ROCm-FP4: la pérdida de precisión frente al modelo base no está cuantificada en la información disponible.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 (gfx1151); no hay datos para otras GPUs AMD ni para NVIDIA.
- El soporte en RDNA 3, RDNA 3.5 y RDNA 4 es una build de vista previa sin velocidades publicadas y sin garantía de funcionamiento; el autor pide reportar resultados en el issue #4 del repositorio.
- En GPUs con menos memoria que el modelo, el offload de capas a memoria del sistema reduce la velocidad.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Kwaipilot/KAT-Coder-V2.5-Dev.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- El modo thinking está desactivado en el comando de ejemplo y debe activarse por petición; el comportamiento por defecto puede afectar a tareas de razonamiento.
- La cuantización ROCm-FP4 requiere motores con soporte específico (Super Roc o builds de ROCmFPX); no funciona en llama.cpp estándar sin ese soporte.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
