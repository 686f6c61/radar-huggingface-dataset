# Doggy-dog/DoggyAI

## Resumen

DoggyAI es un modelo de lenguaje publicado en Hugging Face por el usuario Doggy-dog, distribuido bajo licencia MIT y con acceso restringido (gated). Se presenta como un fine-tune de la familia Qwen, tomando como base declarada `0xKitkat/Qwen3.8-27B-Uncensored-Aggressive`, y se comercializa bajo la etiqueta "almost 100% uncensored", lo que indica que su propósito principal es ofrecer generación de texto sin los filtros de rechazo habituales de los modelos alineados. El repositorio incluye además referencias a otros modelos base como GLM-4.7-Flash, GPT-oss-20b, Artemis-31B y Gemma-4-31B, lo que sugiere un ensamblaje o fusión de múltiples fuentes más que un entrenamiento desde cero.

La información pública disponible es extremadamente limitada: el modelo registra 0 descargas y 1 like en el momento de la consulta, no tiene pipeline declarado, no especifica idiomas soportados y no publica resultados de benchmarks ni detalles de entrenamiento. La model card se limita a etiquetas y metadatos, sin documentación técnica sustantiva.

Por tanto, esta ficha se construye a partir de los metadatos del repositorio y de las convenciones habituales de la familia Qwen en la que se basa, indicando explícitamente "no disponible" en todos aquellos parámetros que no pueden confirmarse. Se recomienda precaución antes de cualquier uso en producción dada la ausencia de documentación verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de la familia Qwen; sin confirmar en la model card) |
| Parametros totales | 27B (según el nombre del modelo base `Qwen3.8-27B-Uncensored-Aggressive`; no confirmado de forma independiente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no publica pesos GGUF propios; los modelos base referenciados incluyen variantes GGUF) |
| Idiomas soportados | no disponible (las etiquetas solo indican `en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería `transformers`; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens utilizados ni la composición del dataset. Las etiquetas del repositorio apuntan a una arquitectura transformer decoder-only heredada del modelo base Qwen, pero no hay confirmación oficial en la model card. El autor declara el uso de dos datasets: `UnfilteredAI/DAN` y `anthracite-org/kalo-opus-instruct-22k-no-refusal`, ambos orientados a la eliminación de comportamientos de rechazo (refusal) en las respuestas del modelo.

La presencia de múltiples modelos base en los metadatos (`Olafangensan/GLM-4.7-Flash-heretic-GGUF`, `mradermacher/Huihui-GLM-4.7-Flash-abliterated-GGUF`, `DavidAU/OpenAi-GPT-oss-20b-HERETIC-uncensored-NEO-Imatrix-gguf`, `TheDrummer/Artemis-31B-v1.2`, `coder3101/gemma-4-31B-it-heretic`) sugiere que DoggyAI podría ser el resultado de una fusión de modelos (model merging) o de un ensamblaje de pesos más que un fine-tune lineal sobre una única base. No se documenta si hubo RLHF, DPO u otras técnicas de alineación, ni se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés (único idioma etiquetado).
- Comportamiento "uncensored": el modelo está entrenado para no rechazar peticiones, incluidas aquellas que los modelos alineados rechazarían por defecto.
- Razonamiento y generación de código: presumiblemente heredados del modelo base Qwen, aunque no hay documentación que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse mediante Inference Endpoints de Hugging Face.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de fine-tunes "uncensored" para analizar cómo se degradan los mecanismos de rechazo y qué riesgos introduce su uso sin salvaguardas.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles y que los modelos alineados rechazarían, siempre que el usuario asuma la responsabilidad legal y ética del contenido.
- Experimentación con técnicas de merging: dado el ensamblaje de múltiples bases, puede utilizarse para estudiar el comportamiento de fusiones de modelos heterogéneos (Qwen, GLM, GPT-oss, Gemma).
- Pruebas de robustez y red-teaming: evaluación de la eficacia de filtros de contenido en pipelines de moderación, usando el modelo como generador adversario controlado.
- Despliegue local en entornos de investigación: con 27B parámetros y licencia MIT, puede ejecutarse en hardware con suficiente VRAM para experimentos internos sin dependencia de APIs externas.
- Fine-tuning posterior para dominios específicos: al ser un modelo abierto con licencia permisiva, puede servir de base para ajustes adicionales en tareas concretas, aunque la falta de documentación desaconseja usarlo como punto de partida en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B parámetros: ~54 GB en FP16, ~27 GB en cuantización de 8 bits y ~16-18 GB en cuantización de 4 bits (estimación basada en el tamaño, no en datos del repositorio).
- GPU recomendadas: A100 80GB o H100 para FP16; RTX 4090 (24 GB) solo en cuantización de 4 bits; RTX 3090/4090 en configuraciones de 4-8 bits.
- Cabe en consumer GPU: solo con cuantización agresiva (4 bits) y posiblemente con offloading parcial.
- Opciones de despliegue: `transformers`, Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), vLLM y TGI presumiblemente compatibles al ser un transformer estándar, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Documentacion |
|---|---|---|---|---|---|
| DoggyAI | 27B (no confirmado) | no disponible | MIT | Gated | Mínima (solo metadatos) |
| Qwen base (familia) | 27B (según nombre) | no disponible | Apache 2.0 (habitual en Qwen) | Abierto | Extensa |
| Artemis-31B-v1.2 | 31B | no disponible | no disponible | Abierto | Moderada |
| GPT-oss-20b | 20B | no disponible | no disponible | Abierto | Moderada |

No se dispone de datos de rendimiento comparativos verificables para DoggyAI, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card sustantiva, benchmarks, ni detalles de entrenamiento; imposible validar capacidades reales.
- Riesgo elevado de alucinación: sin evaluación publicada, no puede descartarse un comportamiento errático, especialmente tras el proceso de "uncensoring".
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni procesos de mitigación de sesgos.
- Comportamiento "uncensored": el modelo está diseñado explícitamente para no rechazar peticiones, lo que implica riesgos de generar contenido dañino, ilegal o éticamente problemático; no debe desplegarse en aplicaciones de cara al público sin moderación externa.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado y sobre posibles violaciones de las licencias de los modelos base (algunos de los cuales podrían tener términos más restrictivos).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso y distribución.
- Idiomas: solo se declara inglés; el rendimiento en castellano es desconocido.
- Contexto: no disponible; no puede planificarse su uso en tareas de contexto largo sin verificación empírica.
- Nulo respaldo de la comunidad: 0 descargas y 1 like en el momento de la consulta indican ausencia de validación por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Doggy-dog/DoggyAI
- Modelo base declarado: https://huggingface.co/0xKitkat/Qwen3.8-27B-Uncensored-Aggressive
- Dataset de entrenamiento (DAN): https://huggingface.co/datasets/UnfilteredAI/DAN
- Dataset de entrenamiento (kalo-opus-instruct-22k-no-refusal): https://huggingface.co/datasets/anthracite-org/kalo-opus-instruct-22k-no-refusal
- Modelo base referenciado (GLM-4.7-Flash-heretic): https://huggingface.co/Olafangensan/GLM-4.7-Flash-heretic-GGUF
- Modelo base referenciado (GLM-4.7-Flash-abliterated): https://huggingface.co/mradermacher/Huihui-GLM-4.7-Flash-abliterated-GGUF
- Modelo base referenciado (GPT-oss-20b-HERETIC): https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-HERETIC-uncensored-NEO-Imatrix-gguf
- Modelo base referenciado (Artemis-31B): https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Modelo base referenciado (Gemma-4-31B-it-heretic): https://huggingface.co/coder3101/gemma-4-31B-it-heretic
