# addiesam/Qwen3.5-2B_qvb8_2e-3_mobile

## Resumen

`addiesam/Qwen3.5-2B_qvb8_2e-3_mobile` es un paquete de pesos cuantizados del modelo base Qwen3.5-2B, empaquetado en el formato propietario `.qvbm` para el motor de inferencia qvb8, desarrollado por el Dr. Addie Sam (Sam, Chi Ngai). El paquete está pensado para ejecución en dispositivo (on-device), concretamente en CPU de teléfonos Android, y no es compatible con transformers, llama.cpp/GGUF ni SGLang: solo carga en el motor qvb8.

La propuesta técnica de qvb8 es un paradigma de compresión certificada: cada fila de pesos se codifica en una banda virtual con un error de reconstrucción acotado por un parámetro `tau` (en este paquete, `tau = 2e-3`). Los pesos cuya reconstrucción superaría `tau` se almacenan como escapes exactos, de modo que todo peso no escapado lleva una garantía formal de `|error| <= tau`. El kernel opera directamente sobre la representación comprimida (decodificación de identificadores al vuelo, producto escalar factorizado) en lugar de expandir los pesos a fp16 denso.

El paquete ocupa 1,97 GB, incluye una cabeza MTP (multi-token prediction) para decodificación especulativa y requiere un conjunto de trabajo de aproximadamente 2,3 GB. Su relevancia radica en habilitar inferencia LLM totalmente offline en hardware móvil de gama media, con servidor API compatible con OpenAI integrado en la aplicación Android.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-2B; el paquete es una representación cuantizada qvb8) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | qvb8 con banda virtual certificada, `tau = 2e-3`, escapes exactos para pesos fuera de banda |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | `.qvbm` (formato propietario del motor qvb8; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-2B en la documentación proporcionada (tipo de transformer, número de capas, dimensión de atención, datos de entrenamiento, uso de RLHF/DPO o composición del dataset). Lo que sí se detalla es la capa de compresión aplicada sobre el modelo base.

qvb8 es un paradigma de compresión certificada con garantía L-infinito. Cada fila de pesos se codifica en una banda virtual definida por `min_s = row_min + tau` y `tau_s = 2 * tau`, con identificador `id = floor((w - row_min) / tau_s)`. Los pesos cuya reconstrucción excedería `tau` se almacenan como escapes exactos. El resultado es que todo peso no escapado tiene un certificado de error máximo `|error| <= tau`. El kernel de inferencia sigue la forma del paquete (decodificación de identificadores al vuelo, producto escalar factorizado, operaciones compatibles con shift-add) en lugar de descomprimir a fp16 denso. El paquete de 2B incluye una cabeza MTP para decodificación especulativa, y el paquete hermano de 0.8B incluye un drafter DeepONet con el mismo fin.

## Capacidades

- Generación de texto y conversación multi-turno (chat) en la aplicación Android.
- Traducción en tiempo real (escucha-traducción, 聽譯) con ASR offline, traducción y TTS opcional.
- Subtitulado de conferencias en tiempo real (mencionado para el paquete de 0.8B, aplicable al ecosistema de la app).
- Servidor API compatible con OpenAI en la red local (`http://PHONE-IP:8080/v1`, cualquier API key), lo que permite usar el teléfono como backend de inferencia para otros dispositivos.
- Decodificación especulativa mediante cabeza MTP incluida en el paquete.
- Capacidades multilingües limitadas a los idiomas declarados: inglés, chino, japonés y coreano.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio nativo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción en tiempo real en el dispositivo: la aplicación usa el paquete para escucha-traducción con ASR offline, traducción y TTS opcional, sin conexión a red. El paquete de 2B ofrece mejor calidad de traducción que el de 0.8B a costa de una decodificación más lenta.
- Subtitulado de conferencias y clases: el modelo traduce y transcribe en directo en el teléfono; el paquete de 0.8B es el recomendado por velocidad para este escenario, mientras que el de 2B se usa cuando prima la calidad.
- Asistente de chat offline en Android: la app ejecuta conversaciones multi-turno en CPU del teléfono con el modelo cargado localmente, útil en entornos sin conectividad o con requisitos de privacidad.
- Backend de inferencia para dispositivos cercanos: la app expone una API compatible con OpenAI en la red local, de modo que otros gadgets o scripts pueden enviar peticiones al teléfono como servidor.
- Procesamiento de texto privado en campo: escenarios de trabajo sin cobertura (inspección, sanidad rural, trabajo de campo) donde se necesita generación o traducción de texto sin enviar datos a la nube.
- Evaluación e investigación de compresión certificada: el paquete permite reproducir y medir el comportamiento de qvb8 con garantía `|error| <= tau` sobre un modelo de 2B en hardware móvil real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican mediciones de rendimiento de inferencia en un Redmi Note 12 5G (Snapdragon 4 Gen 1, Adreno 619), con el paquete de 0.8B y en CPU pura:

| Metrica | Valor |
|---|---|
| Ancho de banda de lectura de memoria | ~12,6 GB/s desde 1 hilo (la decodificación está limitada por ancho de banda) |
| Decodificación (2 hilos, núcleos rápidos) | 14,5 tok/s |
| Decodificación (8 hilos) | 11,8 tok/s |
| Decodificación especulativa (n-gram + DeepONet) | Hasta ~22 tok/s en texto repetitivo |
| Prompt | ~47,7 tok/s en CPU |
| Prompt con Vulkan | Más lento en esa GPU y copia el archivo del modelo a RAM; se recomienda CPU |

No hay mediciones publicadas específicas para el paquete de 2B en la información disponible.

## Requisitos de hardware

- Tamaño del paquete de 2B: 1,97 GB en disco; conjunto de trabajo aproximado de 2,3 GB en RAM.
- Inferencia en CPU de teléfono Android de gama media; el rendimiento medido del paquete de 0.8B indica que la decodificación está limitada por el ancho de banda de memoria (~12,6 GB/s en el dispositivo de prueba).
- Configuración recomendada en teléfono de gama media: threads = auto (núcleos rápidos), GPU = off, spec = auto.
- No se recomienda Vulkan en el dispositivo de prueba: es más lento y copia el archivo del modelo a RAM. El dispositivo de prueba no tiene runtime OpenCL.
- Compatibilidad con GPU de escritorio (A100, H100, RTX 4090) no documentada: el paquete solo carga en el motor qvb8, no en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: aplicación Android qvb8 (descarga desde el catálogo `models.json` o colocando el `.qvbm` en `Android/data/com.addiesam.qvb8engine/files/models/`), más servidor API compatible con OpenAI en `http://PHONE-IP:8080/v1`.
- Latencia y throughput del paquete de 2B: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B qvb8 (este paquete) | 2B | No disponible | `.qvbm` / qvb8 | Apache-2.0 | Hugging Face, app Android qvb8 |
| Qwen3.5-0.8B qvb8 (paquete hermano) | 0.8B | No disponible | `.qvbm` / qvb8 | Apache-2.0 | Hugging Face, app Android qvb8 |
| Qwen3.5-2B (modelo base) | 2B | No disponible | Pesos originales del modelo base | Apache-2.0 | Repositorio del equipo Qwen |

El paquete de 0.8B es la alternativa directa dentro del mismo ecosistema: 826 MB, `tau = 1e-3`, drafter DeepONet, más rápido en teléfono y orientado a traducción en tiempo real y subtítulos. El paquete de 2B prioriza calidad de traducción a costa de velocidad de decodificación. No se dispone de datos de benchmarks para comparar la calidad de salida entre ambos ni frente a otras alternativas.

## Limitaciones y advertencias

- Compatibilidad restringida: el paquete solo funciona en el motor qvb8; no carga en transformers, llama.cpp/GGUF ni SGLang.
- Idiomas limitados a en, zh, ja y ko; no se declara soporte de español.
- La compresión introduce un error acotado por `tau = 2e-3` en los pesos no escapados; los escapes exactos mitigan los casos fuera de banda, pero el efecto sobre la calidad de salida no está cuantificado en la documentación.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K, etc.), por lo que no es posible evaluar la degradación frente al modelo base con datos.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- El rendimiento medido corresponde al paquete de 0.8B en un dispositivo concreto (Redmi Note 12 5G); no hay mediciones del paquete de 2B.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B también es Apache-2.0 según la model card; conviene verificar los términos del modelo base en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente o de nicho sin validación comunitaria amplia.
- La API local expuesta en la red (`http://PHONE-IP:8080/v1`) acepta cualquier API key según la documentación, lo que supone un riesgo de seguridad si el teléfono está en una red no confiable.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_2e-3_mobile
- Motor qvb8 (GitHub): https://github.com/addiesam/qvb8
- Publicación I (Zenodo): doi:10.5281/zenodo.23815007 — Sam, Chi Ngai, *Certified L∞-Bounded Compression for AI Models* I
- Publicación II (Zenodo): doi:10.5281/zenodo.23816044 — Sam, Chi Ngai, *Certified L∞-Bounded Compression for AI Models* II
- Aplicación Android qvb8: paquete `com.addiesam.qvb8engine` (referenciado en la model card; no se proporciona enlace directo)
