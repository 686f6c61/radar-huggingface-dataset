# Huage001/MAGI-2-INT4-G64

## Resumen

MAGI-2-INT4-G64 es una version cuantizada a 4 bits del modelo de generacion de video texto-a-video MAGI-2, desarrollado por Sand AI y publicado en el repositorio de Huage001 bajo el nombre de proyecto Economic-MAGI-2. Se trata de una modificacion independiente del modelo base `sand-ai/MAGI-2` que reduce el peso en disco de la variante original a aproximadamente 265 GiB mediante cuantizacion de los expertos enrutados de sus 36 capas MoE, manteniendo el resto de componentes en precision original.

La cuantizacion emplea INT4 con signo, grupos de 64 elementos y rango 0, combinada con tecnicas de SmoothQuant y ajuste por error cuadratico medio (MSE fitting) para preservar la calidad numerica de los pesos calibrados. El checkpoint esta pensado para inferencia W4A4 nativa en GPUs NVIDIA A100 y tambien soporta W4A16 sobre Ascend 910B, lo que lo convierte en una alternativa de despliegue para entornos con memoria limitada respecto al modelo BF16 original.

La relevancia actual reside en que permite ejecutar un modelo generativo de video de arquitectura MoE de gran escala en hardware de una sola generacion, con menores requisitos de VRAM, aunque la licencia comunitaria de MAGI impone restricciones relevantes para uso comercial y para el desarrollo de modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (36 capas MoE con expertos enrutados cuantizados + 41 shards densos) |
| Parametros totales | No disponible (modelo base MoE; el recuento del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (W4A4 nativo en A100, W4A16 en Ascend 910B), MXFP4, NVFP4; grupos de 64 (INT4-G64), 32 (MXFP4) y 16 (NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (propietaria, con restricciones de uso comercial y de desarrollo de modelos derivados) |
| Formato de pesos | safetensors (1.152 shards de expertos + 41 shards densos, mas estadisticas de latentes de audio y dos indices JSON) |

Detalles adicionales del checkpoint: tamano en disco de 265,01 GiB para INT4-G64; el repositorio completo ocupa 1.076,5 GB; los ficheros auxiliares de descarga suman 55,34 GiB adicionales; se incluye `SHA256.json` para verificar los 1.196 archivos.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts aplicada a generacion de video. En esta version cuantizada solo se cuantizan los expertos enrutados de las 36 capas MoE; las proyecciones densas y el resto de componentes mantienen la precision original del modelo base. La receta de calibracion, documentada como receta RedRoman, combina SmoothQuant para equilibrar escalas de activacion y pesos, y ajuste por MSE para elegir los parametros de cuantizacion por grupo. El checkpoint INT4-G64 preserva byte a byte los pesos calibrados originales, mientras que MXFP4 y NVFP4 emplean layouts distintos (rotacion H32, grupos de 32 y 16 respectivamente) y dejan sin suavizar la proyeccion Down.

El modelo base MAGI-2 fue desarrollado por Sand AI y su model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. La generacion base del pipeline reutiliza modelos auxiliares externos: Qwen3.5-27B como encoder de texto, Wan 2.2 VAE, EAR VAE y TurboVAED. Las etapas opcionales de superresolucion emplean conversions UniLatent para LTX-2.5 y Wan 2.1, y FlashVSR v1.1 como decodificador en el flujo de mayor resolucion.

## Capacidades

- Generacion de video texto-a-video a partir de descripciones en lenguaje natural.
- Generacion de video con componentes auxiliares de audio y video (VAE de audio y video integrados en el pipeline).
- Superresolucion opcional en dos rutas: LTX-2.5 (via UniLatent) y Wan 2.1 con FlashVSR v1.1.
- Ejecucion en precision INT4 con kernels nativos W4A4 en A100 y W4A16 en Ascend 910B, mas rutas MXFP4 y NVFP4 para hardware NVIDIA SM100/SM120 y Ascend 950DT.
- Flujo de descarga e inferencia orquestado con `prepare_base.py` y `prepare_quant.py`, con verificacion por checksums SHA256.
- Soporte de cuantizacion mixta: solo los expertos enrutados se cuantizan, manteniendo el resto de pesos en su formato original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingueismo en la informacion disponible.

## Casos de uso

- Generacion de video publicitario a partir de guiones textuales: el modelo recibe una descripcion y produce clips, con las etapas opcionales de superresolucion para entregas en mayor resolucion.
- Creacion de prototipos de video para previsualizacion de escenas: util en estudios que necesitan iterar sobre ideas visuales antes de rodar, reduciendo coste frente a produccion real.
- Investigacion academica en generacion de video: la disponibilidad de checkpoints INT4 con kernels W4A4 permite estudiar tecnicas de cuantizacion extrema en modelos MoE de video sobre GPUs A100 o Ascend.
- Evaluacion de pipelines de inferencia cuantizada: el repositorio incluye manifiestos, indices y verificacion SHA256, lo que facilita reproducir experimentos de compresion y comparar INT4, MXFP4 y NVFP4.
- Fine-tuning o destilacion supervisada sobre dominios especificos (si la licencia lo permite) partiendo de los pesos cuantizados o del modelo base BF16.
- Despliegue en entornos con limitaciones de memoria: al reducir el modelo a 265 GiB en disco y habilitar W4A4, se puede servir en nodos con menos VRAM que los requeridos por BF16, aunque sigue siendo un despliegue de gran escala.
- Generacion de video con audio en pipelines mixtos que integren los VAE auxiliares (Wan 2.2 VAE, EAR VAE, TurboVAED) para video con pista sonora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint INT4-G64 ocupa 265,01 GiB en disco, por lo que la huella en VRAM sera del mismo orden mas los buffers de activacion del pipeline (VAE, encoder de texto y etapas de superresolucion).
- GPU recomendadas: NVIDIA A100 para W4A4 nativo (rama `main`), NVIDIA SM100 y SM120 para kernels NVFP4 nativos (A100 usa implementacion de referencia para NVFP4), y Ascend 910B (W4A16) o Ascend 950DT (W4A4 con MXFP4) para hardware Huawei Ascend.
- Cabe en GPU consumer: no disponible; con 265 GiB de pesos no es viable en GPUs consumer de 24-48 GB sin tecnicas adicionales de offload o sharding, no documentadas en la informacion.
- Opciones de despliegue: el repositorio incluye codigo de inferencia propio (`prepare_base.py`, `prepare_quant.py`, ramas `main` y `Ascend910B`/`Ascend950`), ademas de integracion con `huggingface_hub` para la descarga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (el pipeline tag es text-to-video de difusion/MoE, no de LLM textual).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no describe modelos comparables en la misma categoria con datos suficientes para construir una comparativa fiable. Como referencia interna, el modelo base `sand-ai/MAGI-2` en BF16 seria el punto de comparacion natural, pero no se aportan sus especificaciones numericas.

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License Agreement v1.0 impide el uso comercial de modelos, derivados o salidas sin autorizacion previa por escrito, y restringe el uso para desarrollar o mejorar otros modelos de IA (seccion V.2).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos de video; no se aportan tasas de fallo.
- Soporte de idiomas: no disponible; no se documenta en que idiomas acepta prompts.
- El modelo cuantizado INT4 puede degradar la fidelidad visual y temporal respecto al BF16 original; el autor no publica evaluaciones comparativas.
- La verificacion de integridad depende de `SHA256.json`; los 1.196 archivos deben comprobarse antes de usar.
- El repositorio completo ocupa 1.076,5 GB, por lo que la descarga requiere espacio considerable y gestion cuidadosa de patrones.
- Las etapas de superresolucion con LTX-2.5 y FlashVSR v1.1 dependen de licencias de terceros y de descargas directas con cuenta autorizada; no estan incluidas en el checkpoint principal.
- Componentes auxiliares (Qwen3.5-27B, Wan 2.2 VAE, EAR VAE, TurboVAED) tienen sus propias licencias y deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Huage001/MAGI-2-INT4-G64
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio del proyecto Economic-MAGI-2: https://huggingface.co/Huage001/Economic-MAGI-2
- README en chino: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/README_zh.md
- Licencia: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/LICENSE
- NOTICE: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/NOTICE
- Modificaciones: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/MODIFICATIONS.md
- Receta RedRoman MAGI-2-INT4: https://github.com/RedRoman/MAGI-2-INT4
- Guia MXFP4: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/MXFP4/README.md
- Guia NVFP4: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/NVFP4/README.md
- Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Wan 2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- EAR VAE: https://huggingface.co/earlab/EAR_VAE
- MAGI-2-TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- UniLatent support profiles: https://huggingface.co/RedRoman/UniLatent/tree/main/support_profiles
- Wan 2.1 T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Upsampler_LTX25: https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_LTX25
- Upsampler_Wan21: https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_Wan21
- FlashVSR v1.1: https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1
- FlashVSR v1.1 fixed conditioning: https://huggingface.co/deAPI-ai/flashvsr-v1-1
