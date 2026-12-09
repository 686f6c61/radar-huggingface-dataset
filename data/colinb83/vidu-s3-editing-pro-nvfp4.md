# colinb83/Vidu-S3-Editing-Pro-NVFP4

## Resumen

Vidu-S3-Editing-Pro-NVFP4 es una re-cuantización a NVFP4 del backbone de Vidu S3 Editing Pro, un modelo de generación y edición de vídeo desarrollado por GensPI. El modelo original es una arquitectura MoE con 256 expertos, enrutamiento top-8 y 28 bloques MoE. Esta versión, publicada por el usuario colinb83, no entrena ni modifica el modelo: únicamente re-cuantiza los pesos de los expertos enrutados y de las proyecciones densas al formato NVFP4, aprovechando los núcleos tensoriales FP4 de las GPU NVIDIA Blackwell.

El paquete contiene 120.500 millones de parámetros en NVFP4 (112.700 millones en expertos enrutados y 7.800 millones en 173 capas de proyecciones de atención y MLP), distribuidos en 67,8 GB. El resto de componentes del modelo (router, normalizaciones, embeddings, capas bf16 restantes, refiner, VAE y encoders) se mantiene en la release original de GensPI/Vidu-S3.

La relevancia de esta ficha es práctica: demuestra una aceleración de 2,08× en el paso del backbone (de 0,54 s a 0,26 s) y reduce una edición completa de 213 s a 177 s en una RTX PRO 6000, con un error relativo de pesos del 8,8% frente a bf16 y sin diferencias visuales perceptibles en comparación lado a lado. Requiere hardware Blackwell y una extensión específica de ComfyUI para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos, top-8, 28 bloques MoE) sobre backbone de vídeo |
| Parámetros totales | 120.500 millones en NVFP4 (112.700 M expertos enrutados + 7.800 M proyecciones); el modelo completo incluye capas bf16 adicionales no cuantizadas |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1 con escala E4M3 por cada 16 entradas y escala FP32 por matriz de experto) |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license |
| Formato de pesos | safetensors (`experts-blockNN.safetensors`, `dense-blockNN.safetensors`) con codificación FP4 personalizada |

## Arquitectura y entrenamiento

El modelo base Vidu S3 Editing Pro es un MoE con 256 expertos, enrutamiento top-8 y 28 bloques MoE. Cada MLP de experto tiene tamaño oculto 1920 y se computa como `fc2(gelu(fc1(x)))`. Esta versión NVFP4 no introduce ningún entrenamiento, fine-tuning ni destilación: es una conversión pura de pesos. Los pesos originales en bf16 almacenaban cada matriz como cuatro slices de paralelismo tensorial; el proceso de conversión los concatena en matrices completas (exacto, ya que bf16 no tiene escalas por slice) y luego los re-cuantiza a NVFP4.

La cuantización usa valores E2M1 con una escala E4M3 por cada 16 entradas y una escala FP32 por matriz de experto. La escala de cada bloque de 16 se calcula como `amax/6 × f`, con `f ∈ {1.0, 0.95, …, 0.7}` elegido para minimizar el error cuadrático del bloque. En inferencia, las activaciones se cuantizan a NVFP4 por fila enrutada (E4M3 por cada 16, FP32 por fila) y ambos operandos pasan por `tl.dot_scaled` (Triton 3.6, sm_120), de modo que la aritmética de expertos es NVFP4 × NVFP4. Los scripts de conversión (`quantize_nvfp4_experts.py`, `quantize_nvfp4_dense.py`) están incluidos en el repositorio; en una RTX PRO 6000 los expertos se convirtieron en 3,4 minutos y las proyecciones en 14 segundos.

## Capacidades

- Generación y edición de vídeo: el modelo base Vidu S3 Editing Pro está orientado a tareas de edición de vídeo, y esta versión mantiene esa funcionalidad con pesos cuantizados.
- Aceleración por hardware: aprovecha los núcleos tensoriales FP4 de NVIDIA Blackwell para acelerar el cómputo de expertos y proyecciones.
- Integración con ComfyUI: el nodo ComfyUI-Vidu-S3-NVFP4 proporciona los kernels, los scripts de conversión, los flujos de trabajo de ejemplo y los resultados de test.
- Compatibilidad con el ecosistema original: el router, las normalizaciones, los embeddings, las capas bf16 restantes, el refiner, los VAE y los encoders provienen de la release original de GensPI/Vidu-S3.
- Modos de velocidad configurables: `off` (nodo original), `fast` (slices fusionados, tiles mayores) y `fast+nvfp4-all` (estos pesos).
- No se dispone de información sobre tool calling, function calling, agentes, capacidades multilingües ni modo thinking en la información proporcionada.

## Casos de uso

