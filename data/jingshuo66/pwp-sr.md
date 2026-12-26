# JingShuo66/PwP-SR

## Resumen

PwP-SR es un checkpoint de superresolucion de video 360 grados en proyeccion equirectangular (ERP), desarrollado por el usuario JingShuo66. El modelo transforma entradas de 1024x512 pixeles en salidas de 3840x1920 pixeles, es decir, una mejora de 4x por eje, orientada a flujos de trabajo con video inmersivo de alta resolucion. La arquitectura es STCDiT-Large, montada sobre el modelo base Wan-AI/Wan2.1-I2V-14B-720P, y se ha afinado con clips 360 grados nativos en 4K.

El checkpoint publica unicamente los tensores afinados (1.053 tensores, 2,6 GB en un unico fichero .ckpt), mientras que el resto de pesos se descarga por separado del modelo base Wan2.1. Esto lo convierte en una pieza ligera de distribuir, pero obliga a disponer del pipeline completo de Wan2.1 y del codigo PwP SR para ejecutarlo.

Es relevante ahora porque aborda un cuello de botella concreto del video inmersivo: la generacion y el reescalado de material 360 en 4K siguen siendo costosos, y este checkpoint permite subir resolucion desde una entrada 2K-equirectangular con una configuracion de inferencia fija y reproducible. Su principal restriccion practica es el requisito de memoria: cerca de 80 GB de VRAM en una GPU de 96 GB para un clip de 93 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STCDiT-Large (difusion sobre Wan2.1-I2V-14B-720P) |
| Parametros totales | No disponible explicitamente; el modelo base es Wan2.1-I2V-14B (14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de video); no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (tarea de vision/video) |
| Licencia | No disponible para el checkpoint; los componentes base (STCDiT, Wan2.1, DiffSynth-Studio) se citan como Apache License 2.0 |
| Formato de pesos | .ckpt (checkpoint PyTorch con 1.053 tensores afinados, 2.630.320.058 bytes) |

## Arquitectura y entrenamiento

PwP-SR se construye sobre STCDiT-Large, un transformer de difusion para video, aplicado sobre el backbone Wan2.1-I2V-14B-720P. El checkpoint contiene solo los tensores afinados: el resto de la red se carga desde Wan-AI/Wan2.1-I2V-14B-720P, que se descarga aparte. El fichero distribuido pesa 2,63 GB y lleva verificacion de tamano y sha256 en el codigo de carga.

El ajuste fino consistio en 2.000 pasos sobre 1.627 clips 360 grados nativos en 4K, partiendo del checkpoint `large_5k.bin` de STCDiT. Para generar los pares de entrenamiento, las entradas de baja resolucion se degradaron mediante codificacion y decodificacion con el VAE de Wan2.1 seguido de compresion x264 con `crf 25`. La inferencia usa una configuracion fija: 10 pasos de muestreo, sigma shift 0.5, CFG 1, prompt vacio y semilla 42.

## Capacidades

- Superresolucion de video 360 grados en proyeccion equirectangular, de 1024x512 a 3840x1920.
- Reconstruccion de detalle en video inmersivo nativo en 4K.
- Procesamiento de clips de video de al menos 93 fotogramas en la configuracion probada.
- Inferencia condicionada por difusion con prompt vacio y CFG 1 (no usa condicionamiento textual).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision/clasificacion general.

## Casos de uso

- Restauracion de archivos 360 heredados: clips capturados o archivados a 1024x512 pueden subirse a 3840x1920, lo que permite explotar material inmersivo antiguo en visores VR sin volver a grabar.
- Postproduccion de video para visores VR: el modelo actua como paso de reescalado antes de la publicacion en plataformas de video 360, reduciendo el coste de renderizar desde una fuente de menor resolucion.
- Prototipado de contenido inmersivo: un pipeline puede generar o editar clips a baja resolucion y escalarlos a 4K en una etapa final, abaratando las iteraciones creativas.
- Investigacion en superresolucion esferica: el checkpoint sirve de base para experimentar con arquitecturas de difusion sobre ERP, reutilizando el codigo PwP SR y comparando contra STCDiT.
- Archivado y remasterizacion de material patrimonial o de eventos: grabaciones 360 de bajo bitrate pueden recuperarse a una resolucion apta para reproduccion en pantallas grandes.
- Generacion de datasets 360 en alta resolucion: a partir de clips 2K se obtienen pares de alta calidad para entrenar o evaluar otros modelos de video inmersivo.
- Integracion en pipelines de difusion de video basados en Wan2.1: al compartir backbone y VAE, el modelo puede encajar como etapa de upscaling dentro de un flujo ya existente con DiffSynth-Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 96 GB por GPU; en pruebas con RTX PRO 6000 Blackwell (96 GB) el pico observado en `nvidia-smi` fue de 80.782 MiB para un clip de 93 fotogramas.
- GPU recomendadas: GPU profesional con 96 GB de memoria como RTX PRO 6000 Blackwell. No se documentan pruebas en A100, H100 ni otras tarjetas.
- GPU de consumo: no cabe en tarjetas de consumo actuales (24 GB o menos) con la configuracion documentada.
- Despliegue: inferencia a traves del codigo PwP SR (`sr/sr_infer.py`), que descarga el checkpoint y verifica tamano y sha256. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuracion usa 10 pasos de muestreo, sigma shift 0.5, CFG 1 y semilla 42.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| PwP-SR (STCDiT-Large sobre Wan2.1-I2V-14B) | Base 14B; checkpoint afinado de 2,6 GB | Entrada 1024x512, salida 3840x1920 | No disponible (bases Apache 2.0) | Hugging Face, codigo PwP SR |
| Wan2.1-I2V-14B-720P | 14B | Generacion imagen-a-video 720p | Apache License 2.0 | Hugging Face, codigo Wan-Video |
| STCDiT | No disponible | Superresolucion de video (checkpoint `large_5k.bin`) | Apache License 2.0 segun ModelScope | GitHub, ModelScope |

## Limitaciones y advertencias

- El checkpoint no incluye los pesos completos: sin Wan-AI/Wan2.1-I2V-14B-720P y el codigo PwP SR no es utilizable.
- Licencia no indicada en la ficha de Hugging Face para el checkpoint afinado; solo los componentes base se citan como Apache 2.0. Antes de uso comercial hay que aclarar los terminos del checkpoint.
- Requisito de memoria muy alto (cerca de 80 GB de VRAM medidos), lo que excluye el despliegue en GPU de consumo y encarece la inferencia en produccion.
- Configuracion de inferencia rigida documentada (10 pasos, sigma shift 0.5, CFG 1, prompt vacio, semilla 42); no hay estudio de sensibilidad a estos hiperparametros.
- Entrenado sobre 1.627 clips 360 en 4K: la cobertura de escenas, iluminacion y dominios puede ser limitada, con riesgo de artefactos en contenido fuera de distribucion.
- No se documentan sesgos, evaluaciones de alucinacion visual ni metricas de calidad (PSNR, SSIM, LPIPS).
- No hay informacion sobre cuantizacion, lo que impide reducir el consumo de memoria por esa via con los datos publicados.
- La proyeccion de salida es equirectangular; no se documenta soporte para otras proyecciones (cubemap, estereo) ni para audio.

## Enlaces

- Hugging Face: https://huggingface.co/JingShuo66/PwP-SR
- Modelo base Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- Repositorio Wan2.1: https://github.com/Wan-Video/Wan2.1
- Repositorio STCDiT: https://github.com/JyChen9811/STCDiT
- Checkpoint STCDiT `large_5k.bin` en ModelScope: `junyangchen/STCDiT_ckpt`
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
