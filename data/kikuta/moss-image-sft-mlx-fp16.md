# kikuta/MOSS-Image-SFT-MLX-FP16

## Resumen

MOSS-Image-SFT-MLX-FP16 es una conversión del modelo de generación de imágenes texto-a-imagen MOSS-Image-SFT (desarrollado por OpenMOSS-Team) al formato FP16 optimizado para MLX, el framework de Apple para ejecutar modelos en chips Apple Silicon. El autor de la conversión es el usuario kikuta, que publica tanto los pesos del transformer en FP16 como un runtime Python propio (`moss_image_mlx`) que permite ejecutar el pipeline completo en Macs con M1/M2/M3.

El modelo resuelve el problema de ejecutar un generador de imágenes de gran tamaño (10,17 GB de transformer DiT) en hardware de consumo Apple Silicon sin recurrir a BF16 ni a cuantización agresiva. Para ello aplica un "residual fold" (escalado de escritores residuales y puertas por 1/16 antes de convertir a FP16), técnica publicada por KBlueLeaf, que evita el desbordamiento numérico del FP16 y produce imágenes más cercanas a la referencia FP32 que el BF16 ajustado.

Es relevante porque demuestra que es posible generar imágenes a 1024×1024 con calidad numéricamente próxima a FP32 en una GPU integrada de Apple, con reducciones de tiempo de denoising de entre el 6 % y el 20 % frente a BF16 en un M1 Max. No es un modelo base nuevo: es una distribución de pesos derivada del SFT original de OpenMOSS, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para texto-a-imagen; text encoder y VAE separados |
| Parametros totales | 5.082.308.608 elementos en el transformer (463 tensores); el repo completo pesa 10,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (esta release); el pipeline original admite BF16; el path FP16 no soporta cuantización del DiT ni LoRA/Turbo |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el text encoder determina los idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformer en FP16); runtime Python empaquetado como wheel |

## Arquitectura y entrenamiento

El transformer es un Diffusion Transformer (DiT) de aproximadamente 5.080 millones de elementos, que sustituye únicamente al DiT original del modelo MOSS-Image-SFT. El pipeline completo requiere además un text encoder, un tokenizer y un VAE FP32, que se descargan sin modificar desde la release original de OpenMOSS-Team (revisión f972bd4b4b9e3852133cc5da954d87bc32cd8fb9). El runtime MLX mapea los safetensors directamente en memoria, hace streaming del text encoder y libera el DiT antes de la decodificación del VAE en FP32.

La innovación técnica principal es el residual fold: antes de convertir el DiT a FP16 se escalan por 1/16 determinados escritores residuales y puertas, lo que evita el desbordamiento del rango FP16. La auditoría de conversión reporta 463 tensores, 5.082.308.608 elementos, ningún desbordamiento FP16 y 5.478 elementos no nulos redondeados a cero. Opcionalmente se ofrece fusión de normalización Q/K y RoPE en FP16, que en una comparación ABBA a 1024² y 4 pasos coincidió píxel a píxel con la salida sin fusionar y redujo el tiempo de paso en caliente un 5,33 %. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO, ya que esta release solo redistribuye pesos convertidos.

## Capacidades

