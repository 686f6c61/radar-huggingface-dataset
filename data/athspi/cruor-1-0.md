# Athspi/cruor-1.0

## Resumen
cruor-1.0 (denominado en la model card como "trio") es un modelo de síntesis de voz (text-to-speech) multilingüe de pesos abiertos desarrollado por Athspi, obtenido mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3-TTS-12Hz-1.7B-Base. El modelo conserva los 10 idiomas nativos del modelo base (inglés, chino, alemán, español, francés, italiano, japonés, coreano, portugués y ruso) y añade cobertura de cinco idiomas adicionales de Asia del Sur y Oriente Medio: hindi, bengalí, tamil, telugu y árabe. En total, 15 idiomas entrenados activamente.

Con 1.928.677.440 parámetros (aproximadamente 1,7 mil millones para el componente talker más el tokenizador de voz de 12,5 Hz), el modelo genera audio mono a 24 kHz a partir de texto y permite clonación de voz según las etiquetas del repositorio. Su relevancia radica en que amplía el alcance lingüístico del base a idiomas habitualmente infrarrepresentados en sistemas TTS de pesos abiertos con un coste de entrenamiento muy reducido (una única GPU T4), manteniendo la licencia Apache 2.0.

El repositorio ocupa 4,5 GB, se publica en formato safetensors y está orientado a un pipeline text-to-speech. Es una opción interesante para desarrolladores que necesiten síntesis de voz multilingüe con clonación de voz y restricciones de coste, aunque su estado de publicación inicial (0 descargas, 0 likes) y la ausencia de métricas objetivas publicadas exigen validación propia antes de llevarlo a producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla la topología interna; el base es Qwen3-TTS con componente talker y tokenizador de voz de 12,5 Hz) |
| Parámetros totales | 1.928.677.440 aproximadamente (etiquetado como ~1,7B en la model card) |
| Parámetros activos | no disponible (no es un MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se listan cuantizaciones publicadas; pesos en safetensors sin cuantizar) |
| Idiomas soportados | en, hi, bn, ta, te, ar, zh, de, es, fr, it, ja, ko, pt, ru (15 activos: 10 nativos + 5 entrenados en cruor-1.0) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card identifica el modelo base como Qwen/Qwen3-TTS-12Hz-1.7B-Base (licencia Apache 2.0), sobre el que Athspi aplica un ajuste fino supervisado equilibrado en una única GPU T4. El modelo base emplea el esquema Qwen3-TTS, con un componente "talker" de ~1,7B parámetros acoplado a un tokenizador de voz a 12,5 Hz; el audio se emite a 24 kHz en mono.

El vocabulario del códec tiene 3072 tokens, con un ID máximo nativo de 2157. Los idiomas nativos ocupan una serie de IDs del códec (2050, 2053, 2054, 2055, 2058, 2061, 2064, 2069, 2070 y 2071) y los cinco idiomas nuevos se asignan a IDs personalizados (2200, 2201, 2202, 2203 y 2210). El modelo registra 75 idiomas en total: los 10 nativos más 65 IDs personalizados (2200–2264) preasignados en config.json y cruor_languages.json, inicializados a partir de la media de los 10 embeddings de idioma nativos para mantener compatibilidad hacia atrás en futuros checkpoints cruor 1.x. De esos 65, solo 5 se han entrenado realmente en cruor-1.0; el resto son "slots" de hoja de ruta sin entrenar. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si se utilizó RLHF o DPO.

## Capacidades
- Síntesis de voz multilingüe a partir de texto en 15 idiomas activos (inglés, hindi, bengalí, tamil, telugu, árabe, chino, alemán, español, francés, italiano, japonés, coreano, portugués y ruso).
- Generación de audio mono a 24 kHz.
- Clonación de voz (según la etiqueta "voice-cloning" del repositorio; la model card no detalla el flujo de uso).
- Registro de 75 idiomas en configuración (10 nativos + 65 IDs personalizados preasignados).
- Compatibilidad con la librería qwen-tts para inferencia.
- Capacidades de razonamiento, tool calling, agentes, visión o audio de entrada: no disponibles (se trata de un modelo TTS).

