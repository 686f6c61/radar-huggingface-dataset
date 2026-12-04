# JYP2024/vpc2026-timing-attacker

## Resumen

El modelo `vpc2026-timing-attacker` es un atacante de verificación de hablante basado en la duración de los fonemas, desarrollado por JYP2024 en el contexto de la VoicePrivacy Challenge 2026. Su función no es la generación de texto ni de voz, sino evaluar hasta qué punto la duración temporal de los fonemas de una locución permite identificar al hablante, incluso cuando el contenido lingüístico ha sido anonimizado. Se trata, por tanto, de una herramienta de evaluación de privacidad, no de un modelo de propósito general.

Técnicamente es un ECAPA-TDNN que opera sobre la secuencia de fonemas de una locución, donde cada fonema se representa por su duración extraída mediante alineamiento forzado con Montreal Forced Aligner. La arquitectura sigue el trabajo de N. Tomashenko et al., "Analysis of speech temporal dynamics in the context of speaker verification and voice anonymization" (ICASSP 2025). El repositorio contiene cinco variantes entrenadas para distintos idiomas y pistas del desafío: `libri` (Track 1, LibriSpeech train-clean-360, 921 hablantes, 69 fonemas), `en` (Track 2 inglés, MLS, 3930 hablantes, 69 fonemas), `de` (Track 2 alemán, MLS, 176 hablantes, 52 fonemas), `es` (Track 2 español, MLS, 86 hablantes, 42 fonemas) y `fr` (Track 2 francés, MLS, 142 hablantes, 43 fonemas).

El modelo es relevante para investigadores en privacidad de la voz porque demuestra un canal de fuga de información biométrica que no depende del contenido acústico espectral ni del texto: únicamente del ritmo y la duración fonética. Cualquier sistema de anonimización de voz que preserve las duraciones originales puede ser vulnerable a este atacante, por lo que sirve como referencia para medir la robustez de dichos sistemas. El tamaño del repositorio es de 0,4 GB y los pesos se distribuyen en formato safetensors sin el clasificador de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN sobre secuencia de duraciones de fonemas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de fonemas de una locucion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | Ingles, aleman, espanol, frances (segun variantes) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (con model.json por variante) |

## Arquitectura y entrenamiento

El modelo es un ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time-Delay Neural Network) adaptado para operar sobre una secuencia unidimensional de duraciones de fonemas en lugar de sobre tramas acústicas. La entrada se obtiene mediante alineamiento forzado con Montreal Forced Aligner: para cada locución se extrae la secuencia de fonemas y la duración de cada uno, y esa secuencia temporal es la que consume la red. El inventario de fonemas depende del modelo MFA empleado: `english_us_arpa` (69 fonemas) para las variantes `libri` y `en`, `german_mfa` (52), `spanish_mfa` (42) y `french_mfa` (43).

El entrenamiento se realizó con datos de LibriSpeech train-clean-360 (921 hablantes) para la variante `libri` de Track 1, y con los subconjuntos `train_english` (3930 hablantes), `train_german` (176), `train_spanish` (86) y `train_french` (142) del corpus MLS para las variantes de Track 2. Cada directorio incluye `model.safetensors` con los pesos sin el clasificador de entrenamiento y `model.json` con el inventario de fonemas y la procedencia de los datos. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los corpus citados, ni sobre el uso de RLHF o DPO (no aplicables a una tarea de verificación de hablante).

## Capacidades

- Verificación de hablante a partir exclusivamente de la secuencia de duraciones de fonemas de una locución.
- Extracción de embeddings de hablante sobre representaciones temporales (duraciones), no sobre características espectrales.
- Evaluación de la fuga de información biométrica en sistemas de anonimización de voz que preservan las duraciones fonéticas.
- Soporte multilingüe limitado a las cuatro variantes entrenadas: inglés, alemán, español y francés.
- Integración con el pipeline de evaluación de la VoicePrivacy Challenge 2026 (`evaluation/privacy/timing_attacker`).
- No soporta generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso: es un clasificador/verificador, no un modelo generativo.
- No dispone de modo thinking ni de capacidades de agente.

