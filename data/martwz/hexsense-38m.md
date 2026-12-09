# martwz/HexSense-38M

## Resumen

HexSense-38M es un modelo de lenguaje de 37,4 millones de parámetros desarrollado por martwz, concebido específicamente como motor de autocorrección y predicción de texto para el teclado de la aplicación Hex. No es un modelo conversacional de propósito general: su función es puntuar candidatos de palabras en los límites de palabra mientras el usuario escribe, ejecutándose íntegramente en el dispositivo (móvil Android o iOS) sin enviar datos a la nube. Los pesos publicados son la conversión a GGUF del modelo fp16 original de la versión iOS (`HexTypingLM-38M-v1`), extraídos del paquete Core ML y convertidos con llama.cpp.

Arquitectura Llama con atención de consultas agrupadas (GQA), 12 capas, dimensión oculta 384, FFN de 1024 y vocabulario de 48.128 tokens con embeddings atados. El contexto de entrenamiento es de 256 tokens, aunque en producción Hex emplea una ventana de 32 tokens. El modelo soporta 17 idiomas europeos y se distribuye bajo licencia MIT en dos cuantizaciones GGUF (f16 y Q8_0), con un tamaño de repositorio de 0,1 GB.

Su relevancia reside en el nicho: demuestra que un transformer de menos de 40M de parámetros puede realizar corrección tipográfica multilingüe de baja latencia en hardware móvil, con verificación de paridad frente a una referencia NumPy fp16 y sin dependencia de servicios externos. Es un caso de estudio útil para quienes diseñan modelos on-device de dominio estrecho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama con grouped-query attention (GQA) |
| Parámetros totales | 37.365.120 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens entrenados; 32 tokens en uso por Hex |
| Tipos de cuantización | f16 y Q8_0 (GGUF) |
| Idiomas soportados | en, es, fr, de, pt, it, pl, tr, nl, cs, sv, nb, hu, ro, ru, da |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el recuento de parámetros) |

Detalles arquitectónicos adicionales: hidden 384, FFN 1024, 12 capas, 6 cabezas de atención y 2 cabezas KV (head dim 64), RMSNorm con eps 1e-5, RoPE con theta 10.000, vocabulario de 48.128, embeddings atados y sin sesgos. Tokenizador BPE a nivel de byte con 47.868 merges, normalización NFC y patrón de división `'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+`. Tokens especiales: BOS 0, EOS 1, PAD 2.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama, denso y de pequeña escala, con atención de consultas agrupadas para reducir el coste de la caché KV en inferencia móvil. La ventana de 32 tokens que usa Hex en producción está muy por debajo del contexto de entrenamiento de 256, lo que sugiere un diseño orientado a latencia mínima en cada pulsación de tecla más que a comprensión de documentos largos.

Los datos de entrenamiento proceden exclusivamente de fuentes permisivas: FineWeb, FineWeb-Edu, FineWeb-2, OpenAssistant (oasst1 y oasst2) y el dataset Aya. El autor remite a `LICENSES.md` para el listado completo de licencias. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición porcentual del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovación técnica más allá del pipeline de conversión desde Core ML a GGUF y la verificación de paridad numérica frente a una referencia NumPy fp16.

## Capacidades

