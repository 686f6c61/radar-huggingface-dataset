# acidsound/korean-tts-nano-1m

## Resumen

Korean TTS Nano 1M es un modelo de síntesis de voz (text-to-speech) en coreano desarrollado por el usuario acidsound, publicado en Hugging Face con el identificador `acidsound/korean-tts-nano-1m`. Su rasgo diferencial es que se distribuye como un único fichero WebAssembly (`nano1m_<voice>_simd128.wasm`) de 1,43 MB comprimido con Brotli-q11, sin importaciones externas, que se ejecuta íntegramente en navegador o en el edge sin servidor ni runtime adicional. Incorpora cuatro voces preentrenadas (dos femeninas y dos masculinas, con F0 entre 96 y 249 Hz), un motor G2P coreano y un vocoder GAN multi-stream.

La arquitectura es un transformer acústico denominado LoopedNanoAcousticV2 (1,21 millones de parámetros) que comparte encoder y decoder en cuatro bucles, seguido de un postnet no causal y de un vocoder MS-Wavehax de cuatro streams con 138 mil parámetros y cuantización W8. El modelo sintetiza audio a 24 kHz en modo streaming con un lookahead de 53,3 ms. El repositorio ocupa 0,2 GB e incluye checkpoints, ficheros WASM, muestras de audio y scripts de evaluación.

Su relevancia radica en hacer viable TTS neuronal en coreano dentro del navegador con latencia muy baja (TTFA p95 de 26,7 a 28,0 ms en Node.js con SIMD128 y un solo hilo; 38 a 41 ms en el flujo completo de demo) y ratio de tiempo real de 0,13 a 0,20, un perfil poco habitual para modelos con parámetros entrenables en lugar de plantillas o concatenación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopedNanoAcousticV2 (encoder/decoder compartido en 4 bucles, transformer acústico) + postnet no causal + vocoder GAN MS-Wavehax de 4 streams |
| Parametros totales | Aproximadamente 1,35 M (1,21 M del modelo acústico + 138 K del vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por fonemas; no gestiona contexto de texto en el sentido de un LLM) |
| Tipos de cuantizacion | Peso W8 en los ficheros WASM; checkpoints PyTorch en punto flotante (no se especifica precisión) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | WebAssembly SIMD128 (.wasm) cuantizado W8; checkpoints PyTorch (.pt) para entrenamiento |
| Tamano del despliegue | 1.436.613 a 1.436.939 bytes por voz (Brotli-q11); 1.685.605 bytes en bruto |
| Frecuencia de muestreo | 24 kHz, hop 256 |
| Voces | 4 (voice5_scholar 211 Hz, voice1_guide 249 Hz, voice4_adventurer 138 Hz, voice7_wizard 96 Hz) |

## Arquitectura y entrenamiento

El pipeline se divide en tres capas. La capa externa de JavaScript (`ko_frontend.js`) realiza normalización de texto (números, unidades, palabras extranjeras, diccionario personalizado), segmentación en frases y expansión de abreviaturas. La capa C++17 compilada a WASM SIMD128 ejecuta la descomposición en jamo, las reglas fonológicas básicas (enlace, nasalización, palatalización, inserción de ㄴ), el modelo LoopedNanoAcoustic, un regulador de longitud y el vocoder MS-Wavehax con una salida PCM a 24 kHz. La tercera capa corresponde a los artefactos de entrenamiento y evaluación.

El modelo acústico consta de 1,21 millones de parámetros y usa pesos W8. El vocoder MS-Wavehax (138.280 parámetros) utiliza un prior conjugado de Poisson para armónicos y ruido, entrenado con pérdidas MPD, MRD, feature matching y GAN sobre mel de 80 y 160 bandas, con EMA. Se conoce un checkpoint de backbone preentrenado para cuatro voces (`checkpoints/pretrain_4spk_best.pt`) y un vocoder GAN universal (`checkpoints/stage1b_4spk_ema.pt`) que cubre el rango de F0 de 96 a 249 Hz.

