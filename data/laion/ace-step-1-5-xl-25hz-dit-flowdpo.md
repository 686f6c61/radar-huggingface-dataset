# laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO

## Resumen

ACE-Step 1.5 XL 25-Hz DiT Flow-DPO es un Diffusion Transformer de 4,17 mil millones de parámetros desarrollado por LAION para generación de música a partir de texto y de letras. Forma parte del ecosistema ACE-Step 1.5 de 25 Hz, en el que el modelo actúa como decodificador acústico: recibe tokens semánticos de audio a 25 Hz producidos por un LM compositor y los convierte en audio estéreo de 48 kHz.

El modelo parte de la base ACE-Step 1.5 XL y ha pasado por un currículo de entrenamiento en cuatro fases ejecutado en MareNostrum 5 (32 GPU NVIDIA H100): calentamiento de puentes LoRA, ajuste completo de parámetros sobre 151.624 canciones en 19 idiomas, pulido con las 10.000 pistas de mayor estética y una etapa final de Flow-DPO offline con adaptadores DoRA de rango 128. El resultado declarado por LAION es la mejor puntuación de estética en 497 géneros (3,412/5, +0,29 sobre la versión Vanilla XL) y la mayor limpieza en altas frecuencias (anti-hiss de 0,810, con -28,70 dB en la banda de 12–20 kHz) sin coste extra de inferencia.

Su relevancia inmediata radica en que combina cobertura multilingüe amplia (19 idiomas), reinterpetación vocal a canción completa y una licencia Apache-2.0 permisiva, lo que facilita su integración en productos de generación musical sin las restricciones habituales de los modelos de audio propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con acondicionamiento a 25 Hz y puente semántico (Stage2ConditioningBridge con detok_lora, TemporalDetokRefiner y FSQ6DBiGRUBridge) |
| Parametros totales | 4,17 mil millones (4,17B) en el DiT, más adaptadores DoRA r=128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en BF16) |
| Idiomas soportados | 19: en, de, fr, nl, es, pt, it, ru, pl, uk, ro, cs, el, zh, ja, ko, vi, th, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (DiT fusionado en BF16 + adaptador DoRA r=128 sin fusionar) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de 4,17B que opera sobre representaciones semánticas de audio a 25 Hz. El puente de acondicionamiento (Stage2ConditioningBridge) alinea los tokens semánticos del tokenizador de 25 Hz con el espacio latente del DiT mediante una combinación de LoRA de destokenización, un refinador temporal y un puente bi-GRU con cuantización FSQ de 6 dimensiones. El repositorio incluye el DiT fusionado en BF16 junto con el adaptador DoRA r=128 sin fusionar, lo que permite aplicar el ajuste de preferencias por separado.

El entrenamiento se organizó en cuatro etapas sobre MareNostrum 5 con 32 H100. La etapa 2B calentó los LoRA r=128 del puente sobre 151.624 canciones multilingües (50 % cover/reconstrucción a 25 Hz y 50 % text-to-music puro). La etapa 2C aplicó ajuste completo de parámetros con FSDP sobre los 4,17B en los 19 idiomas. La etapa 2D refinó durante 2,5 épocas con las 10.000 pistas de mayor estética (PQ de 7,93 a 8,24; estética de 3,12 a 3,39). La etapa 3 aplicó Flow-DPO offline con DoRA r=128 durante 2 épocas y 414 pasos. El texto de la model card disponible se corta en la descripción de esta etapa, por lo que no se detalla el número de pares generados ni la función de recompensa.

## Capacidades

- Generación de música a partir de texto (text-to-music) con prompts en 19 idiomas.
- Generación con letras y control de estructura vocal.
- Reinterpretación cover de voz a canción completa (vocal-to-full-song cover reinterpretation).
- Decodificación de tokens semánticos a 25 Hz hacia audio estéreo de 48 kHz.
- Reproducción de amplia cobertura de géneros: evaluación sobre 497 géneros según la métrica LAION CLAP2-M.
- Supresión agresiva de siseo en altas frecuencias (anti-hiss): -28,70 dB en la banda 12–20 kHz.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Generación de música de fondo para vídeo y publicidad: el modelo produce pistas completas de 76–78 s evaluadas en su benchmark, con control por prompt de género y estado de ánimo, lo que permite crear bandas sonoras bajo demanda sin licencias de terceros.
- Creación de covers vocales: la capacidad de reinterpretación vocal a canción completa permite tomar una voz o interpretación y reconstruir la producción instrumental alrededor, útil en estudios de remezclas y contenido para creadores.
- Localización musical multilingüe: con 19 idiomas soportados, un mismo producto puede generar variantes de una canción para mercados como alemán, japonés, coreano o árabe-griego sin cambiar de modelo.
- Prototipado rápido en producción musical: compositores pueden iterar sobre prompts y letras para obtener maquetas de alta fidelidad (48 kHz estéreo) antes de la grabación real, reduciendo el coste de preproducción.
- Publicación de audio bajo demanda en plataformas: al ser Apache-2.0, el modelo puede integrarse en servicios comerciales de generación musical sin restricciones de redistribución.
- Evaluación e investigación en audio generativo: el ecosistema incluye tokenizador, LM compositor y laboratorios de codec, lo que permite estudiar por separado las etapas de composición semántica y decodificación acústica.
- Generación de jingles y sintonías por género: la métrica de estética sobre 497 géneros indica capacidad de cubrir nichos concretos (jazz romántico, metal sinfónico, synth-pop de los 80, J-pop) con prompts específicos.

## Benchmarks y rendimiento

