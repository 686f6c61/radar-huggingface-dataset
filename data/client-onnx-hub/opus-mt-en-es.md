# client-onnx-hub/opus-mt-en-es

## Resumen

`client-onnx-hub/opus-mt-en-es` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-es`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP y está construido sobre la arquitectura Marian NMT, un transformer encoder-decoder especializado en traducción neuronal. Este repositorio no entrena un modelo nuevo, sino que redistribuye los pesos convertidos a ONNX junto con el tokenizador, en una disposición de directorios `onnx/` lista para inferencia en navegador o en Node.js.

La relevancia de esta ficha radica en que permite ejecutar traducción inglés-español completamente en el cliente (navegador, edge, aplicaciones web) sin depender de una API externa, gracias a las variantes cuantizadas incluidas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU). El repositorio ocupa aproximadamente 0,4 GB e incluye únicamente los artefactos de runtime ONNX y los ficheros del tokenizador; los pesos originales en PyTorch permanecen en el repositorio upstream.

Se trata de un modelo de tamaño compacto (familia Marian base, del orden de decenas de millones de parámetros; el dato exacto no está disponible en la información proporcionada), con licencia Apache 2.0, orientado a un caso de uso muy concreto: traducción de texto de inglés a español con baja latencia y despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | inglés y español (dirección en→es); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (disposición `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-es`, un sistema de traducción neuronal de la familia OPUS-MT basado en la arquitectura Marian NMT. Marian es un transformer encoder-decoder entrenado específicamente para tareas de traducción automática, con un vocabulario compartido y mecanismos de atención estándar. El modelo original fue entrenado por el grupo Language Technology de la Universidad de Helsinki sobre corpus paralelos de OPUS.

Esta exportación concreta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos datos corresponden al repositorio upstream y no están disponibles en la información proporcionada. Las modificaciones realizadas en esta versión consisten en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando aplica, y la cuantización para inferencia en el cliente. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de inglés a español (dirección única en→es).
- Generación de texto secuencial condicionada a la secuencia de entrada (pipeline `translation`).
- Ejecución en el cliente mediante Transformers.js, tanto en navegador (WASM/CPU con `q8`) como con aceleración WebGPU (con `fp16`).
- Inferencia offline sin dependencia de servicios externos una vez descargados los artefactos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al par inglés-español indicado.

## Casos de uso

- Traducción en aplicaciones web sin backend: integrar el modelo con Transformers.js en una SPA para traducir contenido introducido por el usuario directamente en el navegador, evitando enviar texto a servidores externos y reduciendo costes de infraestructura.
- Procesamiento de documentos en el edge: traducir fragmentos de documentación técnica o formularios en una aplicación de escritorio o extensión de navegador usando la variante `q8` sobre WASM, con un peso de repositorio de unos 0,4 GB.
- Privacidad de datos sensibles: traducir correos, notas clínicas o textos internos localmente, ya que la inferencia ocurre en el dispositivo del usuario y no requiere salida de red.
- Traducción de comentarios y reseñas en plataformas comunitarias: procesar en lote textos cortos generados por usuarios angloparlantes para mostrarlos en español en tiempo real.
- Prototipado rápido de pipelines de traducción: usar el modelo como baseline ligero en experimentos de evaluación o como componente en una cadena mayor de procesamiento de lenguaje natural en Node.js.
- Asistencia offline en dispositivos con recursos limitados: desplegar la variante `fp16` con WebGPU en portátiles modernos para traducción interactiva con baja latencia percibida.
- Traducción de subtítulos o transcripciones cortas: dado su tamaño compacto, es adecuado para traducir segmentos breves en aplicaciones de accesibilidad o herramientas de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa aproximadamente 0,4 GB; la variante `q8` (INT8) reduce el uso de memoria frente a `fp16`, siendo adecuada para CPU/WASM.
- GPU recomendadas: no se especifican GPU concretas; la variante `fp16` está pensada para WebGPU, por lo que funciona en GPU integradas y dedicadas compatibles con WebGPU en navegador.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo es viable en GPU de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato ONNX específico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-es | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js | Exportación cuantizada (q8, fp16) del modelo OPUS-MT |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) | Modelo original; requiere framework Python |
| Otros modelos OPUS-MT en→es de Helsinki-NLP | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX según repositorio | Misma familia Marian; variantes de calidad y tamaño no detalladas |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Dirección de traducción única: solo inglés a español; no soporta la dirección inversa ni otros pares de idiomas.
- Sesgos conocidos: no documentados en la información proporcionada; al tratarse de un modelo entrenado sobre corpus OPUS, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación: no evaluado en la información disponible; en traducción automática el riesgo se manifiesta como omisiones o inserciones incorrectas, no como invención factual, pero no hay métricas publicadas aquí.
- Limitaciones de contexto: la longitud máxima de contexto no está indicada; los modelos Marian suelen tener ventanas limitadas, por lo que textos largos deberán segmentarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; conviene revisar los términos del repositorio upstream para la atribución completa.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una exportación reciente o poco validada por la comunidad; se recomienda verificar la calidad de la cuantización `q8` frente a los pesos originales antes de usarla en producción.
- Al ser una exportación de terceros, la responsabilidad sobre posibles diferencias de comportamiento respecto al modelo original recae en el mantenedor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-es
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Librería Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