El entrenamiento y los ajustes posteriores se documentan en términos de evaluación más que de composición del dataset. Las notas indican una auditoría de 133 frases reales que detectó dos fonemas sin gradiente en el entrenamiento original (28: yae/ㅒ y 40: we/ㅞ, con gradient=0) y debilidades en secuencias 구어체 ㅈ/ㅉ/ㅊ + ㅛ/ㅠ, 연음 de ㅢ/ㅖ, consonantes tensas raras y límites de acrónimos en inglés. La corrección se abordó en dos vías: reglas G2P (ㅢ→ㅣ, ㅖ→ㅔ, ㅛ→ㅗ, ㅠ→ㅜ tras ㅈ/ㅉ/ㅊ y separación por espacio tras acrónimos) y un ajuste del decoder/postnet con CTC sobre 2.268 emisiones de 24 kHz, un adaptador de voz separado con el decoder original congelado y self-replay de salida completa, preservando los embeddings de las 51 fonemas existentes (delta máximo 0,0) y el timbre (similitud WavLM de 0,99543). No se indica el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en coreano con cobertura de las 53 fonemas del alfabeto coreano, incluidas yae (ㅒ) y we (ㅞ).
- Cuatro voces diferenciadas con rangos de F0 de 96 a 249 Hz y estilos de registro (scholar, guide, adventurer, wizard).
- Conversión grafema a fonema (G2P) en coreano con reglas de pronunciación estándar (ley estándar de pronunciación, artículo 5 para ㅈ/ㅉ/ㅊ seguido de ㅛ/ㅠ).
- Normalización de texto: números, unidades, palabras extranjeras, dialectos y diccionario personalizado.
- Streaming de audio con lookahead de 53,3 ms y fundido de salida de 15 ms; chunk de 4 hops.
- Silencios de cola normalizados de forma uniforme (117,3 ms) y regulación de longitud condicional para terminaciones cortas, largas e interrogativas.
- Expansión de acrónimos en inglés con inserción de espacio antes de partículas coreanas.
- Ejecución en navegador y edge sin servidor: fichero único, `imports: 0`, sin SharedArrayBuffer, sin COOP/COEP y sin dependencias de Rust.
- Adaptación a voces nuevas mediante `add-voice` con 300 emisiones (14,6 minutos) y 600 pasos (62,4 s de preprocesado incluido), alcanzando similitud de voz WavLM de 0,9432.
- Proporciona texturización de voz para guiones de dialog y lectura de texto en coreano.

## Casos de uso

- Síntesis en navegador sin backend: la demo integra el `.wasm` directamente en una etiqueta del navegador y reproduce texto coreano en el cliente con TTFA de 38 a 41 ms, sin solicitudes de red hacia un servicio de voz.
- Asistentes de voz en aplicaciones web o extensiones: al comprimirse en menos de 1,44 MB por voz, el modelo cabe en el presupuesto de carga inicial de una PWA y permite respuestas habladas a consultas del usuario sin despliegue de infraestructura.
- Lectura de contenido dinámico en aplicaciones educativas en coreano: el frontend normaliza números y unidades, el G2P resuelve pronunciaciones irregulares y la regulación de longitud ajusta la duración de las terminaciones interrogativas y exclamativas.
- Generación de audiolibros o resúmenes hablados por lotes en el borde: la ejecución sin runtime permite integrar el modelo en funciones edge (por ejemplo, Cloudflare Workers o entornos WASM compatibles) para convertir notificaciones en audio sin invocar servicios de TTS externos.
- Doblaje y creación de contenido en coreano con cuatro personajes: las cuatro voces preentrenadas (`voice5_scholar`, `voice1_guide`, `voice4_adventurer`, `voice7_wizard`) permiten guiones de diálogo con cambios de registro sin entrenar modelos nuevos.
- Clonación ligera de voz para un único hablante: el flujo `add-voice` adapta una voz nueva con 14,6 minutos de audio en 62,4 s y conserva una similitud WavLM de 0,9432, útil en prototipos de accesibilidad o lectura personalizada.
- Lectura en voz alta de interfaces y mensajes en aplicaciones de accesibilidad: el modelo funciona en el cliente a 24 kHz, lo que evita latencias de red y protege los textos del usuario al no salir del navegador.
- Sistemas embebidos compatibles con WASM en el edge: el fichero con `imports: 0` y SIMD128 puede ejecutarse en entornos deterministas donde no se permite red ni Java, para avisos y locuciones cortas en coreano.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el conjunto eval_missing30 (Fixed-22, auditoría de 133 frases). Se presentan los datos por voz tal como aparecen en la fuente.

