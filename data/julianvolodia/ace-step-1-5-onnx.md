# julianvolodia/ace-step-1.5-onnx

## Resumen

ACE-Step 1.5 ONNX es una exportación parcial a formato ONNX de dos componentes del modelo de generación musical ACE-Step 1.5 (MIT), desarrollado por ACEStep y convertido por Julian Volodia. Concretamente, el repositorio contiene un paso de denoising del DiT turbo (`AceStepDiTModel`) en versión int8 por canal y en fp32 de referencia, junto con el decodificador VAE (`AutoencoderOobleck`) que transforma latentes de 64 canales a 25 Hz en audio estéreo a 48 kHz.

No se trata de un pipeline completo y ejecutable: faltan el codificador de condicionamiento de letra/texto, el codificador de texto Qwen3-Embedding-0.6B y el modelo de lenguaje de 5 Hz (`acestep-5Hz-lm-1.7B`) que planifica los códigos de audio. Sin esos componentes, el DiT no puede recibir condicionamiento real, por lo que el repositorio sirve como material de referencia para integración en motores ONNX (ONNX Runtime, TensorRT, etc.) más que como modelo listo para usar.

El interés actual radica en que permite ejecutar la parte más costosa del pipeline (el bucle de denoising de 8 pasos del DiT) en entornos donde no hay PyTorch disponible o donde se busca aceleración por hardware específico, con una penalización de cuantización medida de aproximadamente 5,5 % en latentes y 11-13 % en audio frente a fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) turbo + VAE decoder (AutoencoderOobleck); exportación ONNX parcial |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 per-channel (DiT step) y fp32 (referencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx` + `.data`), int8 y fp32 |

## Arquitectura y entrenamiento

El componente principal exportado es un paso individual de denoising del DiT turbo de ACE-Step 1.5. La entrada son latentes `hidden_states [1, T, 64]`, un `timestep` escalar, `encoder_hidden_states [1, L, 2048]` (condicionamiento, no incluido en el repo) y `context_latents [1, T, 128]`; la salida es la velocidad `vt [1, T, 64]`. El muestreo turbo utiliza 8 pasos con shift 3 y una secuencia de tiempos `t = [1.0, 0.9545, 0.9, 0.8333, 0.75, 0.6429, 0.5, 0.3]`, con actualización `x_{k+1} = x_k - v * (t_k - t_{k+1})` y paso final `x0 = x - v * t_last`.

El decodificador VAE (`AutoencoderOobleck`) recibe latentes `[1, 64, F]` y produce audio `[1, 2, 1920·F]`, es decir, estéreo a 48 kHz desde latentes a 25 Hz. La exportación expande `enable_gqa` en repeticiones explícitas de key/value para ONNX (las matemáticas son equivalentes) y poda `attention_mask` y `encoder_attention_mask` durante el trazado, lo que es correcto solo para clips sin padding. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de audio musical a partir de latentes y condicionamiento (un paso de DiT turbo; el bucle completo requiere los componentes no incluidos).
- Decodificación de latentes de 64 canales a 25 Hz en audio estéreo a 48 kHz mediante el VAE decoder.
- Ejecución en ONNX Runtime y otros motores compatibles con ONNX, sin dependencia de PyTorch.
- Cuantización int8 por canal con escalas por canal para reducir el peso del DiT step de 6,3 GB (fp32) a 1,58 GB (int8).
- No soporta tool calling, agentes, visión, audio de entrada ni capacidades multilingües: es una exportación de inferencia de un componente de generación de audio.
- No incluye el codificador de texto/letra, el codificador Qwen3-Embedding-0.6B ni el LM de 5 Hz, por lo que no genera música de extremo a extremo.

## Casos de uso

- Integración en motores ONNX Runtime: desplegar el bucle de denoising del DiT turbo en entornos C++/C#/Rust o en dispositivos sin PyTorch, usando el grafo int8 (`dit_step_int8pc.onnx`) y el VAE decoder para producir audio a 48 kHz.
- Aceleración por hardware específico: exportar el grafo ONNX a TensorRT, OpenVINO o CoreML para aprovechar aceleradores de GPU/NPU donde no hay soporte nativo de PyTorch.
- Investigación sobre cuantización: comparar el error de cuantización int8 per-channel (5,1 % relativo en un paso) frente a per-tensor (9,6 %) y frente a fp32 usando los grafos incluidos y `test_loop.py`.
- Referencia para portar ACE-Step 1.5 a otros runtimes: los scripts `export_dit.py`, `quantize_dit_pc.py` y `export_vae.py` sirven como plantilla reproducible para exportar el resto de componentes (encoder de texto, LM de 5 Hz).
- Validación de pipelines de audio en CI: usar el VAE decoder aislado para verificar que latentes sintéticos se decodifican a audio estéreo 48 kHz con la forma esperada `[1, 2, 1920·F]`.
- Prototipado de servicios de generación musical en producción: una vez completados los componentes faltantes, el DiT int8 de 1,58 GB permite servir el bucle de denoising en GPUs de gama media con menor huella de memoria que la versión fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de error de cuantización:

| Metrica | int8 per-channel | int8 per-tensor | fp32 |
|---|---|---|---|
| Error relativo, un paso DiT (entradas aleatorias) | 5,1 % | 9,6 % | referencia |
| Error en latentes, bucle de 8 pasos (condicionamiento aleatorio) | ~5,5 % | no disponible | referencia |
| Error en audio, bucle de 8 pasos (condicionamiento aleatorio) | 11-13 % | no disponible | referencia |

El propio autor advierte que estas cifras miden error de cuantización, no calidad musical.

## Requisitos de hardware

- VRAM estimada para inferencia: el DiT step int8 ocupa 1,58 GB en disco y el VAE decoder 338 MB; el DiT fp32 de referencia ocupa 6,3 GB. La VRAM en ejecución depende del tamaño `T` de los latentes y de `L` del condicionamiento, no disponible en la información proporcionada.
- GPU recomendadas: no disponible; al ser grafos ONNX, son compatibles con cualquier GPU con soporte de ONNX Runtime (CUDA, ROCm, DirectML) o aceleradores como TensorRT y OpenVINO.
- Cabe en GPU de consumo: sí, la versión int8 (1,58 GB) más el VAE (338 MB) cabe en GPUs de consumo con 4-8 GB de VRAM, siempre que se complete el pipeline con los componentes faltantes.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), TensorRT, OpenVINO, CoreML; no se proporcionan scripts de servidor (vLLM, TGI, Ollama no aplican a este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ACE-Step 1.5 ONNX (este repo) | no disponible | no disponible | ONNX int8/fp32 (parcial) | MIT | Exportación parcial, no ejecutable de extremo a extremo |
| ACE-Step 1.5 (original, ACE-Music) | no disponible | no disponible | PyTorch (checkpoint completo) | MIT | Pipeline completo con encoder de texto y LM de 5 Hz |
| Otros modelos text-to-audio open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no es un pipeline completo: faltan el codificador de condicionamiento de letra/texto, el codificador Qwen3-Embedding-0.6B y el LM de 5 Hz (`acestep-5Hz-lm-1.7B`); sin ellos el DiT no recibe condicionamiento real.
- El grafo exportado ignora `attention_mask` y `encoder_attention_mask` (podados en el trazado); los batches con longitudes distintas producirán resultados incorrectos.
- La cuantización int8 introduce un error de aproximadamente 5,5 % en latentes y 11-13 % en audio frente a fp32 en el bucle de 8 pasos; no se ha evaluado la calidad musical resultante.
- Los scripts en `scripts/` contienen rutas absolutas de la máquina del autor y deben editarse antes de ejecutarse.
- No se han publicado datos sobre sesgos, alucinaciones, idiomas soportados ni evaluación cualitativa del audio generado.
- Licencia MIT: permite uso comercial con atribución, pero el aviso de copyright debe conservarse (Copyright (c) 2026 ACEStep y conversión por Julian Volodia).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julianvolodia/ace-step-1.5-onnx
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Repositorio GitHub de ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