- Puntuación de candidatos de palabras en los límites de palabra, orientada a autocorrección y predicción de texto en teclados.
- Modelado de lenguaje causal de dominio estrecho (texto corto, contexto de decenas de tokens).
- Multilingüe en 17 idiomas europeos: inglés, español, francés, alemán, portugués, italiano, polaco, turco, neerlandés, checo, sueco, noruego bokmål, húngaro, rumano, ruso y danés.
- Inferencia on-device sin conexión, sin envío de datos a servidores.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue servido.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocorrección en teclados móviles: el modelo puntúa candidatos en cada límite de palabra con una ventana de 32 tokens, lo que permite corregir errores tipográficos con latencia de milisegundos en el propio teléfono.
- Predicción de siguiente palabra en apps de mensajería: dado el contexto inmediato de la frase, ordena las sugerencias de la barra de predicción sin salir del dispositivo.
- Escritura asistida en aplicaciones de notas: integrado como motor local, sugiere correcciones ortográficas y de concordancia en 17 idiomas sin requerir conexión.
- Procesamiento de texto sensible con privacidad estricta: al no enviar datos fuera del dispositivo, encaja en entornos sanitarios, legales o corporativos donde el texto no puede salir del terminal.
- Filtrado y priorización de candidatos en sistemas de entrada personalizados: sirve como componente de ranking de bajo coste dentro de un pipeline mayor de IME (input method editor).
- Prototipado e investigación en modelos on-device: con 37M de parámetros y formatos f16/Q8_0, es un banco de pruebas económico para estudiar cuantización, paridad numérica y latencia en hardware móvil.
- Corrección multilingüe en aplicaciones educativas: ayuda a estudiantes a detectar errores de escritura en su lengua materna o en lenguas extranjeras del conjunto soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta una verificación de paridad frente a una referencia NumPy fp16 sobre 32 contextos en 10 idiomas:

| GGUF | Top-1 | Solapamiento Top-5 | Máx. Δ absoluto ln P (top 100 de referencia) |
|---|---:|---:|---:|
| f16 | 32/32 | 160/160 | 0,0083 |
| Q8_0 | 30/32 | 147/160 | 0,4374 |

La cuantización Q8_0 introduce una degradación medible (2 contextos con distinto Top-1 y 13 de 160 solapamientos Top-5 perdidos), relevante si la precisión de ranking es crítica.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en f16 (76,5 MB de pesos) y unos 41,4 MB en Q8_0; la caché KV para 32 tokens es despreciable.
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU móvil (ARM) y ejecución on-device.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en Raspberry Pi y teléfonos de gama media.
- Opciones de despliegue: llama.cpp (versión usada en la conversión: commit `458681e1d5d4a29a1463c4732e03226cf384b997`), Ollama y cualquier runtime compatible con GGUF. Para tokenizar correctamente hay que usar `tokenizer.json` incluido, no el pre-tokenizador de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia por token debería situarse en el rango de microsegundos a pocos milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas comparables en la información proporcionada. A modo orientativo de categoría (modelos de menos de 100M para tareas on-device), las alternativas habituales serían TinyLlama-1.1B (mucho mayor), SmolLM-135M o modelos de corrección tipo GECToR, pero no se han contrastado sus cifras con las de HexSense-38M.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| HexSense-38M | 37,4M | 256 (32 en uso) | MIT | Autocorrección de teclado on-device |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: no es adecuado para generación de texto abierta, razonamiento, código ni diálogo; su entrenamiento y evaluación están orientados a puntuar candidatos de palabras.
- Contexto efectivo de 32 tokens en producción: no maneja documentos, conversaciones multi-turno ni instrucciones largas.
- La cuantización Q8_0 degrada la paridad (30/32 Top-1, 147/160 Top-5), por lo que en aplicaciones sensibles al ranking conviene usar f16.
- El tokenizador del GGUF declara un pre-tokenizador `gpt2` de marcador de posición que no coincide con el de llama.cpp; tokenizar con el runtime nativo produce resultados incorrectos. Hay que usar `tokenizer.json`.
- Riesgo de alucinación y de sugerencias erróneas inherente a cualquier modelo de lenguaje pequeño; en un teclado, esto se traduce en correcciones incorrectas que el usuario debe poder rechazar.
- Sesgos: no se documentan evaluaciones de sesgo ni de robustez; el corpus (FineWeb, OpenAssistant, Aya) puede arrastrar sesgos de sus fuentes.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar `LICENSES.md` para las obligaciones de las fuentes de datos.
- Sin soporte de tool calling, agentes ni multimodalidad; no debe evaluarse con expectativas de modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martwz/HexSense-38M
- Release de los pesos fp16 originales (iOS): https://github.com/anomalyco/hex/releases/tag/ios-typing-lm-v1
- Herramientas de conversión y verificación de paridad: https://github.com/anomalyco/hex/tree/dev/tools/typinglm
- Listado de licencias de datos: `LICENSES.md` en el repositorio del modelo
