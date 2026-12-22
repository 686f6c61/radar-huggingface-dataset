# listeningpost/chip-audio-phi-scrub-300m

## Resumen

`chip-audio-phi-scrub-300m` es un modelo de código abierto desarrollado por Listening Post para la eliminación (scrubbing) de identificadores PHI (Protected Health Information) directamente sobre la forma de onda de audio clínico en inglés, en entornos airgapped y on-premises. Se construye sobre el encoder causal Conformer `gemma4_audio` de `google/gemma-4-E2B-it`, del que conserva únicamente los pesos del encoder de audio (307,2 M de parámetros) y descarta los pesos del modelo de lenguaje, y le añade una cabeza `Gemma4FramePHIHead` con las tres capas superiores del Conformer descongeladas más una Conv1d ligera.

El modelo procesa audio mono a 16 kHz y emite, por cada trama de 40 ms (25 tramas por segundo), una probabilidad calibrada de presencia de PHI y una clasificación en seis categorías HIPAA (`NONE`, `NAME`, `DATE`, `ID`, `CONTACT`, `LOCATION/CLINICAL`). Su relevancia actual radica en que permite redactar identificadores sensibles en tiempo real (RTF 0,0116, aproximadamente 86× más rápido que el tiempo real en una Radeon 8060S con ROCm) sin enviar audio a la nube, con umbrales operativos bloqueados en validación y manifiestos de auditoría SHA-256 libres de PHI.

El entrenamiento se realizó íntegramente con tramos PHI sintéticos generados con SpeechT5 (x-vectors de CMU-Arctic) más voz clínica y general no-PHI de fuentes públicas; no se empleó PHI de pacientes reales en ningún momento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder causal Conformer (`gemma4_audio`) + cabeza `Gemma4FramePHIHead` (top-3 capas descongeladas + Conv1d) |
| Parámetros totales | 307,2 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por tramas causales de 40 ms) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`gemma4_frame_phi_head_v2_1.pt`, 166 MB) |
| Modelo base | `google/gemma-4-E2B-it` (solo encoder de audio) |
| Tarea (pipeline) | `audio-classification` |
| Entrada | PCM mono a 16 kHz, tramas de 40 ms, `output_proj_dims=1536` |
| Umbrales calibrados | `tau_95 = 0,1990` (95 % recall), `tau_99 = 0,0387` (99 % recall); ECE = 0,0188 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de audio causal Conformer de `google/gemma-4-E2B-it` como extractor de características: codifica el audio mono a 16 kHz en embeddings de trama de 40 ms con 25 tramas por segundo y dimensión de proyección 1536. Sobre esas representaciones se aplica `Gemma4FramePHIHead`, que combina las tres capas superiores del Conformer descongeladas con una cabeza Conv1d ligera que produce dos salidas: `phi_logits` (logit binario por trama, convertido a probabilidad calibrada `p_phi` mediante sigmoid) y `cat_logits` (seis clases HIPAA por trama). Los pesos del modelo de lenguaje se eliminan por completo de la VRAM, de modo que el artefacto final pesa 166 MB.

El entrenamiento utilizó exclusivamente tramos PHI sintéticos generados con SpeechT5 y x-vectors de CMU-Arctic (incluidos clips empalmados de voz humana más PHI sintético), junto con voz clínica y general no-PHI de `ekacare`, `Hani89` y `LibriSpeech`. No se empleó PHI de pacientes reales. La validación se realizó sobre clips disjuntos por hablante y entidad (167 clips), con umbrales bloqueados en validación y calibración de probabilidades (ECE 0,0188). La versión v2.1 descongela las tres capas superiores del Conformer respecto a la v2 con encoder congelado.

## Capacidades

- Detección binaria de PHI por trama de 40 ms con probabilidad calibrada (`p_phi`).
- Clasificación en seis categorías HIPAA: `NONE`, `NAME`, `DATE`, `ID`, `CONTACT`, `LOCATION/CLINICAL`.
- Redacción (scrubbing) de la forma de onda en una sola pasada, con enmascarado mediante tono, silencio o ruido rosa con rampa coseno.
- Generación de manifiestos de auditoría SHA-256 estrictamente libres de PHI.
- Ejecución airgapped y on-premises, sin dependencia de servicios externos.
- Procesamiento causal apto para flujo en tiempo real (RTF 0,0116, ~86× tiempo real).
- Operación con dos modos de conformidad: equilibrio (tau_95) y máximo recall (tau_99).
- Verificación semántica offline de tramos marcados mediante el modelo hermano `listeningpost/chip-audio-phi-verify-2b`.
- No soporta tool calling, agentes, visión ni otros idiomas distintos del inglés.

## Casos de uso

- Redacción de grabaciones clínicas antes de almacenarlas o compartirlas: el modelo detecta y enmascara identificadores HIPAA directamente sobre el waveform a 16 kHz, de modo que el audio resultante puede archivarse sin exponer nombres, fechas, identificadores o datos de contacto.
- Cumplimiento HIPAA en entornos airgapped: al ejecutarse on-premises sobre hardware controlado por el cliente y generar manifiestos SHA-256 sin PHI, encaja en infraestructuras hospitalarias que no permiten salida a la nube.
- Preprocesado para pipelines de ASR clínico: al redactar el audio antes de la transcripción, se reduce el riesgo de que un sistema ASR posterior almacene PHI en texto; el ataque de fuga con Whisper-small sobre 20 clips PHI arrojó 0/20 de fuga por clip y por token.
- Auditoría y trazabilidad de datos: los manifiestos SHA-256 permiten verificar qué tramos se redactaron y con qué umbral, facilitando revisiones de conformidad reproducibles.
- Telemedicina y grabación de consultas en tiempo real: el RTF de 0,0116 (~86× tiempo real) permite procesar flujos de audio en directo con margen amplio sobre una GPU de consumo.
- Filtrado previo en datasets de investigación clínica: antes de publicar o compartir corpus de audio médico, el modelo puede aplicarse como paso de desidentificación con umbral tau_99 para maximizar el recall.
- Detección de tramos sensibles para revisión humana: la clasificación en seis categorías HIPAA permite priorizar qué segmentos requieren inspección manual en lugar de revisar la grabación completa.