## Casos de uso

- Evaluación de sistemas de anonimización de voz: se emplea como atacante de referencia para medir si un sistema anonimizador filtra información del hablante a través de las duraciones fonéticas; si el atacante acierta por encima del azar, el sistema no protege ese canal.
- Auditoría de privacidad en pipelines de voz: integrado en el repositorio de la VoicePrivacy Challenge 2026, permite ejecutar una prueba estandarizada de fuga temporal sobre locuciones anonimizadas antes de desplegar un sistema en producción.
- Investigación en verificación de hablante: sirve para estudiar cuánta información de identidad reside en la dinámica temporal del habla, separándola de la información espectral.
- Análisis comparativo de corpus: con las variantes `en`, `de`, `es` y `fr` se puede comparar la cantidad de información de hablante contenida en las duraciones fonéticas entre idiomas y entre conjuntos de datos (LibriSpeech frente a MLS).
- Desarrollo de contramedidas: los resultados del atacante guían el diseño de anonimizadores que modifiquen o normalicen las duraciones fonéticas, no solo el timbre.
- Reproducción de resultados de investigación: permite replicar los experimentos del artículo de Tomashenko et al. (ICASSP 2025) sobre dinámica temporal y anonimización de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de referencia del repositorio de la VoicePrivacy Challenge 2026, pero no incluye cifras de EER ni de accuracy en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,4 GB, por lo que cada variante es de tamaño reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el procesamiento por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors` y `model.json`; el pipeline completo requiere Montreal Forced Aligner para extraer las duraciones de fonemas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste dominante en producción será el alineamiento forzado con MFA, no la inferencia del ECAPA-TDNN.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vpc2026-timing-attacker` (este) | Verificacion de hablante por duraciones de fonemas | no disponible | no aplica | CC-BY-4.0 | Hugging Face |
| ECAPA-TDNN estandar (SpeechBrain) | Verificacion de hablante sobre espectrogramas | ~20M (referencia tipica) | no aplica | Apache-2.0 | Hugging Face / GitHub |
| Atacantes de VoicePrivacy Challenge (semantic, spectral) | Evaluacion de fuga de informacion en anonimizacion | no disponible | no aplica | segun edicion | GitHub del desafio |

La comparativa directa con modelos de la misma categoría (atacantes de privacidad de la VoicePrivacy Challenge) no está disponible en la información proporcionada. La diferencia clave frente a un ECAPA-TDNN convencional es que este modelo consume duraciones de fonemas en lugar de tramas acústicas, lo que lo convierte en una prueba específica del canal temporal.

## Limitaciones y advertencias

- Es un modelo de evaluación de privacidad, no un modelo generativo: no debe emplearse para tareas de texto, código o visión.
- Depende críticamente de Montreal Forced Aligner y de los modelos MFA por idioma; errores de alineamiento degradan la calidad de las duraciones y, por tanto, la fiabilidad del atacante.
- Cobertura lingüística limitada a inglés, alemán, español y francés; no hay variantes para otros idiomas.
- Los conjuntos de entrenamiento tienen tamaños muy dispares (921, 3930, 176, 86 y 142 hablantes), lo que puede introducir sesgos de rendimiento entre variantes e idiomas.
- Riesgo de sobreajuste en las variantes con pocos hablantes (`es` con 86 y `fr` con 142), lo que puede inflar o desinflar artificialmente las métricas de privacidad.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible calibrar su poder discriminativo sin ejecutar la evaluación del repositorio.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo está pensado para investigación en privacidad; su uso para identificar hablantes reales plantea riesgos éticos y legales según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JYP2024/vpc2026-timing-attacker
- Repositorio de la VoicePrivacy Challenge 2026: https://github.com/JunyiPeng00/Voice-Privacy-Challenge-2026 (ruta `evaluation/privacy/timing_attacker`)
- Articulo de referencia: N. Tomashenko et al., "Analysis of speech temporal dynamics in the context of speaker verification and voice anonymization", ICASSP 2025 (enlace no disponible en la informacion proporcionada)
- Montreal Forced Aligner: no disponible en la informacion proporcionada
