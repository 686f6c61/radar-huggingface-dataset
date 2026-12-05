# Keiner-dev/tinta-traductor-en-es

## Resumen

Tinta · traductor inglés → español (ONNX int8) es una conversión del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-es, desarrollado por el equipo Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo original es un transformer encoder-decoder de arquitectura Marian entrenado para traducir del inglés al español, y esta copia lo exporta a formato ONNX con cuantización dinámica int8 para ejecutarse en CPU mediante ONNX Runtime.

La conversión la firma Keiner-dev y está pensada para integrarse en Tinta, un editor de LaTeX local que traduce artículos científicos en el propio equipo del usuario sin enviar texto a ningún servidor. El repositorio incluye el encoder y el decoder (con caché) en ONNX int8, el tokenizador SentencePiece en formato tokenizers, la configuración del modelo original y los binarios oficiales de ONNX Runtime 1.23.2 para Windows x64 y macOS arm64/x64.

Su relevancia es práctica: ofrece traducción EN→ES de calidad razonable con un peso de repositorio de solo 0,4 GB, sin dependencia de GPU ni de servicios en la nube, lo que lo hace adecuado para aplicaciones de escritorio con requisitos de privacidad. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico (ONNX) |
| Idiomas soportados | en, es |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_model_int8.onnx, decoder_model_merged_int8.onnx) |

## Arquitectura y entrenamiento

El modelo base es un Marian NMT, la arquitectura de traducción neuronal de código abierto desarrollada por Microsoft Research y adoptada por el proyecto OPUS-MT de la Universidad de Helsinki. Se trata de un transformer encoder-decoder con atención estándar, entrenado sobre corpus paralelos del ecosistema OPUS y del Tatoeba Translation Challenge. La variante "tc-big" del modelo original corresponde a un tamaño mayor dentro de la familia opus-mt-tc, orientada a pares de idiomas con datos abundantes como inglés-español.

Esta copia concreta no reentrena ni modifica los pesos: aplica una exportación a ONNX con el decodificador fusionado (merged, con gestión de caché) y una cuantización dinámica a int8. Según la model card, la cuantización cambia levemente algunas traducciones respecto al modelo original. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Traducción automática directa de inglés a español, tanto de frases sueltas como de párrafos.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Tokenización SentencePiece compatible con la librería tokenizers.
- Decodificador con caché fusionada, lo que reduce el coste computacional en generación autoregresiva.
- Funcionamiento completamente local y offline, sin llamadas a servicios externos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.
- Cobertura limitada a un único par de idiomas (en→es); no es un modelo multilingüe general.

## Casos de uso

- Traducción de artículos científicos en un editor de LaTeX local: es el caso de uso original de la conversión, donde Tinta traduce papers en el equipo del usuario sin enviar el texto a ningún servidor, preservando la confidencialidad del manuscrito.
- Aplicaciones de escritorio con requisitos de privacidad: cualquier herramienta que necesite traducir texto EN→ES sin conexión puede embeber los ficheros ONNX y el runtime incluido, con un peso total inferior a 0,5 GB.
- Traducción de documentación técnica y READMEs: el modelo está entrenado sobre corpus paralelos de OPUS, que incluyen textos técnicos y de software, por lo que es adecuado para traducir manuales y notas de versión.
- Preprocesado de datasets para PLN: permite generar versiones en español de corpus en inglés de forma masiva y local, útil para aumentar datos de entrenamiento o evaluación.
- Traducción de correspondencia y textos administrativos: para flujos internos donde la latencia y el coste por petición importan más que la calidad literaria.
- Prototipado rápido de pipelines de traducción: al ejecutarse en CPU con ONNX Runtime, sirve para validar arquitecturas de traducción antes de escalar a modelos mayores o a servicios en la nube.
- Traducción en entornos con hardware limitado: portátiles sin GPU, servidores sin aceleradores o dispositivos edge donde no es viable desplegar un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU); el repositorio completo ocupa 0,4 GB en disco.
- GPU recomendadas: no aplica; el modelo está exportado y cuantizado para CPU mediante ONNX Runtime.
- Cabe en cualquier equipo de consumo: Windows x64 y macOS arm64/x64 son las plataformas con runtime incluido en el repositorio.
- Opciones de despliegue: ONNX Runtime 1.23.2 (incluido en `runtime/`), o cualquier runtime compatible con ONNX (por ejemplo, onnxruntime en Python). No se distribuyen pesos GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo Marian de tamaño medio cuantizado a int8, se espera latencia de decenas a cientos de milisegundos por frase en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tinta · traductor en→es (esta ficha) | no disponible | no disponible | en, es | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-es | no disponible | no disponible | en, es | CC-BY-4.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | en, es | CC-BY-4.0 | safetensors / PyTorch |
| NLLB-200 (variantes destiladas) | no disponible | no disponible | multilingüe | CC-BY-NC-4.0 (variantes grandes) | safetensors / PyTorch |

La ventaja diferencial de esta copia frente al modelo original es el formato ONNX int8 y la inclusión del runtime, que simplifican el despliegue en CPU. Frente a NLLB, la cobertura de idiomas es mucho menor, pero la licencia CC-BY-4.0 permite uso comercial sin las restricciones no comerciales de algunas variantes de NLLB.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés → español; no soporta la dirección inversa ni otros pares de idiomas.
- La cuantización int8 introduce cambios leves en las traducciones respecto al modelo original, según reconoce la model card.
- Riesgo de alucinación y de traducciones literales en textos muy especializados, dominios poco representados en OPUS o con terminología muy específica.
- No hay información publicada sobre sesgos de género, dialectales o culturales; conviene evaluar el modelo en el dominio concreto antes de usarlo en producción.
- La licencia CC-BY-4.0 exige atribución a los autores originales (Tiedemann y Thottingal) y al modelo base; es compatible con uso comercial siempre que se cumpla esa condición.
- El repositorio incluye binarios de ONNX Runtime bajo licencia MIT; su redistribución debe respetar los avisos de terceros incluidos.
- No es adecuado para tareas que requieran contexto largo, razonamiento, tool calling o generación de código; es exclusivamente un traductor.
- El número de descargas (54) y de likes (0) es bajo, lo que sugiere poca validación comunitaria; conviene probarlo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keiner-dev/tinta-traductor-en-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es
- Proyecto Tinta (editor de LaTeX): https://github.com/K31NER/tinta
- Script de conversión: https://github.com/K31NER/tinta/blob/main/tools/convert-translator.py
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
