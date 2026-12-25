# larryliu0820/MOSS-Transcribe-Diarize-INT6-INT4-ExecuTorch-CUDA

## Resumen

MOSS-Transcribe-Diarize-INT6-INT4-ExecuTorch-CUDA es una exportación en formato ExecuTorch de los programas CUDA para Windows del modelo de reconocimiento automático de voz con diarización de hablantes MOSS-Transcribe-Diarize (OpenMOSS-Team). El paquete lo publica larryliu0820 e incluye tanto el codificador de audio (bfloat16) como el decodificador cuantizado en int6/int4, junto con un draft de decodificación especulativa (DFlash) de wilsonzheng0327.

El repositorio ocupa 1,6 GB y está pensado para GPUs NVIDIA de las series RTX 30, RTX 40 y RTX 50 en Windows x86-64, con un fatbin por arquitectura (sm_86, sm_89, sm_120) y fallback PTX para el resto. La propuesta técnica es interesante de cara a despliegues locales de ASR con diarización: se combina cuantización mixta agresiva con decodificación especulativa y un runtime que compila grafos CUDA estáticos con CUDA graphs, reduciendo la sobrecarga de lanzamiento de kernels.

Es relevante como ejemplo de pipeline completo de exportación para ExecuTorch en Windows, pero el propio autor advierte que es experimental: ninguno de los programas se ha ejecutado todavía en Windows ni en ninguna tarjeta RTX. El contexto (cache_length) configurado es de 2048 y el codificador procesa hasta 8 ventanas mel por llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR con diarización, más draft de decodificación especulativa (DFlash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 (cache_length en settings.json) |
| Tipos de cuantizacion | Decoder atención y cabeza de salida: int6; decoder MLP y draft: int4; encoder de audio: bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch (.pte + .ptd) con fatbin CUDA por arquitectura (sm_86, sm_89, sm_120) y PTX de fallback; tokenizer.json; settings.json |

## Arquitectura y entrenamiento

El modelo base, MOSS-Transcribe-Diarize, se organiza en un codificador de audio y un decodificador autoregresivo, al que se añade un modelo draft (DFlash) para decodificación especulativa. En esta exportación cada ronda especulativa se compila como un único programa estático con CUDA graph, lo que elimina el coste de planificación de kernels por paso. El codificador admite hasta 8 ventanas mel por llamada (encoder_windows = 8) y la caché está limitada a 2048 posiciones. Los kernels Triton se ajustaron cronometrándolos en una NVIDIA B200, no en las GPUs objetivo.

El proceso de exportación se hizo desde el ejemplo `examples/executorch_asr` de SGLang Omni (PR #6124), con una bandera local `--windows` que añade `platform=windows` al spec de compilación. Cada arquitectura (86, 89 y 120) se exportó por separado en Linux con el toolkit CUDA 13.0 y cabeceras/bibliotecas CUDA 13.2 de Windows, y luego se fusionaron con `executorch.backends.cuda.merge_ptes` usando el programa sm_86 como fallback PTX. Los DLLs x86-64 se cross-compilaron con MinGW-w64 GCC 14.2 y enlazan contra `cudart64_13.dll` y `aoti_cuda_shims.dll`. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en audio.
- Diarización de hablantes, es decir, atribución de segmentos de audio a distintas voces.
- Decodificación especulativa mediante el draft DFlash para reducir el número de pasos del decodificador.
- Inferencia local en Windows sobre GPU NVIDIA con el backend CUDA de ExecuTorch.
- Procesamiento por lotes de ventanas mel (hasta 8 por llamada al codificador).
- Número de idiomas, tool calling, capacidades de razonamiento, matemáticas o visión: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones con separación de interlocutores en local: el modelo combina ASR y diarización en un único pipeline, de modo que el usuario obtiene un texto etiquetado por hablante sin depender de servicios en la nube; encaja en equipos con RTX 30/40/50 y ventanas mel procesadas de 8 en 8.
- Aplicaciones de escritorio en Windows para grabación y transcripción: el paquete incluye tokenizer, settings y programas compilados específicamente para Windows x86-64, lo que simplifica la integración en clientes nativos.
- Post-producción de pódcast y entrevistas: permite generar transcripciones con marcas de hablante que luego se revisan en editores de audio; la ventana de contexto de 2048 cubre bloques amplios de transcripción antes de hacer compactación.
- Despliegue en estaciones con RTX para entornos con requisitos de confidencialidad (sanidad, legal, banca): al ejecutarse en local con CUDA 13 y driver 580+, el audio no sale del equipo.
- Prototipos de investigación sobre decodificación especulativa en ASR: el uso de DFlash más CUDA graphs permite medir aceleraciones reproducibles frente a decodificación estándar en la misma máquina.
- Integración en pipelines de ingesta de audio offline: ejecutado como herramienta por lotes dentro de un flujo Windows, sirve para transcribir archivos largos divididos en segmentos compatibles con la ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA RTX 30 (sm_86), RTX 40 (sm_89) y RTX 50 (sm_120). Para otras arquitecturas, fallback PTX compilado por el driver en la primera carga, con un coste inicial de JIT.
- Requisitos de software: runtime ExecuTorch 1.6 con backend CUDA en Windows, runtime CUDA 13 (`cudart64_13.dll`) y driver NVIDIA 580 o superior.
- VRAM estimada: no disponible de forma experimental; el repo pesa 1,6 GB, cifra coherente con un modelo pequeño cuantizado que debería caber en GPUs de consumo de la generación indicada.
- Tooling de exportación: ExecuTorch 1.6.0+cu132, PyTorch 2.15.0+cu132, torchao 0.18.0+cu132, transformers 5.27.1, CUDA 13.0 en Linux y 13.2 en Windows, MinGW-w64 GCC 14.2.
- Despliegue: el ejemplo incluye un `benchmark.py` que consume la carpeta `windows`; alternativas como vLLM, llama.cpp o Ollama no están soportadas para este formato (.pte/.ptd).
- Latencia y throughput: no disponibles, ya que los programas no se han ejecutado.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| larryliu0820/MOSS-Transcribe-Diarize-INT6-INT4-ExecuTorch-CUDA | ExecuTorch CUDA (.pte/.ptd) | int6/int4 + bf16 | 2048 | Apache-2.0 | Experimental, sin ejecutar |
| XXXXRT/executorch-asr-cuda (builds Linux del mismo modelo) | ExecuTorch CUDA | no disponible | no disponible | no disponible | no disponible |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (modelo base) | Pesos originales | no disponible | no disponible | Apache-2.0 | Base de referencia |
| wilsonzheng0327/MOSS-Transcribe-Diarize-dflash (draft) | Pesos originales | no disponible | no disponible | Apache-2.0 | Draft de decodificación especulativa |

No hay datos suficientes para comparar rendimiento o exactitud frente a otros modelos ASR con diarización.

## Limitaciones y advertencias

- El propio autor indica que los programas son experimentales y no se han ejecutado en Windows ni en ninguna tarjeta RTX. No deben usarse en producción sin validación previa.
- Los kernels Triton se ajustaron en una NVIDIA B200, no en las GPUs objetivo; el rendimiento real en RTX 30/40/50 puede diferir.
- En GPUs distintas a sm_86/89/120 se depende del fallback PTX, con coste de compilación JIT al primer uso y posible sobrecoste posterior.
- La cobertura de idiomas no está documentada en la información disponible.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta exportación.
- Licencia Apache-2.0 en checkpoint y draft: uso comercial permitido, pero al haberse modificado los pesos (cuantización y layouts ExecuTorch) conviene revisar los avisos de atribución.
- Requiere CUDA 13 y driver 580+; no funciona en equipos con versiones anteriores ni sin GPU NVIDIA o con CUDA antiguo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larryliu0820/MOSS-Transcribe-Diarize-INT6-INT4-ExecuTorch-CUDA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Draft DFlash: https://huggingface.co/wilsonzheng0327/MOSS-Transcribe-Diarize-dflash
- Ejemplo de exportación (SGLang Omni, PR #6124): https://github.com/sgl-project/sglang-omni/pull/6124
- Builds Linux equivalentes: https://huggingface.co/XXXXRT/executorch-asr-cuda
