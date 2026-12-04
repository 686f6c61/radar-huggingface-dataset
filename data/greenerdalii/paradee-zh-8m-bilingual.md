# greenerdalii/paradee-zh-8m-bilingual

## Resumen

Paradee-zh es un modelo de síntesis de voz (text-to-speech) bilingüe de tan solo 7,885 millones de parámetros (7,885M) que genera audio a 24 kHz en mandarín, inglés y frases que mezclan ambos idiomas dentro de la misma oración (code-switching). Lo desarrolla el autor independiente greenerdalii como estudiante destilado de Kokoro-82M-v1.1-zh, partiendo de la arquitectura en dos mitades del proyecto Paradee. Su peso en formato ONNX int8 ocupa únicamente 8,46 MB, lo que lo convierte en una opción viable para despliegue en CPU y dispositivos de borde.

El modelo resuelve el problema de la síntesis bilingüe eficiente: la mayoría de sistemas TTS de calidad requieren GPU y decenas o cientos de millones de parámetros, mientras que Paradee-zh ofrece una huella mínima con una velocidad declarada de 35-37 veces tiempo real en un solo hilo de CPU. Está pensado para escenarios donde el coste computacional y el tamaño del binario son críticos, como asistentes embebidos o aplicaciones web del lado del cliente.

