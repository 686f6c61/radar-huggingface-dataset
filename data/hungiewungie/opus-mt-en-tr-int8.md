# hungiewungie/opus-mt-en-tr-int8

## Resumen

opus-mt-en-tr-int8 es una conversión al formato ONNX con cuantización dinámica int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-tr, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo realiza traducción unidireccional de inglés a turco y está pensado para despliegues ligeros en entornos de inferencia con ONNX Runtime, donde el tamaño reducido y la ausencia de dependencias de PyTorch facilitan su integración en servicios de producción.

La arquitectura subyacente es Marian NMT, un transformer encoder-decoder específicamente diseñado para traducción automática neuronal, con vocabularios SentencePiece y atención estándar. La versión original "tc-big" corresponde a la variante de mayor tamaño de la familia OPUS-MT para el par inglés-turco, entrenada sobre corpus paralelos multilingües del ecosistema OPUS. Esta conversión concreta, publicada por el usuario hungiewungie, mantiene la licencia CC-BY 4.0 del modelo original.

El interés de esta ficha radica en que ejemplifica el patrón habitual de reutilización de modelos OPUS-MT en pipelines de traducción de bajo coste: cuantización int8 sobre ONNX para reducir el peso del repositorio a unos 0,4 GB y permitir inferencia en CPU sin GPU dedicada. No obstante, se trata de una conversión de terceros sin métricas publicadas ni validación documentada más allá de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (dynamic quantization) sobre ONNX |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo base Helsinki-NLP/opus-mt-tc-big-en-tr emplea la arquitectura Marian NMT, un transformer encoder-decoder con atención multi-cabeza estándar, normalización por capas y embeddings posicionales sinusoidales, implementado originalmente en el framework Marian de Microsoft Research. La variante "tc-big" forma parte de la colección de modelos OPUS-MT de mayor capacidad, entrenada sobre corpus paralelos agregados del ecosistema OPUS (incluyendo entre otros OpenSubtitles, TED, EUbookshop y JW300) con tokenización SentencePiece. Los detalles exactos sobre número de tokens de entrenamiento, composición del dataset y uso de técnicas de ajuste fino no están documentados en la información disponible.

Esta conversión concreta aplica cuantización dinámica int8 a los pesos del modelo mediante herramientas de ONNX, un proceso que reduce el tamaño del repositorio a 0,4 GB y acelera la inferencia en CPU, a costa de una posible pérdida menor de calidad en la traducción. No se documenta ningún proceso adicional de entrenamiento, destilación ni ajuste fino tras la cuantización, ni se especifica la versión de opset de ONNX ni el runtime objetivo.

## Capacidades

- Traducción automática unidireccional de inglés a turco.
- Generación de texto traducido con tokenización SentencePiece.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Inferencia de bajo coste gracias a los pesos int8.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- No es un modelo multilingüe general: solo cubre el par en→tr.
- No soporta traducción inversa (turco→inglés) ni otros pares de idiomas.

## Casos de uso

- Traducción de documentación técnica: integración en pipelines de CI/CD que traduzcan READMEs y manuales del inglés al turco antes de publicarlos, aprovechando el bajo peso del modelo ONNX.
- Localización de interfaces de usuario: traducción por lotes de cadenas de texto en aplicaciones web o móviles dirigidas al mercado turco, con inferencia en CPU dentro del mismo servidor de aplicación.
- Subtitulado y post-edición de contenido audiovisual: generación de subtítulos en turco a partir de transcripciones en inglés, con revisión humana posterior dado el riesgo de errores en frases largas.
- Atención al cliente en comercio electrónico: traducción automática de mensajes de clientes o de respuestas de soporte entre equipos angloparlantes y turcoparlantes, como capa auxiliar a un sistema de gestión de tickets.
- Traducción de artículos y noticias: procesamiento por lotes de contenido editorial en inglés hacia turco en entornos sin GPU, usando ONNX Runtime en contenedores ligeros.
- Investigación en traducción automática de bajo recurso: uso como baseline cuantizado para comparar el impacto de la cuantización int8 frente al modelo original en métricas como BLEU o COMET.
- Despliegue en dispositivos edge: ejecución embebida en dispositivos con recursos limitados donde no es viable cargar un modelo de traducción de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas BLEU, COMET, chrF ni comparaciones con el modelo original sin cuantizar, por lo que no es posible cuantificar la pérdida de calidad introducida por la cuantización int8.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo int8 ocupa del orden de 0,4 GB de memoria, aunque no se documenta soporte GPU específico.
- GPU recomendadas: no disponible; el formato ONNX int8 está orientado principalmente a CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU de un solo núcleo moderno, dado el reducido tamaño.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente integrable en servidores de inferencia compatibles con ONNX como Triton Inference Server; no es compatible directamente con vLLM, llama.cpp ni Ollama, que esperan otros formatos.
- Latencia y throughput estimados: no disponibles; dependerá del hardware y del runtime ONNX empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hungiewungie/opus-mt-en-tr-int8 | no disponible | no disponible | en→tr | CC-BY 4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible | no disponible | en→tr | CC-BY 4.0 | safetensors/PyTorch |
| Helsinki-NLP/opus-mt-en-tr | no disponible | no disponible | en→tr | CC-BY 4.0 | safetensors/PyTorch |
| Facebook NLLB-200 (distilled 600M) | ~600M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | safetensors/PyTorch |

La comparación con NLLB-200 resulta relevante porque cubre el par inglés-turco dentro de un modelo multilingüe mucho más amplio, aunque con licencia no comercial en su variante distilled. Frente al modelo base sin cuantizar, esta versión int8 ofrece un tamaño notablemente menor y ejecución en CPU, a cambio de una posible degradación de calidad no documentada. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de inglés a turco, sin capacidad inversa.
- La cuantización int8 puede introducir degradación de calidad respecto al modelo original; no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación y de traducciones incorrectas en frases largas, terminología especializada o dominios alejados de los corpus OPUS.
- Sesgos potenciales heredados de los corpus de entrenamiento (OpenSubtitles, JW300, etc.), incluyendo posibles sesgos de género y culturales.
- Longitud de contexto no documentada; los modelos Marian suelen limitarse a secuencias de unos 512 tokens, pero este dato no se confirma en la información disponible.
- Licencia CC-BY 4.0: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base y de los corpus originales.
- Conversión de terceros sin validación independiente publicada; para producción se recomienda evaluar con un conjunto de test propio antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de uso comunitario y de retroalimentación sobre su calidad.
- No apta para tareas generativas generales, razonamiento, código ni diálogo; su única función es la traducción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hungiewungie/opus-mt-en-tr-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Paper de OPUS-MT (Tiedemann y Thottingal): https://aclanthology.org/2020.wmt-1.77/
- Framework Marian: https://github.com/marian-nmt/marian
- ONNX Runtime: https://onnxruntime.ai/
