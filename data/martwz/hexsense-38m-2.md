# martwz/hexsense-38m

## Resumen

HexSense-38M es un modelo de lenguaje de 37,4 millones de parámetros diseñado específicamente para autocorrección y predicción de texto en teclados móviles. Lo desarrolla el proyecto Hex (autor martwz en Hugging Face) y constituye el motor de lenguaje que puntúa palabras candidatas en los límites de palabra mientras el usuario escribe, ejecutándose íntegramente en el dispositivo sin enviar datos a la nube. Esta versión es la conversión a GGUF del modelo original de iOS (`HexTypingLM-38M-v1`), pensada para su uso en Android mediante llama.cpp.

El modelo parte de una arquitectura Llama compacta con atención de consultas agrupadas (GQA), 12 capas y una ventana de entrenamiento de solo 256 tokens, de los cuales Hex emplea 32 en producción. Su relevancia radica en su tamaño mínimo (41 MB en cuantización Q8_0) y su enfoque en privacidad: toda la inferencia ocurre localmente, lo que lo hace adecuado para integración en teclados de terceros sin dependencias de red.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face; no se han publicado resultados de benchmarks de calidad lingüística ni de precisión de autocorrección en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama con grouped-query attention (GQA) |
| Parámetros totales | 37.365.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens entrenados; 32 tokens en uso en producción |
| Tipos de cuantización | Q8_0 y F16 (GGUF) |
| Idiomas soportados | en, es, fr, de, pt, it, pl, tr, nl, cs, sv, nb, hu, ro, ru, da |
| Licencia | MIT |
| Formato de pesos | GGUF (con `tokenizer.json` incluido) |

Detalles arquitectónicos: hidden 384, FFN 1024, 12 capas, 6 cabezas de atención y 2 cabezas KV (dimensión de cabeza 64), RMSNorm con eps 1e-5, RoPE θ 10.000, vocabulario de 48.128 entradas, embeddings atados y sin sesgos. Tokens especiales: BOS 0, EOS 1, PAD 2.

## Arquitectura y entrenamiento

El modelo es un transformer tipo Llama de 12 capas con atención GQA (relación 3:1 entre cabezas de consulta y cabezas KV), lo que reduce el coste de memoria de la caché KV en inferencia. Usa embeddings atados entre entrada y salida y no emplea sesgos en las capas lineales. La ventana de entrenamiento es de 256 tokens, aunque la aplicación real emplea solo 32, coherente con el caso de uso de puntuar candidatos en límites de palabra.

Los datos de entrenamiento provienen exclusivamente de fuentes permisivas: FineWeb, FineWeb-Edu, FineWeb-2, OpenAssistant (oasst1 y oasst2) y Aya Dataset. La model card no detalla el número total de tokens vistos, la composición exacta por idioma ni si se aplicaron fases de RLHF o DPO. El tokenizador es un BPE a nivel de byte con 47.868 merges y normalización NFC; el autor advierte que el campo `tokenizer.ggml.pre` del GGUF es un marcador `gpt2` y que debe tokenizarse con el `tokenizer.json` incluido, no con el pre-tokenizador propio de llama.cpp.

## Capacidades

- Puntuación de palabras candidatas en límites de palabra para autocorrección y predicción de tecleo.
- Generación de texto a nivel de palabra o fragmento corto (ventana de 32 tokens en uso).
- Soporte multilingüe limitado a los 16 idiomas declarados (inglés, español, francés, alemán, portugués, italiano, polaco, turco, neerlandés, checo, sueco, noruego bokmål, húngaro, rumano, ruso y danés).
- Inferencia en dispositivo sin conexión de red.
- Compatibilidad con llama.cpp y runtimes GGUF (incluido el ecosistema Android).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocorrección en teclados Android: el modelo puntúa las palabras candidatas en cada límite de palabra y el teclado selecciona la mejor opción; su tamaño de 41 MB en Q8_0 permite incluirlo en el APK sin descargas adicionales.
- Predicción de siguiente palabra en barra de sugerencias: con una ventana de 32 tokens, genera las tres primeras alternativas de forma local y con latencia mínima en CPU móvil.
- Teclados con privacidad estricta: al ejecutarse íntegramente en el dispositivo, encaja en aplicaciones de mensajería o sectores regulados donde no puede salir texto del terminal.
- Corrección multilingüe en un mismo teclado: los 16 idiomas declarados permiten cambiar de idioma sin descargar modelos adicionales, útil en usuarios bilingües.
- Filtrado de candidatos en sistemas de entrada de bajo consumo: la caché KV reducida por GQA y el contexto de 32 tokens mantienen el consumo de memoria y batería bajo en dispositivos de gama media.
- Prototipado e investigación en modelos de lenguaje para teclados: al ser MIT y de tamaño mínimo, sirve como base para experimentos de destilación o ajuste fino en tareas de puntuación léxica.
- Integración en pipelines de CI/CD para validar tokenización: el `tokenizer.json` incluido y la comprobación de paridad documentada permiten verificar conversiones GGUF en pruebas automatizadas.

## Benchmarks y rendimiento

La model card solo publica pruebas de paridad numérica frente a una referencia NumPy en fp16, sobre 32 contextos y 10 idiomas:

| GGUF | Top-1 | Solapamiento Top-5 | Máx. Δ absoluta ln P (top 100 de referencia) |
|---|---:|---:|---:|
| f16 | 32/32 | 160/160 | 0,0083 |
| Q8_0 | 30/32 | 147/160 | 0,4374 |

No se han publicado resultados de benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K ni métricas de autocorrección) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 41 MB para Q8_0 y 76 MB para F16, más la caché KV (mínima con 32 tokens y GQA).
- GPU recomendadas: no requiere GPU; está pensado para CPU de móvil. En escritorio funciona en cualquier CPU x86 o ARM.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en Raspberry Pi y dispositivos Android de gama media.
- Opciones de despliegue: llama.cpp, Ollama (con GGUF personalizado), bindings de llama.cpp para Android y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y el contexto de 32 tokens, se espera latencia de milisegundos en CPU móvil, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. A modo orientativo por tamaño y propósito, podrían considerarse modelos de teclado o de puntuación léxica de menos de 100 M de parámetros, pero no se han encontrado especificaciones verificables en la búsqueda para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| HexSense-38M | 37,4 M | 256 (32 en uso) | MIT | GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El contexto efectivo es de solo 32 tokens; no es adecuado para generación de texto largo, resumen ni diálogo multi-turno.
- El modelo está especializado en puntuación de palabras en teclados; su calidad fuera de ese dominio no está documentada.
- Riesgo de alucinación y de sugerencias incorrectas en palabras poco frecuentes, nombres propios y jerga, especialmente en idiomas con menos datos de entrenamiento.
- El autor advierte de una discrepancia de tokenización: el pre-tokenizador de llama.cpp no coincide con el del modelo, por lo que debe usarse el `tokenizer.json` incluido; ignorar esto degrada la paridad.
- La cuantización Q8_0 pierde paridad en 2 de 32 contextos (Top-1) y reduce el solapamiento Top-5 a 147/160; para máxima fidelidad debe usarse F16.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni evaluación de sesgos.
- No hay información sobre sesgos demográficos, toxicidad ni evaluación de seguridad; en producción conviene añadir filtros propios.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/martwz/hexsense-38m
- Pesos originales iOS (release): https://github.com/anomalyco/hex/releases/tag/ios-typing-lm-v1
- Herramientas de conversión y paridad: https://github.com/anomalyco/hex/tree/dev/tools/typinglm
- Repositorio del proyecto Hex: https://github.com/anomalyco/hex
