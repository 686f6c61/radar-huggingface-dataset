# EliovpAI/Qwen_Image-2.1-Uncensored-MXFP4-Paiton

## Resumen

Qwen_Image-2.1-Uncensored-MXFP4-Paiton es una conversión cuantizada en formato MXFP4 del checkpoint BF16 publicado por abenzerps, derivado a su vez del modelo de generación de imágenes Qwen-Image-2.1 de Alibaba Qwen. El trabajo de conversión y empaquetado corre a cargo de EliovpAI, que publica los pesos junto con un decodificador nativo HIP verificado por SHA-256 y una integración de runtime orientada a GPUs AMD con ROCm. El modelo base es un fine-tune descrito por su autor como «uncensored», con una receta de entrenamiento no publicada.

El paquete ocupa 8,674 GiB de payload tensorial y emplea cuantización E2M1 MXFP4 con una escala E8M0 por cada 32 columnas, manteniendo en BF16 las entradas y salidas del transformer, las normalizaciones, los sesgos, las condicionales y el VAE. Esto lo sitúa en un rango de memoria mucho más manejable que el checkpoint BF16 original, con un pico medido de 32,31 GiB en una generación a 2048 píxeles sobre MI355X.

Su relevancia es doble: por un lado demuestra un flujo de cuantización MXFP4 de bajo nivel con verificación tensor a tensor (224 capas del transformer convertidas y 73 tensores mantenidos intencionadamente en BF16); por otro, expone las limitaciones prácticas de un formato empaquetado que exige un loader específico y que no puede cargarse con un `DiffusionPipeline.from_pretrained` sin modificar. La licencia es qwen-research, no permisiva para uso comercial sin condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para texto-a-imagen (base Qwen-Image-2.1), con VAE y codificador de texto/visión |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (E2M1 con escala E8M0 por cada 32 columnas); componentes críticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `other`) |
| Formato de pesos | MXFP4 empaquetado con decodificador HIP nativo; requiere loader propio |
| Tamaño del payload | 8,674 GiB |
| Resoluciones soportadas | 1024 y 2048 cuadradas, batch 1 |
| Pasos de muestreo | 40, guidance 1.0 |
| Modos | generación, edición (`--mode edit`), RGBA con alfa 0–255 |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión texto-a-imagen heredado de Qwen-Image-2.1, con un transformer como denoiser, un VAE para la decodificación a píxeles y un codificador de texto y visión para las condicionales. La conversión de EliovpAI no altera la arquitectura: empaqueta 224 tensores del transformer en MXFP4 y conserva 73 tensores en BF16 para preservar la precisión en puntos sensibles. Las activaciones permanecen en BF16.

El fine-tune «uncensored» procede de abenzerps y, según su propia discusión en el repositorio fuente, corresponde a un LoRA fusionado. La receta de entrenamiento no está publicada, de modo que no se conocen el volumen de datos, la composición del dataset ni si hubo etapas de RLHF o preferencias. La conversión se realizó desde el checkpoint BF16 y no desde un GGUF de menor precisión, lo que evita la acumulación de errores de una cuantización previa. El decodificador nativo incluido es un binario HIP ya publicado, sin dependencias de Torch ni Triton; las optimizaciones adicionales de atención, normalización y GEMM las aporta el plugin o contenedor de Paiton, no el decodificador portable.

## Capacidades

- Generación de imágenes a partir de texto en resoluciones de 1024 y 2048 píxeles cuadrados.
- Edición de imágenes: modo `edit` con una imagen de entrada y tamaño 1024.
- Salida con canal alfa (RGBA), con transparencia que abarca el rango completo 0–255.
- Reproducibilidad determinista: embeddings de prompt repetidos y latentes finales del denoiser resultaron bit-idénticos en las pruebas del autor.
- Compatibilidad con dos checkpoints en un mismo contenedor: selección entre `original` y `uncensored` en el arranque del worker.
- Ejecución en GPUs AMD ROCm, con decodificación nativa acelerada en `gfx1201` y reconstrucción por framework en otras GPUs soportadas (probado en MI355X, `gfx950`).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.

## Casos de uso

- Prototipado visual rápido en estaciones AMD: el paquete permite generar imágenes de 2048 píxeles en torno a 21–23 segundos por petición en MI355X, suficiente para iterar sobre conceptos de diseño sin salir del ecosistema ROCm.
- Generación de assets con transparencia: el modo RGBA con alfa completo sirve para producir sprites, logotipos o elementos de interfaz que se integran directamente en pipelines de composición sin recorte manual.
- Edición de imágenes existentes: el modo `edit` a 1024 píxeles permite retocar o transformar una imagen de entrada, útil para variaciones de producto o ajustes de estilo en flujos de preproducción.
- Investigación en cuantización de bajo bit: el paquete incluye métricas de fidelidad (CLIPScore, LPIPS) y scripts de evaluación, lo que lo convierte en un banco de pruebas para estudiar el impacto de MXFP4 en modelos de difusión.
- Despliegue en infraestructura AMD on-premise: el contenedor de Paiton con soporte ROCm facilita servir el modelo detrás de una API local sin depender de CUDA.
- Experimentación con modelos sin filtrado: para equipos de investigación que estudian comportamiento de modelos fine-tuneados, el checkpoint permite comparar el original y la variante «uncensored» con el mismo runtime y las mismas librerías nativas.
- Evaluación comparativa de decodificadores: la posibilidad de alternar entre decodificador nativo y de framework permite medir el coste y la fidelidad de cada ruta en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de generación de imagen. El autor sí reporta métricas de fidelidad de la cuantización y de rendimiento de inferencia:

