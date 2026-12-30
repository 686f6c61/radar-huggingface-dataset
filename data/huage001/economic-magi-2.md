# Huage001/Economic-MAGI-2

## Resumen

Economic-MAGI-2 es una modificacion independiente del modelo de generacion de video MAGI-2 de Sand AI, publicada por el usuario Huage001. Se trata de una version cuantizada a 4 bits del modelo base sand-ai/MAGI-2, con dos variantes de precision adaptadas a hardware especifico: INT4-G64 (para Ascend 910B W4A16 y NVIDIA A100 nativo INT4 W4A4) y MXFP4 (para Ascend 950DT W4A4). El objetivo es reducir el coste de memoria y almacenamiento del modelo original manteniendo un comportamiento de inferencia equivalente.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generacion de video texto-a-video de arquitectura MoE en aceleradores de memoria limitada. El repositorio ocupa 535,9 GB e incluye 1.194 archivos safetensors distribuidos entre 41 shards no-expertos, 1.152 shards de expertos, estadisticas de audio y dos indices, ademas de dos carpetas opcionales de superresolucion (Upsampler_Wan21 y Upsampler_LTX25).

El modelo no es autonomo: requiere componentes auxiliares como Qwen3.5-27B, Wan 2.2 VAE, EAR VAE y TurboVAED para la generacion base, y FlashVSR v1.1, LTX-2.5 y Wan 2.1 VAE para las rutas de superresolucion. No hay informacion publicada sobre idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), generacion de video texto-a-video; cuantizacion W4A4/W4A16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4-G64 (signed INT4, grupo 64, rank 0, SmoothQuant y MSE fitting) y MXFP4 (H32, grupos de 32 elementos, head-wise smoothing en Gate/Up, sin smoothing en Down) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso comercial con autorizacion previa por escrito) |
| Formato de pesos | safetensors (1.194 archivos por checkpoint completo, dos indices y SHA256.json) |

## Arquitectura y entrenamiento

Economic-MAGI-2 hereda la arquitectura del base sand-ai/MAGI-2, descrita en el repositorio como un modelo MoE para generacion de video texto-a-video. La modificacion aplica dos esquemas de cuantizacion de 4 bits. La variante INT4-G64 emplea cuantizacion signed INT4 con tamano de grupo 64, rango 0, SmoothQuant y ajuste por error cuadratico medio (MSE fitting); la variante MXFP4 usa formato microscaling FP4 con grupos de 32 elementos y smoothing por cabeza en las proyecciones Gate y Up, sin smoothing en Down.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de inferencia como decodificacion especulativa. La model card indica que los pesos INT4-G64 coinciden archivo por archivo con el repositorio calibrado original, y que el proceso de conversion se documenta en MODIFICATIONS.md. Se menciona que cada checkpoint incluye estadisticas de audio y dos indices, y que los proyectos Wan convertidos y la cabeza decodificadora deben usarse en conjunto.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video).
- Ejecucion bajo cuantizacion 4 bits con dos precisiones orientadas a hardware distinto: Ascend 910B (W4A16) y NVIDIA A100 con INT4 nativo (W4A4) para INT4-G64; Ascend 950DT (W4A4) para MXFP4.
- Superresolucion de video mediante los modulos Upsampler_Wan21 (usado con FlashVSR v1.1 y su TCDecoder) y Upsampler_LTX25 (cuatro safetensors de solo inferencia convertidos desde UniLatent).
- Integracion en el pipeline completo de MAGI-2 junto a Qwen3.5-27B, Wan 2.2 VAE, EAR VAE y TurboVAED.
- Soporte de rutas de superresolucion con backbone y adaptadores Wan 2.2 y LTX-2.5.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio independiente.

## Casos de uso