## Benchmarks y rendimiento

| Métrica | v1 Zero-Shot | v2 Frozen Encoder | chip-audio-phi-scrub-300m (v2.1 Top-3 Unfrozen) |
|---|---:|---:|---:|
| Recall / Specificity / F1 de trama en test (tau_95) | 100,0 % / 0,0 % / 0,234 | 92,0 % / 93,7 % / 0,791 (40 clips) | 89,9 % / 85,2 % / 0,696 (167 clips disjuntos por hablante y entidad) |
| Recall / Specificity en test (tau_99) | — | 98,4 % / 80,7 % | 97,3 % / 66,0 % |
| PR-AUC en validación / ECE en test | — | 0,9290 / 0,0240 | 0,8498 / 0,0188 |
| Precisión en 6 clases HIPAA (tramas PHI) | — | Sin entrenar | 61,74 % |
| Ataque de fuga PHI con Whisper-small (20 clips PHI) | — | 0/20 (0,0 %) | 0/20 (0,0 %) por clip y por token |
| Audio clínico humano real held-out (`ekacare`, 30 clips) | — | 75,73 % tiempo medio redactado | 5,87 % tiempo medio redactado (reducción 12,9×) |
| Auditoría de artefactos y manifiestos sin PHI (40 WAV) | — | PASSED (0 fugas) | PASSED (0 incidencias, 0 fugas, 0 omisiones) |
| Velocidad (Radeon 8060S ROCm) | RTF 0,3116 (3,2× RT) | RTF 0,0082 (122× RT) | RTF 0,0116 (~86× RT) |

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 166 MB; con el encoder de audio de 307,2 M de parámetros y activaciones de trama, la huella esperada es de aproximadamente 1-2 GB en precisión completa, aunque no se publica una cifra oficial (no disponible).
- GPU recomendadas: no se especifican modelos concretos; el benchmark publicado se ejecutó en una Radeon 8060S con ROCm.
- GPU de consumo: por el tamaño del modelo (307,2 M de parámetros, 166 MB de pesos), cabe previsiblemente en cualquier GPU de consumo moderna, aunque no se ha verificado en el material disponible.
- Opciones de despliegue: PyTorch con los scripts incluidos (`frame_head.py`, `v2_scrubber.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF 0,0116 (~86× tiempo real) en Radeon 8060S con ROCm; RTF 0,0082 (~122× tiempo real) en la versión v2 con encoder congelado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de redacción de PHI en audio. La propia model card compara únicamente versiones del mismo modelo (v1 zero-shot, v2 con encoder congelado y v2.1 con top-3 descongeladas), cuyos datos figuran en la tabla de benchmarks. Como referencia interna, existe el modelo hermano `listeningpost/chip-audio-phi-verify-2b` para verificación semántica offline de tramos marcados, pero no se ofrecen métricas comparativas entre ambos.

## Limitaciones y advertencias

- Todos los tramos PHI positivos del entrenamiento son sintéticos (SpeechT5 + CMU-Arctic); el recall sobre pacientes reales hablando PHI de forma continua no se ha medido.
- En 26 de 30 clips held-out de `ekacare` apareció al menos un falso positivo breve (5,87 % de tiempo medio redactado), por lo que se recomienda validar sobre audio real de cada sitio antes de producción.
- La precisión de clasificación en las seis categorías HIPAA es del 61,74 % en tramas PHI, insuficiente para etiquetado fino sin revisión.
- Solo soporta inglés; el uso con habla clínica en otros idiomas queda fuera de alcance.
- No debe usarse como certificación legal HIPAA autónoma sin validación específica del sitio.
- Riesgo de sobre-redacción en modo tau_99 (especificidad del 66,0 %), que puede eliminar contenido clínico no sensible.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan restricciones adicionales ni garantías de idoneidad clínica.
- No se han publicado datos de cuantización ni de despliegue en frameworks de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/chip-audio-phi-scrub-300m
- Modelo hermano de verificación: https://huggingface.co/listeningpost/chip-audio-phi-verify-2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset `ekacare/eka-medical-asr-evaluation-dataset`: https://huggingface.co/datasets/ekacare/eka-medical-asr-evaluation-dataset
- Dataset `Hani89/Synthetic-Medical-Speech-Dataset`: https://huggingface.co/datasets/Hani89/Synthetic-Medical-Speech-Dataset
- Dataset `openslr/librispeech_asr`: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset `vkatg/multimodal-phi-masking-benchmark`: https://huggingface.co/datasets/vkatg/multimodal-phi-masking-benchmark
- Dataset `gretelai/gretel-pii-masking-en-v1`: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset `Matthijs/cmu-arctic-xvectors`: https://huggingface.co/datasets/Matthijs/cmu-arctic-xvectors
