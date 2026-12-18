# debdut/koyal-kn-120m-coreml-q4

## Resumen

`koyal-kn-120m-coreml-q4` es una conversión cuantizada a CoreML del modelo de reconocimiento automático de voz (ASR) `adalat-ai/koyal-kn-120m-1.0`, orientada a la transcripción offline de audio en kannada (escritura kannada). Lo publica el usuario `debdut` en Hugging Face como un paquete de ~79 MB pensado para ejecutarse en Apple Silicon mediante CoreML, con pesos del decodificador en safetensors.

El modelo emplea una arquitectura híbrida Conformer TDT-CTC de 17 capas con `d_model=512`, extractor de 80 mels y *striding* x4, con duraciones de predicción de 0 a 4 marcos. Incluye decodificación TDT voraz y preserva ortografía enriquecida (puntuación y numerales) sobre audio mono de 16 kHz.

Su relevancia práctica es acotada pero concreta: es un ASR de ~120 M de parámetros, cuantizado a 4 bits y empaquetado para CoreML, que reporta un RTFx de 89,2x y un WER/CER global de 18,85 % / 5,06 %, lo que lo hace apto para transcripción local en dispositivos Apple sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | ~120 M (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR; ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | q4 (cuantización a 4 bits, según el sufijo del nombre) |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | CoreML (`pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc`) + `rnnt_decoder.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida con doble cabeza TDT (Token-and-Duration Transducer) y CTC. El encoder consta de 17 capas Conformer con dimensión de modelo 512, entrada de características de 80 bancos de filtros mel y un factor de reducción temporal (*striding*) de 4. La cabeza TDT predice duraciones entre 0 y 4 marcos, lo que permite decodificación voraz sin necesidad de un modelo de lenguaje externo. El paquete CoreML separa el preprocesado (`pre_encode.mlmodelc`), el encoder para Neural Engine (`encoder_ane_*.mlmodelc`) y el decodificador RNN-T en safetensors (`rnnt_decoder.safetensors`).

No se dispone de información sobre el corpus de entrenamiento, el número de tokens/horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente en ASR). La model card tampoco detalla innovaciones adicionales más allá del esquema TDT-CTC y la preservación de puntuación y numerales en la salida.

## Capacidades

- Reconocimiento automático de voz (ASR) offline en kannada, con audio de entrada mono a 16 kHz.
- Decodificación TDT voraz (greedy) sin modelo de lenguaje externo.
- Salida con ortografía enriquecida: puntuación y numerales en escritura kannada.
- Ejecución en Apple Silicon mediante CoreML (`MLComputeUnits.all`), con encoder acelerado en Neural Engine.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de ASR, no un LLM).
- No se documentan capacidades multilingües más allá del kannada.
- No se documentan modos especiales (thinking, visión, audio generativo).

## Casos de uso

- Transcripción offline en dispositivos Apple: el paquete CoreML de ~79 MB permite transcribir audio en kannada localmente en un Mac o iPhone sin enviar datos a la nube, con un pico de memoria de 79,1 MB.
- Subtitulado y actas de reuniones en kannada: con un RTFx de 89,2x, puede procesar audio en tiempo real o más rápido que tiempo real en Apple Silicon, apto para generar transcripciones de reuniones o clases.
- Procesamiento por lotes de archivos de audio: la decodificación voraz TDT y la ausencia de dependencias externas facilitan integrar el modelo en pipelines de transcripción masiva en local.
- Aplicaciones de accesibilidad: dictado por voz en kannada para usuarios con movilidad reducida, ejecutándose íntegramente en el dispositivo.
- Archivado y búsqueda de contenido audiovisual: transcripción de grabaciones en kannada para indexación y búsqueda textual posterior.
- Evaluación y prototipado de ASR en entornos Apple: útil para desarrolladores que quieran comparar el rendimiento de un modelo ASR cuantizado en CoreML frente a alternativas en la nube.
- Integración en apps de notas de voz: transcripción en tiempo real en aplicaciones nativas de macOS/iOS aprovechando el Neural Engine.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 18,85 % |
| CER global | 5,06 % |
| RTFx | 89,2x |
| Tamano en disco | 79,1 MB |
| Tiempo de carga | 2,02 s |
| Memoria pico | 79,1 MB |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo, desglose por conjunto de evaluación o comparación con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~79,1 MB en disco y pico de memoria de 79,1 MB durante la inferencia (según la model card).
- GPU recomendadas: hardware Apple con soporte CoreML y Neural Engine (Apple Silicon: M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se mencionan GPU NVIDIA/AMD.
- Cabe en hardware consumer: sí, en cualquier Mac o dispositivo Apple Silicon; también podría ejecutarse en CPU vía CoreML, aunque la model card apunta a `MLComputeUnits.all` para aprovechar Neural Engine.
- Opciones de despliegue: CoreML (`MLComputeUnits.all`) cargando `pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc` y `rnnt_decoder.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR CoreML).
- Latencia y throughput: RTFx de 89,2x y tiempo de carga de 2,02 s según la model card; no se detallan latencias absolutas por segundo de audio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo original `adalat-ai/koyal-kn-120m-1.0` sería el punto de referencia natural (misma arquitectura, sin cuantizar a CoreML), pero no se han incluido sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-kn-120m-coreml-q4 | ~120 M | no disponible | WER 18,85 % / CER 5,06 % | no disponible | Hugging Face (CoreML) |
| adalat-ai/koyal-kn-120m-1.0 | ~120 M | no disponible | no disponible | no disponible | Hugging Face |
| Otros ASR en kannada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta kannada; no se documenta multilingüismo ni cambio de idioma.
- El WER global de 18,85 % es relativamente alto para producción en dominios exigentes; conviene evaluar por dominio antes de desplegar.
- La cuantización q4 puede degradar la precisión respecto al modelo original sin cuantizar; no se reporta comparación directa de WER entre ambos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es un riesgo relevante antes de integrarlo en productos.
- Dependencia de CoreML y hardware Apple: no es portable a entornos Linux/Windows con GPU NVIDIA sin reconversión.
- Riesgo de alucinación típico de ASR: posibles transcripciones erróneas en audio ruidoso, con acentos marcados o vocabulario técnico.
- No se documenta el corpus de entrenamiento, por lo que no se puede evaluar el sesgo de dominio ni la cobertura dialectal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-coreml-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