- Generación de imágenes texto-a-imagen a resoluciones variables (512×384, 512×512, 1024×1024, 1536×1024 según los benchmarks).
- Control de pasos de muestreo (Euler), escala de CFG (por ejemplo CFG 3) y shift (por ejemplo shift 5).
- Control de semilla para reproducibilidad (`--seed`).
- Ejecución nativa en Apple Silicon mediante MLX, con mapeo de memoria del DiT y streaming del text encoder.
- Decodificación VAE en FP32 para preservar fidelidad de color y detalle.
- Fusión opcional de Q/K y RoPE en Metal (`--fused-metal`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imágenes, no un LLM.
- No soporta LoRA, Turbo ni cuantización del DiT en la ruta FP16.

## Casos de uso

- Generación de ilustraciones en local en un Mac: un desarrollador con M1 Max 32 GiB puede generar imágenes a 1024×1024 con 50 pasos en unos 10 minutos de denoising, sin depender de servicios en la nube ni de GPUs dedicadas.
- Prototipado rápido de conceptos visuales: usar resoluciones bajas (512×384, ~105 s de denoising) para iterar sobre prompts y semillas antes de lanzar una generación a alta resolución.
- Integración en pipelines de diseño asistido: el runtime Python permite invocar `moss-mlx` desde scripts y automatizar la generación por lotes con parámetros fijos de CFG y shift.
- Investigación sobre precisión numérica en difusión: el repo incluye metadatos de conversión, checksums SHA256 y `benchmarks.json`, lo que facilita reproducir experimentos FP16 frente a BF16 y FP32.
- Evaluación de MLX como backend de difusión: sirve como referencia para medir latencia y fidelidad de un DiT de ~5.000 millones de parámetros en Apple Silicon frente a CUDA.
- Generación de material gráfico interno con requisitos de licencia permisiva: al ser Apache-2.0, se puede usar en productos comerciales sin restricciones de atribución más allá de las habituales de la licencia.
- Docencia y demos en hardware de consumo: permite mostrar un pipeline texto-a-imagen completo en un portátil Apple sin infraestructura adicional.

## Benchmarks y rendimiento

Datos del autor en M1 Max (32 GiB), MLX 0.32.5, 50 pasos Euler, CFG 3, shift 5. Una ejecución emparejada por precisión y resolución; tres prompts distintos en cuatro filas. La referencia evalúa los pesos BF16 originales en FP32 con el mismo text encoder BF16 y VAE FP32.

| Resolución | Denoise BF16 ajustado | Denoise FP16 rescalado | Reducción de tiempo | RMSE RGB vs FP32 (BF16 → FP16) |
|---|---:|---:|---:|---:|
| 512 × 384 | 114,67 s | 104,81 s | 8,6 % | 8,223 → 2,709 |
| 512 × 512 | 194,09 s | 178,58 s | 8,0 % | 4,020 → 0,248 |
| 1024 × 1024 | 747,04 s | 596,47 s | 20,2 % | 13,147 → 3,001 |
| 1536 × 1024 | 1138,32 s | 1066,01 s | 6,4 % | 3,498 → 0,740 |

Notas: son tiempos de denoising, no de generación extremo a extremo. El RMSE RGB usa valores de canal 0–255 y mide proximidad numérica, no calidad estética. La tabla corresponde a FP16 sin fusión; la fusión Q/K opcional redujo el tiempo de paso en caliente un 5,33 % en una prueba ABBA a 1024² y 4 pasos, sin reclamación de velocidad a 50 pasos.

## Requisitos de hardware

- VRAM/espacio estimado: aproximadamente 27 GB para todos los pesos más espacio de trabajo (transformer FP16 de 10,17 GB, text encoder, tokenizer y VAE FP32 separados).
- GPU recomendadas: Apple Silicon con al menos 32 GiB de memoria unificada (el autor prueba en M1 Max 32 GiB). No se documentan pruebas en M2/M3/M4.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo por la ruta MLX; en Apple Silicon, sí en configuraciones de 32 GiB o superiores. No se dispone de datos para 16 GiB o 24 GiB.
- Opciones de despliegue: runtime propio `moss_image_mlx` (wheel `moss_image_mlx-0.2.0+kikuta.2-py3-none-any.whl`), invocado con el comando `moss-mlx`. No es un pipeline estándar de mlx-lm ni de Diffusers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: denoising de 104,81 s a 512×384 y 596,47 s a 1024×1024 con 50 pasos en M1 Max. No se publican cifras de throughput por segundo ni de latencia extremo a extremo.
- Requisitos de software: Python 3.11+ (probado con 3.12), MLX 0.32.5.

## Comparativa con modelos similares

| Modelo | Parámetros (transformer) | Precisión | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kikuta/MOSS-Image-SFT-MLX-FP16 | 5.082.308.608 elementos | FP16 con residual fold | hasta 1536×1024 en benchmarks | Apache-2.0 | Hugging Face, runtime MLX propio |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible en la información | BF16 | no disponible | Apache-2.0 (según la release derivada) | Hugging Face |
| KBlueLeaf/MOSS-Image-FP16-fixed | no disponible en la información | FP16 con residual fold | no disponible | no disponible | Hugging Face |
| Felix Brener, port MLX (moss-image-mlx) | no disponible en la información | no disponible | no disponible | no disponible | GitHub |

La comparación cuantitativa con alternativas de la misma categoría (por ejemplo, otros DiT texto-a-imagen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión de pesos del SFT de OpenMOSS; los sesgos y limitaciones del modelo base se heredan y no se documentan aquí.
- Riesgo de alucinación visual y de fidelidad limitada al prompt: no se aportan métricas de calidad estética, solo RMSE numérico frente a FP32.
- El RMSE bajo no garantiza mejor calidad percibida; el autor lo indica explícitamente.
- La ruta FP16 no soporta LoRA, Turbo ni cuantización del DiT, lo que limita el ajuste fino y la reducción de memoria.
- Requiere descargar componentes adicionales del modelo original (text encoder, tokenizer, VAE) desde una revisión concreta; sin ellos el transformer no funciona.
- El runtime no es un pipeline estándar de Diffusers ni de mlx-lm, lo que complica la integración con herramientas existentes.
- Solo se documenta funcionamiento en Apple Silicon; no hay soporte ni pruebas en CUDA, ROCm ni CPU convencional.
- Consumo de memoria elevado (~27 GB en total), lo que excluye Macs de 16 GiB.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de LICENSE y NOTICE y la atribución a OpenMOSS, KBlueLeaf y Felix Brener.
- No se dispone de información sobre idiomas soportados por el text encoder ni sobre sesgos culturales o de representación.

## Enlaces

- Hugging Face: https://huggingface.co/kikuta/MOSS-Image-SFT-MLX-FP16
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Método residual fold de KBlueLeaf: https://huggingface.co/KBlueLeaf/MOSS-Image-FP16-fixed
- Port MLX de Felix Brener: https://github.com/felix-ab/moss-image-mlx
- Código del runtime: https://huggingface.co/kikuta/MOSS-Image-SFT-MLX-FP16/tree/main/runtime
- Metadatos de conversión: https://huggingface.co/kikuta/MOSS-Image-SFT-MLX-FP16/blob/main/transformer/fp16_conversion.json
- Checksums: https://huggingface.co/kikuta/MOSS-Image-SFT-MLX-FP16/blob/main/SHA256SUMS
- Resumen de benchmarks: https://huggingface.co/kikuta/MOSS-Image-SFT-MLX-FP16/blob/main/benchmarks.json
