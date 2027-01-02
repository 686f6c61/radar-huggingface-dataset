# marimona/Irodori-TTS-v5-Small-PDD4-Continuation-CoreML

## Resumen

Irodori-TTS-v5-Small-PDD4-Continuation-CoreML es una conversión no oficial a Core ML de Irodori-TTS v5 Small, un sistema de síntesis de voz en japonés para iPhone y Mac. El paquete integra tres componentes: el modelo base de Aratako (Irodori-TTS-v5-Small-MF), la versión destilada en 4 pasos de DeNA (PDD, 4-step) y el decodificador ligero Semantic-DACVAE-Japanese-32dim-Distilled-Decoder de DeNA, que produce audio a 48 kHz. La conversión la firma marimona dentro del proyecto Mitama (aplicación de conversación con personajes) y su tamaño total es de aproximadamente 1,09 GB, con pesos mayoritariamente en INT8.

La característica distintiva frente a otras exportaciones Core ML del modelo es el soporte de "continuación": antes de sintetizar un fragmento, el modelo recibe el audio del fragmento anterior mediante el componente `context_kv_prefix`, de modo que un texto largo troceado en partes mantiene un tono de voz coherente. Está pensado para la inferencia en local en dispositivos Apple (iOS 18 o superior, macOS 15 o superior), sin necesidad de servidores de voz.