| Voz | F0 | Fixed-22 PER | Fixed-22 kocer CER | Fixed-22 KOMOS | Contraste armónico 4-8 kHz | PER audit-133 |
|---|---:|---:|---:|---:|---:|---:|
| voice5_scholar | 211 Hz | 3,52 % | 2,90 % | 4,037 | 17,0 dB | 4,25 % |
| voice1_guide | 249 Hz | 4,25 % | 2,61 % | 4,167 | 17,0 dB | 4,42 % |
| voice4_adventurer | 138 Hz | 3,14 % | 4,06 % | 3,820 | 16,4 dB | 4,52 % |
| voice7_wizard | 96 Hz | 4,14 % | 3,51 % | 3,512 | 16,1 dB | 4,55 % |
| Media de 4 voces | 96-249 Hz | 3,76 % | 3,27 % | 3,884 | 16,6 dB | 4,44 % |

Métricas de recuperación de fonemas ausentes (`eval_missing30`, yae y we):

| Voz | yae exactitud (antes → después) | yae PER (antes → después) | we exactitud (antes → después) | we PER (antes → después) |
|---|---:|---:|---:|---:|
| voice5_scholar | 0,0 % → 55,6 % | 13,32 % → 5,25 % | 0,0 % → 40,0 % | 14,36 % → 11,17 % |
| voice1_guide | 0,0 % → 55,6 % | 19,29 % → 8,19 % | 10,0 % → 35,0 % | 18,83 % → 13,50 % |
| voice4_adventurer | 0,0 % → 61,1 % | 13,27 % → 5,48 % | 5,0 % → 40,0 % | 16,25 % → 11,87 % |
| voice7_wizard | 0,0 % → 50,0 % | 12,46 % → 5,46 % | 10,0 % → 75,0 % | 13,96 % → 10,36 % |
| Media | 0,00 % → 55,56 % | 14,58 % → 6,10 % | 6,25 % → 47,50 % | 15,85 % → 11,72 % |

Métricas de ejecución publicadas:

| Métrica | Valor |
|---|---|
| TTFA p95 (Node.js, SIMD128, un hilo) | 26,7 a 28,0 ms |
| RTF p95 (Node.js, SIMD128, un hilo) | 0,1310 a 0,1317 |
| TTFA p95 en demo completa | 38 a 41 ms |
| RTF p95 en demo completa | 0,20 |
| Normalización de silencio final | 117,3 ms uniforme |
| Suelo de silencio final | inferior a -110 dB |
| Similitud WavLM para voz nueva (`add-voice`) | 0,9432 |
| Fixed-22 PER para voz nueva | 6,53 % |
| KOMOS para voz nueva | 3,611 |

No se han publicado resultados de benchmarks en la información disponible comparando con modelos como MMS-TTS o VITS en un mismo conjunto.

## Requisitos de hardware

