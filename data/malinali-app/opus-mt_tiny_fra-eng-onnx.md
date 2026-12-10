# malinali-app/opus-mt_tiny_fra-eng-onnx

## Resumen

`opus-mt_tiny_fra-eng-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_fra-eng`, publicada por el usuario `malinali-app`. Se trata de un modelo Marian de traducción francés-inglés, optimizado para su ejecución en el runtime nativo de Malinali (`native/marian_onnx`). El repositorio ocupa 0,4 GB e incluye los grafos ONNX separados para encoder, decoder inicial y decoder con caché KV incremental, junto con los modelos SentencePiece para tokenización.

La relevancia de esta ficha es acotada: el modelo tiene un volumen de descargas muy bajo (10 descargas, 0 likes) y no se ha publicado información sobre benchmarks, datos de entrenamiento ni arquitectura detallada más allá de su naturaleza Marian. Su interés práctico radica en ser una opción ligera y de licencia permisiva (Apache 2.0) para traducción FR-EN en entornos con recursos limitados o con requisitos de despliegue ONNX.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los tipos de cuantización disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo Marian de traducción automática. La arquitectura Marian es un transformer encoder-decoder diseñado específicamente para traducción neuronal, originalmente desarrollado en el marco del proyecto OPUS de Helsinki-NLP. La exportación incluye tres grafos ONNX diferenciados: el encoder, el decoder para el primer paso de decodificación (que produce las salidas `present.*`) y el decoder con caché KV para los pasos posteriores (que consume `past_key_values.*`). Esta separación permite una decodificación incremental eficiente, reutilizando las claves y valores calculados en pasos anteriores.

La tokenización se realiza mediante SentencePiece, con modelos separados para el idioma fuente (`source.spm`) y el de destino (`target.spm`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El sufijo "tiny" en el nombre sugiere un tamaño reducido, pero no se especifican los parámetros exactos.

## Capacidades

- Traducción de texto de francés a inglés.
- Ejecución mediante runtime ONNX con decodificación incremental basada en caché KV.
- Tokenización SentencePiece para ambos idiomas.
- Compatible con el runtime nativo de Malinali (`native/marian_onnx`).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada exclusivamente al par francés-inglés.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales o guías escritas en francés al inglés dentro de un pipeline ONNX, aprovechando su licencia Apache 2.0 para uso comercial sin restricciones adicionales.
- Localización de contenido web: integrado en un servicio backend que consuma el runtime ONNX, permite traducir dinámicamente textos de interfaz o artículos del francés al inglés con una huella de memoria reducida (repo de 0,4 GB).
- Preprocesamiento en pipelines de NLP: traducción previa de corpus franceses al inglés antes de aplicar modelos de análisis de sentimiento, clasificación o extracción de información entrenados en inglés.
- Traducción en dispositivos con recursos limitados: al ser un modelo "tiny" exportado a ONNX, es adecuado para entornos edge o contenedores ligeros donde no se dispone de GPU dedicada.
- Prototipado rápido de sistemas de traducción: la disponibilidad de grafos ONNX separados para encoder y decoder facilita la integración con frameworks como ONNX Runtime sin necesidad de dependencias de PyTorch.
- Traducción de correspondencia y correos electrónicos: uso en herramientas internas de comunicación para empleados que reciben mensajes en francés y necesitan una versión en inglés.
- Evaluación comparativa de modelos Marian: sirve como referencia ligera para comparar calidad y latencia frente a modelos de traducción de mayor tamaño en el mismo par de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,4 GB) sugiere que el modelo puede ejecutarse en CPU con memoria RAM modesta, pero no se especifican los requisitos exactos.
- GPU recomendadas: no disponible. Dado el tamaño reducido del repositorio, es plausible que funcione en GPUs de consumo como GTX 1650 o superiores, pero no hay confirmación en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato ONNX y el tamaño del repo indican que debería caber en GPUs con 2-4 GB de VRAM, pero este dato no está verificado.
- Opciones de despliegue: ONNX Runtime, runtime nativo de Malinali (`native/marian_onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `malinali-app/opus-mt_tiny_fra-eng-onnx` | no disponible | no disponible | fr-en | Apache 2.0 | ONNX |
| `Helsinki-NLP/opus-mt-fr-en` | no disponible | no disponible | fr-en | Apache 2.0 | PyTorch/safetensors |
| `Helsinki-NLP/opus-mt-tiny_fra-eng` | no disponible | no disponible | fr-en | no disponible | PyTorch |

La comparativa se limita a los modelos de la familia OPUS-MT para el par francés-inglés. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada. La ventaja diferencial de la variante ONNX es su formato de despliegue y la inclusión del decoder con caché KV, mientras que las variantes PyTorch requieren el stack de transformers.

## Limitaciones y advertencias

- El modelo solo traduce de francés a inglés; no soporta otras direcciones ni otros pares de idiomas.
- No se dispone de información sobre sesgos conocidos, pero al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos presentes en los datos de origen.
- Riesgo de alucinación en traducción: como todo modelo neuronal, puede generar traducciones fluidas pero incorrectas en segmentos ambiguos o con terminología especializada.
- No hay datos publicados sobre la longitud máxima de contexto soportada, lo que limita la planificación de su uso en documentos largos.
- El volumen de descargas (10) y la ausencia de likes sugieren que el modelo no ha sido ampliamente validado por la comunidad; se recomienda evaluar su calidad antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el modelo subyacente `Helsinki-NLP/opus-mt-tiny_fra-eng` podría tener condiciones adicionales no reflejadas en la información disponible.
- El modelo está diseñado para el runtime nativo de Malinali; su uso fuera de ese ecosistema requiere verificar la compatibilidad de los grafos ONNX con otros runtimes.

## Enlaces

- [Hugging Face: malinali-app/opus-mt_tiny_fra-eng-onnx](https://huggingface.co/malinali-app/opus-mt_tiny_fra-eng-onnx)
- [Modelo base: Helsinki-NLP/opus-mt_tiny_fra-eng](https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
