# goodmai/Ideogram-4.6-dev-PV-MACaQ-4bit-Affine-MLX

## Resumen

Ideogram-4.6-dev-PV-MACaQ-4bit-Affine-MLX es una cuantización de 4 bits del modelo de generación de imágenes Ideogram-4.6-dev, publicada por el usuario goodmai sobre el checkpoint intermedio de 8 bits de mlx-community. El modelo combina un transformer de difusión de 34 capas (`Ideogram46Transformer2DModel`) con un codificador de texto `Qwen3VL` y un VAE `AutoencoderKLFlux2`, todo ello empaquetado para el framework MLX de Apple Silicon mediante el formato Basalt.

La propuesta técnica del repositorio no es solo reducir precisión, sino aplicar un esquema de cuantización propietario denominado PV-MACaQ (block-64 con transformada de Walsh-Hadamard como pre-escalado y un paso de refinamiento PV-polish). Según las métricas del autor, esta técnica mejora la relación señal-ruido de cuantización (SQNR) de 20,77 dB a 21,34 dB respecto a un 4-bit RTN ingenuo y reduce el error cuadrático medio un 12,3%, manteniendo un peso de 9,98 GB frente a los 17,53 GB del checkpoint de origen.

El modelo es relevante para desarrolladores que quieran ejecutar generación de imágenes texto-a-imagen de una familia de modelos de gran tamaño en hardware Apple Silicon con memoria unificada limitada, ya que el empaquetado de 4 bits permite cargar el modelo completo en configuraciones donde la versión de 8 bits no cabría. No obstante, la información pública disponible es escasa: no se detallan la licencia, los idiomas soportados ni los resultados cualitativos de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de 34 capas (`Ideogram46Transformer2DModel`) + codificador de texto `Qwen3VL` + VAE `AutoencoderKLFlux2` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PV-MACaQ 4-bit Affine (g64/g32, Walsh-Hadamard pre_scale, PV-polish); 532 módulos cuantizados, 397 módulos BF16/F32 protegidos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 7 shards, 9,98 GB |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de difusión latente texto-a-imagen. El codificador de texto `Qwen3VL` procesa los prompts y produce embeddings condicionantes; el transformer de difusión `Ideogram46Transformer2DModel` de 34 capas opera en el espacio latente del VAE `AutoencoderKLFlux2`, que decodifica los latentes a píxeles. La cuantización afecta a 280 módulos del transformer (4,87 GB) y 252 módulos del codificador de texto (4,80 GB), mientras que el VAE se conserva sin cuantizar (0,31 GB) y los embeddings, normalizaciones, convoluciones y cabezales se mantienen en BF16/F32 (397 módulos protegidos).

