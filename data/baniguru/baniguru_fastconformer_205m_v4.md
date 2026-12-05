# baniguru/baniguru_fastconformer_205m_v4

## Resumen

baniguru_fastconformer_205m_v4 es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura FastConformer, empaquetado con la libreria NeMo de NVIDIA. Lo publica el usuario baniguru en Hugging Face bajo licencia MIT. El modelo tiene aproximadamente 205 millones de parametros (segun el nombre del repositorio) y esta orientado a la transcripcion de audio, presumiblemente en punjabi, dado que la model card reporta metricas sobre dos conjuntos de evaluacion denominados "Kirtan" y "sehaj Paath", terminos vinculados a la tradicion sikh.

La relevancia del modelo es limitada y muy especifica: se trata de un ajuste fino de un modelo FastConformer para un dominio concreto (canto devocional y recitacion religiosa) y un idioma de bajos recursos. No hay informacion publicada sobre el dataset de entrenamiento, los idiomas exactos soportados ni el pipeline asociado. El repositorio no registra descargas ni likes en el momento de la consulta.

Las metricas publicadas muestran una diferencia muy marcada entre los dos conjuntos de evaluacion: mientras que en "sehaj Paath" el modelo alcanza un WER de 3,41 con decodificacion RNNT, en "Kirtan" el WER sube a 31,92. Esta disparidad sugiere que el modelo funciona bien en recitacion relativamente limpia y mal en audio musical o con acompanamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Conformer con atencion subsampleada), con cabezas RNNT y CTC |
| Parametros totales | aproximadamente 205 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (las metricas sugieren punjabi) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio NeMo, 0,8 GB) |

## Arquitectura y entrenamiento

FastConformer es una variante del transformer Conformer que aplica subsampling agresivo en la capa de atencion para reducir la longitud de la secuencia y, con ello, el coste computacional en tareas de audio de secuencias largas. El modelo incluye dos cabezas de decodificacion, RNNT (transducer) y CTC, tal como reflejan las metricas publicadas para ambas. El empaquetado es en formato NeMo (`.nemo`), lo que permite cargarlo directamente con la libreria NeMo de NVIDIA.

No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, el uso de aumentacion de datos ni si hubo ajuste fino supervisado a partir de un checkpoint preentrenado. La model card unicamente incluye los resultados de evaluacion, sin seccion de entrenamiento, hiperparametros ni procedencia de los datos.

## Capacidades

- Transcripcion de voz a texto (ASR) con decodificacion RNNT y CTC.
- Reconocimiento de recitacion religiosa en punjabi, con muy buen rendimiento en el conjunto "sehaj Paath" (WER 3,41 en RNNT).
- Manejo de audio con contenido musical o devocional ("Kirtan"), aunque con calidad notablemente inferior (WER 31,92 en RNNT).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponibles.

## Casos de uso

- Transcripcion de recitacion de "sehaj Paath": el modelo esta ajustado especificamente para este dominio y alcanza un WER de 3,41 con RNNT, lo que lo hace adecuado para digitalizar grabaciones de recitacion continua de textos sikh.
- Archivado y busqueda de grabaciones religiosas: convertir audio de sesiones de recitacion en texto indexable para busquedas posteriores, aprovechando el bajo error en ese dominio.
- Subtitulado de contenido devocional: generar subtitulos para videos de recitacion, con la advertencia de que en fragmentos con musica ("Kirtan") el error sube considerablemente y requerira revision humana.
- Investigacion en ASR de bajos recursos: servir como punto de partida o referencia para experimentos con punjabi y dominios religiosos, dado que es un checkpoint abierto con licencia MIT.
- Ajuste fino adicional: al estar empaquetado en NeMo y con licencia permisiva, puede usarse como base para fine-tuning en variantes dialectales o dominios relacionados.
- Evaluacion comparativa de decodificadores: permite comparar RNNT frente a CTC sobre el mismo modelo, ya que publica metricas de ambos.

## Benchmarks y rendimiento

| Conjunto | Decodificador | WER | CER |
|---|---|---|---|
| Kirtan | RNNT | 31,92 | 14,45 |
| Kirtan | CTC | 35,43 | 15,30 |
| sehaj Paath | RNNT | 3,41 | 1,14 |
| sehaj Paath | CTC | 5,29 | 1,89 |

No se han publicado resultados de benchmarks estandar (LibriSpeech, Common Voice, etc.) en la informacion disponible. Las cifras anteriores provienen exclusivamente de la model card del autor y corresponden a dos conjuntos de evaluacion propios.

## Requisitos de hardware

- VRAM estimada para inferencia: con 205 millones de parametros, en FP16 el modelo ocupa aproximadamente 0,4 GB de pesos; en FP32, unos 0,8 GB. La VRAM real dependera del backend y del tamano de los lotes de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar el modelo; una RTX 3060 o superior es suficiente. Para lotes grandes o despliegue concurrente, se recomienda A10, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso podria ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: NeMo (nativo), con exportacion a ONNX o TensorRT posible a traves de las herramientas de NeMo. No hay confirmacion de soporte en vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| baniguru_fastconformer_205m_v4 | ~205 M | no disponible | MIT | Hugging Face, NeMo |
| NVIDIA FastConformer (checkpoints base) | variable (desde ~100 M) | no disponible | variable (a menudo CC-BY-4.0) | NGC / Hugging Face |
| Whisper small | 244 M | 30 s de audio | MIT | Hugging Face, OpenAI |
| Wav2Vec2 base | 95 M | no disponible | Apache 2.0 / MIT segun checkpoint | Hugging Face |

La comparacion directa con Whisper o Wav2Vec2 no es posible en terminos de rendimiento porque no se han publicado resultados sobre conjuntos estandar. El modelo de baniguru esta especializado en un dominio muy concreto y no pretende competir en ASR generalista.

## Limitaciones y advertencias

- Rendimiento muy desigual: el WER en "Kirtan" (31,92) es casi diez veces mayor que en "sehaj Paath" (3,41), lo que indica que el modelo no es fiable en audio con musica o ruido.
- Sin documentacion de entrenamiento: se desconoce el dataset, el idioma exacto y el procedimiento, lo que dificulta evaluar sesgos y generalizacion.
- Idiomas no declarados: aunque las metricas apuntan a punjabi, no hay confirmacion oficial; no debe asumirse soporte multilingue.
- Riesgo de alucinacion en ASR: como todo modelo transducer, puede producir texto plausible en segmentos de silencio o ruido.
- Cero traccion en la comunidad: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la procedencia de los datos de entrenamiento, lo que conviene verificar antes de un uso en produccion.
- Sin pipeline declarado: la integracion requiere conocer NeMo y gestionar manualmente la carga del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baniguru/baniguru_fastconformer_205m_v4
- Libreria NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- Documentacion de FastConformer en NeMo: https://docs.nvidia.com/nemo-framework/
