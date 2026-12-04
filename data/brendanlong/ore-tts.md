# brendanlong/ore-tts

## Resumen

Órë TTS es un modelo de síntesis de voz (text-to-speech) derivado de Kokoro-82M mediante destilación selectiva. Lo desarrolla brendanlong y su objetivo es sustituir los componentes más lentos de Kokoro por versiones más pequeñas entrenadas para imitar el comportamiento del original, manteniendo los mismos fonemas, las mismas voces y los mismos nueve ajustes de idioma, pero con una velocidad de inferencia varias veces superior y sin el largo tiempo de compilación inicial.

Técnicamente no es un modelo completo en este repositorio: los ficheros publicados contienen únicamente las tres piezas reemplazadas (las capas de secuencia, el predictor de tono y energía y el decodificador). El codificador de texto ALBERT, las convoluciones del codificador de texto, el resto del predictor de duración y los paquetes de voces deben cargarse desde `hexgrad/Kokoro-82M`. El repositorio ocupa 0,5 GB y los pesos se distribuyen como checkpoints de PyTorch (`.pt`), no en safetensors ni GGUF.

La versión `v0.2` es el primer modelo completo según el autor, que lo marca explícitamente como trabajo en curso: no se ha realizado ninguna prueba de escucha formal ni entrenamiento adversario. Es relevante para quienes despliegan Kokoro en producción y necesitan reducir latencia y coste de cómputo sin cambiar de voces ni de pipeline de fonemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (base Kokoro-82M) con capas de secuencia ConvNeXt y decodificador estilo Vocos con iSTFT |
| Parametros totales | no disponible (el repo solo contiene las piezas sustituidas; el modelo completo depende de Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; trabaja por pasajes, no por ventana de contexto) |
| Tipos de cuantizacion | no disponible (solo checkpoints `.pt` en fp32/fp16 según se carguen) |
| Idiomas soportados | en (americano y britanico), es, fr, hi, it, ja, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (`.pt`), cargables con `torch.load(path, weights_only=True)` |

## Arquitectura y entrenamiento

Kokoro-82M es un modelo StyleTTS 2 con decodificador iSTFTNet. Órë TTS reemplaza tres bloques, cada uno entrenado para imitar al original con el resto del modelo congelado: (1) las seis capas LSTM bidireccionales (10,8 M de parámetros) pasan a bloques ConvNeXt pequeños (11,4 M); (2) el predictor de tono y energía pasa de normalización por instancia sobre la frase completa a normalización por capa sobre cada fotograma, lo que permite agrupar frases en lotes mediante padding; (3) el decodificador baja de 53 M a 19,5 M (anchura 512) o 12,3 M (anchura 384) parámetros, con bloques ConvNeXt a 80 fotogramas por segundo y una única STFT inversa.

El decodificador es de estilo Vocos con tres modificaciones: tres espectros cortos por fotograma (ventanas de 16,7 ms, n_fft 400, hop 100) en lugar de uno de 50 ms; una cabeza híbrida que suma al espectro de la red dos fuentes filtradas (la fuente armónica de Kokoro con senos en el tono y ocho sobretonos más ruido, y una fuente con armónicos hasta 11,5 kHz en fase); y pérdidas de fase (mel a siete resoluciones, STFT multirresolución, pérdida de fase sobre fasores unitarios y L1 sobre espectros complejos comprimidos). No se usó entrenamiento adversario.

Todos los datos de entrenamiento son audio generado por el propio Kokoro-82M, sin grabaciones humanas. El texto proviene de novelas inglesas de dominio público (Project Gutenberg) y de párrafos de Wikipedia (volcado del 1 de noviembre de 2023) en los ocho idiomas, convertidos a fonemas con el pipeline de optimized-kokoro. Los decodificadores `original-front` se entrenaron 150.000 pasos con unas 50 horas de audio de Kokoro en los nueve ajustes de idioma; los `distilled-front` se afinaron desde esos durante 100.000 pasos sobre 78 horas de audio.

## Capacidades

