# huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4

## Resumen

Z-Image-MACaQ-Diff4Diff-W4A4 es un checkpoint cuantizado del modelo de generación de imágenes texto-a-imagen Z-Image, desarrollado originalmente por Tongyi-MAI (Alibaba) y adaptado por el laboratorio huawei-csl. El modelo aplica una cuantización de pesos y activaciones a 4 bits (W4A4) sobre el transformer de difusión, combinando dos técnicas propietarias: MACaQ, un método de cuantización calibrada agnóstica al modelo, y Diff4Diff, una técnica de cuantización diferencial de activaciones específica para transformers de difusión.

El resultado es un checkpoint de aproximadamente 3.415 millones de parámetros en el transformer cuantizado (3,64 GB de pesos) que, según el autor, ofrece una aceleración de 1,61× frente al modelo BF16 original manteniendo una calidad visual muy cercana (PSNR de 18,01 dB y LPIPS de 0,3832 frente a la referencia BF16). Incorpora además una corrección SVD de rango 32 en BF16 para compensar la pérdida de precisión introducida por la cuantización.

La relevancia de este modelo reside en su enfoque práctico: permite desplegar un generador de imágenes de alta calidad en hardware con recursos limitados, reduciendo el coste computacional y la memoria necesarios sin renunciar de forma significativa a la fidelidad de las imágenes generadas. Se distribuye bajo licencia Apache 2.0 y requiere el runtime MACaQ (basado en Triton) para su carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) cuantizado W4A4, con corrección SVD de rango 32 en BF16 |
| Parametros totales | 3.415.568.448 (transformer cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits); corrección SVD en BF16; pesos del transformer en 3,64 GB |
| Idiomas soportados | No disponible (prompts de texto; el modelo base Z-Image no especifica idiomas en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Z-Image, un transformer de difusión (DiT) para generación texto-a-imagen. Sobre esta arquitectura, huawei-csl aplica una cuantización post-entrenamiento W4A4 (4 bits para pesos y activaciones) mediante dos técnicas complementarias. MACaQ es un método de cuantización calibrada agnóstica al modelo que ajusta los parámetros de cuantización para minimizar el error; Diff4Diff es una técnica de cuantización diferencial de activaciones diseñada específicamente para transformers de difusión, que explota la estructura temporal del proceso de difusión.

Para compensar la pérdida de precisión, se añade una corrección de descomposición en valores singulares (SVD) de rango 32 en BF16, que captura las componentes de mayor energía de las matrices de pesos. La inferencia utiliza un runtime fusionado en Triton que integra las operaciones cuantizadas y la corrección SVD, logrando una aceleración de 1,61× frente a BF16. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución de 1024×1024 (y otras resoluciones configurables mediante altura y anchura).
- Soporte de prompts negativos para especificar contenido no deseado.
- Control de pasos de muestreo (por defecto 28), escala de guía (guidance) y semilla para reproducibilidad.
- Inferencia cuantizada W4A4 con corrección SVD integrada y runtime fusionado en Triton.
- Compatibilidad con el ecosistema Diffusers mediante el CLI de MACaQ.
- Carga automática del codificador de texto, tokenizador, VAE y planificador desde el modelo base original.

## Casos de uso

- Generación de imágenes en producción con recursos limitados: el checkpoint cuantizado reduce el uso de memoria y acelera la inferencia (1,61×), lo que permite desplegar generación de imágenes en GPUs de gama media o en entornos con presupuesto computacional ajustado.
- Prototipado rápido de aplicaciones creativas: gracias a la aceleración y al menor coste de memoria, los equipos pueden iterar sobre prompts y configuraciones de muestreo con menor latencia.
- Generación de ilustraciones y contenido visual para marketing: el modelo produce imágenes de 1024×1024 con control de estilo mediante prompts y prompts negativos, adecuado para borradores y material visual.
- Integración en pipelines de Diffusers: al cargarse con el CLI de MACaQ y ser compatible con Diffusers, puede incorporarse en flujos automatizados de generación por lotes.
- Investigación en cuantización de modelos generativos: sirve como referencia práctica para evaluar técnicas W4A4 (MACaQ, Diff4Diff) sobre transformers de difusión, con métricas PSNR y LPIPS publicadas.
- Despliegue en entornos con restricciones de memoria: los 3,64 GB de pesos del transformer cuantizado permiten ejecutar el modelo en GPUs con VRAM moderada, ampliando el acceso a la generación de imágenes de calidad.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos frente a BF16 (1×) sobre 200 imágenes emparejadas:

| Metodo | Aceleracion | PSNR (dB) | LPIPS |
|---|---:|---:|---:|
| SVDQuant | 1,21× | 17,91 | 0,3945 |
| MACaQ + SVD + Diff4Diff | 1,61× | 18,01 | 0,3832 |

La referencia SVDQuant utiliza kernels W4A4 nativos y proyecciones SVD BF16 separadas; MACaQ emplea el runtime fusionado en Triton. Ambos usan SVD de rango 32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos del transformer cuantizado ocupan 3,64 GB, a lo que hay que sumar el codificador de texto, el VAE, el planificador y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada; el runtime usa kernels Triton, por lo que se requiere una GPU compatible con Triton (típicamente NVIDIA).
- Cabe en GPU de consumo: probablemente sí en GPUs con suficiente VRAM para el conjunto del pipeline, aunque el dato exacto no está disponible.
- Opciones de despliegue: runtime MACaQ (basado en Diffusers) con kernels fusionados en Triton; CLI `diffusers/cli.py run`.
- Latencia y throughput: se reporta una aceleración de 1,61× frente a BF16, pero no se proporcionan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Aceleracion | PSNR (dB) | LPIPS | Licencia |
|---|---|---:|---:|---:|---:|---|
| Z-Image-MACaQ-Diff4Diff-W4A4 | 3.415.568.448 | W4A4 + SVD r32 | 1,61× | 18,01 | 0,3832 | Apache 2.0 |
| Z-Image con SVDQuant | No disponible | W4A4 + SVD r32 | 1,21× | 17,91 | 0,3945 | No disponible |
| Z-Image (BF16, base) | No disponible | BF16 | 1× (referencia) | — | — | No disponible |

## Limitaciones y advertencias

- La cuantización W4A4 introduce pérdida de fidelidad respecto a BF16; el PSNR de 18,01 dB y el LPIPS de 0,3832 indican diferencias perceptibles en algunas imágenes.
- Requiere el runtime MACaQ y kernels Triton para funcionar; no es un checkpoint estándar de Diffusers cargable sin dicho entorno.
- El checkpoint contiene únicamente el transformer cuantizado; el codificador de texto, tokenizador, VAE y planificador deben cargarse desde el modelo base Z-Image.
- No se especifican los idiomas soportados en los prompts; la cobertura multilingüe no está documentada.
- Riesgo de alucinación visual y de sesgos heredados del modelo base Z-Image, no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Z-Image y de las técnicas MACaQ/Diff4Diff citadas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guía Z-Image con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#z-image-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- GitHub CLI: https://cli.github.com/
