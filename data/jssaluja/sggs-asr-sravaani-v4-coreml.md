# jssaluja/sggs-asr-sravaani-v4-coreml

## Resumen

SraVaani V4 Core ML es una exportación del checkpoint SraVaani V4 Gurbani CTC, un modelo de reconocimiento automático del habla (ASR) especializado en panyabí escrito en alfabeto gurmuji, orientado a la transcripción de textos sikhs (Gurbani). El modelo original es un ajuste fino de ARTPARK-IISc/SraVaani-1.0, desarrollado por el autor jssaluja, y esta versión concreta se distribuye empaquetada en formato Core ML para su ejecución en dispositivos Apple.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) con un tokenizador SentencePiece BPE, y se ofrece en dos variantes de cuantización: FP16 y pesos int8 simétricos por canal con cómputo FP16. La entrada de audio es fija: exactamente 8 segundos de PCM mono a 16 kHz (128.000 muestras float32), y la salida son log-probabilidades de forma [1, 100, 513], con un frame cada 80 ms.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, con muy poca documentación pública y sin resultados de benchmarks publicados en la información disponible. Su interés principal es la transcripción de Gurbani en gurmuji sobre iOS 17 o superior, y su utilidad queda acotada a ese dominio lingüístico y a ese ecosistema de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre modelo base SraVaani-1.0; exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de 8 s (128.000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP16 (pesos y cómputo); int8 simétrico por canal con cómputo FP16 |
| Idiomas soportados | panyabí (pa, pan), escritura gurmuji |
| Licencia | no disponible |
| Formato de pesos | Core ML (.mlpackage); tokenizador SentencePiece BPE (bpe.model) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR basado en CTC, construido a partir de ARTPARK-IISc/SraVaani-1.0 y ajustado finamente en el checkpoint SraVaani V4 Gurbani (jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246). La conversión a Core ML reutiliza los scripts de la release V3 Core ML del mismo autor. La salida CTC se decodifica de forma greedy con el tokenizador SentencePiece incluido, cuyo ID de blank es 512.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). La model card únicamente documenta el proceso de exportación, los paquetes generados y los ficheros de paridad en Linux (pre_coreml_parity.json), que no miden las predicciones reales del modelo en un dispositivo Apple. No se detalla ninguna innovación técnica adicional más allá de la propia conversión a Core ML y la compresión int8 por canal.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmuji) mediante decodificación CTC greedy.
- Transcripción de audio de exactamente 8 segundos por inferencia, con ventana fija.
- Salida de log-probabilidades por frame (100 frames, 513 clases, un frame cada 80 ms).
- Ejecución en dispositivos Apple mediante Core ML (iOS 17 o superior).
- Dos variantes de despliegue: FP16 para máxima fidelidad e int8 para menor huella de memoria.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al panyabí; no se documentan otros idiomas.

## Casos de uso

- Transcripción de Gurbani en aplicaciones móviles: el modelo permite convertir recitaciones o lecturas del texto sikh en gurmuji a texto digital dentro de una app iOS, gracias a su empaquetado Core ML y a la ventana fija de 8 segundos que encaja con fragmentos breves de recitación.
- Subtitulado de grabaciones religiosas: para audios de ceremonias o kirtan divididos en segmentos de 8 segundos, el modelo genera transcripciones con decodificación CTC y puede integrarse en un pipeline por lotes.
- Búsqueda y archivado de contenido oral: indexar grabaciones en gurmuji transcribiéndolas previamente, de modo que el texto resultante alimente un motor de búsqueda o un archivo documental.
- Accesibilidad para hablantes de panyabí: convertir audio en texto para personas con dificultades auditivas en el ecosistema Apple, aprovechando la variante int8 para reducir el consumo de memoria en dispositivos móviles.
- Investigación lingüística y preservación: generar corpus transcritos de panyabí gurmuji para estudios fonéticos o de preservación del patrimonio oral, con la ventaja de ejecutarse localmente sin enviar audio a servidores.
- Prototipado en macOS/iOS: validar flujos de ASR en gurmuji dentro de Xcode antes de escalar a un modelo mayor, usando los ficheros de paridad en Linux como referencia previa a la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye ficheros de paridad en Linux (pre_coreml_parity.json) que no miden las predicciones del modelo en un dispositivo Apple, por lo que no se pueden aportar cifras de WER, MMLU ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,3 GB, lo que da una idea del orden de magnitud de los pesos, pero no se detalla el reparto por variante.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está pensado para el Neural Engine y la GPU integrada de dispositivos Apple (iPhone, iPad, Mac con Apple Silicon).
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con iOS 17 o superior; la variante int8 reduce la huella de memoria frente a FP16.
- Opciones de despliegue: Core ML (iOS 17+); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/sggs-asr-sravaani-v4-coreml | CTC sobre SraVaani-1.0, Core ML | panyabí (gurmuji) | audio fijo de 8 s | no disponible | Hugging Face (Core ML) |
| jssaluja/sggs-asr-sravaani-v3-coreml | CTC, Core ML (versión previa) | panyabí (gurmuji) | no disponible | no disponible | Hugging Face (Core ML) |
| ARTPARK-IISc/SraVaani-1.0 | ASR base (modelo del que deriva) | panyabí y otros (no detallado) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Ventana de audio fija de 8 segundos: audios más largos deben segmentarse manualmente, lo que puede introducir errores en las fronteras entre segmentos.
- Dominio muy restringido: entrenado para Gurbani en gurmuji; el rendimiento fuera de ese registro lingüístico es incierto.
- Sin benchmarks publicados: no hay métricas de WER ni comparaciones objetivas que permitan estimar su calidad real.
- Los ficheros de paridad en Linux no garantizan el comportamiento del modelo en dispositivos Apple; la validación en dispositivo queda pendiente.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas CTC, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- Documentación muy escasa: no se detallan sesgos, composición del dataset ni limitaciones conocidas por el autor.
- Dependencia del ecosistema Apple (iOS 17+): no es desplegable en otras plataformas sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-coreml
- Modelo base (checkpoint V4): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246
- Modelo original SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Release previa V3 Core ML (scripts de conversión): https://huggingface.co/jssaluja/sggs-asr-sravaani-v3-coreml