- Síntesis de voz a partir de texto en ocho idiomas (nueve ajustes contando inglés americano y británico).
- Reutiliza los paquetes de voces de Kokoro-82M, incluida `af_heart`, la voz sobre la que se ajustó el modelo.
- Misma representación de fonemas que Kokoro, por lo que es intercambiable en pipelines existentes que ya hagan la conversión texto-fonema.
- Inferencia por lotes con padding gracias a la normalización por fotograma del predictor de tono y energía.
- Dos anchuras de decodificador (512 y 384) para elegir entre calidad y coste.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Lectura por voz de artículos y documentación: el modelo convierte texto plano en audio con voces consistentes en ocho idiomas, adecuado para integrarse en un pipeline que ya use Kokoro y quiera reducir el tiempo de síntesis.
- Asistentes de voz de baja latencia: al sustituir el decodificador de 53 M por uno de 19,5 M o 12,3 M y eliminar la compilación larga, encaja en servicios interactivos donde el primer token de audio debe llegar rápido.
- Generación de audiolibros y pódcasts: la ventana de trabajo por pasajes y la posibilidad de agrupar frases en lotes permiten procesar lotes grandes de texto con una sola GPU.
- Accesibilidad y lectura de pantalla: síntesis local en el dispositivo o en servidor para convertir contenido web o de aplicaciones en voz, con licencia Apache 2.0 que facilita su inclusión en productos.
- Doblaje y localización de contenido: los nueve ajustes de idioma permiten generar pistas de voz en español, francés, italiano, portugués, hindi, japonés y chino desde el mismo modelo.
- Prototipado de interfaces conversacionales: al no requerir paquete pip todavía, se puede usar directamente con los checkpoints y el código de referencia para validar una experiencia de voz antes de invertir en infraestructura.
- Evaluación comparativa de decodificadores: las dos anchuras y las variantes `original-front` y `distilled-front` permiten medir el compromiso entre calidad y velocidad en un mismo pipeline.

## Benchmarks y rendimiento

La model card incluye una tabla de medidas de cada decodificador frente al decodificador original de Kokoro-82M sobre 180 pasajes retenidos (20 por ajuste de idioma), pero el contenido de la tabla quedó truncado en la información disponible. Los únicos datos citados son que una fase aleatoria puntúa aproximadamente 1,27 en el error de fase y que en todas las medidas, salvo la concordancia voiced/unvoiced, menor es mejor. No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un modelo de menos de 100 M de parámetros en total, la inferencia cabe holgadamente en GPUs de consumo, pero no se han publicado cifras.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería bastar.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: no hay paquete pip instalable; el código de referencia está en `brendanlong/kokoro` (rama `brendanlong/vocos-review`) y se está construyendo un worker de serving en `brendanlong/optimized-kokoro`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma que es "varias veces más rápido" que Kokoro-82M y que arranca sin compilación larga, pero no se proporcionan números concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Órë TTS (v0.2) | Piezas sustituidas: 11,4 M (capas) + 19,5 M o 12,3 M (decoder) | 8 | Apache 2.0 | `.pt` | Requiere Kokoro-82M para el resto del modelo |
| Kokoro-82M | 82 M | 8 | Apache 2.0 | `.pt` / safetensors | Modelo base; más lento y con compilación larga |
| StyleTTS 2 | no disponible | no disponible | no disponible | no disponible | Arquitectura en la que se basa Kokoro; referencia académica |
| Vocos | no disponible | no disponible | no disponible | no disponible | Decodificador neuronal en el que se inspira el decodificador de Órë |

No se dispone de datos de rendimiento comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Estado de trabajo en curso: el autor indica que no ha habido prueba de escucha formal ni entrenamiento adversario, por lo que la calidad percibida no está validada.
- No es un modelo autónomo: sin los ficheros de Kokoro-82M (ALBERT, convoluciones del codificador de texto, predictor de duración y paquetes de voces) no funciona.
- El repositorio solo contiene las piezas reemplazadas; el tamaño total del modelo en ejecución es mayor que los 0,5 GB del repo.
- Todos los datos de entrenamiento son audio sintético de Kokoro, por lo que hereda los sesgos y artefactos del modelo base.
- Riesgo de alucinación y errores de pronunciación en textos con nombres propios, siglas o dominios especializados, no evaluado.
- Sin paquete pip ni API estable: la rama `main` se mueve y conviene fijar una revisión con `revision=` para producción.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y procedencia de los componentes de Kokoro-82M que se cargan aparte.
- No hay soporte documentado de cuantización, lo que limita optimizaciones de despliegue en hardware restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brendanlong/ore-tts
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Código de referencia: https://github.com/brendanlong/kokoro (rama `brendanlong/vocos-review`)
- Worker de serving en construcción: https://github.com/brendanlong/optimized-kokoro
- Paper de Vocos: https://arxiv.org/abs/2306.00814
- Paper de StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper de iSTFTNet: https://arxiv.org/abs/2311.11545
- Referencia adicional citada en los tags: https://arxiv.org/abs/2610.06817
