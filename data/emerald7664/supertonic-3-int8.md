# Emerald7664/supertonic-3-int8

## Resumen

Supertonic 3 int8 es una versión cuantizada del modelo de síntesis de voz Supertone/supertonic-3, publicada por el usuario Emerald7664 en Hugging Face. No se trata de un lanzamiento oficial de Supertone: es una copia modificada en la que se han aplicado técnicas de cuantización int8 a los grafos ONNX del modelo original, sin reentrenamiento y manteniendo intactas las entradas y salidas del grafo, de modo que el código de inferencia oficial funciona sin cambios.

El objetivo es reducir el peso del modelo de 398 MB (fp32) a unos 105 MB, facilitando su despliegue en dispositivos con recursos limitados (on-device). El repositorio ofrece dos variantes: una orientada a calidad, con cuantización weight-only int8 por canal en las capas Conv, MatMul, Gemm y Gather y activaciones en fp32, y otra orientada a velocidad, con cuantización dinámica en el codificador de texto y el estimador de vectores.

El modelo base es un sistema text-to-speech que soporta coreano e inglés y se distribuye bajo licencia BigScience Open RAIL-M. Esta ficha describe la variante cuantizada, por lo que los datos de arquitectura y entrenamiento del modelo original no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para text-to-speech exportada a ONNX (grafos: text_encoder, vector_estimator, vocoder, duration_predictor); detalles internos del modelo base no disponibles |
| Parametros totales | No disponible (tamaño de pesos: 398 MB en fp32, 105 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | int8 weight-only por canal simétrico (Conv/MatMul/Gemm/Gather) con nodo DequantizeLinear; cuantización dinámica QUInt8 por canal (variante Fast) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | BigScience Open RAIL-M (openrail) |
| Formato de pesos | ONNX (grafos en `onnx/` y `variants/mixed-fast/onnx/`), más ficheros JSON auxiliares (`tts.json`, `unicode_indexer.json`, `voice_styles/*.json`) |

## Arquitectura y entrenamiento

El modelo base es un sistema de síntesis de voz con cuatro grafos ONNX diferenciados: `text_encoder`, `vector_estimator`, `vocoder` y `duration_predictor`. La variante cuantizada no introduce reentrenamiento ni cambios en las entradas y salidas de los grafos, por lo que la arquitectura funcional es idéntica a la del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación reside en la estrategia de cuantización. La variante Quality aplica int8 weight-only por canal simétrico a los pesos de Conv, MatMul, Gemm y Gather, insertando nodos DequantizeLinear y manteniendo todas las activaciones en fp32; el `duration_predictor` se deja en fp32 (3,7 MB) para que la duración del enunciado coincida exactamente con el original. La variante Fast aplica cuantización dinámica de ONNX Runtime (QUInt8, por canal) al `text_encoder` y al `vector_estimator`, mientras que el `vocoder` usa int8 weight-only y el `duration_predictor` permanece en fp32. El autor documenta que la cuantización dinámica del vocoder degrada gravemente la calidad (nivel de salida a 0,46× y mayor error espectral), por lo que se evita en ambas variantes.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano e inglés a partir de texto.
- Control de estilo de voz mediante ficheros `voice_styles/*.json`.
- Inferencia en dispositivo (on-device) gracias al tamaño reducido de los pesos int8.
- Compatibilidad directa con el código de inferencia oficial de Supertonic, sin cambios en la interfaz de los grafos.
- Dos modos de compromiso calidad/velocidad: variante Quality (misma velocidad que fp32) y variante Fast (aproximadamente 2× más rápida en CPU multihilo nativa).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en aplicaciones móviles y de escritorio: el tamaño de 105 MB permite empaquetar el modelo dentro de apps sin depender de servicios en la nube, con inferencia local en CPU.
- Asistentes de voz embebidos en dispositivos de bajo consumo: la variante Quality mantiene el nivel de salida a 0,99× respecto a fp32, adecuada para lectura de notificaciones y respuestas conversacionales.
- Generación de audiolibros o contenido narrado en coreano e inglés: la conservación del `duration_predictor` en fp32 garantiza que la duración del enunciado coincida con el modelo original, útil para sincronización con subtítulos.
- Sistemas de accesibilidad (lectores de pantalla): la inferencia local evita enviar texto del usuario a servidores externos, reduciendo exposición de datos.
- Prototipado rápido de pipelines TTS: al reutilizar el código oficial de Supertonic, se puede sustituir el modelo fp32 por la variante int8 sin reescribir la integración.
- Despliegue en entornos con CPU multihilo y sin GPU: la variante Fast ofrece aproximadamente el doble de velocidad en CPU nativa multihilo, útil para servir varios flujos de audio concurrentes en hardware modesto.
- Pruebas de regresión de calidad de audio: las métricas RMS y distancia log-espectral documentadas permiten comparar variantes cuantizadas frente a fp32 con la misma semilla de ruido.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de audio frente al modelo fp32 original, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K no aplican a un modelo TTS).

