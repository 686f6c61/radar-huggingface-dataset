# aaaaxiaoxu/Ascend-H3

## Resumen
Ascend-H3 es un paquete de pesos derivado de MiniMax-H3, publicado por el usuario aaaaxiaoxu, orientado a la generacion de video con audio sobre aceleradores Ascend NPU. No es un modelo entrenado desde cero: es una destilacion y optimizacion del transformer de MiniMax-H3 (50 bloques) combinada con un refinador de LTX 2.5, que permite generar video en dos perfiles de inferencia de baja latencia (2 y 4 pasos de denoising) mediante LoRA de destilacion pDMD+GAN y adaptadores FastH3 VSA.

El pipeline es en dos etapas: un borrador de MiniMax-H3 a baja resolucion (448x256 o 672x384), seguido de un upsampler que eleva el latente de video x3 o x2, un mapper que lo proyecta al espacio latente de LTX y tres pasos de refinado LTX a 1344x768. El audio final proviene del modulo de audio de H3. Su relevancia actual radica en que demuestra una via practica de despliegue de modelos de video de gran tamano en hardware Ascend, con pesos reducidos y perfiles de inferencia configurables.

El repositorio ocupa 10,0 GB e incluye los cuatro ficheros de perfil, el upsampler y el mapper; las dependencias compartidas (transformer, VAE y text encoder de H3, y componentes de LTX 2.5) deben obtenerse por separado de sus repositorios originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (MiniMax-H3, 50 bloques, variante VSA) + refinador LTX 2.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16/FP segun los ficheros: `.safetensors` y checkpoints `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (componentes LTX bajo LTX 2.x Community License) |
| Formato de pesos | safetensors y checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento
Ascend-H3 reutiliza el transformer de 50 bloques de MiniMax-H3 como base y lo adapta mediante dos rutas de destilacion. El perfil `third` retiene 40 bloques (se descartan los IDs 6, 7, 8, 9, 13, 15, 16, 22, 23 y 26 con indexacion desde cero), fusiona el LoRA FM entrenado antes del pruning y anade un LoRA pDMD+GAN de dos pasos (`third.safetensors`). El perfil `half` parte de los 50 bloques completos, aplica el adaptador oficial FastH3 VSA (fusion de parametros y gates congelados) y anade un LoRA FM de rango 64 tras continuacion pDMD+GAN (`half.pt`) para inferencia en cuatro pasos.

La segunda etapa es un refinador: `upsampler.safetensors` eleva el latente de video de H3 (x3 en `third`, x2 en `half`), el directorio `mapper/` lo convierte al espacio latente de LTX y se ejecutan tres pasos de refinado LTX a 1344x768. El audio se conserva del generado por H3. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades
- Generacion de video a partir de texto con audio sincronizado (audio generado por el modulo de audio de H3).
- Generacion de video en dos perfiles de calidad/latencia: `third` (borrador 448x256, 40 bloques densos, 2 pasos) y `half` (borrador 672x384, 50 bloques con VSA, 4 pasos).
- Refinado a resolucion final de 1344x768 mediante LTX 2.5 en tres pasos.
- Destilacion few-step (pDMD+GAN) para reducir el numero de pasos de denoising.
- Inferencia optimizada para Ascend NPU con kernels propios.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso
- Generacion rapida de borradores de video para previsualizacion creativa: el perfil `third` produce video a 448x256 en dos pasos, adecuado para iterar ideas antes de un render final.
- Produccion de clips cortos con audio en pipelines de publicidad o redes sociales: el perfil `half` genera a 672x384 y refina a 1344x768 con audio de H3, suficiente para piezas breves.
- Despliegue en infraestructura Ascend: los kernels y el codigo de inferencia del repositorio permiten ejecutar el modelo en NPUs Ascend sin depender de GPUs NVIDIA.
- Investigacion en destilacion de modelos de difusion: los LoRA pDMD+GAN y la composicion de pesos (pruning + merge + attach) sirven como referencia reproducible para reducir pasos de denoising.
- Evaluacion comparativa de refinadores: el pipeline H3 + LTX 2.5 permite estudiar el impacto del upsampler y del mapper en la calidad final.
- Prototipado de video generativo con audio en entornos de investigacion con hardware Ascend, verificando checksums y manifiestos antes de integrar los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/NPU: no disponible de forma explicita; el repo ocupa 10,0 GB y requiere ademas los pesos compartidos de MiniMax-H3 y LTX 2.5, por lo que el consumo total supera ampliamente el tamano del repositorio.
- Hardware objetivo: Ascend NPU (kernels y codigo de inferencia especificos en el repositorio de GitHub).
- GPU consumer: no disponible; el diseno esta orientado a Ascend NPU, no a GPUs de consumo.
- Despliegue: CLI de referencia del repositorio `WillWu111/MiniMax-H3-on-Ascend-NPUs`, con manifiesto `assets.local.json` y compilacion de kernels Ascend. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ascend-H3 | Video + audio, destilado few-step sobre Ascend | Borrador 448x256 o 672x384, refinado 1344x768 | MiniMax H3 Community License | Hugging Face (aaaaxiaoxu/Ascend-H3) |
| MiniMax-H3 | Modelo base de video + audio | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| LTX 2.5 | Modelo de video (refinador) | no disponible | LTX 2.x Community License | Hugging Face (Lightricks/LTX-2.5) |
| FastH3 VSA adapter | LoRA de destilacion 4 pasos | no disponible | no disponible | Hugging Face (FastVideo) |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere descargar y configurar los pesos de MiniMax-H3 y LTX 2.5 por separado, con sus configuraciones originales.
- Los ficheros `.pt` son checkpoints PyTorch y deben provenir de una fuente confiable; se recomienda verificar con `SHA256SUMS` y `MANIFEST.json`.
- La licencia MiniMax H3 Community License Agreement puede imponer restricciones al uso comercial; los componentes LTX estan sujetos a la LTX 2.x Community License.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El pipeline esta orientado a Ascend NPU; no se garantiza funcionamiento en GPUs convencionales.
- Riesgo de aplicar adaptadores dos veces: la model card advierte de no aplicar el mismo adaptador mas de una vez y de aplicar FastH3 antes de `half.pt`.
- El manifiesto de ejemplo usa nombres y subdirectorios distintos, por lo que es necesario actualizar las rutas en `assets.local.json`.

## Enlaces
- Hugging Face: https://huggingface.co/aaaaxiaoxu/Ascend-H3
- Paper: https://arxiv.org/abs/2612.09934
- Project page: https://willwu111.github.io/MiniMax-H3-on-Ascend-NPUs/
- Codigo de inferencia: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/INFERENCE.md
- Loader y checks: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/h3_release/stage1_weights.py#L263
- Manifiesto de ejemplo: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/assets.example.json
- Kernels Ascend: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/tree/main/kernels
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LTX 2.5: https://huggingface.co/Lightricks/LTX-2.5
- FastH3 VSA adapter: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-LoRA/tree/main/vsa-datafree
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