Evaluación sobre 28 canciones completas de 76–78 s (DE/EN/FR/NL × 7 géneros, semillas idénticas, `gs=7.0`, 60 pasos APG), con WAV estéreo de 48 kHz sin compresión:

| Modelo | AudioBox PQ ↑ | AudioBox CE ↑ | 497-Genre AES ↑ | Anti-Hiss ↑ | HF 12–20 kHz ↓ | Quiet SFM ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Stage-3 Offline Flow-DPO (DoRA r=128, este repo) | 8,203 | 7,559 | 3,412 | 0,810 | -28,70 dB | 0,239 |
| Stage-2D Gold Full-FT | 8,240 | 7,581 | 3,388 | 0,472 | -22,04 dB | 0,338 |
| Local 6c FINAL v2.1-L4 Full-FT | 8,127 | 7,452 | 3,203 | 0,526 | -24,73 dB | 0,340 |
| Vanilla ACE-Step 1.5 XL Base | 7,930 | 7,354 | 3,120 | 0,726 | -27,26 dB | 0,285 |

El modelo logra la mejor estética (3,412) y la mejor limpieza anti-hiss (0,810, con 4,6 veces menos potencia de siseo en 12–20 kHz que Stage-2D Gold y -1,44 dB más limpio que Vanilla XL). En calidad perceptual (PQ y CE) queda ligeramente por debajo de Stage-2D Gold (8,203 frente a 8,240 y 7,559 frente a 7,581). No se publican resultados de MMLU, HumanEval ni GSM8K por no ser modelos de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con el DiT de 4,17B en BF16, los pesos ocupan aproximadamente 8,34 GB; sumando el adaptador DoRA r=128, los descriptores y los búferes de activación, se debe prever del orden de 12–16 GB en BF16 para una inferencia cómoda. No se proporciona una tabla oficial de VRAM por cuantización.
- GPU recomendadas: H100 o A100 de 80 GB para el entrenamiento (se usaron 32 H100 en MareNostrum 5); para inferencia se puede usar una única GPU de 24 GB o superior.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090) siempre que el pipeline completo quepa en memoria; con 12 GB o menos sería necesario cuantizar, opción no documentada en la información disponible.
- Opciones de despliegue: el modelo está en formato safetensors y el modelo base está etiquetado como `acestep-v15-xl-base-diffusers`, lo que apunta a carga mediante diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de audio).
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación usó 60 pasos APG con `gs=7.0`, pero no se indica el tiempo de generación por canción.
- El repositorio ocupa 9,7 GB, lo que incluye pesos en BF16, adaptadores y muestras de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL DiT Flow-DPO (este repo) | 4,17B + DoRA r=128 | No disponible | AES 3,412 · PSQ 8,203 · Anti-Hiss 0,810 | Apache-2.0 | Hugging Face, LAION |
| ACE-Step 1.5 XL Base (modelo base) | 4,17B | No disponible | AES 3,120 · PQ 7,930 · Anti-Hiss 0,726 | Apache-2.0 | Hugging Face, ACE-Music |
| Stage-2D Gold Full-FT | 4,17B | No disponible | AES 3,388 · PQ 8,240 · Anti-Hiss 0,472 | No disponible | No disponible |
| Local 6c FINAL v2.1-L4 Full-FT | 4,17B | No disponible | AES 3,203 · PQ 8,127 · Anti-Hiss 0,526 | No disponible | No disponible |

Todos los modelos comparados pertenecen a la misma familia ACE-Step 1.5 XL y proceden de las mismas evaluaciones internas de LAION. No se dispone de comparaciones con modelos de audio propietarios (Suno, Udio) ni con otros modelos abiertos de música en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos: al ser un modelo generativo de audio, puede producir incoherencias de estructura musical, letra o instrumentación no solicitadas; los benchmarks publicados son del propio autor y se basan en 28 canciones, una muestra reducida.
- Sesgos: el entrenamiento incluye 151.624 canciones multilingües con una selección de las 10.000 de mayor estética, lo que puede sesgar la producción hacia estilos sobre-representados en ese subconjunto; no se detalla la composición étnica ni lingüística del dataset.
- Cobertura lingüística: aunque declara 19 idiomas, no se reportan métricas por idioma ni datos de calidad para idiomas con menos presencia (por ejemplo, checo, griego, tailandés o indonesio).
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución, pero conviene verificar que las métricas de evaluación (Meta AudioBox, LAION CLAP2-M) no impongan condiciones adicionales en productos derivados; su licencia no se indica en la información disponible.
- Dependencia del ecosistema: el modelo requiere el tokenizador semántico de 25 Hz y, en el flujo completo, el LM compositor de 4,19B; su uso fuera de ese ecosistema no está documentado.
- Longitud de contexto y duración máxima: no se especifica; las pruebas se hicieron con canciones de 76–78 s, por lo que no hay garantía de estabilidad en composiciones mucho más largas.
- Reproducibilidad: el Flow-DPO se entrenó con 414 pasos y 2 épocas, pero la descripción de la etapa 3 en la model card está cortada, lo que limita la reproducción exacta del procedimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-xl-base-diffusers
- Tokenizador semántico de 25 Hz: https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer
- LM compositor de 25 Hz (4,19B): https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B
- Space de demostración interactiva: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase
- Space de laboratorio de codec: https://huggingface.co/spaces/laion/acestep-15-25hz-codec-lab
- Muestras de audio (recurso del repositorio): https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO/resolve/main/samples/jazz_en__dpo_r128.mp3
- Paper, blog y repositorio de código: no disponibles en la información proporcionada.