## Casos de uso
- Atención al cliente por voz en español y portugués: el modelo puede sintetizar respuestas en los idiomas nativos del base con audio a 24 kHz, adecuado para IVR y asistentes telefónicos; admite clonación de voz para personalizar la locución.
- Locución multilingüe para e-learning y audiolibros en hindi, bengalí, tamil, telugu y árabe: cubre cinco idiomas infrarrepresentados que el base no soporta, lo que permite una única tubería TTS para catálogos de contenido en Asia del Sur y Oriente Medio.
- Doblaje y localización de vídeo: generación de pistas de voz en 15 idiomas desde un mismo guion, con la posibilidad de clonar una voz de referencia para mantener coherencia entre idiomas (sujeto a las limitaciones de clonación no documentadas).
- Accesibilidad y lectores de pantalla: conversión de texto en castellano o inglés a voz natural para aplicaciones de lectura en dispositivos; el coste de 4,5 GB de pesos en safetensors permite despliegue local.
- Sistemas de megafonía e información pública en aeropuertos, hospitales o transporte: anuncios en árabe, hindi y lenguas indias junto con los idiomas europeos nativos, con una sola instancia del modelo.
- Prototipos de asistentes conversacionales con voz: integración como módulo TTS en pipelines de agentes donde ya se genera texto; la API qwen-tts y el formato safetensors facilitan el despliegue en Python.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en los 1.928.677.440 parámetros en safetensors, los pesos en fp16 ocupan aproximadamente 3,9 GB, pero no se publica una medición real de VRAM en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU T4 según la model card, lo que sugiere que la inferencia es viable en GPUs de gama de entrada con al menos varios GB de VRAM, aunque no se documentan requisitos específicos.
- ¿Cabe en consumer GPU? No confirmado por la información disponible; el entrenamiento en T4 (16 GB) indica que es plausible en GPUs consumer con VRAM suficiente, pero no hay cifras oficiales.
- Opciones de despliegue: la model card indica `pip install -U qwen-tts soundfile torch huggingface_hub`, por lo que el despliegue previsto es mediante la librería qwen-tts. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni comparativas publicadas en la información proporcionada. La siguiente tabla resume únicamente los datos disponibles del modelo frente a su base:

| Modelo | Parámetros | Idiomas activos | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cruor-1.0 | 1.928.677.440 | 15 | Apache 2.0 | safetensors | Hugging Face (Athspi/cruor-1.0) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,7B | 10 | Apache 2.0 | safetensors | Hugging Face (Qwen) |

No se identifican en la información proporcionada otros modelos TTS comparables de tamaños o categoría similares; los datos de benchmarks y comparativas de rendimiento se marcan como no disponibles.

## Limitaciones y advertencias
- El modelo registra 75 idiomas, pero solo 15 están entrenados activamente; los 65 IDs personalizados (2200–2264) son espacios reservados no entrenados y su uso puede producir salidas no válidas. No debe asumirse soporte de los idiomas solo por aparecer en config.json.
- No se han publicado benchmarks objetivos (MOS, WER, SIM de clonación), por lo que la calidad real de síntesis en los cinco idiomas nuevos no está validada más allá de las muestras de audio de hindi y árabe incluidas en la model card.
- La clonación de voz plantea riesgos de uso indebido (suplantación, fraude). La model card no detalla mecanismos de consentimiento ni salvaguardas, por lo que el despliegue en producción debe incorporar controles propios y cumplimiento normativo.
- No se documenta la composición del dataset de entrenamiento ni si hubo filtrado o mitigación de sesgos; pueden existir sesgos de acento, género o prosodia en los idiomas nuevos.
- Riesgo de alucinación y artefactos de pronunciación en textos fuera de dominio o con nombres propios, especialmente en los idiomas recién entrenados; no se publican métricas que cuantifiquen este riesgo.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios; conviene conservar los avisos de licencia del base Qwen y de cruor-1.0.
- El repositorio está recién publicado (0 descargas, 0 likes): no hay evidencia comunitaria de estabilidad ni de compatibilidad con versiones futuras de qwen-tts.
- No se documenta el comportamiento en textos muy largos ni límites de longitud de entrada; no usar como sustituto de un sistema con streaming o control de prosodia hasta validarlo.

## Enlaces
- Hugging Face: https://huggingface.co/Athspi/cruor-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Sitio web del autor: aiaudiotranslate.space
- Librería de inferencia mencionada: qwen-tts (instalable vía pip)
