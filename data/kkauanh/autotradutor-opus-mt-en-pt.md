# Kkauanh/autotradutor-opus-mt-en-pt

## Resumen

AutoTradutor opus-mt-en-pt es una conversión a formato ONNX (fp32) del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-pt, desarrollado originalmente por Jörg Tiedemann y el equipo OPUS-MT de la Universidad de Helsinki. El modelo realiza traducción directa de inglés a portugués (con orientación al portugués de Brasil) y ha sido empaquetado por el usuario Kkauanh para su uso offline dentro del mod de Minecraft AutoTradutor.

Se trata de un transformer encoder-decoder de arquitectura Marian, la familia de modelos de traducción neuronal de código abierto mantenida por Hugging Face y el proyecto OPUS. El repositorio no incluye pesos en formato PyTorch, sino dos grafos ONNX separados (encoder y decoder sin caché) más el tokenizer SentencePiece, lo que permite ejecución en entornos sin framework de deep learning completo, como aplicaciones de escritorio o mods de videojuegos.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora sobre el original, sino de una distribución de formato alternativo para un caso de uso muy específico. No hay datos publicados de benchmarks propios ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX); no se distribuyen otras precisiones |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es Helsinki-NLP/opus-mt-tc-big-en-pt, un transformer encoder-decoder de la familia Marian entrenado sobre corpus paralelos del proyecto OPUS. La variante "tc-big" corresponde a la gama de mayor tamaño dentro de los modelos OPUS-MT, aunque la información disponible no detalla el número exacto de parámetros ni el volumen de tokens de entrenamiento. No se documenta en esta ficha el uso de RLHF, DPO ni técnicas de alineación posteriores.

La conversión realizada por Kkauanh no modifica los pesos: según la model card, solo cambia el formato. El encoder recibe input_ids y attention_mask y produce estados ocultos; el decoder opera sin caché (recibe decoder_input_ids, encoder_hidden_states y encoder_attention_mask y devuelve log-probabilidades del siguiente token). La ausencia de caché KV implica que la decodificación autoregresiva recalcula el decoder completo en cada paso, lo que penaliza el throughput en secuencias largas.

## Capacidades

- Traducción de texto de inglés a portugués (orientada a portugués de Brasil).
- Ejecución offline sin dependencia de APIs externas ni de PyTorch en tiempo de inferencia.
- Integración en aplicaciones ligeras mediante runtime ONNX (onnxruntime).
- Procesamiento de texto plano por fragmentos; no se documenta soporte de lotes, tool calling ni function calling.
- No dispone de modo de razonamiento, visión, audio ni capacidades de agente.
- Multilingüismo limitado estrictamente al par en-pt.

## Casos de uso

- Traducción in-game en Minecraft: el mod AutoTradutor emplea los grafos ONNX para traducir chat y textos del juego de inglés a portugués de Brasil sin conexión a internet, aprovechando que el modelo es pequeño y no requiere GPU dedicada.
- Traducción de documentación técnica en-pt en herramientas de escritorio: al ejecutarse con onnxruntime, puede embeberse en aplicaciones Electron o nativas para traducir fragmentos de manuales sin enviar datos a servidores externos.
- Preprocesado de corpus: uso del modelo para generar traducciones automáticas de referencia en pipelines de datos en-pt antes de una revisión humana.
- Traducción de subtítulos o textos cortos en entornos con recursos limitados, dado que el formato ONNX fp32 permite despliegue en CPU.
- Prototipado de sistemas de traducción sin instalar el stack de Hugging Face Transformers, útil en entornos con restricciones de dependencias.
- Filtrado y normalización de texto multilingüe en-pt en tareas de minería de datos, donde se necesita una traducción rápida y aproximada más que una salida de calidad editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas BLEU, COMET ni comparaciones cuantitativas con el modelo original ni con alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,4 GB en fp32, por lo que la inferencia en CPU es viable y en GPU requiere del orden de 1-2 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en modelos como GTX 1050 Ti, RTX 3050 o superiores.
- Despliegue: onnxruntime (CPU o CUDA), sin soporte documentado para vLLM, TGI o llama.cpp (este último no aplica a Marian).
- Latencia y throughput: no disponibles; la decodificación sin caché KV incrementa el coste por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AutoTradutor opus-mt-en-pt (este) | no disponible | no disponible | en, pt | CC-BY-4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | en, pt | CC-BY-4.0 | safetensors/PyTorch |
| Helsinki-NLP/opus-mt-en-ROMANCE | no disponible | no disponible | en, varias lenguas romances | CC-BY-4.0 | safetensors/PyTorch |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors/PyTorch |

La diferencia principal frente al modelo original es el formato (ONNX frente a PyTorch) y la ausencia de caché KV. Frente a NLLB, este modelo cubre solo un par de idiomas pero con licencia permisiva para uso comercial (CC-BY-4.0 frente a CC-BY-NC-4.0).

## Limitaciones y advertencias

- Solo traduce inglés a portugués; no soporta el par inverso ni otros idiomas.
- El decoder sin caché KV degrada el rendimiento en secuencias largas.
- Riesgo de alucinación y de traducciones literales en terminología especializada, habitual en modelos Marian entrenados sobre corpus OPUS.
- Sesgos heredados del corpus de entrenamiento original; no se documenta ningún proceso de mitigación.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor original (Jörg Tiedemann / OPUS-MT) y al conversor.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria de la conversión.
- No se documenta la versión de opset ONNX ni la compatibilidad con versiones concretas de onnxruntime.
- El modelo está orientado al portugués de Brasil, no al portugués europeo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kkauanh/autotradutor-opus-mt-en-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Proyecto OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP
- Paper de Marian: https://arxiv.org/abs/1804.00344