- Generacion de video texto-a-video en entornos con VRAM limitada: la cuantizacion a 4 bits permite cargar el backbone MoE en GPUs de 80 GB (A100) o aceleradores Ascend 910B/950DT, reduciendo el espacio de memoria frente a los pesos en precision completa.
- Despliegue en infraestructura Ascend: las variantes INT4-G64 y MXFP4 estan disenadas explicitamente para Ascend 910B y Ascend 950DT respectivamente, lo que permite servir generacion de video en centros con hardware Huawei.
- Produccion de video con superresolucion integrada: la combinacion con FlashVSR v1.1 y TCDecoder permite ampliar resolucion de clips generados sin salir del ecosistema MAGI-2.
- Investigacion comparativa de cuantizacion: al ofrecer INT4-G64 (SmoothQuant + MSE) y MXFP4 con configuraciones distintas de smoothing, resulta util para evaluar perdida de calidad frente al modelo base.
- Pipelines de generacion de contenido publicitario o editorial de video corto: uso del modelo base con espacio de contexto y resolucion controlados por los VAE auxiliares.
- Prototipado de rutas de superresolucion LTX: la carpeta Upsampler_LTX25, con licencia MIT del upstream, permite experimentar con mapeadores compartidos y adaptadores fuente Wan 2.2 / destino LTX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 535,9 GB y cada checkpoint completo tiene 1.194 safetensors; solo debe descargarse una carpeta de 4 bits.
- GPU/aceleradores recomendados por variante:
  - INT4-G64: Ascend 910B (W4A16) y NVIDIA A100 con soporte nativo INT4 (W4A4).
  - MXFP4: Ascend 950DT con soporte MXFP4 (W4A4). La model card advierte de que MXFP4 seguia subiendose en el momento de la publicacion.
- No cabe en GPU consumer (no se indica soporte para RTX 4090 ni similares).
- Opciones de despliegue: no se especifican frameworks (vLLM, llama.cpp, Ollama, TGI). La descarga se recomienda via snapshot_download de huggingface_hub con patrones por carpeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Economic-MAGI-2 | no disponible | no disponible | INT4-G64, MXFP4 | MAGI Community License v1.0 | Hugging Face (Huage001) |
| sand-ai/MAGI-2 (base) | no disponible | no disponible | no disponible | MAGI Community License | Hugging Face (sand-ai) |
| Wan 2.2 TI2V-5B | 5B (por nombre) | no disponible | no disponible | no disponible | Hugging Face (Wan-AI) |
| LTX-2.5 | no disponible | no disponible | no disponible | requiere aceptacion en Lightricks/LTX-2.5 | Hugging Face (Lightricks) |

Los dos ultimos se usan como componentes auxiliares (VAE/backbone y superresolucion) y no como sustitutos directos; la comparativa de rendimiento no es posible con la informacion disponible.

## Limitaciones y advertencias

- Uso comercial restringido: la licencia MAGI Model Community License v1.0 exige autorizacion previa por escrito para uso comercial del modelo, derivados o salidas (seccion III).
- Seccion V.2 de la licencia restringe usar el modelo, derivados o salidas para desarrollar o mejorar otros modelos de IA; revisar el texto completo y NOTICE antes de descargar.
- No es autonomo: requiere Qwen3.5-27B, Wan 2.2 VAE, EAR VAE, TurboVAED y, para superresolucion, FlashVSR v1.1, UniLatent support profiles, Wan 2.1 VAE y LTX-2.5 (con aceptacion de licencia en Lightricks).
- Repositorio muy grande (535,9 GB); descargar una sola carpeta de 4 bits. La variante MXFP4 no estaba completa en el momento de la publicacion: esperar a mxfp4_manifest.json y SHA256.json.
- Integridad: verificar los pesos con SHA256.json disponible en cada checkpoint.
- Idiomas soportados, sesgos y riesgo de alucinacion no documentados.
- La carpeta Upsampler_LTX25 conserva la licencia MIT del upstream; el resto de componentes de terceros mantiene sus propias licencias.
- No se publican resultados de benchmarks ni mediciones de latencia; no hay garantias de calidad frente al modelo base en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huage001/Economic-MAGI-2
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Componentes auxiliares:
  - https://huggingface.co/Qwen/Qwen3.5-27B
  - https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
  - https://huggingface.co/earlab/EAR_VAE
  - https://huggingface.co/sand-ai/MAGI-2-TurboVAED
  - https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1
  - https://huggingface.co/RedRoman/UniLatent
  - https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
  - https://huggingface.co/Lightricks/LTX-2.5
- Carpetas del repositorio:
  - https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/INT4-G64
  - https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/MXFP4
  - https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_Wan21
  - https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_LTX25
- Licencia (archivo LICENSE en el repositorio) y MODIFICATIONS.md / NOTICE no tienen URL publica en la informacion proporcionada.
