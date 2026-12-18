# debdut/koyal-hi-120m-coreml-q4

## Resumen

`koyal-hi-120m-coreml-q4` es una conversión a CoreML cuantizada en 4 bits del modelo de reconocimiento automático del habla `adalat-ai/koyal-hi-120m-1.0`, publicado por el usuario `debdut` en Hugging Face. El modelo original es un sistema ASR en hindi (escritura devanagari) con arquitectura Conformer híbrida que combina TDT (Token-and-Duration Transducer) y CTC, pensado para transcripción offline de audio mono a 16 kHz.

La conversión está orientada a ejecución local en dispositivos Apple mediante CoreML, con partición del encoder para el Neural Engine (`encoder_ane_*.mlmodelc`) y un decodificador RNNT en formato `safetensors`. El paquete pesa 79,1 MB en disco, carga en 1,97 s y reporta un rendimiento de 97,2x RTFx con un WER del 8,65 % y un CER del 2,17 % según la model card.

Su relevancia es práctica: permite ejecutar un ASR en hindi de 120M de parámetros en hardware Apple sin conexión, con huella de memoria mínima (79,1 MB de pico) y decodificación greedy TDT, preservando puntuación y numerales en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 120M (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Q4 (cuantización de 4 bits para CoreML) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | CoreML (`pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc`) y `rnnt_decoder.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida con doble cabeza de decodificación: TDT (Token-and-Duration Transducer) y CTC. El encoder consta de 17 capas con dimensión de modelo 512, entrada de 80 bancos de filtros mel, factor de reducción temporal de x4 y un rango de duraciones de 0 a 4 para el decodificador TDT. La decodificación es greedy sobre la cabeza TDT, lo que elimina la necesidad de búsqueda en haz y reduce el coste computacional en inferencia.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La conversión a CoreML cuantiza los pesos a 4 bits y separa el encoder en módulos ejecutables en el Neural Engine de Apple (`MLComputeUnits.all`), mientras que el decodificador RNNT se distribuye en `safetensors`. Se preservan las características del modelo original: audio offline mono a 16 kHz y ortografía enriquecida con puntuación y numerales en devanagari.

## Capacidades

- Reconocimiento automático del habla en hindi (devanagari) sobre audio mono a 16 kHz.
- Decodificación greedy TDT con predicción conjunta de tokens y duraciones (0-4).
- Salida con ortografía enriquecida: puntuación y numerales en devanagari.
- Ejecución offline, sin dependencia de red una vez cargado el modelo.
- Aceleración mediante CoreML con reparto entre CPU, GPU y Neural Engine (`MLComputeUnits.all`).
- No se documentan capacidades de traducción, diálogo, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de notas de voz en hindi en aplicaciones iOS o macOS: el modelo se integra como `mlmodelc` y procesa audio mono a 16 kHz en local, con 79,1 MB de pico de memoria, adecuado para apps con restricciones de tamaño.
- Subtitulado offline de contenido en hindi: la salida preserva puntuación y numerales, lo que reduce el postprocesado necesario para generar subtítulos legibles.
- Dictado por voz en entornos sin conectividad: al ser un modelo offline, funciona en dispositivos sin red y con latencia baja gracias a 97,2x RTFx.
- Procesamiento por lotes de grabaciones en servidores Apple Silicon: el formato CoreML permite ejecutar el encoder en el Neural Engine y escalar el throughput en máquinas con chip M-series.
- Investigación en ASR de bajo recurso: sirve como punto de partida cuantizado y portable para comparar variantes TDT-CTC frente a CTC puro en hindi.
- Integración en pipelines de accesibilidad: transcripción en tiempo real de audio para personas con discapacidad auditiva en dispositivos Apple, con huella reducida y sin coste de nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 8,65 % |
| CER global | 2,17 % |
| RTFx | 97,2x |
| Tamano en disco | 79,1 MB |
| Tiempo de carga | 1,97 s |
| Memoria pico | 79,1 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas por dominio o conjunto de evaluación) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria pico: 79,1 MB según la model card; el modelo cabe holgadamente en cualquier dispositivo Apple moderno.
- GPU recomendadas: no aplica en el sentido tradicional; el formato CoreML está orientado a Apple Silicon (M1, M2, M3, M4) y a dispositivos iOS con Neural Engine.
- Cabe en hardware consumer: sí, en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles con CoreML y Neural Engine.
- Opciones de despliegue: CoreML (`MLComputeUnits.all`) con `pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc` y `rnnt_decoder.safetensors`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 97,2x reportado; tiempo de carga de 1,97 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/koyal-hi-120m-coreml-q4 | 120M | no disponible (ASR) | WER 8,65 %, CER 2,17 %, RTFx 97,2x | no disponible | Hugging Face (CoreML) |
| adalat-ai/koyal-hi-120m-1.0 | 120M | no disponible (ASR) | no disponible en esta ficha | no disponible | Hugging Face (formato original) |
| Otros ASR en hindi (p. ej. Whisper) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable documentada es el modelo original `adalat-ai/koyal-hi-120m-1.0`, del que esta ficha es una conversión cuantizada a CoreML. No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer comparativas numéricas con otros sistemas ASR.

## Limitaciones y advertencias

- Solo soporta hindi en escritura devanagari; no se documentan otros idiomas.
- La licencia no está indicada en la información disponible, por lo que el uso comercial requiere verificar los términos del modelo original `adalat-ai/koyal-hi-120m-1.0`.
- El modelo está cuantizado a 4 bits; puede haber una degradación menor del WER/CER respecto al modelo original, aunque no se reporta la comparativa.
- Es un modelo específico de ASR: no realiza traducción, diálogo, razonamiento ni tool calling.
- Depende de CoreML y del Neural Engine de Apple; no es portable directamente a GPUs NVIDIA o entornos Linux sin reconversión.
- El WER del 8,65 % implica un margen de error no despreciable en dominios ruidosos o con acentos no representados en el entrenamiento.
- No se documentan sesgos específicos ni riesgos de alucinación textual, pero al ser un ASR puede producir transcripciones incorrectas en audio de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-hi-120m-coreml-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
