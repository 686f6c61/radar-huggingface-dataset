# andrepato/ACE-Step-1.5-turbo-dit-4bit

## Resumen

ACE-Step 1.5 turbo DiT 4-bit es una variante pre-cuantizada del modelo de generación de audio a partir de texto ACE-Step 1.5 turbo, adaptada al framework MLX de Apple para su ejecución en hardware de la compañía. La publica el usuario andrepato como artefacto derivado de `mlx-community/ACE-Step-1.5-turbo-bf16`, con el objetivo concreto de encajar en el límite de memoria por aplicación de un iPhone de 4 GB (aproximadamente 2,46 GB), cota que el DiT en bf16 no respeta durante la carga y el proceso de denoising.

El modelo conserva la arquitectura del original (un transformer de difusión, DiT, que opera sobre latentes de audio) y solo modifica la cuantización de las capas lineales del decoder. Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: no se ha reentrenado ni ajustado, y el autor declara explícitamente que no reclama calidad de audio, sino que la validación se hace mediante escucha en dispositivo.

Su relevancia es acotada pero clara para quien quiera ejecutar generación texto-a-audio en ecosistema Apple (macOS o iOS) con un presupuesto de memoria muy ajustado. El repositorio tiene 2,6 GB y 2.393.872.518 parámetros totales según los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) sobre latentes de audio, derivado de ACE-Step 1.5 turbo |
| Parametros totales | 2.393.872.518 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4 bits, group size 64, solo en las 264 capas Linear de `decoder.layers.*`; el resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), `model.safetensors`, `config.json`, `silence_latent.safetensors` |
| Tamano del repo | 2,6 GB (2.617.333.955 bytes) |
| Libreria | mlx |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACE-Step 1.5 turbo: un transformer de difusión (DiT) que genera latentes de audio condicionados por texto, con un codificador de condición, un tokenizador/descodificador FSQ y un decoder con proyecciones de entrada y salida. Este artefacto no entrena nada: parte de la revisión fijada `017ae1ba083087d8ac3770d0b7d9e30fe9fc1081` de `mlx-community/ACE-Step-1.5-turbo-bf16` y aplica la misma cuantización que el propio motor del modelo (`ACEStepModel.quantizeDiT(groupSize: 64, bits: 4)`) ejecutaría en carga.

La cuantización afecta a 264 capas `Linear` dentro de `decoder.layers.*`: por capa, las proyecciones q/k/v/o de self-attention y cross-attention y las proyecciones gate/up/down del MLP. El resto de componentes (codificador de condición, tokenizador FSQ, `proj_in`/`proj_out`, normas) permanece en bf16 bit a bit idéntico al origen. Los pesos del decoder pasan de 3.019.898.880 bytes en bf16 a 849.346.560 bytes empaquetados en uint32 con escalas y sesgos bf16. El error de dequantización medido con `dequantize` de MLX es un RMSE relativo de 0,088–0,106 (mediana 0,095) en las 264 capas. No hay datos sobre el dataset de entrenamiento original, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Generación de audio a partir de descripciones de texto (text-to-audio), heredada de ACE-Step 1.5 turbo.
- Condicionamiento por texto mediante codificador de condición y tokenizador FSQ.
- Generación de latentes de audio con proceso de denoising iterativo (diffusion).
- Ejecución nativa en MLX sobre Apple Silicon (CPU/GPU unificada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de efectos de sonido y ambientes en apps iOS: el bundle de 2,6 GB y la cuantización 4 bits permiten cargar el DiT dentro del límite de memoria por app de un iPhone de 4 GB, algo que el bf16 no consigue.
- Prototipado de audio en macOS: con MLX se puede iterar sobre prompts de texto a audio en un Mac con memoria unificada sin depender de CUDA ni de servicios en la nube.
- Aplicaciones de creación musical asistida: el modelo original ACE-Step está orientado a generación musical; esta variante permite integrar esa función en apps ligeras con presupuesto de memoria estricto.
- Pruebas de concepto de pipelines text-to-audio en el borde (on-device): útil para evaluar latencia y calidad de un DiT cuantizado sin infraestructura de servidor.
- Investigación sobre cuantización de modelos de difusión: el repositorio documenta métricas de error de dequantización (RMSE relativo 0,088–0,106) y permite reproducir el proceso.
- Integración en herramientas de edición de audio para escritorio en Apple Silicon: generación de clips o capas de sonido bajo demanda desde una descripción textual.
- Evaluación comparativa de calidad audio bf16 frente a 4 bits: el autor plantea la validación mediante escucha en dispositivo, lo que sirve como caso de estudio metodológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas internas de cuantización: RMSE relativo de dequantización de 0,088–0,106 (mediana 0,095) en las 264 capas lineales del decoder, y la reducción de tamaño del decoder de 3.019.898.880 a 849.346.560 bytes.

## Requisitos de hardware

- VRAM/memoria: el bundle completo ocupa 2,6 GB; el límite objetivo de diseño es de aproximadamente 2,46 GB de memoria por aplicación, suficiente para un iPhone de 4 GB con MLX.
- Hardware objetivo: Apple Silicon (iPhone, iPad, Mac con chip M-series); el autor lo produjo con MLX en CPU y lo valida en dispositivo.
- GPU NVIDIA/AMD: no aplicable; el formato es MLX y no se distribuyen pesos GGUF ni safetensors estándar de PyTorch.
- Despliegue: MLX (Python en macOS, MLX en iOS); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andrepato/ACE-Step-1.5-turbo-dit-4bit | 2.393.872.518 | no disponible | MLX 4 bits (decoder) | MIT | Hugging Face, MLX |
| mlx-community/ACE-Step-1.5-turbo-bf16 | mismo modelo base | no disponible | bf16 | MIT | Hugging Face, MLX |
| ACE-Step 1.5 (original) | no disponible | no disponible | bf16/fp16 (segun distribucion) | MIT | Hugging Face |

La comparación principal es con el modelo bf16 del que deriva: misma arquitectura y licencia, pero el bundle 4 bits reduce el tamaño total de 4.787.825.596 a 2.617.333.955 bytes. No se dispone de datos de benchmarks para comparar rendimiento de calidad entre ambas variantes.

## Limitaciones y advertencias

- El autor no reclama calidad de audio: la aceptación del bundle se basa en una comprobación de escucha en dispositivo, no en métricas objetivas.
- La cuantización 4 bits introduce un error de dequantización con RMSE relativo de hasta 0,106; puede degradar la fidelidad del audio respecto al bf16.
- Solo se cuantiza el decoder; el resto del modelo permanece en bf16, por lo que el ahorro de memoria es parcial.
- Formato exclusivo MLX: no es portable a CUDA, ROCm ni a runtimes estándar de PyTorch sin conversión.
- Sin datos sobre sesgos, idiomas soportados, alucinación o comportamiento en dominios específicos.
- Licencia MIT permite uso comercial, pero el NOTICE del bundle original debe conservarse según indica el autor.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.
- No se documentan límites de longitud de prompt ni de audio generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit
- Modelo base bf16: https://huggingface.co/mlx-community/ACE-Step-1.5-turbo-bf16
- Repositorio ACE-Step (referencia del proyecto original): https://github.com/ace-step/ACE-Step
- Documentación de MLX: https://ml-explore.github.io/mlx/
