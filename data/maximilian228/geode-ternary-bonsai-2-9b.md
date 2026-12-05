# Maximilian228/Geode-Ternary-Bonsai-2-9B

## Resumen

Geode · Ternary Bonsai 2 9B es un paquete de pesos para Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono sin nube ni cuenta. Está construido sobre Ternary Bonsai 2 9B de PrismML, que a su vez es una versión con pesos ternarios del Qwen3.5-9B de Qwen: cada peso toma uno de tres valores (-1, 0 o +1) multiplicado por una escala compartida por cada grupo de 64, lo que comprime un modelo denso de 9B en 2,8 GB.

El modelo conserva el diseño híbrido Gated DeltaNet + atención y el vocabulario de los Qwen, entiende imágenes mediante un codificador de visión de 8 bits y añade una capa MTP (multi-token prediction) de PrismML para el borrador del siguiente token. El paquete completo ocupa 3,3 GB (2,6 GiB de pesos más 0,46 GiB del codificador de visión) y está pensado para teléfonos de 64 bits con 8 GB de RAM o más.

Es relevante porque demuestra que un modelo de 9B con capacidades multimodales puede ejecutarse en hardware móvil de consumo con velocidades utilizables: entre 12 y 15 tokens/s de generación y hasta 214 tokens/s de procesamiento de prompt en modo NPU + GPU sobre un Snapdragon 8 Elite. La licencia Apache-2.0 y el formato propio de Geode condicionan, sin embargo, su uso fuera de esa aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención, con pesos ternarios y capa MTP |
| Parametros totales | 9B (modelo base Qwen3.5-9B); el campo safetensors del repo declara 86.016, correspondiente al recuento de tensores del paquete |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios (códigos de 2 bits con escala fp16 por grupo de 64); capa MTP en 8 bits; codificador de visión en 8 bits |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés y ucraniano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json` describe los ficheros); no es GGUF y no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9B parámetros, y aplica una cuantización ternaria: cada peso se representa con un código de 2 bits que selecciona entre -1, 0 y +1, multiplicado por una escala fp16 compartida por cada grupo de 64 pesos. PrismML entrega además las entradas rotadas mediante transformada de Hadamard, que Geode consume tal cual sin recuantizar. La arquitectura conserva el diseño híbrido Gated DeltaNet + atención del modelo original, lo que reduce el coste de atención en secuencias largas.

Sobre esa base se añade la capa MTP de PrismML, un módulo de predicción multi-token que genera borradores del siguiente token verificados por el modelo principal, una forma de decodificación especulativa. El codificador de visión va en 8 bits y es un complemento opcional en Geode 0.10.13 o superior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card menciona un complemento opcional de "menos rechazos" (341 KB) construido a partir de los propios pesos del modelo, con una dirección de rechazo calculada sobre 320 prompts dañinos y 320 inofensivos y aplicada como proyección sobre el flujo residual en las capas 11 a 31.

## Capacidades

- Generación de texto y razonamiento, heredados del Qwen3.5-9B subyacente.
- Comprensión de imágenes mediante el codificador de visión opcional de 8 bits (pipeline image-text-to-text).
- Modo de pensamiento (thinking) con etiquetas think, según se desprende de las pruebas de rechazo con el pensamiento activado y desactivado.
- Decodificación especulativa con la capa MTP: los borradores se verifican token a token.
- Multilingüismo parcial: la model card documenta pruebas en inglés y ucraniano; no se detalla la lista completa de idiomas.
- Ejecución local en el dispositivo sin conexión ni cuenta de usuario.
- API local en Geode con opción `"fewer_refusals": true` para el complemento de reducción de rechazos.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Asistente conversacional sin conexión: la aplicación Geode ejecuta el modelo íntegramente en el teléfono, de modo que las conversaciones no salen del dispositivo; adecuado para entornos sin red o con requisitos de privacidad estrictos.
- Análisis de fotos en el dispositivo: con el codificador de visión descargado, el modelo puede describir o interpretar imágenes capturadas con la cámara sin subirlas a ningún servidor, lo que resulta útil para accesibilidad o para catalogar contenido sensible.
- Respuestas largas en movilidad: con 12 a 15 tokens/s de generación en un Snapdragon 8 Elite, el modelo permite redactar correos, resúmenes o borradores de documentos directamente en el teléfono.
- Procesamiento rápido de prompts extensos: en modo NPU + GPU alcanza 214 tokens/s de lectura de prompt, lo que hace viable pegar documentos de más de mil tokens y obtener respuestas en segundos.
- Herramientas de estudio o consulta con contexto largo: la ventana de contexto del Qwen3.5-9B permite mantener conversaciones multi-turno con material de referencia, aunque el valor exacto no está publicado.
- Prototipado de aplicaciones móviles con IA local: la API local de Geode y el interruptor de rechazos permiten integrar el modelo en flujos de prueba dentro de Android sin infraestructura de servidores.
- Evaluación de cuantización ternaria: investigadores pueden comparar la calidad del paquete frente al GGUF de PrismML en llama.cpp; la model card reporta KL de 0,00004 en código y 0,00010 en inglés sobre texto reservado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KL frente a llama.cpp con el GGUF de PrismML (código / inglés) | 0,00004 / 0,00010 |
| Mismo token superior (código / inglés) | 100% / 98,4% |
| Prompt en NPU, Snapdragon 8 Elite (150-160 tokens de prompt) | 150-160 tokens/s |
| Generación sin MTP | 12-14,5 tokens/s |
| Generación con borradores MTP | 14,4-15 tokens/s |
| Memoria en ejecución | Aproximadamente 4,4 GB |

Velocidad por modo de ejecución en un RedMagic 10 Pro (Snapdragon 8 Elite, 16 GB), prompt de 1.300 tokens y respuesta de 48 tokens con MTP:

| Modo | Prompt (tokens/s) | Respuesta (tokens/s) |
|---|---|---|
| CPU | 33,2 | 22,1 |
| GPU | 33,3 | 7,2 |
| NPU | 129 | 6,6 |
| CPU + GPU | 56,5 | 26,4 |
| NPU + GPU | 214 | 9,2 |
| NPU + CPU | 160 | 22,1 |

## Requisitos de hardware

- Almacenamiento: 3,3 GB para el paquete completo (2,6 GiB de pesos más 0,46 GiB de visión); el codificador de visión puede omitirse y añadirse después.
- RAM: 8 GB o más en teléfonos de 64 bits; en ejecución consume aproximadamente 4,4 GB, incluida la copia de pesos de la NPU.
- Procesador: ARM de 64 bits con instrucciones de producto escalar (ARMv8.2), Android 11 o superior.
- Aceleradores: CPU, GPU, NPU (Hexagon en Snapdragon 8 Elite) y combinaciones de dos unidades; el modo se elige en los ajustes de Geode.
- Despliegue: exclusivamente mediante la aplicación Geode (versión 0.10.4 o superior para este modelo; 0.10.13 o superior para visión y actualizaciones incrementales). No es compatible con vLLM, llama.cpp, Ollama ni TGI por su formato propio.
- Latencia y throughput: los medidos en la tabla anterior; la model card advierte una deriva de aproximadamente el 15% por temperatura del teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode · Ternary Bonsai 2 9B | 9B denso, ternario | No disponible | 12-15 tokens/s en Snapdragon 8 Elite; KL 0,00004 frente al GGUF | Apache-2.0 | Solo en Geode para Android |
| Ternary Bonsai 2 9B (PrismML, GGUF) | 9B denso, ternario | No disponible | Referencia de fidelidad del paquete Geode | No disponible | Hugging Face, formato GGUF para llama.cpp |
| Qwen3.5-9B (modelo base) | 9B denso | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre sí; la única comparación documentada es la fidelidad del paquete Geode frente al GGUF de PrismML.

## Limitaciones y advertencias

- El formato de pesos es propietario de Geode: no carga en llama.cpp, vLLM, Ollama ni otros runtimes, lo que limita su uso a la aplicación Android.
- La cuantización ternaria introduce pérdida de calidad frente al modelo de precisión completa; la model card solo reporta la divergencia respecto al GGUF, no respecto al Qwen3.5-9B original.
- El complemento de "menos rechazos" elimina prácticamente la negativa a peticiones dañinas (de 104/104 a 0/104 en inglés con el pensamiento desactivado); activarlo traslada al usuario la responsabilidad del contenido generado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la compresión ternaria y sin datos publicados de evaluación en tareas de conocimiento.
- Idiomas soportados no documentados; las pruebas se limitan a inglés y ucraniano, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no publicada, lo que dificulta planificar aplicaciones con documentos largos.
- El rendimiento depende fuertemente del teléfono: en modo GPU la generación cae a 7,2 tokens/s y en NPU a 6,6 tokens/s, frente a los 22,1 tokens/s del modo CPU.
- Requiere ARMv8.2 y Android 11 o superior; los dispositivos más antiguos quedan excluidos.
- El repositorio tiene un volumen de descargas bajo (130) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Ternary-Bonsai-2-9B
- Modelo base ternario de PrismML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio de Geode: https://geode.tifu.xyz
- Tabla pública de velocidades por teléfono: https://geode.tifu.xyz/board
- Aplicación en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