La relevancia actual reside en su combinación de licencia Apache-2.0, cuantización int8 con solo pesos cuantizados y soporte nativo de code-switching chino-inglés, una capacidad poco frecuente en modelos de este tamaño. No obstante, las cifras de rendimiento proceden del autor y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paradee de dos mitades (predictor de duraciones, F0, energía y fonemas + decodificador de audio), destilada de Kokoro-82M-v1.1-zh |
| Parametros totales | 7,885M (7.885M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 solo pesos (weight-only int8), ONNX opset 17 |
| Idiomas soportados | chino mandarín (zh) e inglés (en), incluido code-switching intra-oración |
| Licencia | Apache-2.0 (pesos y runtime) |
| Formato de pesos | ONNX (`paradee_int8.onnx`, 8.462.409 bytes) |
| Frecuencia de muestreo | 24 kHz mono, salida float32 |
| Vocabulario de entrada | 178 slots (171 símbolos) + velocidad + voz + ruido de excitación |
| Voces incluidas | `zf_023` (mandarín) y `af_heart` (inglés) |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

Paradee-zh sigue la arquitectura Paradee de dos mitades: una mitad textual predice duraciones, frecuencia fundamental (F0), energía y características fonéticas; la otra mitad, un decodificador, transforma esas representaciones en audio a 24 kHz. El modelo es un estudiante destilado de Kokoro-82M-v1.1-zh (82M de parámetros) y se apoya en la implementación Paradee-8M-v1.3 de sahilmahendrakar. La reducción de 82M a 7,885M parámetros se logra mediante destilación, manteniendo una similitud de hablante de 0,9445 frente al profesor según la métrica CAM++.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Sí indica que el modelo se evaluó sobre un conjunto held-out de 600 frases (200 en mandarín, 200 en inglés y 200 con code-switching) y que la cuantización es weight-only int8 sobre ONNX opset 17. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo TTS. Como innovación destacable, el runtime incluye modo tolerante ante tokens fuera de vocabulario (OOV), timestamps a nivel de palabra y streaming por frases con latencia de primera audio de aproximadamente 100-200 ms.

## Capacidades

- Síntesis de voz en mandarín e inglés con una sola voz por idioma (`zf_023` y `af_heart`).
- Code-switching intra-oración: la voz mandarín lee correctamente términos ingleses intercalados (por ejemplo, "este PR lo reviso por la tarde").
- Generación de audio a 24 kHz en formato float32 listo para reproducir.
- Streaming por frases mediante `tts.stream`, con primera audio en 100-200 ms.
- Timestamps a nivel de palabra con `tts.with_timestamps`.
- Síntesis directa desde fonemas (`synth_phonemes`) sin necesidad de G2P.
- Fonemización de texto (`phonemize`) para inspección o encadenamiento.
- Control de velocidad mediante el parámetro `speed`.
- Modo estricto ante OOV (lanza `OOVError`) y modo tolerante que registra lo descartado en `last_dropped`.
- No soporta clonación de voz, emociones, canto ni idiomas distintos de zh/en.

## Casos de uso

- Asistentes de voz embebidos en dispositivos de borde: el modelo cabe en 8,46 MB y corre a 35-37 veces tiempo real en un solo hilo de CPU, por lo que puede integrarse en routers, Raspberry Pi o wearables sin GPU.
- Síntesis en el navegador del lado del cliente: al ser ONNX int8, puede ejecutarse con onnxruntime-web y evitar enviar texto del usuario a un servidor, lo que reduce latencia y mejora la privacidad.
- Lectura de notificaciones y alertas en aplicaciones móviles: la generación por frases con streaming permite empezar a reproducir en 100-200 ms, adecuada para avisos cortos.
- Atención al cliente automatizada en chino con términos técnicos en inglés: el code-switching intra-oración evita que palabras como "API", "PR" o "latency" se pronuncien de forma incorrecta o se descarten.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para personas con discapacidad visual en entornos de bajos recursos, donde un TTS de 82M o basado en GPU sería inviable.
- Generación de audiolibros cortos o pódcast de formato breve: aunque la model card desaconseja audiolibros de formato largo, es apto para fragmentos de pocas frases con timestamps por palabra para subtitulado.
- Pruebas automatizadas de pipelines de voz: su naturaleza determinista (con semilla de ruido fija) y su API de fonemas facilitan la verificación en CI.

## Benchmarks y rendimiento

Datos declarados por el autor sobre el conjunto held-out de 600 frases (200 mandarín, 200 inglés, 200 code-switching). No verificados de forma independiente.

| Metrica | Valor | Conjunto / evaluador |
|---|---|---|
| CER mandarín (↓) | 8,49 % | held-out zh, Paraformer-zh |
| WER inglés (↓) | 3,31 % | held-out en, Whisper large-v3 |
| CER code-switching (↓) | 3,79 % | held-out mixto, Whisper large-v3 |
| Similitud de hablante vs profesor (↑) | 0,9445 | CAM++ |
| UTMOS22 zh (↑) | 3,57 | solo relativo |
| Velocidad en CPU | 35-37× tiempo real (1 hilo), 53-55× (2 hilos) | Apple M1 Pro, onnxruntime 1.30.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está diseñado para CPU. En GPU, el peso int8 de 8,46 MB ocupa una fracción despreciable de memoria.
- GPU recomendadas: no necesarias. Cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o inferior, y también en CPU sin aceleración.
- Opciones de despliegue: onnxruntime (Python, C++, C#, Java, web), onnxruntime-web para navegador, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: 35-37× tiempo real en un hilo de CPU (Apple M1 Pro); 53-55× con dos hilos. Primera audio en streaming en 100-200 ms.
- Almacenamiento: 8,46 MB para los pesos, más el tokenizador y spaCy `en_core_web_sm` para inglés.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / formato | Notas |
|---|---|---|---|---|---|
| Paradee-zh 8M (este) | 7,885M | zh, en (code-switching) | Apache-2.0 | ONNX int8, 24 kHz | Destilado de Kokoro-82M-zh; CPU-first |
| Kokoro-82M-v1.1-zh | 82M | zh, en | Apache-2.0 | safetensors/PyTorch | Profesor del que se destila; mayor calidad potencial, más pesado |
| Paradee-8M-v1.3 | ~8M | en | no disponible en la informacion | PyTorch | Base arquitectónica del estudiante; solo inglés |
| Piper (variantes zh/en) | variable (5-20M típico) | múltiples | MIT/GPL según voz | ONNX | Alternativa CPU-first ampliamente usada; sin code-switching nativo declarado |

La comparación con Piper es orientativa: la model card no ofrece una comparación directa con ese sistema. No se dispone de datos de benchmarks de Kokoro-82M-v1.1-zh ni de Paradee-8M-v1.3 en la información proporcionada para comparar cifras de CER/WER.

## Limitaciones y advertencias

- No apto para clonación de voz: solo incluye dos voces fijas (`zf_023` y `af_heart`).
- No soporta idiomas distintos de mandarín e inglés; el code-switching se limita a esos dos idiomas.
- No permite control emocional, de estilo ni canto.
- La model card desaconseja explícitamente el uso para audiolibros de formato largo; está pensado para frases o fragmentos breves.
- Las cifras de CER, WER, similitud de hablante y UTMOS proceden del autor y no están verificadas de forma independiente (`verified: false` en el model-index).
- La métrica UTMOS22 zh se declara "solo relativo", por lo que no debe compararse con valores absolutos de otros sistemas.
- Riesgo de alucinación o pronunciación incorrecta ante términos fuera de vocabulario; el modo estricto lanza `OOVError` y el tolerante descarta y registra, lo que puede alterar el texto leído.
- El modelo tiene solo 3 descargas y 0 likes en el momento de la ficha, lo que implica escasa validación por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener la atribución indicada en NOTICE y THIRD_PARTY_LICENSES.md.
- El repositorio figura con tamaño 0.0 GB, lo que puede indicar que los pesos no están alojados en el repo de Hugging Face o que la medición no está actualizada; conviene verificar la disponibilidad de `paradee_int8.onnx` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- Repositorio fuente y issues: https://github.com/green-dalii/paradee-zh
- Demo en navegador (guía ilustrada, 7 capítulos): https://green-dalii.github.io/paradee-zh/
- README en chino: https://github.com/green-dalii/paradee-zh/blob/main/README.zh-CN.md
- Documentación de usuario (quickstart, API, despliegue, FAQ): https://github.com/green-dalii/paradee-zh/tree/main/docs
- Benchmark público fijo (400 frases): https://github.com/green-dalii/paradee-zh/tree/main/release/benchmarks
- Manifiestos de números congelados (sha256): https://github.com/green-dalii/paradee-zh/tree/main/baseline
- Citación: https://github.com/green-dalii/paradee-zh/blob/main/CITATION.cff
- Modelo base (profesor): https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Modelo base arquitectónico: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Repositorio Paradee original: https://github.com/sahilmahendrakar/paradee
- Paper referenciado en los tags: arXiv:2610.06817 (no verificado en la información disponible)