- Edición de vídeo en producción con ComfyUI: el modelo se integra como nodo en ComfyUI y permite aplicar ediciones sobre vídeo existente; la versión NVFP4 reduce el tiempo de edición completa de 213 s a 177 s en una RTX PRO 6000, lo que resulta adecuado para iterar con más rapidez en flujos de postproducción.
- Prototipado e iteración rápida: al reducir el paso del backbone de 0,54 s a 0,26 s, los equipos pueden probar más variaciones de edición en el mismo tiempo de cómputo, lo que acelera la experimentación creativa.
- Despliegue en estaciones de trabajo con GPU Blackwell: el paquete de 67,8 GB cabe en los 96 GB de una RTX PRO 6000, lo que permite ejecutar el modelo en una sola GPU profesional sin clúster multi-GPU.
- Investigación en cuantización de modelos MoE de vídeo: los scripts de conversión y los kernels Triton incluidos sirven como referencia reproducible para estudiar el impacto de NVFP4 en modelos de generación de vídeo.
- Evaluación comparativa de calidad de cuantización: el repositorio incluye resultados de error relativo por matriz (8,8% de media) y comparaciones lado a lado, útiles para equipos que necesiten validar la viabilidad de FP4 en sus propios pipelines.
- Automatización de pipelines de edición por lotes: la reducción del tiempo por edición y el soporte de ComfyUI permiten encadenar ediciones en lote sobre múltiples vídeos con un coste computacional menor por unidad.

## Benchmarks y rendimiento

Resultados medidos en Linux con RTX PRO 6000 Blackwell (96 GB), PyTorch 2.11 (CUDA 13.0) y Triton 3.6, usando ComfyUI-Vidu-S3-NVFP4, ejemplo oficial de Editing Pro, todos los bloques residentes, semilla 42, media de los pasos de denoise 1–10:

| Configuración | s/paso | Edición completa |
|---|---|---|
| off (nodo original) | 0,54 | 213 s |
| fast (slices fusionados, tiles mayores) | 0,47 | 214 s |
| fast+nvfp4-all (estos pesos) | 0,26 | 177 s |

Calidad de la cuantización:

| Métrica | Valor |
|---|---|
| Error relativo medio por matriz (expertos, 56 matrices) | 0,0878 (8,8%) |
| Error relativo medio por matriz (proyecciones, 173 capas) | 0,0881 (8,8%) |
| Diferencia visual en comparación lado a lado | no perceptible a simple vista |
| Coincidencia de kernels NVFP4 agrupados y densos con referencia de-cuantizada | dentro del 0,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria (núcleos tensoriales FP4), como la RTX PRO 6000 con 96 GB.
- VRAM estimada: el paquete NVFP4 ocupa 67,8 GB en disco (63,4 GB de expertos + 4,4 GB de proyecciones); se necesita espacio adicional para el resto de componentes del modelo (router, normas, embeddings, capas bf16, refiner, VAE, encoders) y para las activaciones.
- No cabe en GPU de consumo convencionales: requiere una GPU Blackwell profesional con memoria suficiente; no se dispone de datos para otras GPU.
- Software: Triton 3.6 o superior, PyTorch 2.11 con CUDA 13.0, y la extensión ComfyUI-Vidu-S3-NVFP4.
- Despliegue: mediante el nodo de ComfyUI; los pesos deben colocarse en `ComfyUI/models/Vidu-S3/editing-pro/backbone/nvfp4/`, junto a `quantized/`.
- Latencia y throughput: 0,26 s por paso del backbone y 177 s por edición completa en RTX PRO 6000 con `fast+nvfp4-all`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu-S3-Editing-Pro-NVFP4 | 120.500 M en NVFP4 (expertos + proyecciones) | no disponible | NVFP4 | vidu-s3-community-model-license | Hugging Face (colinb83) |
| Vidu-S3 (original, bf16) | no disponible | no disponible | bf16 | vidu-s3-community-model-license | Hugging Face (GensPI) |
| Vidu-S3-Avatar-Pro-NVFP4 | no disponible | no disponible | NVFP4 | vidu-s3-community-model-license | Hugging Face (colinb83) |

No se dispone de información sobre otros modelos de generación o edición de vídeo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell con núcleos tensoriales FP4; no funciona en GPU Ampere, Ada u otras arquitecturas sin soporte FP4.
- Depende de la extensión ComfyUI-Vidu-S3-NVFP4 y de Triton 3.6 o superior; sin ellos los pesos no se pueden ejecutar.
- La cuantización introduce un error relativo de pesos del 8,8% por matriz frente a bf16; aunque no se percibe visualmente en la comparación realizada, puede afectar a casos límite no evaluados.
- Solo se cuantizan los expertos enrutados y 173 capas de proyecciones; el resto del modelo (router, normas, embeddings, capas bf16, refiner, VAE, encoders) debe descargarse de la release original de GensPI/Vidu-S3.
- Licencia `vidu-s3-community-model-license`: es necesario revisar los términos del archivo LICENSE para uso comercial; la licencia es distinta de las licencias open source habituales.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09; se trata de una publicación muy reciente y sin validación comunitaria amplia.
- Los resultados de rendimiento proceden de una única configuración de hardware (RTX PRO 6000, PyTorch 2.11, CUDA 13.0, Triton 3.6) y un único ejemplo oficial; no se garantiza que se reproduzcan en otros entornos.

## Enlaces

- [Hugging Face: colinb83/Vidu-S3-Editing-Pro-NVFP4](https://huggingface.co/colinb83/Vidu-S3-Editing-Pro-NVFP4)
- [Modelo base: GensPI/Vidu-S3](https://huggingface.co/GensPI/Vidu-S3)
- [Pesos NVFP4 Avatar Pro](https://huggingface.co/colinb83/Vidu-S3-Avatar-Pro-NVFP4)
- [Repositorio ComfyUI-Vidu-S3-NVFP4](https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4)
- [Scripts de conversión NVFP4](https://github.com/Colnb83/ComfyUI-Vidu-S3-NVFP4/tree/main/nvfp4_tools)
