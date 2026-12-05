# luzhengsong/vxtools-models

## Resumen

vxtools-models es un repositorio de recursos locales empaquetados para el cliente de escritorio HiPangWork "速记纪要" (actas de reunion) en su version EN. No es un modelo unico, sino un contenedor de 64 archivos que agrupa 12 pesos/vocabularios y 52 binarios del runtime de llama.cpp para Windows. El conjunto ocupa unos 2,29 GB y esta disenado para inferencia completamente offline, sin dependencia de APIs remotas de IA. El autor, luzhengsong, actua como espejo de redistribucion de pesos de terceros; no posee los derechos de los modelos incluidos.

El componente de lenguaje natural es un unico LFM3-1.7B en cuantizacion Q4_K_M (1.048,7 MB), de Liquid AI, con arquitectura hibrida de tres capas y 256K de contexto segun la model card. Este mismo GGUF se reutiliza para dos funciones: resumen de actas de reunion y conversacion del asistente. La parte de voz la cubren Fun-ASR-Nano (encoder, adaptador, embeddings y decodificador LLM en ONNX int8), SenseVoice para transcripcion en tiempo real y un conjunto de utilidades (VAD de Silero, embeddings de hablante ERes2Net y realce de voz GTCRN).

La relevancia de este repositorio es practica: muestra un patron de despliegue de IA local en escritorio Windows combinando ONNX Runtime para el pipeline de audio y llama.cpp para el LLM, con verificacion de integridad SHA-256 y descarga por trozos. La cifra de parametros totales reportada por safetensors (1.728.801.600) corresponde al modelo de lenguaje incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: LFM3-1.7B (hibrida de tres capas, segun model card) + Fun-ASR-Nano (encoder/adaptador/LLM decoder) + SenseVoice (ASR) + ERes2Net (speaker embedding) + GTCRN (realce) + Silero VAD |
| Parametros totales | 1.728.801.600 (safetensors, corresponde al LLM) |
| Parametros activos | no disponible (no es un unico MoE; LFM3 no se describe como MoE) |
| Longitud de contexto | 256K para LFM3-1.7B (segun model card); no disponible para los componentes ASR |
| Tipos de cuantizacion | Q4_K_M (GGUF) para LFM3; int8 (ONNX) para Fun-ASR-Nano y SenseVoice |
| Idiomas soportados | SenseVoice: chino, ingles, japones, coreano y cantonés; LFM3: no disponible en la informacion |
| Licencia | other / mixed-third-party-model-licenses (cada archivo rige por su licencia upstream) |
| Formato de pesos | GGUF (LFM3), ONNX (resto de modelos), DLL/EXE (runtime llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye pesos ya publicados. El LLM es LFM3-1.7B de Liquid AI, descrito en la model card como arquitectura hibrida de tres capas con 256K de contexto; se distribuye en Q4_K_M y se sirve con llama.cpp (build b12721, primera que soporta el tipo de arquitectura `lfm3`). El pipeline de voz combina un encoder y adaptador de audio con un decodificador basado en un LLM (Fun-ASR-Nano, con tokenizer derivado de Qwen3-0.6B), un modelo SenseVoiceSmall exportado a ONNX int8 para transcripcion, embeddings de hablante ERes2Net de 3D-Speaker, realce GTCRN y VAD de Silero v5.

No se aportan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La innovacion tecnica del paquete no esta en el entrenamiento, sino en la integracion: un unico GGUF sirve dos funciones (resumen y chat) reduciendo descarga y disco un 70 % frente al esquema anterior con dos modelos Qwen3; el runtime de llama.cpp incluye variantes de `ggml-cpu-*.dll` compiladas por conjunto de instrucciones (sse42, haswell, icelake, zen4) con seleccion automatica en tiempo de carga.

## Capacidades

- Generacion de texto y resumen de actas de reunion (LFM3-1.7B).
- Conversacion multi-turno como asistente (mismo GGUF, en un segundo slot).
- Generacion de esquemas de presentaciones (PPT) segun la model card.
- Transcripcion de audio de larga duracion con Fun-ASR-Nano (decodificador LLM).
- Transcripcion en tiempo real multilingue (chino, ingles, japones, coreano, cantonés) con SenseVoice.
- Diarizacion de hablantes por embeddings de voz (ERes2Net).
- Deteccion de actividad de voz (VAD) neuronal con Silero.
- Realce y reduccion de ruido de audio a 16 kHz con GTCRN.
- Servicio HTTP compatible con OpenAI (`/v1/chat/completions`) mediante `llama-server`.
- Inferencia completamente local y offline, sin llamadas a APIs remotas.

## Casos de uso

- Actas de reunion automaticas: el cliente transcribe audio con Fun-ASR-Nano, segmenta con Silero VAD y resume con LFM3-1.7B; todo el flujo ocurre en local, sin enviar audio a la nube.
- Asistente de escritorio offline: el mismo GGUF atiende el chat del asistente mediante el endpoint compatible con OpenAI que expone `llama-server`, ideal para entornos sin conectividad o con requisitos de privacidad.
- Subtitulado y transcripcion en tiempo real: SenseVoice int8 permite transcribir en chino, ingles, japones, coreano y cantonés con baja latencia sobre CPU.
- Identificacion de participantes: los embeddings ERes2Net permiten agrupar segmentos por hablante y etiquetar quien dijo que en la transcripcion.
- Preprocesado de audio ruidoso: GTCRN reduce ruido de fondo antes de la transcripcion, mejorando la precision en grabaciones de sala.
- Generacion de resumenes de reuniones largas: el contexto de 256K de LFM3 permite procesar transcripciones extensas sin truncar.
- Base para prototipos de IA local en Windows: el paquete sirve como referencia de integracion ONNX Runtime + llama.cpp con verificacion SHA-256 y descarga por trozos.
- Redistribucion controlada en entornos aislados: el manifiesto de hashes y la estructura de directorios facilitan el despliegue en maquinas sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre CPU x64: el runtime incluido es la build `llama-b12721-bin-win-cpu-x64` de llama.cpp, sin backend GPU.
- VRAM: no aplica en la configuracion empaquetada (CPU). Para LFM3-1.7B Q4_K_M (1.048,7 MB) se estima en torno a 2 GB de RAM para pesos y estado, sin cifra oficial en la informacion.
- GPU recomendadas: no disponibles para esta configuracion; al ser CPU-only no requiere GPU.
- Cabe en cualquier PC Windows x64 moderno con RAM suficiente; no requiere GPU de consumo.
- Despliegue: llama.cpp (`llama-server`) para el LLM y ONNX Runtime para el pipeline de audio; no se incluyen configuraciones para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vxtools-models (este repo) | 1.728.801.600 (LLM) | 256K (LFM3) | other / mixta | GGUF + ONNX | Paquete de escritorio offline con ASR, diarizacion y LLM |
| LiquidAI/LFM3-1.7B-GGUF | ~1,7B | 256K | segun upstream Liquid AI | GGUF | Solo el LLM, sin pipeline de audio |
| Qwen3-4B / Qwen3-1.7B (esquema anterior) | 4B / 1,7B | no disponible | segun upstream | GGUF | Esquema previo del cliente; el autor reporta un 70 % menos de descarga con el cambio a LFM3 |
| Fun-ASR-Nano (upstream) | no disponible | no disponible | segun upstream | ONNX int8 | Solo ASR de larga duracion |

## Limitaciones y advertencias

- No es un modelo unico: es un espejo de pesos de terceros; la licencia `other` obliga a revisar los terminos de cada upstream antes de redistribuir o usar comercialmente.
- El autor no posee los derechos de los modelos incluidos; la model card advierte de verificar las clausulas de redistribucion de cada model card original.
- El runtime empaquetado es exclusivamente Windows x64 CPU; no hay backend CUDA, Metal ni Vulkan.
- La version de Silero VAD esta fijada: solo `silero_vad.onnx` y `silero_vad_16k_op15.onnx` son aceptados por sherpa-onnx 1.13.6; otros variantes provocan terminacion del proceso (`SHERPA_ONNX_EXIT(-1)`), no una excepcion.
- `llama-server.exe` depende de las DLL del mismo directorio; descargar solo el ejecutable no funciona.
- Riesgo de alucinacion inherente a un LLM de 1,7B en tareas de resumen; no se documentan evaluaciones de fidelidad.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: el LLM no declara cobertura; el ASR cubre cinco idiomas, con el castellano no listado explicitamente.
- No se aportan benchmarks, por lo que el rendimiento real en produccion no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/luzhengsong/vxtools-models
- Liquid AI LFM3-1.7B-GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Silero VAD: https://github.com/snakers4/silero-vad
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- ModelScope (mirror de Fun-ASR-Nano y SenseVoice): https://modelscope.cn/models/lu18851615825/fuyuan_sherpa_onnx_funasr_nano_int8_2025_12_30_mirror
