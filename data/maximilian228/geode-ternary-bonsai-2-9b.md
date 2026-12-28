# Maximilian228/Geode-Ternary-Bonsai-2-9B

## Resumen

Geode · Ternary Bonsai 2 9B es un paquete de pesos para Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono sin conexión a la nube ni cuenta de usuario. Se trata de Ternary Bonsai 2 9B, de PrismML, que a su vez es una versión ternaria de Qwen3.5-9B de Qwen: todos los pesos del transformer se reducen a valores -1, 0 o +1 con una escala fp16 cada 64 elementos, lo que comprime un modelo denso de 9B parámetros hasta unos 2,8 GB de pesos.

El modelo conserva la arquitectura híbrida Gated DeltaNet + atención de Qwen3.5-9B, su vocabulario y un codificador de visión que le permite procesar imágenes (pipeline `image-text-to-text`). Incorpora además una capa MTP (multi-token prediction) de PrismML para decodificación especulativa, que eleva la velocidad de generación en el dispositivo.

Su relevancia radica en que demuestra que un modelo de 9B parámetros con ventana de contexto de hasta 262.144 tokens, capacidades multimodales y un rendimiento medido de 40-44 tokens/s en un Snapdragon 8 Elite puede ejecutarse íntegramente en el NPU Hexagon de un teléfono. El repo publica dos paquetes (T2 para CPU/normal y NPU para Hexagon) en formato propio de Geode, no compatible con GGUF ni con otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (heredado de Qwen3.5-9B), con pesos ternarios (-1, 0, +1) y escala fp16 por grupo de 64; capa MTP para decodificación especulativa; codificador de visión |
| Parametros totales | 9B (base Qwen3.5-9B); pesos comprimidos a unos 2,8 GB en ternario |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens (con caché de contexto de 8 bits o 4 bits en el paquete NPU) |
| Tipos de cuantizacion | Ternary 2 bits (códigos) con escalas fp16 por grupo de 64; en NPU: códigos ternarios 2 bits con multiplicación en 4 bits, capa MTP 4 bits (GPTQ), codificador de visión 8 bits |
| Idiomas soportados | No disponible (la model card no detalla la lista; el modelo base Qwen3.5-9B es multilingüe, pero no se especifica en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json` describe los archivos); no es GGUF y no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y aplica una cuantización ternaria desarrollada por PrismML: cada peso se representa como uno de tres valores enteros (-1, 0, +1) multiplicado por una escala fp16 asociada a cada grupo de 64 pesos. Además, las entradas se transforman con una rotación de Hadamard que viene plegada en los pesos, tal como la distribuye PrismML. Esto permite un modelo denso de 9B en unos 2,8 GB con una pérdida de calidad muy reducida: frente a llama.cpp ejecutando el GGUF de PrismML en CPU, la divergencia KL sobre texto de código y texto en inglés es de 0,00004 y 0,00010 respectivamente, y coincide el token de mayor probabilidad en el 100 % y el 98,4 % de las posiciones.

La arquitectura combina capas Gated DeltaNet (un mecanismo de atención recurrente lineal) con capas de atención estándar, lo que reduce el coste de memoria del contexto y explica la ventana de 262.144 tokens. Se añade una capa MTP de PrismML que genera borradores del siguiente token para decodificación especulativa verificada, y un codificador de visión de 8 bits (466 MB) para el procesamiento de imágenes. El paquete NPU reestructura los pesos para que el motor matricial del Hexagon los multiplique en 4 bits sin recuantizar los códigos ternarios. No se dispone de información sobre el entrenamiento original de Qwen3.5-9B ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto y razonamiento general en un modelo de 9B parámetros.
- Comprensión de imágenes mediante el codificador de visión (pipeline `image-text-to-text`).
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos y conversaciones multirrurno.
- Decodificación especulativa con capa MTP integrada: los borradores se verifican y la respuesta es idéntica a la del modelo sin MTP.
- Ejecución íntegra en el NPU Hexagon de Snapdragon (paquete NPU), liberando CPU y GPU del teléfono.
- Optimización para código y texto en inglés, con medidas de calidad específicas sobre código y texto inglés.
- Complemento opcional de "Fewer refusals" (vectores de dirección de rechazo en formato de control-vector de llama.cpp) que actúa sobre el flujo residual de las capas 11-31 para reducir rechazos.
- API local de Geode con opción `"fewer_refusals": true`.
- No se documentan tool calling, function calling ni capacidades de audio en la información disponible.

## Casos de uso

- Asistente personal sin conexión en Android: el modelo se ejecuta con la API local de Geode y responde sin enviar datos a la nube, lo que resulta adecuado para usuarios con requisitos de privacidad. La ventana de 262K tokens permite mantener conversaciones largas y arrastrar documentos.
- Análisis de documentos y fotos en el propio teléfono: el codificador de visión y la ventana larga permiten pasar una imagen de unos 960 x 1056 píxeles (leída en 0,84 s en un Snapdragon 8 Elite) y hacer preguntas sobre su contenido o sobre textos extensos.
- Autocompletado y asistencia de código en movilidad: la calidad medida sobre código (KL 0,00004 frente al GGUF) y la velocidad de 40-44 tokens/s hacen viable un asistente de programación en el dispositivo.
- Resumen y extracción de datos de contratos o informes extensos: con 32K-131K de contexto y una lectura de prompt de 1.550-830 tokens/s en el NPU, se pueden procesar documentos largos sin subirlos a servidores.
- Aplicaciones de accesibilidad con voz y visión: generación rápida de respuestas (12-15 tokens/s en modo normal, 40-44 tokens/s con MTP en NPU) para describir escenas o responder consultas de personas con discapacidad visual.
- Desarrollo de aplicaciones móviles offline para sectores con poca cobertura (zonas rurales, aviación, industria): el modelo no depende de conectividad y su paquete NPU deja libres CPU y GPU para el resto de la aplicación.
- Experimentación con cuantización ternaria y decodificación especulativa en dispositivos móviles: el pack permite evaluar arquitecturas híbridas Gated DeltaNet con pesos ternarios y MTP sobre NPU real (Hexagon v69 o superior).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Sí se publican métricas de calidad y rendimiento del propio paquete, medidas contra las referencias del modelo base:

| Métrica | Valor |
|---|---|
| KL frente a llama.cpp con GGUF de PrismML (código / inglés) | 0,00004 / 0,00010 |
| Coincidencia del token top (código / inglés) | 100 % / 98,4 % |
| KL del paquete NPU frente al ternario en precisión completa (8 prompts, 1.536 tokens) | 0,0039 |
| Coincidencia del token top en NPU | 97,8 % |
| Error relativo de logits en NPU (8 bits de caché / 4 bits) | 1-3 % / 4,5-11 % |
| Acierto de borradores de la capa MTP (4 bits) | 84 % |
| Velocidad en Snapdragon 8 Elite, modo normal (prompt / respuesta) | 150-160 tokens/s / 12-14,5 tokens/s |
| Velocidad en Snapdragon 8 Elite con MTP (prompt / respuesta) | 144-149 tokens/s / 14,4-15 tokens/s |
| Velocidad en NPU, paquete NPU (prompt / respuesta) | 2.120 tokens/s al inicio; 1.950 a 8K; 1.550 a 32K; 830 a 131K / 40-44 tokens/s |
| Lectura de imagen 960 x 1056 | 0,84 s |
| Velocidad en Snapdragon 8 Gen 2 (paquete NPU) | 1.610 tokens/s de prompt / 35 tokens/s de respuesta |
| Memoria en ejecución (Snapdragon 8 Elite, paquete normal) | unos 4,4 GB |
| Memoria de contexto (paquete NPU) | ~18 MB por 1.000 tokens (caché 8 bits), ~10 MB (4 bits); 2,3 GB de modelo |

## Requisitos de hardware

- Teléfono de 64 bits con 8 GB de RAM o más para el paquete `T2/`: ocupa 3,3 GB (2,6 GiB de pesos + 0,46 GiB de visión) y en ejecución consume unos 4,4 GB.
- Paquete `NPU/`: requiere un Snapdragon con Hexagon v69 o superior y al menos 8 MB de memoria VTCM del NPU (Snapdragon 8 Gen 1, 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5; el 8s Gen 3, con 3 MB, no es compatible). Ocupa 3,0 GB (2,4 GiB + 0,43 GiB de visión).
- Aplicación Geode 0.10.38 o posterior (0.10.46 o posterior para Snapdragon 8 Gen 1). En el resto de teléfonos la aplicación muestra el motivo y no ofrece el botón de descarga.
- No cabe en GPUs de consumo convencionales: los paquetes están en formato propio de Geode y no se cargan en llama.cpp, vLLM, TGI ni Ollama. El único runtime es Geode en Android.
- Latencia y throughput de referencia: 40-44 tokens/s de respuesta y hasta 2.120 tokens/s de prompt en un Snapdragon 8 Elite; 35 tokens/s de respuesta y 1.610 tokens/s de prompt en un Snapdragon 8 Gen 2; 12-15 tokens/s de respuesta en modo normal en un 8 Elite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode · Ternary Bonsai 2 9B (este) | 9B denso, pesos ternarios ~2,8 GB | 262.144 tokens | 40-44 tok/s en NPU 8 Elite; 12-15 tok/s en modo normal | Apache 2.0 | Formato Geode (solo aplicación Android) |
| PrismML Ternary Bonsai 2 9B GGUF | 9B denso, ternario | No disponible | Referencia de calidad citada por este repo; ejecuta en llama.cpp | No disponible en la ficha | GGUF, multiplataforma |
| Qwen3.5-9B (base) | 9B denso, fp16/bf16 | Hasta 262.144 tokens (según el paquete) | Demasiado grande para móvil sin cuantizar | No disponible en la ficha | Hugging Face, múltiples runtimes |

La comparativa directa con otros modelos móviles de 9B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los paquetes usan el formato propio de Geode y no son GGUF: no se pueden cargar en llama.cpp, Ollama, vLLM ni TGI.
- La cuantización tiene pérdida: el paquete NPU se desvía un 4,1 % de los pesos de PrismML y el error relativo de logits alcanza el 4,5-11 % con caché de contexto de 4 bits.
- El paquete NPU solo funciona en Snapdragon con Hexagon v69 o superior y 8 MB de VTCM; el 8s Gen 3 no es compatible.
- Se requiere Geode 0.10.38 o posterior (0.10.46 para 8 Gen 1).
- El complemento "Fewer refusals" está desactivado por defecto, no forma parte de la descarga base (341 KB aparte) y no está disponible aún para el pack NPU.
- No se detalla la lista de idiomas soportados ni sesgos conocidos en la model card.
- El rendimiento publicado se ha medido en un dispositivo concreto (RedMagic 10 Pro) y varía con la temperatura del teléfono.
- La memoria de contexto se reserva al abrir el modelo: en contextos de 262K con caché de 4 bits la memoria total llega a unos 4,8 GB.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados que permitan comparar el rendimiento en tareas académicas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Maximilian228/Geode-Ternary-Bonsai-2-9B)
- [Aplicación Geode](https://geode.tifu.xyz)
- [Ternary Bonsai 2 9B GGUF de PrismML](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf)
- [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Licencia Apache 2.0](LICENSE)