La innovación técnica del repositorio es el esquema PV-MACaQ: cuantización affine de 4 bits con bloques de 64 elementos, pre-escalado mediante transformada de Walsh-Hadamard para redistribuir la energía de los pesos y un paso de refinamiento (PV-polish) que ajusta los valores cuantizados. El autor reporta una mejora de SQNR de 20,77 dB a 21,34 dB frente a RTN 4-bit y una reducción de MSE del 12,3%. No se dispone de información sobre el proceso de entrenamiento original de Ideogram-4.6-dev (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre si la cuantización se validó con métricas de calidad de imagen como FID o CLIP score.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, mediante pipeline `text-to-image`.
- Condicionamiento textual a través del codificador `Qwen3VL`, que aporta capacidad de comprensión de prompts complejos.
- Ejecución en Apple Silicon mediante MLX y el formato Basalt (`model_type: ideogram_4_6`).
- Cuantización de 4 bits con pesos empaquetados en safetensors, compatible con el runtime MLX.
- No se ha documentado soporte de tool calling, function calling, agentes, modo thinking, visión de entrada, audio ni otras capacidades multimodales más allá del pipeline texto-a-imagen.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de imágenes en local sobre Mac con Apple Silicon: el empaquetado de 9,98 GB permite cargar el modelo en equipos con memoria unificada de 16-24 GB, algo inviable con el checkpoint de 8 bits de 17,53 GB.
- Prototipado rápido de pipelines texto-a-imagen en entornos de desarrollo macOS: al usar MLX de forma nativa, se integra en flujos de trabajo Python sin necesidad de GPU NVIDIA ni CUDA.
- Generación de ilustraciones y material gráfico para aplicaciones de escritorio: el modelo puede invocarse desde una app macOS que consuma MLX para producir imágenes bajo demanda.
- Investigación en cuantización de modelos generativos: el repositorio incluye un informe de SQNR por capa (`sqnr_report.md`) útil para estudiar el impacto del esquema PV-MACaQ en un transformer de difusión.
- Evaluación comparativa de esquemas de cuantización: sirve como referencia para comparar 4-bit RTN frente a PV-MACaQ en términos de SQNR y MSE en modelos de imagen de gran tamaño.
- Despliegue en entornos con restricciones de memoria: al reducir el peso a 1,76x, permite servir el modelo en hardware donde la versión de 8 bits no cabría, a costa de una posible pérdida de calidad aún no cuantificada públicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. El autor solo reporta métricas de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio de pesos (RTN 4-bit -> PV-MACaQ 4-bit) | 20,77 dB -> 21,34 dB (+0,57 dB; polish +0,20 dB) |
| Reducción de MSE frente a RTN 4-bit ingenuo | -12,3% |
| Huella del checkpoint de origen | 17,53 GB |
| Huella del pack cuantizado | 9,98 GB (7 shards, compresión 1,76x) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack pesa 9,98 GB en disco; en ejecución hay que sumar los buffers de activación y el VAE, por lo que se recomienda un mínimo de 16 GB de memoria unificada y idealmente 24-32 GB para prompts largos y resoluciones altas.
- GPU recomendadas: Apple Silicon con MLX (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No está pensado para CUDA/NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o superior; no aplica a GPU discretas NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: runtime MLX y formato Basalt (`model_type: ideogram_4_6`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ideogram-4.6-dev-PV-MACaQ-4bit-Affine-MLX | Texto-a-imagen (difusión) | 9,98 GB | PV-MACaQ 4-bit | no disponible | Hugging Face (MLX) |
| mlx-community/Ideogram-4.6-dev-8bit | Texto-a-imagen (difusión) | 17,53 GB | 8-bit | no disponible | Hugging Face (MLX) |
| Ideogram-4.6-dev (original) | Texto-a-imagen (difusión) | no disponible | BF16/FP16 | no disponible | Referenciado como base |

No se dispone de datos de rendimiento cualitativo (FID, CLIP) para comparar la calidad de generación entre estas variantes.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial del modelo ni del checkpoint base.
- No se han publicado evaluaciones de calidad de imagen del pack de 4 bits frente al de 8 bits; la reducción de MSE del 12,3% no garantiza una degradación visual aceptable en todos los casos.
- El esquema PV-MACaQ es específico del autor y no está estandarizado; la reproducibilidad y compatibilidad con futuras versiones de MLX/Basalt no están garantizadas.
- El modelo está atado al ecosistema MLX y Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversión.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión texto-a-imagen; no se documentan mitigaciones.
- Idiomas soportados no declarados; el comportamiento con prompts en castellano no está verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- El VAE se mantiene sin cuantizar, por lo que el ahorro de memoria se concentra en transformer y codificador de texto.

## Enlaces

- [Hugging Face: goodmai/Ideogram-4.6-dev-PV-MACaQ-4bit-Affine-MLX](https://huggingface.co/goodmai/Ideogram-4.6-dev-PV-MACaQ-4bit-Affine-MLX)
- [Checkpoint base: mlx-community/Ideogram-4.6-dev-8bit](https://huggingface.co/mlx-community/Ideogram-4.6-dev-8bit)
- Informe SQNR por capa: `sqnr_report.md` (incluido en el repositorio)
