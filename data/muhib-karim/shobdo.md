# muhib-karim/shobdo

## Resumen

Shobdo `v1.0.0` es una suite multimodal de IA para bangla y banglish empaquetada en ONNX, publicada por el usuario muhib-karim bajo licencia Apache-2.0. Agrupa cuatro modalidades en un mismo repositorio: síntesis de voz (TTS), reconocimiento automático de voz (ASR) en streaming, OCR de documentos y cámaras, y generación texto-a-texto para transliteración, normalización de dialectos y reparación de errores. El objetivo declarado es ofrecer una alternativa de "clean-room" (entrenada sin reutilizar pesos ni datos de terceros de forma derivada) que pueda ejecutarse en el borde (edge) con cuantización INT8 y WASM.

La suite se apoya en dos modelos base: `google/flan-t5-small` para las tareas de texto y `n4ze3m/tiny-voca` para las componentes de voz. El repositorio ocupa 0,1 GB y está pensado para despliegues con onnxruntime en CPU, con un factor de tiempo real (RTF) muy bajo en ASR y latencias de milisegundos por página en OCR. Los idiomas soportados son bangla (bn) y inglés (en), con énfasis en variantes regionales de Bangladés e India.

Es relevante ahora porque cubre un hueco poco atendido: herramientas de procesamiento de lengua bangla de licencia permisiva, cuantizadas y ligeras, que no dependen de infraestructura GPU. Sin embargo, la model card no está verificada por terceros y las cifras de rendimiento son declaraciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite multimodal ONNX: componentes de voz (base `n4ze3m/tiny-voca`) y texto (base `google/flan-t5-small`, transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Safe-INT8, Pure-INT8); referencia FP32 para auditoría de deriva |
| Idiomas soportados | bangla (bn), inglés (en); variantes bn-BD y bn-IN |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La suite combina varias componentes especializadas en lugar de un único modelo monolítico. Las tareas de texto (transliteración, normalización de dialectos, reparación de errores ASR y restauración de puntuación) se construyen sobre `google/flan-t5-small`, un transformer encoder-decoder de pequeño tamaño, mientras que las componentes de voz parten de `n4ze3m/tiny-voca`. Todo se exporta a ONNX y se cuantiza a INT8 para ejecución en CPU y WASM.

El autor describe el entrenamiento como "clean-room", es decir, sin reutilizar pesos derivados de otros modelos más allá de los base declarados. La model card enumera un conjunto amplio de datasets de entrenamiento, entre ellos IndicTTS_Bengali, SUBAK.KO, FLEURS, IndicCorpV2, Sangraha, HPLT2.0, BanglaTLit, BanglaGEC, BanglaPRCorpus y varios corpus de OCR sintético y manuscrito. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La innovación destacable es la auditoría de cuantización: el autor reporta una deriva media INT8 frente a FP32 de 0,031 puntos porcentuales en diez tareas emparejadas, con un p-valor de 0,4766.

## Capacidades

- Síntesis de voz (TTS) en bangla con variantes Pro-A y Lite, en INT8.
- Reconocimiento automático de voz (ASR) en streaming con chunks de 320 ms.
- OCR de documentos impresos, capturas de pantalla de interfaz, imágenes sintéticas, fotos de cámara en condiciones reales y texto manuscrito.
- Transliteración bangla-latín (BanglaTLit).
- Normalización de dialectos regionales (cinco regiones, Vashantor).
- Reparación de errores de ASR y restauración de puntuación.
- Manejo de texto code-mix (bangla-inglés mezclado).
- Generación texto-a-texto (pipeline text2text-generation).
- Ejecución en CPU y WASM mediante onnxruntime.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Subtitulado y transcripción en tiempo real de audio bangla: el ASR en streaming con chunks de 320 ms y RTF de 0,0274 permite procesar audio en vivo en CPU sin GPU, adecuado para aplicaciones de accesibilidad o reuniones.
- Lectura de documentos escaneados en bangla: el módulo OCR con CER del 1,57 % en capturas de interfaz y 1,87 % en impresión multilingüe sirve para digitalizar formularios, facturas o páginas administrativas en entornos sin GPU.
- Digitalización de manuscritos: aunque el CER sube al 16,02 % en BN-HTRd, sigue siendo útil para indexación aproximada o búsqueda sobre archivos históricos.
- Normalización de dialectos para moderación o análisis: el 86 % de precisión de identificación regional y el CER del 18,17 % en normalización permiten homogeneizar texto dialectal antes de pasarlo a otros pipelines de NLP.
- Reparación de transcripciones de ASR: el modo de reparación con CER del 5,52 % y la restauración de puntuación con 2,32 % mejoran la legibilidad de transcripciones automáticas antes de publicarlas.
- Transliteración para entrada de texto: el CER del 16,41 % en BanglaTLit facilita teclados y formularios donde el usuario escribe en latín pero el sistema necesita bangla.
- Síntesis de voz para lectores de pantalla o asistentes: el TTS INT8 con PER del 5 % (Pro-A) y factor de tiempo real de 29,7 en CPU permite generar audio en dispositivos de bajos recursos.
- Procesamiento de texto code-mix: el CER del 17,09 % en mezcla bangla-inglés cubre conversaciones informales típicas de redes sociales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por terceros):