- No requiere GPU: el modelo se ejecuta en CPU con instrucciones SIMD128 a través de WebAssembly.
- Navegador compatible con WASM SIMD128 (Chrome, Firefox, Edge y Safari en versiones recientes) para la demo de navegador.
- Edge computing o contenedores con Node.js 18 o superior: el autor mide TTFA p95 de 26,7 a 28,0 ms y RTF p95 de 0,13 en Node.js con un solo hilo y SIMD128.
- Memoria: no se documenta consumo de memoria; el WASM bruto ocupa 1,685.605 bytes y el repo completo 0,2 GB (incluye checkpoints y muestras).
- Despliegue: no se citan vLLM, Ollama, llama.cpp ni TGI; la única vía documentada es el fichero WASM con su frontend JavaScript y, para entrenamiento o adaptación, los checkpoints PyTorch.
- No se recomienda ningún modelo de GPU específico (A100, H100, RTX 4090, etc.): el modelo no usa GPU para inferencia según la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Distribución | Notas |
|---|---|---|---|---|---|
| `acidsound/korean-tts-nano-1m` | ~1,35 M | No disponible | No disponible | WASM SIMD128 (1,43 MB Brotli) y checkpoints PyTorch | Solo coreano, 4 voces, streaming, ejecución en navegador |
| MMS-TTS (coreano, Meta) | No disponible | No aplica | CC-BY-NC 4.0 (habitual en la familia) | PyTorch / ONNX | No es streaming de navegador y requiere runtime Python o servidor |
| VITS (coreano, múltiples implementaciones) | 10-40 M típicamente | No aplica | Varía según implementación | PyTorch y exportaciones | Mayor tamaño y latencia que exige backend; no redistribuido como WASM |
| Piper (coreano) | No disponible | No aplica | GPL-3.0 (habitual) | ONNX y binarios nativos | Orientado a CPU y escritorio, no a navegador con WASM |

No se han publicado resultados de benchmarks en la información disponible para comparar de forma directa estos modelos con Korean TTS Nano 1M.

## Limitaciones y advertencias

- Licencia no indicada: la model card no declara licencia y el campo de licencia en Hugging Face figura como no disponible; no se puede asumir uso comercial sin confirmación del autor.
- Un solo idioma: el modelo solo sintetiza coreano; no se documenta soporte de otros idiomas a pesar de la normalización de acrónimos en inglés.
- Fonemas escasos aún mejorables: la recuperación de yae y we alcanza solo 50-75 % de exactitud por voz, con PER de entorno al 5-14 %, muy por encima de la media de las 53 fonemas.
- Riesgo de pronunciación incorrecta en casos lingüísticos raros: las notas del autor identifican debilidades históricas en consonantes tensas, 받침 y secuencias 구어체, parcialmente corregidas por reglas G2P, pero no hay evaluación fuera de los conjuntos citados.
- Sin contexto de texto largo: el modelo trabaja por frase tras segmentación en el frontend; no gestiona diálogo, referencias o texto sin puntuación.
- Evaluación limitada: los números provienen de conjuntos reducidos (Fixed-22, 133 frases, 30 frases de fonemas ausentes) definidos por el autor; no hay comparación con estándares externos de ASR o MOS humano.
- Advertencia sobre la model card: las secciones de decisiones de diseño y licencia están parcialmente redactadas en la instantánea; el modelo se actualizó el 2026-12-31 con las mejoras v3 y v5, por lo que el comportamiento depende de la versión del `.wasm` descargada.
- Restricciones de despliegue: la ejecución en navegador exige SIMD128, lo que excluye navegadores antiguos o entornos sin esa extensión; no se documentan limitaciones de seguridad ni de privacidad del procesamiento en cliente.

## Enlaces

- Hugging Face: https://huggingface.co/acidsound/korean-tts-nano-1m
- Ficheros WASM del repositorio: `wasm/nano1m_voice5_simd128.wasm`, `wasm/nano1m_voice1_guide_simd128.wasm`, `wasm/nano1m_voice4_adventurer_simd128.wasm`, `wasm/nano1m_voice7_wizard_simd128.wasm`
- Checkpoints: `checkpoints/pretrain_4spk_best.pt`, `checkpoints/stage1b_4spk_ema.pt`, `checkpoints/stage1b_4spk.pt`
- Informes de evaluación: `reports/missing_phoneme_recovery_report.md`, `reports/missing_phoneme_recovery_metrics.json`
- Muestras de audio: `samples/v3/`, `samples/missing_phonemes_1to1/`
- Demo y frontend: `demo/ko_frontend.js`
- Fuentes del modelo y G2P: `src/g2p.py`, `src/stage34/nano1m_core.cpp`
- Paper, blog y repositorio externo: no disponible en la información proporcionada.