La información disponible corresponde a un repositorio recién publicado (0 descargas, 0 me gusta en Hugging Face) y la propia model card indica que la velocidad, el consumo de memoria y la temperatura en dispositivo móvil todavía no se han medido de forma rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con destilación de 4 pasos (PDD, probabilistic diffusion distillation) y decodificador DAC-VAE semántico; componentes auxiliares text_encoder, speaker_encoder y duration |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible; el fragmento de audio de referencia se trunca a los 20 segundos más recientes |
| Tipos de cuantización | pesos INT8 (DiT, text_encoder, speaker_encoder, duration, context_kv_*) y FP16 (decoder_compact_w128); componentes AudioSeal en FP32; tamaño total del paquete ~1,09 GB |
| Idiomas soportados | japonés (ja) |
| Licencia | mit-and-apache-2.0 (conditions por componente; ver NOTICE, THIRD_PARTY_NOTICES.md y LICENSES/) |
| Formato de pesos | Core ML (bundle con `manifest.json` y `provenance.json`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero en esta conversión: se trata de un pipeline formado por un DiT de síntesis de voz en japonés (Irodori-TTS v5 Small de Aratako) al que se le aplicó una destilación de difusión probabilística en 4 pasos por parte de DeNA (PDD-4step), unida a un decodificador DAC-VAE semántico de 32 dimensiones (w768, 48 kHz) también destilado por DeNA. Todos los módulos se convierten a Core ML en cuantización INT8, salvo el decodificador final en FP16.

La innovación clave de esta exportación es el módulo `context_kv_prefix`, que entrega al DiT las claves y valores del audio sintetizado previamente con la rotación posicional ya aplicada, de forma que puede concatenarse a continuación de la referencia sin modificar el cuerpo del DiT. La continuidad se consigue además con tres heurísticas: añadir 0,6 segundos de silencio latente (`silence_latent.f32`) tras la voz anterior, reservar 0,6 segundos de margen en la predicción de duración y recortar el silencio sobrante, y limitar el contexto auditivo a los últimos 20 segundos, descartando lo más antiguo junto con el texto. La model card no incluye detalles sobre el dataset de entrenamiento original, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés a 48 kHz con calidad de decodificador DAC-VAE.
- Clonación de voz (voice cloning) a partir de un audio de referencia (`samples/reference.wav`), incluido el encoder DAC-VAE y estadísticas de normalización.
- Continuación entre fragmentos: mantiene el tono y el timbre al trocear textos largos, mediante `context_kv_prefix`.
- Etiquetas de estilo limitadas: `[sigh]`, `<whisper>...</whisper>` y el estilo calculado `whisper`.
- Marca de agua electrónica con AudioSeal (`audioseal_generator` y `audioseal_detector`) para insertar y detectar trazas en el audio generado.
- Predicción de duración para ajustar la longitud del audio al texto.
- Ejecución local en iOS 18+ y macOS 15+ mediante paquete Swift y herramienta de línea de comandos.
- No soporta descripciones de estilo en lenguaje natural (Style caption).
- No soporta otros idiomas distintos del japonés.

## Casos de uso

- Aplicaciones de personaje conversacional en iOS: la app Mitama usa este paquete para dar voz a un personaje. La combinación de continuación y voz de referencia permite mantener la misma identidad vocal entre turnos y respuestas largas sin recargar el modelo.
- Lectura de artículos o libros largos en japonés en el dispositivo: el texto se divide en párrafos, se sintetiza cada uno con continuación del anterior y se limita el contexto a 20 segundos, con lo que se conserva el timbre a lo largo de capítulos completos sin memoria creciente.
- Accesibilidad y lectores de pantalla en Mac: la herramienta de línea de comandos (`IrodoriCLI read`) sintetiza texto a WAV a 48 kHz localmente, sin subir contenido a la nube, apto para usuarios con discapacidad visual o para escuchar borradores.
- Audiolibros autoeditados en japonés: el soporte de clips largos troceados con coherencia de tono reduce las discontinuidades audibles entre párrafos, uno de los defectos habituales de la síntesis por fragmentos.
- Prototipado de interfaces de voz en macOS antes de llevar la función a iOS: el paquete Swift permite probar el pipeline completo (referencia, duración, DiT, decodificador, marca de agua) en el escritorio.
- Aplicaciones de estudio o accesorios de voz para contenido en japonés: con la voz de referencia (sintética, generada con Irodori-TTS v4.1) se pueden generar locuciones de prueba con etiquetas de susurro o respiración.
- Verificación de contenido generado: el detector AudioSeal incluido permite auditar si un audio produce trazas de marca de agua del propio modelo, útil en flujos de comprobación de procedencia.

## Benchmarks y rendimiento

La única medición publicada en la información disponible es la consistencia entre fragmentos (2 voces, 6 respuestas, 5 semillas, 130 puntos de unión, medido en Mac):

| Métrica de diferencia entre fragmentos | Síntesis separada | Con continuación |
|---|---:|---:|
| Tono (altura) | 1,21 semitonos | 0,98 semitonos |
| Timbre | 4,59 dB | 4,10 dB |
| Volumen | 0,78 dB | 0,91 dB |
| Velocidad de habla | 25,7 % | 27,7 % |

La continuación mejora la consistencia de tono y timbre y empeora ligeramente volumen y velocidad. No se han publicado otros resultados de benchmarks (WER, MOS, CER ni comparativas) en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: aproximadamente 1,09 GB en disco; los pesos se cargan en memoria en INT8 salvo el decodificador en FP16 y AudioSeal en FP32. No se ha publicado la VRAM ni la memoria unificada consumida en ejecución.
- Dispositivos verificados: iPhone 16 (ejecución dentro de la app). La model card advierte que velocidad, calor y memoria de esta versión no se han medido aún de forma rigurosa.
- Sistemas soportados: iOS 18 o posterior y macOS 15 o posterior. No se ha probado en Mac con procesador Intel.
- No requiere GPU discreta: al ser Core ML, se apoya en Neural Engine, GPU o CPU del dispositivo Apple según la partición que aplique el runtime.
- Despliegue: paquete Swift `mitamworks/irodori-v5-continuation-coreml` y herramienta `IrodoriCLI` para Mac. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje sino un pipeline de TTS convertido a Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD4-Continuation-CoreML (marimona) | TTS japonés Core ML, con continuación | no disponible (~1,09 GB de pesos) | referencia de hasta 20 s | mit-and-apache-2.0 | Hugging Face (conversión comunitaria) |
| Aratako/Irodori-TTS-v5-Small-MF | TTS japonés original | no disponible | no disponible | licencia del modelo base | Hugging Face |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | TTS japonés destilado en 4 pasos | no disponible | no disponible | no disponible | Hugging Face |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | Decodificador DAC-VAE japonés 48 kHz | no disponible | n/a | no disponible | Hugging Face |

Las cifras de rendimiento comparativas entre estas alternativas no están publicadas en la información disponible; la única diferencia documentada es el propio mecanismo de continuación que añade esta conversión.

## Limitaciones y advertencias

- No admite indicaciones de estilo en lenguaje natural; el control se limita a las etiquetas `whisper` y `[sigh]` y a las etiquetas `<whisper>...</whisper>`.
- Solo sintetiza en japonés.
- La coherencia entre fragmentos es parcial: el volumen varía un 0,91 dB y la velocidad un 27,7 % entre fragmentos según las mediciones del autor, por encima de la síntesis separada en esos dos aspectos.
- El contexto auditivo se recorta a los 20 segundos más recientes, por lo que los fragmentos antiguos dejan de influir en la voz.
- Exigencia ética: no clonar voces de actores de doblaje o personajes públicos sin su consentimiento explícito, ni generar audio engañoso o desinformación (condición tomada del modelo base de Aratako).
- Es una conversión comunitaria no oficial: no hay garantía de soporte por parte de Aratako, DeNA ni Apple.
- Los archivos de aviso de licencia (NOTICE, THIRD_PARTY_NOTICES.md y LICENSES/) deben mantenerse al redistribuir; la licencia no es una única MIT o Apache-2.0, sino una combinación por componente.
- No se han medido formalmente el rendimiento, el consumo térmico ni la memoria en iPhone; la única ejecución conocida es en iPhone 16 dentro de la app.
- Los pesos INT8 pueden degradar la calidad percibida respecto a las versiones en punto flotante del modelo base; no hay evaluación objetiva publicada.
- Riesgo de alucinación por analogía con modelos de lenguaje no aplicable; el riesgo real del modelo es la generación de voces no consentidas o semejantes a personas reales.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/marimona/Irodori-TTS-v5-Small-PDD4-Continuation-CoreML
- Licencia y avisos de terceros: https://huggingface.co/marimona/Irodori-TTS-v5-Small-PDD4-Continuation-CoreML/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Modelo destilado 4 pasos (DeNA): https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Decodificador DAC-VAE (DeNA): https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Repositorio de código Swift y CLI: https://github.com/mitamaworks/irodori-v5-continuation-coreml
- Muestra de audio de referencia: https://huggingface.co/marimona/Irodori-TTS-v5-Small-PDD4-Continuation-CoreML/resolve/main/samples/reference.wav