| Tarea | Metrica | Valor |
|---|---|---|
| TTS (Voice v2.0 Pro-A Safe-INT8) | PER (%) | 5,00 |
| TTS (Voice v2.0 Lite Safe-INT8) | PER (%) | 6,02 |
| TTS (referencia humana de estudio) | PER (%) | 10,54 |
| TTS (Pro-A Matched-80 Safe-INT8) | PER (%) | 22,91 |
| TTS (Lite Matched-80 Safe-INT8) | PER (%) | 23,03 |
| TTS (Pro-A INT8 menos FP32) | Deriva PER (pp) | 0,03 |
| TTS (Lite, CPU 1 hilo) | RTF | 43,7 |
| TTS (Pro-A, CPU 1 hilo) | RTF | 29,7 |
| Transliteracion y dialectos (Vashantor 5 regiones) | Accuracy (%) | 86,00 |
| Normalizacion de dialectos (Vashantor) | CER (%) | 18,17 |
| Transliteracion (BanglaTLit) | CER (%) | 16,41 |
| Code-mix | CER (%) | 17,09 |
| Reparacion de errores ASR | CER (%) | 5,52 |
| Restauracion de puntuacion | CER (%) | 2,32 |
| Texto (CPU 1 hilo) | Throughput (tok/s) | 90,2 |
| ASR SUBAK.KO (bn-BD) streaming Beam-8 | CER (%) | 7,71 |
| ASR SUBAK.KO (bn-BD) streaming Beam-8 | WER (%) | 20,83 |
| ASR IndicTTS (bn-IN) streaming Beam-8 | CER (%) | 7,76 |
| ASR FLEURS-bn zero-shot streaming Beam-8 | CER (%) | 30,18 |
| ASR (CPU 1 hilo, chunk 320 ms) | Latencia (ms) | 8,66 |
| ASR (CPU 1 hilo) | RTF | 0,0274 |
| OCR capturas de interfaz INT8 | CER (%) | 1,57 |
| OCR impreso multilingüe INT8 | CER (%) | 1,87 |
| OCR sintetico INT8 | CER (%) | 3,47 |
| OCR camara real impreso INT8 | CER (%) | 3,96 |
| OCR BN-HTRd manuscrito real INT8 | CER (%) | 16,02 |
| OCR pagina de 10 lineas (CPU 1 hilo) | Latencia (ms) | 131,1 |
| Auditoria de cuantizacion (10 tareas) | Deriva media INT8-FP32 (pp) | 0,031 |
| Auditoria de cuantizacion (10 tareas) | p-valor | 0,4766 |
| Red-team ONNX en vivo | Tasa de exito (%) | 100,0 |

## Requisitos de hardware

- El repositorio completo ocupa 0,1 GB, por lo que cabe holgadamente en memoria de cualquier equipo.
- Inferencia en CPU: el autor reporta ejecución con un solo hilo (CPU 1T) para todas las tareas, con RTF de 0,0274 en ASR y latencias de 8,66 ms por chunk de 320 ms.
- OCR: 131,1 ms por página de 10 líneas en CPU de un hilo.
- TTS: RTF de 29,7 (Pro-A) y 43,7 (Lite), lo que indica que la síntesis es mucho más costosa que ASR u OCR en la misma CPU.
- No requiere GPU; está diseñado explícitamente para edge y WASM.
- Despliegue mediante onnxruntime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- GPU recomendadas: no disponible (no es el objetivo de la suite).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La suite no se corresponde con un único modelo de referencia, sino con varias componentes especializadas de bangla; una comparación rigurosa requeriría datos de alternativas como modelos ASR, TTS u OCR específicos de bangla, que no se han aportado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shobdo v1.0.0 | no disponible | no disponible | Apache-2.0 | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todas las métricas son declaraciones del autor y no están verificadas por terceros (`verified: false` en la model card).
- El CER del 30,18 % en FLEURS-bn zero-shot indica degradación notable fuera de los dominios de entrenamiento.
- El OCR manuscrito tiene un CER del 16,02 %, muy superior al de texto impreso; no es fiable para transcripción exacta de manuscritos.
- La normalización de dialectos presenta un CER del 18,17 %, lo que limita su uso en producción sensible a la fidelidad.
- Solo cubre bangla e inglés; no hay soporte documentado de otras lenguas.
- No se documentan sesgos concretos, pero al entrenar sobre corpus mayoritariamente bangla de dominios específicos puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en tareas generativas (reparación, transliteración) no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre los datos de entrenamiento subyacentes.
- No se especifican límites de longitud de entrada ni de contexto, lo que dificulta dimensionar integraciones.
- El modelo base `google/flan-t5-small` es de pequeño tamaño, lo que limita la calidad en tareas de razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo
- Modelo base texto: https://huggingface.co/google/flan-t5-small
- Modelo base voz: https://huggingface.co/n4ze3m/tiny-voca
- Dataset IndicTTS_Bengali: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali
- Dataset SUBAK.KO: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Dataset BanglaTLit: https://huggingface.co/datasets/aplycaebous/BanglaTLit
- Dataset normalización de dialectos: https://huggingface.co/datasets/zmsali/bangla-dialect-normalization
- Dataset BanglaGEC: https://huggingface.co/datasets/nahid-hub/BanglaGEC
- Dataset BanglaPRCorpus: https://huggingface.co/datasets/mehedihasanbijoy/BanglaPRCorpus
- Dataset OCR benchmark: https://huggingface.co/datasets/Reza2kn/bangla-ocr-double-benchmark
- Dataset BN-HTRd: https://huggingface.co/datasets/shaoncsecu/BN-HTRd_Splitted
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset IndicCorpV2: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Dataset Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
