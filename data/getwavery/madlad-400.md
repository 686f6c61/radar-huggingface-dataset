# getwavery/madlad-400

## Resumen

`getwavery/madlad-400` es un repositorio de espejo que redistribuye una conversión GGUF cuantizada a 4 bits (Q4_K_M) del modelo de traducción automática `google/madlad400-3b-mt` de Google. No es un modelo nuevo ni un ajuste fino: el archivo publicado es una copia byte a byte de la conversión realizada por MisterAI, alojada en un repositorio controlado por Wavery Studio para garantizar la disponibilidad de la descarga.

El modelo subyacente, MADLAD-400-3B-MT, es un transformer de traducción multitarea de aproximadamente 2.940 millones de parámetros, entrenado para traducir entre un conjunto muy amplio de idiomas (la familia MADLAD-400 cubre más de 400 idiomas). La versión GGUF Q4_K_M reduce el peso del modelo a unos 1,86 GB, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y runtimes compatibles.

Su relevancia práctica radica en que ofrece traducción multilingüe de alta cobertura idiomática en un único archivo portable de menos de 2 GB, sin necesidad de GPU de datacenter ni de infraestructura de inferencia compleja. La licencia Apache-2.0 del modelo original facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia T5/MADLAD-400) |
| Parametros totales | 2.940.374.016 (~2,94 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (incluida en el repo); otras cuantizaciones GGUF no disponibles en este repositorio |
| Idiomas soportados | No disponible en la ficha del repo; el modelo base MADLAD-400-3B-MT está orientado a traducción multilingüe de amplia cobertura |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `madlad400-3b-mt-q4_k_m.gguf`, 1.858.130.016 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/madlad400-3b-mt`, un modelo de traducción de la familia MADLAD-400 de Google, con arquitectura transformer encoder-decoder de aproximadamente 2.940 millones de parámetros. Está diseñado específicamente para traducción automática multitarea y multilingüe, con una cobertura declarada de más de 400 idiomas en la familia MADLAD-400.

La conversión a GGUF y la cuantización Q4_K_M fueron realizadas por MisterAI (repositorio `MisterAI/madlad400-3b-mt-Q4_K_M-GGUF`, commit `9526a1349b77`). El repositorio de Wavery Studio no modifica esos pesos: publica un espejo byte a byte con SHA-256 `f3680b035fe1ee1d5c990ba953d68d8fb815075ca2d3c670ea6b4c0012d252c2`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Traducción automática multilingüe entre un conjunto amplio de idiomas (cobertura de la familia MADLAD-400: más de 400 idiomas).
- Traducción de texto plano en modo encoder-decoder, adecuada para pipelines de traducción por lotes.
- Ejecución local en CPU o GPU mediante runtimes GGUF (llama.cpp y compatibles).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- No se documenta generación de código ni capacidades matemáticas específicas.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el archivo GGUF de 1,86 GB puede integrarse en un paso de build que traduzca páginas de documentación a varios idiomas antes de publicar el sitio, con coste de infraestructura mínimo.
- Traducción local de contenido en aplicaciones de escritorio: al caber en un archivo de menos de 2 GB, se puede distribuir junto a una aplicación de escritorio y traducir textos sin enviar datos a servicios externos.
- Procesamiento de corpus multilingües en investigación: útil para normalizar o traducir datasets de cientos de idiomas antes de análisis comparativos, ejecutando la inferencia en una estación de trabajo con GPU de consumo.
- Atención al cliente multilingüe en entornos con requisitos de privacidad: el modelo puede traducir mensajes entrantes y salientes en local, evitando exponer conversaciones a APIs de terceros.
- Traducción de subtítulos y transcripciones: el modelo puede traducir segmentos de texto de transcripciones por lotes, con la ventaja de que el formato GGUF permite usar llama.cpp en servidores sin GPU dedicada.
- Traducción de correos y comunicaciones internas en organizaciones con plantilla internacional: despliegue en un servicio interno con llama.cpp o un wrapper HTTP, con coste de licencia nulo gracias a Apache-2.0.
- Prototipado rápido de sistemas de traducción: al ser un único archivo Q4_K_M con checksum verificable, es adecuado para pruebas de concepto y comparativas de calidad frente a otros modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 2,5 GB con la cuantización Q4_K_M (archivo de 1,86 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU de consumo: sí, en modelos con 3 GB o más de VRAM; en CPU funciona con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación del GGUF), servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `getwavery/madlad-400` (Q4_K_M de MADLAD-400-3B-MT) | ~2,94 B | No disponible | Apache-2.0 | GGUF | Hugging Face |
| `google/madlad400-3b-mt` (original) | ~2,94 B | No disponible | Apache-2.0 | Pesos originales (safetensors/checkpoint) | Hugging Face |
| `MisterAI/madlad400-3b-mt-Q4_K_M-GGUF` | ~2,94 B | No disponible | Apache-2.0 | GGUF | Hugging Face |
| NLLB-200 (Meta) | 600 M / 1,3 B / 3,3 B / 54 B | No disponible | CC-BY-NC (variantes) | Pesos originales | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a la familia NLLB como alternativa de traducción multilingüe; no se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar la calidad de traducción respecto a los pesos originales en fp32/bf16; el propio autor advierte de que los pesos cuantizados pueden traducir de forma distinta a los originales.
- El repositorio es un espejo de terceros (Wavery Studio) y no está respaldado por Google; Google no avala a Wavery Studio.
- No se documenta la longitud de contexto del modelo en esta ficha, por lo que no se puede garantizar el manejo de documentos largos.
- No se documenta la lista exacta de idiomas soportados en este repositorio; la cobertura debe verificarse en la página del modelo base.
- Riesgo de alucinación en traducciones de idiomas de bajos recursos o textos muy especializados; no se han publicado evaluaciones de calidad en esta información.
- No se documenta soporte de tool calling ni de modo de razonamiento, por lo que no es adecuado para tareas de agente.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Google y a los autores de la conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/madlad-400
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Repositorio de la conversión GGUF original: https://huggingface.co/MisterAI/madlad400-3b-mt-Q4_K_M-GGUF/tree/9526a1349b777d9b817a1427a3ac15f9cf83f0a9
