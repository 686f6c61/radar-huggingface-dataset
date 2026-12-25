# larryliu0820/Qwen3-ASR-0.6B-INT4-ExecuTorch-CUDA

## Resumen

Qwen3-ASR-0.6B-INT4-ExecuTorch-CUDA es un paquete de programas ExecuTorch para reconocimiento automatico del habla (ASR) derivado de Qwen/Qwen3-ASR-0.6B, un modelo de 0.6B parametros orientado a transcripcion de audio. Lo publica el usuario larryliu0820 en Hugging Face y esta empaquetado especificamente para Windows x86-64 con GPUs NVIDIA RTX 30, 40 y 50 mediante el backend CUDA de ExecuTorch.

El paquete incluye encoder y decoder separados en formato `.pte`/`.ptd`, con cuantizacion int4 en las capas lineales del decoder y del draft de decodificacion especulativa (DFlash), mientras que el encoder de audio se mantiene en bfloat16. La ventana de cache del decoder es de 2048 y el encoder procesa hasta 8 ventanas mel por llamada.

Su relevancia radica en ser un ejemplo de despliegue local de ASR en Windows con cuantizacion agresiva y decodificacion especulativa sobre CUDA, aunque el propio autor lo marca como experimental: ninguno de los programas ha sido ejecutado todavia en Windows ni en GPUs RTX. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR con decoder y draft DFlash para decodificacion especulativa (base Qwen3-ASR-0.6B) |
| Parametros totales | 0.6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 en cache del decoder; encoder de hasta 8 ventanas mel por llamada |
| Tipos de cuantizacion | INT4 en capas lineales del decoder y del draft; bfloat16 en el encoder de audio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (programa) y `.ptd` (pesos) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: exporta Qwen/Qwen3-ASR-0.6B junto a su draft wilsonzheng0327/Qwen3-ASR-0.6B-dflash a ExecuTorch. El encoder de audio procesa hasta 8 ventanas mel por llamada con un metodo `encode`, mientras que el decoder expone los metodos `prefill` y `round`, donde una ronda especulativa es un programa estatico con CUDA graph. Las capas lineales del decoder y del draft se cuantizan a int4.

Los `.pte` embebidos contienen un DLL de Windows x86-64 que enlaza `cudart64_13.dll` y `aoti_cuda_shims.dll`, con fatbins por arquitectura: sm_86 (RTX 30), sm_89 (RTX 40) y sm_120 (RTX 50), con PTX sm_86 como fallback para otras GPUs. Se exporto en Linux con CUDA toolkit 13.0 para Windows y MinGW-w64 GCC 14.2, y se fusionaron con `executorch.backends.cuda.merge_ptes`. Los kernels Triton se ajustaron midiendo en una NVIDIA B200, no en las GPUs objetivo. La informacion sobre datos de entrenamiento del modelo base no esta disponible en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Procesamiento de audio por ventanas mel, hasta 8 por llamada al encoder.
- Decodificacion especulativa con draft DFlash para acelerar la generacion.
- Ejecucion en Windows x86-64 con backend CUDA de ExecuTorch.
- Soporte de tres arquitecturas CUDA: sm_86, sm_89 y sm_120.
- No se documenta tool calling, agentes, vision, audio bidireccional ni otros modos en la informacion disponible.

## Casos de uso

- Transcripcion local en estaciones de trabajo Windows con GPU RTX: ejecutar ASR sin depender de servicios en la nube usando el runtime ExecuTorch con backend CUDA.
- Prototipos de subtitulado en tiempo casi real: la decodificacion especulativa con draft DFlash puede reducir la latencia de generacion en la GPU.
- Integracion en aplicaciones de escritorio Windows: el paquete incluye tokenizer, settings y DLL, lo que facilita su carga desde un binario nativo.
- Evaluacion de cuantizacion int4 en ASR: permite comparar la precision del decoder int4 frente al encoder en bfloat16 con el mismo modelo base.
- Pruebas de portabilidad de kernels CUDA: el fatbin con sm_86/89/120 y fallback PTX permite validar la compilacion JIT en distintas generaciones de RTX.
- Pipeline experimental de ASR dentro de un proyecto con SGLang Omni: se puede reutilizar el exportador de `examples/executorch_asr` para generar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que ninguno de los programas se ha ejecutado todavia en Windows ni en GPUs RTX.

## Requisitos de hardware

- GPU NVIDIA de las series RTX 30 (sm_86), RTX 40 (sm_89) o RTX 50 (sm_120); otras GPUs usan PTX sm_86 compilado por JIT del driver al primer uso.
- Driver NVIDIA 580 o superior y runtime CUDA 13 (`cudart64_13.dll`).
- Repo de 1.1 GB en disco para pesos y programas.
- VRAM estimada: no disponible. Con decoder int4 y encoder bfloat16 sobre un modelo de 0.6B, la huella esperada es de pocos GB, pero no hay medicion publicada.
- Opciones de despliegue: runtime ExecuTorch 1.6 con backend CUDA en Windows; `benchmark.py` del ejemplo SGLang Omni (`examples/executorch_asr`) para cargar la carpeta `windows/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larryliu0820/Qwen3-ASR-0.6B-INT4-ExecuTorch-CUDA | 0.6B | 2048 cache decoder | ExecuTorch `.pte`/`.ptd`, int4 | Apache-2.0 | Experimental, sin ejecuciones validadas |
| Qwen/Qwen3-ASR-0.6B | 0.6B | no disponible | PyTorch/Transformers | Apache-2.0 | Modelo base original |
| wilsonzheng0327/Qwen3-ASR-0.6B-dflash | no disponible | no disponible | no disponible | no disponible | Draft para decodificacion especulativa |
| XXXXRT/executorch-asr-cuda | 0.6B | no disponible | ExecuTorch CUDA | no disponible | Construccion Linux del mismo modelo |

No se dispone de datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Estado experimental: ninguno de los programas ha sido ejecutado en Windows ni en GPUs RTX, segun el autor.
- Solo Windows x86-64 con backend CUDA; no hay build para Linux, macOS ni CPU en este repositorio.
- Requiere driver NVIDIA 580+ y CUDA 13; versiones anteriores no son compatibles.
- Los kernels Triton se ajustaron en una NVIDIA B200, no en las GPUs objetivo, por lo que el rendimiento esperado puede diferir.
- Idiomas soportados no documentados en la informacion disponible.
- Sin benchmarks publicados, no hay evidencia de calidad de transcripcion ni de perdida de precision por la cuantizacion int4.
- Los pesos fueron modificados (cuantizados y almacenados en layouts especificos de ExecuTorch CUDA), por lo que no son directamente equivalentes al checkpoint original.
- Riesgo de alusiones y sesgos del modelo base no evaluado; requiere validacion propia antes de uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validacion practica desaconseja despliegue productivo sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/larryliu0820/Qwen3-ASR-0.6B-INT4-ExecuTorch-CUDA
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Draft DFlash: https://huggingface.co/wilsonzheng0327/Qwen3-ASR-0.6B-dflash
- SGLang Omni (PR #6124): https://github.com/sgl-project/sglang-omni/pull/6124
- Build Linux equivalente: https://huggingface.co/XXXXRT/executorch-asr-cuda
