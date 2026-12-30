# mmahdi-sz/shenava-rizeh-v1.6-conversational

## Resumen

Shenava Rizeh v1.6 Conversational es un modelo de reconocimiento automático del habla (ASR) en persa, desarrollado por el usuario de Hugging Face mmahdi-sz como un fine-tune conversacional del modelo base Reza2kn/Shenava-Rizeh-v1.6. Se basa en una arquitectura Zipformer2 RNN-T (transducer) de 59,59 millones de parámetros, orientada a la transcripción de voz espontánea y conversacional en persa (farsi), un dominio donde los modelos ASR persas suelen degradarse notablemente frente al habla formal o de locutor de noticias. El modelo se distribuye en formato cuantizado de 4 bits (.tzf de 34,62 MB) junto con exportaciones int8 listas para sherpa-onnx, lo que lo hace apto para inferencia offline en dispositivo.

La relevancia del modelo radica en su relación calidad-tamaño: el autor reporta una reducción del 25,1 % relativa en WER estricto frente al modelo base sobre 760 clips conversacionales reales de 74 fuentes no vistas, manteniéndose por debajo de la marca del 16 % de WER con un fichero de menos de 35 MB. El entrenamiento se realizó sobre la partición oficial de entrenamiento de 40,4 h del dataset mmahdi-sz/persian-conversational-asr (versión v0.1-45h), e incluye técnicas de merging layerwise (Uni-Merge) y cuantización con QAT y congelación de escalas.

