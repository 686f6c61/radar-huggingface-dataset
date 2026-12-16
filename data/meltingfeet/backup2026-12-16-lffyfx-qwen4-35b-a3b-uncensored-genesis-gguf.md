# meltingfeet/Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF es una recuantización en formato GGUF de un modelo multimodal de tipo mezcla de expertos (MoE) de la familia Qwen4, publicada por el usuario meltingfeet el 16 de diciembre de 2026. Deriva del checkpoint HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, una variante "uncensored" y balanceada de un modelo Qwen4 de 35B de parámetros totales con aproximadamente 3B activos por token, según indica el propio nombre del repositorio.

El modelo resuelve tareas de generación de texto e imagen-a-texto (pipeline `image-text-to-text`) con capacidades multimodales y multilingües (inglés, chino y otros idiomas). Su relevancia radica en que ofrece una distribución GGUF lista para inferencia local con llama.cpp u Ollama, lo que facilita desplegar un MoE multimodal de 35B en hardware de consumo mediante cuantización, algo poco habitual en modelos de esta categoría.

El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos. Los metadatos del Hub indican 56.376.690.560 parámetros en pesos completos y un tamaño de repositorio de 61,4 GB, coherente con múltiples archivos GGUF de distintas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; el nombre del repo indica 35B) |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles, no detallados en la información disponible) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE multimodal de la familia Qwen4, con 35B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto y genera texto. Los tags incluyen `vision` y `multimodal`, confirmando soporte de visión.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El modelo base es HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, una variante "uncensored" que presumiblemente ha sido ajustada para reducir rechazos en contenido sensible; no se especifica la metodología de ese ajuste. El tag `unsloth` sugiere que el proceso de cuantización o ajuste pudo realizarse con herramientas de Unsloth, aunque no se detalla. Existe una referencia a un paper con identificador arXiv:2605.29843 en los tags, pero no se ha proporcionado su contenido.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, tags `vision` y `multimodal`).
- Razonamiento y generación de código: capacidades esperables en la familia Qwen4, aunque no confirmadas explícitamente en la información disponible.
- Soporte multilingüe: inglés, chino y otros idiomas (tag `multilingual`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue mediante APIs compatibles.
- Variante "uncensored": menor probabilidad de rechazo en consultas sensibles, según la denominación del modelo base.

## Casos de uso

- Asistente multimodal local: el modelo puede procesar capturas de pantalla, documentos escaneados o fotografías y responder preguntas sobre ellas en un entorno sin conexión, aprovechando el formato GGUF para ejecutarse con llama.cpp u Ollama.
- Atención al cliente con soporte de imágenes: un chatbot que recibe fotos de productos defectuosos o tickets y genera respuestas contextualizadas, con la ventaja de que el MoE de 3B activos mantiene latencia baja en hardware modesto.
- Análisis de documentos con OCR asistido: extracción de información de facturas, formularios o recibos en inglés y chino, combinando entrada de imagen con generación de texto estructurado.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo permite autocompletar y revisar código sin enviar datos a servicios externos.
- Prototipado de agentes conversacionales: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en frameworks de agentes para pruebas de concepto con razonamiento multi-paso.
- Investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos "uncensored" en tareas de red teaming o evaluación de sesgos, siempre dentro de los límites legales y éticos.
- Despliegue en edge o estaciones de trabajo sin GPU dedicada: las cuantizaciones GGUF de menor precisión permiten ejecutar el modelo en CPU con memoria RAM suficiente, aunque con mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del repo (61,4 GB para el conjunto de cuantizaciones) y en un modelo MoE de 35B totales, las cuantizaciones de 4 bits rondarían los 18-22 GB y las de 8 bits los 35-40 GB; estas cifras son estimaciones, no datos confirmados.
- GPU recomendadas: no disponible. Por tamaño, una RTX 4090 (24 GB) podría ejecutar cuantizaciones de 4 bits; modelos como A100 40/80 GB o H100 permitirían cuantizaciones mayores y mayor throughput.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones de 4 bits o inferiores en GPUs de 24 GB, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. vLLM y TGI no están confirmados para este repositorio GGUF concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored Genesis GGUF) | 35B totales / ~3B activos (nombre); 56,4B en metadatos | No disponible | Sí (visión) | Apache 2.0 | Gated en Hugging Face |
| Qwen2.5-VL-32B | 32B densos | 128K (según documentación pública de Qwen) | Sí | Apache 2.0 (variantes) | Público |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | No | Apache 2.0 | Público |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado para confrontarlo con alternativas. Frente a un denso de 32B, el MoE de ~3B activos ofrece menor coste por token, a cambio de mayor huella de memoria total. Frente a Mixtral 8x7B, añade capacidad multimodal y un ratio de activación más agresivo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una variante "uncensored", es esperable una menor alineación de seguridad, con mayor riesgo de generar contenido inapropiado o dañino.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en tareas de visión.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas confirmados son inglés y chino, con soporte multilingüe adicional no detallado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos del modelo base HauhauCS antes de uso comercial.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (16 de diciembre de 2026), lo que sugiere un artefacto reciente y sin validación comunitaria. La discrepancia entre el nombre (35B) y los metadatos (56,4B) debe verificarse antes de dimensionar hardware. No hay benchmarks publicados que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Paper referenciado en tags: https://arxiv.org/abs/2605.29843 (no verificado en la información disponible)
