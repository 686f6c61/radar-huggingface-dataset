# addiesam/qvb8-mobile

## Resumen

qvb8-mobile es un conjunto de paquetes de modelos para ejecución en dispositivo (on-device) diseñados específicamente para el motor de inferencia qvb8, creado por el Dr. Addie Sam (Sam, Chi Ngai). Incluye dos packs cuantizados de modelos base de la familia Qwen3.5: uno de 0,8B parámetros (826 MB) y otro de 2B parámetros (1,97 GB), ambos con licencia Apache-2.0 y soporte para inglés, chino, japonés y coreano.

La propuesta técnica de qvb8 es un paradigma de compresión certificada: cada fila de pesos se codifica en una banda virtual con un error de reconstrucción acotado garantizado (|error| ≤ tau), de modo que los pesos no escapados llevan una certificación explícita de precisión. El kernel opera directamente sobre la representación comprimida mediante decodificación de identificadores al vuelo y productos punto factorizados, en lugar de expandir los pesos a fp16 denso.

El objetivo es ejecutar inferencia completamente offline en la CPU de un teléfono Android, incluyendo chat, un servidor de API compatible con OpenAI y traducción en tiempo real con ASR, traducción y TTS opcional. Es relevante porque demuestra una vía alternativa de cuantización con garantías formales de error, orientada a dispositivos de gama media sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen3.5); motor qvb8 con compresión certificada por filas |
| Parámetros totales | 0,8B (pack `qwen3.5-0.8b.qvbm`) y 2B (pack `qwen3.5-2b.qvbm`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | qvb8 (compresión certificada con cota L∞, parámetro tau configurable: 1e-3 y 2e-3) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | `.qvbm` (formato propietario del motor qvb8; no compatible con safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

Los packs se basan en los modelos Qwen3.5-0.8B y Qwen3.5-2B, desarrollados por el equipo Qwen con licencia Apache-2.0. Sobre esos modelos, qvb8 aplica un esquema de compresión certificada: cada fila de pesos se codifica en una banda virtual definida por `min_s = row_min + tau` y `tau_s = 2 * tau`, con identificadores calculados como `id = floor((w - row_min) / tau_s)`. Los pesos cuya reconstrucción superaría el umbral tau se almacenan como escapes exactos, de forma que todo peso no escapado garantiza |error| ≤ tau.

El kernel del motor qvb8 sigue la forma del propio pack (decodificación de identificadores al vuelo, producto punto factorizado, operaciones amigables con shift-add) en lugar de reconstruir los pesos a fp16 denso. El pack de 0,8B incluye un drafter DeepONet para decodificación especulativa, y el de 2B incorpora una cabeza MTP (multi-token prediction). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y chat conversacional multilingüe (inglés, chino, japonés y coreano).
- Razonamiento y respuesta a instrucciones heredados de los modelos base Qwen3.5.
- Traducción en tiempo real (listening-translation) con ASR offline, traducción y TTS opcional integrados en la app Android.
- Decodificación especulativa mediante drafter DeepONet y n-gram en el pack de 0,8B; cabeza MTP en el pack de 2B.
- Servidor de API compatible con OpenAI en la red local (`http://PHONE-IP:8080/v1`, cualquier API key), lo que permite usar el teléfono como backend de inferencia para otros dispositivos.
- Ejecución completamente offline en CPU de teléfono, sin dependencia de servicios en la nube.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR/TTS de la app.

## Casos de uso

- Traducción en tiempo real de clases o conferencias: el pack de 0,8B, con decodificación especulativa y ~22 tok/s en texto repetitivo, está pensado para subtítulos de conferencias y listening-translation con ASR offline en el propio teléfono.
- Asistente de chat offline en dispositivos sin conectividad: la app ejecuta el modelo íntegramente en CPU, útil en entornos sin red o con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Backend de inferencia local para gadgets: el servidor compatible con OpenAI en el puerto 8080 permite que otros dispositivos de la red local consuman el modelo con clientes estándar.
- Traducción de documentos o mensajes entre inglés, chino, japonés y coreano en movilidad: el pack de 2B ofrece mayor calidad de traducción a costa de una decodificación más lenta y ~2,3 GB de memoria de trabajo.
- Prototipado de aplicaciones Android con IA generativa: los packs se integran en la app qvb8 y permiten validar flujos de chat y traducción sin infraestructura de servidor.
- Evaluación de compresión certificada en producción: el esquema qvb8 con cota |error| ≤ tau permite estudiar el compromiso entre tamaño, velocidad y fidelidad numérica en hardware de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento en dispositivo:

| Métrica | Valor | Dispositivo |
|---|---|---|
| Lectura de memoria | ~12,6 GB/s desde 1 hilo | Redmi Note 12 5G (Snapdragon 4 Gen 1, Adreno 619) |
| Decodificación (2 hilos, núcleos rápidos) | 14,5 tok/s | mismo dispositivo |
| Decodificación (8 hilos) | 11,8 tok/s | mismo dispositivo |
| Decodificación especulativa (n-gram + DeepONet) | hasta ~22 tok/s en texto repetitivo | mismo dispositivo |
| Prompt | ~47,7 tok/s en CPU | mismo dispositivo |

## Requisitos de hardware

- Pack de 0,8B: 826 MB en disco; ejecutable en CPU de teléfono de gama media. En el Redmi Note 12 5G alcanza 14,5 tok/s con 2 hilos.
- Pack de 2B: 1,97 GB en disco y aproximadamente 2,3 GB de conjunto de trabajo en memoria.
- GPU: el autor recomienda CPU-only; en el dispositivo medido, Vulkan es más lento en prompt y copia el fichero del modelo a RAM. El dispositivo no dispone de runtime OpenCL.
- Configuración recomendada en teléfono de gama media: threads = auto (núcleos rápidos), GPU = off, spec = auto.
- Despliegue: exclusivamente mediante la app Android de qvb8 y el motor qvb8 (`github.com/addiesam/qvb8`). No es compatible con transformers, llama.cpp/GGUF ni SGLang.
- Latencia y throughput: ver tabla de benchmarks; la decodificación está limitada por ancho de banda de memoria (~12,6 GB/s desde 1 hilo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| qvb8-mobile (Qwen3.5-0.8B) | 0,8B | no disponible | `.qvbm` | Apache-2.0 | Solo motor qvb8 |
| qvb8-mobile (Qwen3.5-2B) | 2B | no disponible | `.qvbm` | Apache-2.0 | Solo motor qvb8 |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Apache-2.0 | Ecosistema estándar |
| Qwen3.5-2B (base) | 2B | no disponible | no disponible | Apache-2.0 | Ecosistema estándar |

No se dispone de datos de rendimiento comparativo frente a otras alternativas cuantizadas (por ejemplo, variantes GGUF de los mismos modelos base) en la información proporcionada.

## Limitaciones y advertencias

- Los packs solo funcionan con el motor qvb8: no cargan en transformers, llama.cpp/GGUF ni SGLang, lo que limita su portabilidad y el ecosistema de herramientas disponible.
- El formato `.qvbm` es propietario y no se documenta en la información disponible su especificación completa fuera del repositorio del motor.
- La cuantización introduce un error acotado por tau (1e-3 en el pack de 0,8B y 2e-3 en el de 2B); la fidelidad numérica depende de ese parámetro y de los pesos almacenados como escapes exactos.
- El pack de 2B requiere ~2,3 GB de memoria de trabajo, lo que puede ser restrictivo en teléfonos de gama baja.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluaciones de calidad en benchmarks estándar.
- El soporte multilingüe se limita a inglés, chino, japonés y coreano según las etiquetas del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del motor qvb8 y de la app Android condiciona la integración en producción.
- El rendimiento medido corresponde a un único dispositivo (Redmi Note 12 5G); no hay datos de otros hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/addiesam/qvb8-mobile
- Motor qvb8: https://github.com/addiesam/qvb8
- Artículo I (Zenodo): doi:10.5281/zenodo.23815007 — Sam, Chi Ngai, *Certified L∞-Bounded Compression for AI Models I*
- Artículo II (Zenodo): doi:10.5281/zenodo.23816044 — Sam, Chi Ngai, *Certified L∞-Bounded Compression for AI Models II*