| Configuracion | Tamano | RMS vs fp32 (ko / en) | Distancia log-espectral (ko / en) |
|---|---|---|---|
| fp32 original | 398 MB | 1,00 / 1,00 | 0 |
| Todos los modulos int8 dinamico (revision antigua) | 102 MB | 0,48 / 0,98 | 3,2 / 2,0 |
| Quality (este repo, `onnx/`) | 105 MB | 0,99 / 0,99 | 0,64 / 0,80 |
| Fast (`variants/mixed-fast/`) | 105 MB | 1,09 / 1,07 | 0,84 / 0,92 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 105 MB de pesos en int8 (frente a 398 MB en fp32); el consumo total depende del runtime ONNX y del búfer de activaciones, no cuantificado en la información disponible.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y despliegue on-device.
- Cabe en GPU consumer y en dispositivos de gama baja: con 105 MB de pesos, cualquier GPU con al menos ~1 GB de memoria libre puede alojarlo, aunque no se documenta el rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (el código oficial de Supertonic funciona sin cambios); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la variante Fast es aproximadamente 2× más rápida que fp32 en CPU multihilo nativa; la variante Quality mantiene la misma velocidad que fp32. No se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa es con el propio modelo base:

| Modelo | Tamano de pesos | Idiomas | Cuantizacion | Licencia |
|---|---|---|---|---|
| Supertone/supertonic-3 (fp32) | 398 MB | ko, en | Ninguna | BigScience Open RAIL-M |
| Emerald7664/supertonic-3-int8 Quality | 105 MB | ko, en | int8 weight-only | BigScience Open RAIL-M |
| Emerald7664/supertonic-3-int8 Fast | 105 MB | ko, en | int8 dinamico + weight-only | BigScience Open RAIL-M |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Supertone; es una copia modificada por un tercero (Emerald7664) y no cuenta con el respaldo del autor original.
- Solo soporta coreano e inglés; no hay soporte multilingüe adicional documentado.
- La cuantización dinámica del vocoder degrada severamente la calidad (nivel de salida a 0,46× y voz coreana apenas inteligible), por lo que no debe aplicarse a ese módulo.
- La variante Fast introduce un error espectral mayor que la variante Quality (0,84/0,92 frente a 0,64/0,80) y un nivel de salida ligeramente superior (1,09×/1,07×), lo que puede requerir normalización posterior.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo TTS, el riesgo relevante es de pronunciación incorrecta o artefactos de audio, no de contenido factual.
- La licencia BigScience Open RAIL-M impone restricciones de uso recogidas en el Anexo A (usos prohibidos); deben revisarse antes de cualquier uso comercial o despliegue en producción.
- El audio generado es sintético por IA y debe identificarse como tal cuando corresponda.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emerald7664/supertonic-3-int8
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Licencia BigScience Open RAIL-M: incluida en el repositorio como `LICENSE`
