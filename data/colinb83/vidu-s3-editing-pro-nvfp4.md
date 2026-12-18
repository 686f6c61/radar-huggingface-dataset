# colinb83/Vidu-S3-Editing-Pro-NVFP4

## Resumen
Vidu-S3-Editing-Pro-NVFP4 es una versión re-cuantizada a NVFP4 del backbone de Vidu S3 Editing Pro, un modelo de generación y edición de vídeo con arquitectura Mixture of Experts (MoE) de 256 expertos, enrutado top-8 y 28 bloques MoE. Lo publica el usuario colinb83 como adaptación del modelo base GensPI/Vidu-S3, y no añade entrenamiento ni fine-tuning: únicamente convierte los pesos bf16 originales a FP4 con escalas por bloque (E4M3 cada 16 entradas y una escala global FP32 por matriz de experto).

El objetivo es aprovechar los tensor cores FP4 de las GPU NVIDIA Blackwell para acelerar la inferencia del backbone. Según los datos del autor, el paso del backbone pasa de 0,54 s a 0,26 s (2,08×) en una RTX PRO 6000, y una edición completa oficial baja de 213 s a 177 s. El repositorio ocupa 76,8 GB e incluye el backbone completo en NVFP4 (expertos, proyecciones y resto de capas), por lo que no requiere el backbone original en `quantized/` ni `bf16/`; el refiner, los VAE y los encoders siguen viniendo de la release original de GensPI/Vidu-S3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con bloques MoE): 256 expertos, enrutado top-8, 28 bloques MoE |
| Parametros totales | 120,5 B en NVFP4 (112,7 B en expertos enrutados + 7,8 B en 173 capas de proyecciones); total del backbone no disponible |
| Parametros activos | no disponible (top-8 sobre 256 expertos, pero sin cifra oficial de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: valores E2M1 con escala E4M3 por cada 16 entradas y escala FP32 por matriz de experto; activaciones cuantizadas a NVFP4 por fila enroutada |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license (license: other) |
| Formato de pesos | safetensors (un fichero por bloque MoE `experts-blockNN.safetensors`, más `dense-blockNN.safetensors` y `rest/`) |

## Arquitectura y entrenamiento
El modelo es un backbone de generación y edición de vídeo basado en bloques MoE: 28 bloques con 256 expertos y enrutado top-8. Cada experto es un MLP `fc2(gelu(fc1(x)))` con tamaño oculto 1920. El autor indica que los pesos provienen del export bf16 oficial `editing-pro/backbone/bf16`, donde cada matriz estaba almacenada en cuatro slices de tensor-parallel; esos slices se concatenaron de forma exacta (sin escalas por slice en bf16) y después se re-cuantizaron a NVFP4. Las proyecciones corresponden a 173 capas (QKV, salida de atención y fc1/fc2 de MLP), y el resto del backbone (router, norms, embeddings, AdaLN y capas bf16 restantes) se copia byte a byte del export W4A8 oficial.

No hubo entrenamiento, fine-tuning ni destilación durante la conversión. La innovación técnica es la cuantización NVFP4 con escalas por bloque de 16 entradas, donde el factor de escala de cada bloque es `amax/6 × f` con `f ∈ {1.0, 0.95, …, 0.7}` elegido para minimizar el error cuadrático del bloque. En inferencia, las activaciones se cuantizan a NVFP4 por fila enroutada (E4M3 cada 16, FP32 por fila) y ambos operandos pasan por `tl.dot_scaled` (Triton 3.6, sm_120), de modo que la matemática de expertos es NVFP4 × NVFP4. El error relativo por matriz frente a bf16 es del 8,8 %.

## Capacidades
- Generación de vídeo y edición de vídeo (el modelo base es Vidu S3 Editing Pro).
- Backbone MoE con 256 expertos y enrutado top-8 para escalar capacidad manteniendo coste de activación bajo.
- Inferencia acelerada con tensor cores FP4 en GPU NVIDIA Blackwell (sm_120).
- Integración con ComfyUI mediante el nodo `ComfyUI-Vidu-S3-NVFP4`, que aporta kernels, scripts de conversión y workflows de ejemplo.
- Ejecución con presets de memoria reducida (preset `32 GB`) para GPUs de 32 GB como la RTX 5090.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso
- Edición de vídeo en producción con ComfyUI: el modelo se integra como nodo en un workflow de ComfyUI y permite aplicar ediciones sobre vídeo de 30 s a 832×1248; el preset de 32 GB hace viable el flujo en una RTX 5090 con 64 GB de RAM.
- Aceleración de pipelines existentes de Vidu S3: al ser un backbone completo en NVFP4, sustituye al backbone original sin cambiar el refiner, los VAE ni los encoders, reduciendo el tiempo por paso de 0,54 s a 0,26 s en RTX PRO 6000.
- Prototipado de edición de vídeo en estaciones de trabajo Blackwell: una RTX PRO 6000 de 96 GB mantiene todos los bloques residentes y completa la edición oficial en 177 s, adecuado para iteración rápida de prompts y parámetros.
- Investigación sobre cuantización FP4: los scripts `quantize_nvfp4_experts.py` y `quantize_nvfp4_dense.py` y los resultados de error (8,8 % relativo) sirven como referencia reproducible para estudiar NVFP4 en modelos MoE de vídeo.
- Evaluación de despliegue en VRAM limitada: el preset de 32 GB con 7 de 29 bloques residentes permite medir el compromiso entre memoria y latencia (unos 6,3 s por paso de backbone) antes de invertir en hardware mayor.
- Generación de vídeo con requisitos de calidad visual estrictos: el autor reporta que no hay diferencia perceptible en una comparación lado a lado frente a bf16, por lo que es apto para flujos donde la fidelidad visual es prioritaria.

## Benchmarks y rendimiento
Datos medidos por el autor en Linux con RTX PRO 6000 Blackwell (96 GB), PyTorch 2.11 (CUDA 13.0) y Triton 3.6, ejemplo oficial de Editing Pro, todos los bloques residentes, seed 42, media de pasos de denoise 1–10:

| Configuracion | s/paso | Edicion completa |
|---|---|---|
| off (nodo original) | 0,54 | 213 s |
| fast (slices fusionados, tiles mayores) | 0,47 | 214 s |
| fast+nvfp4-all (estos pesos) | 0,26 | 177 s |

RTX 5090 (32 GB) simulada con 64 GB de RAM, VRAM contenida por debajo de 28 GiB y RAM por debajo de 54 GB: la edición oficial completa de 30 s (832×1248) termina en 1.358 s con el preset `32 GB`, con 7 de 29 bloques residentes y unos 6,3 s por paso de backbone. Error de pesos: 8,8 % relativo por matriz frente a bf16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- GPU NVIDIA Blackwell con tensor cores FP4 (sm_120) y 32 GB de VRAM o más; el autor indica explícitamente este requisito.
- RTX PRO 6000 Blackwell (96 GB): todos los bloques residentes, 0,26 s por paso de backbone, edición completa en 177 s.
- RTX 5090 (32 GB): soportada mediante el preset `32 GB`; requiere unos 64 GB de RAM (proceso contenido bajo 54 GB) y completa la edición oficial de 30 s en 1.358 s.
- Tamaño en disco: 76,8 GB para el backbone completo (63,4 GB de expertos + 4,4 GB de proyecciones + 8,9 GB de `rest/`).
- Software: Triton 3.6 o superior, PyTorch 2.11 con CUDA 13.0 (entorno medido) y el nodo `ComfyUI-Vidu-S3-NVFP4`, que es obligatorio para ejecutar estos pesos.
- Opciones de despliegue: ComfyUI a través del nodo del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 0,26 s por paso de backbone en RTX PRO 6000; unos 6,3 s por paso en RTX 5090 simulada con preset de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu-S3-Editing-Pro-NVFP4 (este) | 120,5 B en NVFP4 | no disponible | 0,26 s/paso backbone en RTX PRO 6000 | vidu-s3-community-model-license | Hugging Face (colinb83) |
| Vidu S3 Editing Pro (bf16 original) | no disponible | no disponible | 0,54 s/paso backbone en RTX PRO 6000 | vidu-s3-community-model-license | Hugging Face (GensPI/Vidu-S3) |
| Vidu-S3-Avatar-Pro-NVFP4 | no disponible | no disponible | no disponible | vidu-s3-community-model-license | Hugging Face (colinb83) |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de otros modelos de generación de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias
- Requiere hardware NVIDIA Blackwell con tensor cores FP4; no funciona en GPU Ampere, Ada u otras arquitecturas sin soporte NVFP4.
- Depende del nodo `ComfyUI-Vidu-S3-NVFP4` y de Triton 3.6+; sin ese entorno los pesos no son utilizables.
- La cuantización introduce un error relativo del 8,8 % por matriz frente a bf16; el autor reporta que no hay diferencia visual perceptible, pero es una afirmación cualitativa sin métricas objetivas publicadas.
- El refiner, los VAE y los encoders no están incluidos y deben obtenerse de la release original GensPI/Vidu-S3.
- Licencia `vidu-s3-community-model-license` (license: other): es necesario revisar sus términos antes de cualquier uso comercial; el autor documenta las modificaciones según la sección III.1(c) de la licencia.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- El rendimiento en RTX 5090 se midió de forma simulada (limitando VRAM y RAM por software), no en hardware real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/colinb83/Vidu-S3-Editing-Pro-NVFP4
- Modelo base: https://huggingface.co/GensPI/Vidu-S3
- Variante Avatar Pro NVFP4: https://huggingface.co/colinb83/Vidu-S3-Avatar-Pro-NVFP4
- Repositorio del nodo ComfyUI: https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4
- Scripts de conversión: https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4/tree/main/nvfp4_tools
