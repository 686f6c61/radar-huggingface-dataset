# mikusama99/h3-mixforcing-checkpoint-1200-inference

## Resumen

H3 MixForcing step 1200 es un paquete de inferencia publicado por el usuario mikusama99 en Hugging Face que contiene pesos LoRA nativos entrenados sobre el modelo base MiniMax-H3, orientado a la generación conjunta de vídeo y audio de forma autorregresiva. No se trata de un modelo completo, sino de un adaptador (rank/alpha 384, 312 módulos adaptados y 624 tensores de parámetros) que requiere descargar por separado los pesos base originales de MiniMax-H3, junto con sus encoders y VAE. El paquete incluye además el código de inferencia y un lanzador listo para ejecutar.

El modelo aborda la generación multimodal condicionada por imagen de referencia y texto por fragmentos (chunks), produciendo 17 fotogramas por fragmento a 24 fps. La técnica denominada Mix Forcing aparece en el checkpoint 4400, mientras que los checkpoints 1200, 2400 y 3200 corresponden a etapas tempranas de entrenamiento autorregresivo. El repositorio ocupa 50 GB e incluye varios checkpoints (1200, 2400, 3200 y 4400) con formatos DCP y safetensors.

Es relevante porque documenta un flujo de entrenamiento a gran escala (144 GPUs en el entrenamiento original, inferencia validada sobre 8 H800) para generación audiovisual autorregresiva con ventana de contexto de historial de 12 fragmentos. No obstante, el propio autor advierte que la calidad de generación de los checkpoints no ha sido evaluada en el momento de la subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MiniMax-H3 (generación autorregresiva de vídeo y audio); arquitectura interna del base no disponible |
| Parametros totales | 2.075.394.048 elementos de parámetros en los tensores LoRA (624 tensores); tamaño del modelo base no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ventana de historial de 12 fragmentos (`--max-context-length 12`); 17 fotogramas por fragmento a 24 fps |
| Tipos de cuantizacion | no disponible (pesos LoRA exportados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | DCP (adapter-only) y safetensors nativo; no es un adaptador PEFT estándar ni un modelo fusionado |

## Arquitectura y entrenamiento

El paquete es un adaptador LoRA de rango y alpha 384 aplicado sobre el modelo base MiniMax-H3, con 312 módulos adaptados y 624 tensores de parámetros exportados en BF16. La inferencia es autorregresiva sobre fragmentos (chunks) de 17 fotogramas a 24 fps, condicionada por una imagen de referencia (`ref_image.png`) y una lista de prompts de texto (`ref_text.json`), uno por fragmento. El lanzador fija `fix_t=true` para coincidir con el entrenamiento y emplea el muestreador AR nativo. La generación incluye vídeo y audio de salida.

Los checkpoints publicados corresponden a distintos pasos de entrenamiento: 1200, 2400, 3200 (etapas tempranas Global/Ref2VA AR) y 4400, este último etiquetado como Mix Forcing y usado en un benchmark del 2026-12-03. El entrenamiento original se ejecutó sobre 144 GPUs y seguía en curso en el momento de la subida. No se incluyen dataset de entrenamiento, caché de latentes, optimizador, estado RNG ni credenciales. La verificación realizada en la subida comprueba que los 624 tensores son finitos y sus hashes SHA-256, pero no evalúa la calidad de generación.

## Capacidades

- Generación de vídeo autorregresiva por fragmentos: 17 fotogramas por fragmento a 24 fps (7 fragmentos ≈ 4,96 s; 13 fragmentos ≈ 9,21 s).
- Generación de audio conjunta con el vídeo en la misma pasada de inferencia.
- Condicionamiento por imagen de referencia (`ref_image.png`) y prompts de texto por fragmento (`ref_text.json`).
- Ventana de contexto de historial de hasta 12 fragmentos (`--max-context-length 12`), correspondiente al máximo entrenado.
- Soporte de caché KV (`--kv-cache`) en el lanzador del checkpoint 4400.
- Modo de validación en CPU sin GPU (`--validate-only`) para comprobar entradas y checkpoint.
- No se documentan tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües explícitas.

## Casos de uso

- Generación de clips audiovisuales cortos a partir de una imagen de referencia y una secuencia de prompts: el modelo produce vídeo y audio sincronizados en fragmentos de ~5 a ~9 segundos, adecuado para prototipos de contenido.
- Investigación en generación autorregresiva multimodal: permite reproducir el flujo Ref2VA AR con ventana de contexto de 12 fragmentos y comparar checkpoints (1200, 2400, 3200, 4400).
- Evaluación de la técnica Mix Forcing: el checkpoint 4400 está pensado para reproducir el benchmark del 2026-12-03 frente a las etapas tempranas.
- Experimentación con adaptadores LoRA de gran rango (384) sobre un modelo base multimodal, útil para estudiar el efecto del rango y del número de módulos adaptados.
- Integración en pipelines de generación condicionada por imagen, empleando el lanzador `run_inference_*.sh` con semilla fija y número de pasos configurable.
- Validación de integridad de pesos en entornos de producción o CI, mediante `sha256sum -c SHA256SUMS` y el modo `--validate-only`.
- Reproducción de resultados en clúster: el paquete está pensado para 8 H800 con PyTorch 2.12 y CUDA compatible, lo que facilita la replicación en entornos de investigación con múltiples GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark del 2026-12-03 asociado al checkpoint 4400, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de calidad audiovisual, y el autor indica explícitamente que la calidad de generación no ha sido evaluada en la subida.

## Requisitos de hardware

- Configuración de referencia: 8 GPUs H800 como punto de partida previsto; el autor indica que configuraciones menores no han sido validadas para este paquete.
- Entrenamiento original: 144 GPUs (no se especifica el modelo de GPU).
- Software: Linux, Python 3.12, PyTorch 2.12 con dependencias CUDA correspondientes, ffmpeg. Instalación con `UV_TORCH_BACKEND=cu126 uv pip install -e ./code`.
- VRAM estimada para inferencia: no disponible (depende del modelo base MiniMax-H3, no incluido).
- Adaptadores LoRA: cada formato (DCP y safetensors) ocupa aproximadamente 4,15 GB.
- Despliegue: lanzadores propios (`run_inference.sh`, `run_inference_2400.sh`, `run_inference_3200.sh`, `run_inference_4400.sh`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación audiovisual autorregresiva con LoRA sobre MiniMax-H3), ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere los pesos base originales de MiniMax-H3, encoders y VAE descargados por separado.
- `lora.safetensors` no es un adaptador PEFT estándar ni un modelo fusionado; no puede cargarse directamente con frameworks PEFT convencionales.
- La calidad de generación de los checkpoints 1200, 2400, 3200 y 4400 no ha sido evaluada por la operación de subida; solo se verificó que los tensores son finitos y sus hashes.
- El ejemplo incluido (`example/input`) es una entrada real de entrenamiento/validación, no un conjunto de test reservado, por lo que no sirve como evaluación imparcial.
- Configuraciones con menos de 8 GPUs no han sido validadas; el paquete está pensado para H800.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles; no se documentan capacidades multilingües.
- El entrenamiento original seguía en curso en el momento de la subida, por lo que los checkpoints pueden ser intermedios y no finales.
- Sesgos y riesgo de alucinación: no documentados en la información disponible, pero aplicables por herencia del modelo base.
- El repositorio es privado en origen según la model card ("Private package"), lo que puede afectar a la disponibilidad y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/mikusama99/h3-mixforcing-checkpoint-1200-inference
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