| Métrica | Valor |
|---|---|
| CLIPScore medio (BF16 referencia → MXFP4) | 0,9024 → 0,8688 |
| LPIPS medio frente a referencia BF16 | 0,1927 |
| PSNR RGB entre imágenes repetidas | ~61,2 dB |
| Latencia, primera petición 2048 | 23,60 s |
| Latencia, siete peticiones posteriores | 21,13–21,52 s |
| Pico de memoria de dispositivo (pantalla de generación) | 32,31 GiB |
| Pico de memoria de dispositivo (suite de modos) | 34,59 GiB |

Hardware y software de la medición: MI355X (`gfx950`), Torch 2.10.0+rocm7.1, HIP 7.1.25424, Quark 0.12.post1+rocm71.torch2.10 y Diffusers commit `7263f3317f6b392d62f41e9d75ed9d7e21fc5a5c`. Un límite de asignador de 30 GiB falló, lo que confirma que el modelo no cabe en configuraciones por debajo de ese umbral en esta suite.

## Requisitos de hardware

- VRAM estimada: entorno a 32–35 GiB de pico medido en MI355X según el modo; un límite de 30 GiB no es suficiente.
- GPU recomendadas: AMD Instinct MI355X (plataforma de referencia); GPUs RDNA4 con `gfx1201` para el decodificador nativo acelerado.
- Consumer GPU: no disponible confirmación de funcionamiento en GPUs de consumo; el paquete está orientado a ROCm y el decodificador nativo requiere cargar el artefacto ROCm 10 incluido.
- Despliegue: contenedor Docker oficial (`ghcr.io/eliovp/paiton-vllm-plugin:qwen-image21-mxfp4-rdna4-v1.0.3`) o uso directo del paquete con Python 3.12 y un stack PyTorch ROCm compatible.
- Limitaciones de despliegue: sin offload de modelo a CPU, sin tiling de VAE, sin captura de grafo de todo el pipeline; un solo worker y un solo checkpoint residente a la vez.
- Throughput: aproximadamente 21–23 segundos por imagen de 2048 píxeles en MI355X, batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen_Image-2.1-Uncensored-MXFP4-Paiton | no disponible | no disponible | MXFP4 empaquetado | qwen-research | Hugging Face, 15 descargas |
| Qwen-Image-2.1 (original) | no disponible | no disponible | BF16 | qwen-research | Hugging Face |
| abenzerps/Qwen-Image-2.1-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face |
| abenzerps/Qwen-Image-2.1-Turbo-Quantized | no disponible | no disponible | cuantizado | no disponible | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada: no se publican recuentos de parámetros ni resultados de benchmarks comparables entre estos checkpoints.

## Limitaciones y advertencias

- La cuantización MXFP4 altera la composición y el renderizado de texto: la caída de CLIPScore de 0,9024 a 0,8688 y un LPIPS de 0,1927 indican diferencias perceptibles frente a la referencia BF16.
- El modelo base está etiquetado como «uncensored», pero el autor advierte que su criba de corrección en imágenes ordinarias no verifica todos los comportamientos atribuidos al fine-tune ni garantiza salidas sin restricciones. No debe asumirse un filtrado de contenido.
- La receta de entrenamiento del fine-tune no está publicada, lo que impide auditar los datos utilizados y evaluar sesgos de forma rigurosa.
- La licencia qwen-research impone condiciones al uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue productivo.
- El formato empaquetado exige el loader incluido: un `DiffusionPipeline.from_pretrained` sin modificar no puede cargarlo.
- Restricciones operativas estrictas: batch 1, resoluciones 1024 o 2048 únicamente, 40 pasos y guidance 1.0; sin offload a CPU ni tiling de VAE, y sin captura de grafo del pipeline completo.
- El decodificador nativo está verificado en `gfx1201`; en otras GPUs ROCm se recurre a reconstrucción por framework, con posible degradación de rendimiento.
- No hay datos sobre idiomas soportados ni sobre calidad multilingüe en la generación de texto dentro de la imagen.
- Riesgo de alucinación visual y de errores en texto renderizado, agravado por la cuantización de bajo bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen_Image-2.1-Uncensored-MXFP4-Paiton
- Modelo base (GGUF): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- Discusión del fine-tune (LoRA fusionado): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF/discussions/20
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Imágenes pareadas de evaluación: `evaluation/quality-pairs-1.png` y `evaluation/quality-pairs-2.png` (en el repositorio del modelo)
- Mediciones completas de corrección: `evaluation/mi355-correctness.json` (en el repositorio del modelo)
- Contenedor de despliegue: ghcr.io/eliovp/paiton-vllm-plugin:qwen-image21-mxfp4-rdna4-v1.0.3
