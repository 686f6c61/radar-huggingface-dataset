# goodmai/Z-Image-MACaQ-Diff4Diff-W4A4

## Resumen

Z-Image-MACaQ-Diff4Diff-W4A4 es una versión cuantizada del modelo de generación de imágenes texto-a-imagen Z-Image (Tongyi-MAI), publicada originalmente por el equipo de Huawei CSL y replicada sin modificaciones por el usuario goodmai bajo el formato de espejo Basalt. El modelo aplica la técnica de cuantización MACaQ (arXiv:2611.10649) junto con la corrección de activaciones Diff4Diff (arXiv:2611.36272) para reducir el transformer de difusión a precisión W4A4 (pesos y activaciones de 4 bits), manteniendo una corrección SVD de rango 32 en BF16.

El resultado es un checkpoint de aproximadamente 3,64 GB de pesos del transformer (3.415.568.448 parámetros totales) que acelera la inferencia un 1,61× respecto al modelo BF16 original, con una pérdida de calidad mínima medida en PSNR (18,01 dB) y LPIPS (0,3832) frente a la referencia. Es relevante para desarrolladores que necesitan desplegar generación de imágenes de alta resolución en hardware con VRAM limitada sin renunciar a la fidelidad visual.

La arquitectura subyacente es la del transformer de difusión de Z-Image; el checkpoint solo contiene el transformer cuantizado, mientras que el codificador de texto, el tokenizador, el VAE y el scheduler se cargan automáticamente desde el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de Z-Image, cuantizado W4A4 |
| Parametros totales | 3.415.568.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, sin contexto de texto declarado) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones de 4 bits) con corrección SVD de rango 32 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint MACaQ macaq-diffusers-v1) |

## Arquitectura y entrenamiento

El modelo parte de Z-Image, un transformer de difusión para generación de imágenes. Sobre esa base se aplica MACaQ, un método de cuantización calibrada agnóstica al modelo que reduce pesos y activaciones a 4 bits (W4A4). Para compensar la pérdida de precisión se añade Diff4Diff, una técnica de cuantización diferencial de activaciones específica para transformers de difusión, junto con una corrección de descomposición en valores singulares (SVD) de rango 32 en BF16. La inferencia fusionada se ejecuta mediante kernels Triton, y Diff4Diff, la corrección SVD y la inferencia fusionada se activan automáticamente al cargar el checkpoint.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable es la combinación de cuantización W4A4 con corrección SVD de bajo rango y un runtime fusionado que logra aceleración real en hardware sin kernels nativos de 4 bits separados.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución configurable (ejemplo documentado: 1024×1024).
- Control de pasos de muestreo (ejemplo: 28 pasos) y de escala de guidance (ejemplo: 4).
- Soporte de prompt negativo para describir contenido no deseado.
- Reproducibilidad mediante semilla fija (`--seed`).
- Inferencia acelerada mediante kernels Triton fusionados con Diff4Diff y corrección SVD automáticas.
- Carga automática del codificador de texto, tokenizador, VAE y scheduler desde el modelo base Z-Image.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de ilustraciones y arte conceptual: el modelo produce imágenes de 1024×1024 a partir de prompts descriptivos, adecuado para prototipado rápido de conceptos visuales gracias a su bajo consumo de VRAM frente al BF16.
- Despliegue en hardware con VRAM limitada: al reducir el transformer a W4A4 (3,64 GB de pesos), permite ejecutar generación de imágenes en GPUs de consumo que no podrían cargar el modelo BF16 completo.
- Generación por lotes en pipelines de contenido: la aceleración de 1,61× frente a BF16 reduce el coste por imagen en flujos de producción que generan muchas imágenes con semilla y parámetros fijos.
- Control fino de contenido mediante prompt negativo: útil en escenarios donde se necesita excluir elementos concretos (marcas de agua, estilos no deseados) de la salida.
- Investigación en cuantización de modelos generativos: sirve como referencia reproducible para comparar MACaQ + Diff4Diff frente a SVDQuant u otros métodos de cuantización W4A4.
- Integración en aplicaciones de diseño asistido: con parámetros de pasos y guidance ajustables, permite a herramientas de diseño generar variaciones controladas de una imagen base.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos frente a BF16 (1×) sobre 200 imágenes emparejadas:

| Metodo | Aceleracion | PSNR (dB) | LPIPS |
|---|---:|---:|---:|
| SVDQuant | 1,21× | 17,91 | 0,3945 |
| MACaQ + SVD + Diff4Diff | 1,61× | 18,01 | 0,3832 |

La referencia SVDQuant usa kernels nativos W4A4 y proyecciones SVD BF16 separadas; MACaQ usa el runtime Triton fusionado. Ambos emplean SVD de rango 32.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa 3,64 GB de pesos; el total depende de los componentes adicionales (codificador de texto, VAE) cargados desde el modelo base, no cuantificados en este checkpoint.
- GPU recomendadas: no especificadas en la model card; el uso de kernels Triton sugiere GPUs NVIDIA compatibles con Triton.
- Compatibilidad con GPU de consumo: probable gracias al reducido tamaño de pesos del transformer, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime Diffusers de MACaQ (`diffusers/cli.py`), con descarga vía `hf download` o `basalt models pull`.
- Latencia y throughput: aceleración de 1,61× respecto a BF16; no se publican valores absolutos de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-MACaQ-Diff4Diff-W4A4 | 3.415.568.448 | W4A4 + SVD r32 BF16 | 1,61× | Apache 2.0 | Hugging Face (espejo Basalt) |
| Z-Image (BF16) | no disponible | BF16 | 1× (referencia) | Apache 2.0 | Hugging Face (Tongyi-MAI) |
| SVDQuant (referencia W4A4) | no disponible | W4A4 + SVD r32 BF16 | 1,21× | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser una cuantizacion W4A4, existe una perdida de fidelidad medible frente a BF16 (PSNR 18,01 dB, LPIPS 0,3832), que puede ser perceptible en detalles finos.
- El checkpoint solo contiene el transformer cuantizado; requiere cargar el codificador de texto, tokenizador, VAE y scheduler desde el modelo base Z-Image, lo que anade dependencias y peso adicional no cuantizado.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion visual inherente a los modelos de difusion: puede generar elementos no solicitados o interpretar erróneamente prompts ambiguos.
- Idiomas soportados no declarados; el comportamiento multilingue del codificador de texto no se especifica en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Tongyi-MAI/Z-Image del que deriva.
- El modelo es un espejo no modificado; la responsabilidad de mantenimiento y soporte recae en el repositorio original huawei-csl.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/goodmai/Z-Image-MACaQ-Diff4Diff-W4A4
- Repositorio original: https://huggingface.co/huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Z-Image con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#z-image-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