El modelo está publicado bajo licencia GPL-3.0, lo que condiciona su uso comercial, y soporta los idiomas persa y inglés según los metadatos del repositorio, con el foco funcional puesto en el reconocimiento de habla persa conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer) |
| Parametros totales | 59,59 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (.tzf, 34,62 MB), int8 (exportacion sherpa-onnx) |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | .tzf (tinyasr, int4), exportaciones sherpa-onnx (ONNX, int8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2 RNN-T (transducer) de 59,59 millones de parámetros, la misma familia arquitectónica que el modelo base Reza2kn/Shenava-Rizeh-v1.6. El autor indica el uso de técnicas de cuantización con QAT (quantization-aware training), congelación de escalas de cuantización (scale freezing, en línea con Nagel et al., ICML 2022) validada experimentalmente en cinco de cinco pruebas, y un proceso de merging en FP32 por capas denominado Uni-Merge. La model card describe también una ablación controlada de cinco escenarios de entrenamiento (S1 a S5), de los cuales solo S1 y S3 resultaron ganadores, así como un "Merge Lab" con 34 merges en FP32 que dio lugar a dos candidatos: la versión conversacional y una versión equilibrada.

El entrenamiento se llevó a cabo sobre la partición oficial de entrenamiento de 40,4 h del dataset mmahdi-sz/persian-conversational-asr, en su versión v0.1-45h, compuesto por clips conversacionales y de un solo hablante. La model card menciona además la evaluación de estrategias de decodificación con un modelo de lenguaje KenLM 4-grama de Wikipedia, corrección de ZWNJ (medio espacio persa) y hotwords, así como preprocesadores de eliminación de ruido. No se detalla en la información proporcionada el uso de RLHF o DPO (no aplica habitualmente a modelos ASR no generativos).

## Capacidades

- Reconocimiento automático del habla en persa conversacional, orientado a mensajes de voz espontáneos grabados con micrófonos móviles.
- Transducción en streaming / offline mediante la arquitectura RNN-T (transducer), apta para decodificación incremental.
- Soporte de decodificación con modelo de lenguaje externo (KenLM 4-grama de Wikipedia) y corrección de medio espacio (ZWNJ).
- Soporte de hotwords (palabras clave) para favorecer vocabulario específico durante la decodificación.
- Cuantización a 4 bits (.tzf) y exportación a int8 para ONNX/sherpa-onnx, orientadas a inferencia en dispositivo.
- Evaluación con métricas WER y CER, incluyendo variantes estricta y "unificada" para normalizar diferencias de ortografía persa.
- Multilingüe según metadatos (fa, en), aunque el foco funcional documentado es el reconocimiento de voz en persa.
- No dispone de capacidades de generación de texto, razonamiento, visión ni tool calling, al ser un modelo puramente ASR.

## Casos de uso

- Transcripción de nota de voz de mensajería móvil: el modelo transforma mensajes de voz cortos, informales y con ruido de micrófono en texto persa, un dominio donde los ASR persas suelen fallar; su tamaño de 34,6 MB permite integrarlo directamente en la aplicación cliente.
- Dictado offline en aplicaciones de escritorio y móviles: la exportación int8 para sherpa-onnx permite ejecutar el reconocimiento en CPU sin conectividad ni envío de audio a servidores, con el peso reducido de 59,59 M de parámetros.
- Subtitulado de podcasts conversacionales persas: la ventana de contexto del RNN-T y la decodificación con KenLM 4-grama permiten reconocer conversaciones con turnos rápidos y solapamientos que los modelos formales no resuelven bien.
- Asistentes de voz en dispositivos embebidos o de bajo consumo: la cuantización int4 (.tzf) y el formato ONNX lo hacen viable en hardware sin GPU dedicada, siempre que se respete la licencia GPL-3.0.
- Transcripción de grabaciones de atención al cliente: el modelo puede usarse en un pipeline interno para convertir llamadas en texto persa, con posterior postproceso de ZWNJ y corrección ortográfica.
- Evaluación comparativa de motores ASR persas: el autor publica tablas comparativas de 12 modelos sobre los mismos splits, por lo que este modelo sirve como referencia reproducible en bancos de pruebas propios.
- Pipeline de accesibilidad para contenido audiovisual persa: generación de transcripciones para vídeos y audios con habla coloquial sin necesidad de infraestructura en la nube.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (resultados no verificados por un tercero).

| Dataset | Metrica | Valor |
|---|---|---|
| Persian Conversational ASR (test, 760 clips / 74 fuentes no vistas) | Strict WER (%), con LM 4-grama de Wiki | 15,36 |
| Persian Conversational ASR (test, 760 clips / 74 fuentes no vistas) | Unified Persian WER (%), con LM 4-grama de Wiki | 14,58 |
| Persian Conversational ASR (test, 760 clips / 74 fuentes no vistas) | Strict CER (%), con LM 4-grama de Wiki | 4,39 |
| Persian Conversational ASR (test, 760 clips / 74 fuentes no vistas) | Strict WER (%), sherpa-onnx int8, sin LM | 15,42 |
| FLEURS (fa_ir, subconjunto de 250 clips) | Strict WER (%), con LM 4-grama de Wiki | 13,95 |
| FLEURS (fa_ir, subconjunto de 250 clips) | Unified Persian WER (%), con LM 4-grama de Wiki | 13,24 |

La model card afirma además una mejora relativa del 25,1 % frente a Shenava-Rizeh-v1.6 base (de 20,52 % a 15,36 % en WER estricto) y del 38,9 % frente a Shenava v4 (115 M) en el set conversacional, así como una comparación favorable frente a modelos Whisper fine-tuneados de 764-809 M parámetros. Estos valores comparativos se citan tal como aparecen en la información proporcionada y no están verificados externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (59,59 M de parámetros, fichero int4 de 34,62 MB) se trata de un modelo diseñado para ejecución en dispositivo y CPU.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: no se indican modelos concretos; el enfoque del modelo es la inferencia offline en CPU mediante sherpa-onnx y el formato .tzf de tinyasr.
- Opciones de despliegue: tinyasr (formato .tzf int4), sherpa-onnx (exportación ONNX int8), con soporte de decodificación KenLM 4-grama y hotwords. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava Rizeh v1.6 Conversational (este modelo) | 59,59 M | ASR persa conversacional (Zipformer2 RNN-T) | no disponible | GPL-3.0 | Hugging Face (mmahdi-sz) |
| Reza2kn/Shenava-Rizeh-v1.6 (base) | 59,59 M | ASR persa general | no disponible | no disponible en la informacion | Hugging Face (Reza2kn) |
| Shenava v4 | 115 M | ASR persa general | no disponible | no disponible en la informacion | citado en la model card, sin ID confirmado |
| Whisper fine-tuneado (764-809 M) | 764-809 M | ASR multilingue fine-tuneado a persa | no disponible | no disponible en la informacion | citado en la model card sin identificadores |

La model card reporta que este modelo supera al base y a Shenava v4 en el conjunto conversacional, y que rinde por encima de modelos Whisper fine-tuneados de 764-809 M parámetros en mensajes de voz reales. No se dispone en la información proporcionada de resultados numéricos por modelo para construir una comparativa completa.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft y puede resultar incompatible con productos propietarios; debe revisarse antes de uso comercial.
- El foco es el persa conversacional; el soporte de inglés aparece solo como metadato de idioma y no hay benchmarks de inglés documentados.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (verified: false) en el model-index.
- La métrica WER puede variar según la normalización ortográfica persa (variante estricta frente a unificada, manejo de ZWNJ); conviene fijar la normalización antes de comparar.
- Las cifras de rendimiento publicadas dependen del uso del LM 4-grama de Wikipedia; sin LM el WER estricto empeora ligeramente (15,42 % frente a 15,36 % en sherpa-onnx int8, según el autor).
- No se proporcionan datos de sesgos, robustez frente a acentos o dialects persas, ni comportamiento con audio de baja calidad fuera del dominio conversacional.
- El tamaño de la evaluación (760 clips / 2,26 h en test y 250 clips en FLEURS) es limitado, lo que reduce la significancia estadística de las comparativas.
- No se documenta soporte para streaming en tiempo real, diarización ni marcas de tiempo, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmahdi-sz/shenava-rizeh-v1.6-conversational
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Dataset: https://huggingface.co/datasets/mmahdi-sz/persian-conversational-asr
- FLEURS (dataset de evaluacion): https://huggingface.co/datasets/google/fleurs
- Biblioteca tinyasr: no disponible enlace directo en la informacion proporcionada
- sherpa-onnx: no disponible enlace directo en la informacion proporcionada
- Paper de congelacion de escalas (Nagel et al., ICML 2022): no disponible enlace directo en la informacion proporcionada
