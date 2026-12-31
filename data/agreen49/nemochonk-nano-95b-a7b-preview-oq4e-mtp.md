# agreen49/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización de 4 bits del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo vision-lenguaje de arquitectura mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos. Lo publica el usuario agreen49 en Hugging Face y está construido específicamente para el motor oMLX sobre Apple Silicon, mediante el pipeline de cuantización oQ4e con calibración por matriz de importancia.

El modelo base fue preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition y combina atención híbrida (32 capas de atención lineal y 8 de atención completa con indexador disperso), 40 capas en total, una torre de visión de la familia Pixtral y una cabeza MTP de profundidad 3 para decodificación especulativa. Su ventana de contexto alcanza 1.048.576 tokens y soporta 48 idiomas.

Su relevancia ahora reside en que permite ejecutar un modelo MoE de casi 100.000 millones de parámetros en un Mac con 128 GB de memoria unificada, con un peso efectivo de aproximadamente 4,9 bits por parámetro (54,4 GiB) y sin sacrificar la torre de visión ni la cabeza MTP. La contrapartida es que no es lossless respecto al lanzamiento original y que solo funciona en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralLarge5ForConditionalGeneration (mistral_large5), transformer híbrido con MoE y torre de visión Pixtral |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Afín de 4 bits (g64) en expertos enrutados y cabeza MTP; afín de 8 bits (g64) en atención, embeddings, LM head, expertos compartidos y FFN densas; BF16 sin cuantizar en la torre de visión y el proyector |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (12 shards, 1.697 tensores, 54,4 GiB) |
| Pipeline | image-text-to-text (entrada de texto e imagen, salida de texto) |
| Biblioteca | mlx (oMLX 0.8.7+ con runtime Mistral Large 5) |
| Precision efectiva | Aproximadamente 4,9 bits por parámetro incluyendo escalas y sesgos |
| Revision base | 001e8a39c5a0559a4da5683056bcc5547f0a2a18 |

## Arquitectura y entrenamiento

El modelo base consta de 40 capas: 28 capas MoE, 4 capas FFN densas y 8 capas solo de atención sin FFN. La atención es híbrida, con 32 capas de atención lineal y 8 de atención completa; cada una de estas últimas incorpora un indexador de atención dispersa (indexer.wq_b). La atención usa 16 cabezas con head_dim 256 y una única cabeza KV. Cada capa MoE dispone de 512 expertos enrutados con enrutamiento top-10 más 1 experto compartido, con moe_intermediate_size 4096 y moe_latent_size 768. El tamaño oculto es 3072 y el vocabulario de 262.144 tokens (tokenizador n4-v6). La torre de visión es de la familia Pixtral, con 30 capas y dimensión oculta 2048.

La cabeza MTP consta de 1 capa de predicción multi-token con profundidad 3, MoE e indexador DSA con top-2048, y habilita decodificación especulativa en oMLX. El lanzamiento original se preentrenó con NVIDIA en la Nemotron Coalition y publica expertos enrutados en MXFP4 nativo con el resto de pesos en BF16; los detalles de composición del dataset, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La cuantización oQ4e añade nuevas aproximaciones numéricas: 275 tensores cuantizados con entrada explícita por tensor en quantization_config (217 a 8 bits y 58 a 4 bits), modo afín con grupo de 64. La calibración se realizó con una pasada de matriz de importancia sobre el conjunto oqe_code_multilingual (341 entradas, 128 muestras procesadas, forward por capas), con cobertura de expertos del 99,8 % (28.624 de 28.672 módulos con activaciones registradas) y exclusión de 48 expertos sin activaciones. El artefacto incluye el informe oq_imatrix_report.json.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1M tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante la torre Pixtral en BF16.
- Generación de código y calibración orientada a código multilingüe (conjunto oqe_code_multilingual).
- Decodificación especulativa mediante la cabeza MTP de profundidad 3.
- Atención híbrida con indexador disperso para manejar contextos largos con coste reducido en las capas lineales.
- Cobertura multilingüe en 48 idiomas, incluidos castellano, catalán, euskera y gallego.
- Compatibilidad con la API OpenAI-compatible de oMLX para servicio conversacional.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos, servido mediante la API OpenAI-compatible de oMLX.
- Análisis de documentos con imágenes: la entrada mixta texto-imagen permite extraer información de capturas, gráficos o escaneos sin un pipeline OCR separado, manteniendo la torre de visión en BF16.
- Generación de código multilingüe en local: la calibración se hizo sobre un conjunto de código multilingüe y el modelo cubre 48 idiomas, adecuado para equipos que trabajan con bases de código políglotas en estaciones Apple Silicon.
- Trabajo intensivo en contexto largo: las 32 capas de atención lineal más 8 de atención completa con indexador disperso permiten procesar repositorios, libros técnicos o expedientes completos dentro de la ventana de 1M tokens.
- Servicio local en Mac de 128 GB: con 54,4 GiB de pesos residentes se puede desplegar como servidor oMLX en un único equipo, evitando costes de GPU en la nube para cargas de desarrollo y evaluación.
- Decodificación especulativa en producción: la cabeza MTP permite acelerar la generación en oMLX sin cambiar el modelo base, útil para reducir latencia en respuestas interactivas.
- Evaluación comparativa de cuantizaciones: el artefacto incluye el informe de matriz de importancia para comparar la pérdida de calidad frente al repack sin nuevas aproximaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo base para las evaluaciones; el artefacto solo documenta medidas de tamaño y calibración, no métricas de calidad.

## Requisitos de hardware

- Memoria de pesos: 54,4 GiB medidos (48,1 GiB núcleo de lenguaje, 3,1 GiB torre de visión, 1,7 GiB cabeza MTP, 0,8 GiB embeddings, 0,8 GiB LM head).
- Mac con 128 GB de memoria unificada: uso cómodo, incluido servicio con contexto largo.
- Mac con 64 GB: uso ajustado; el peso supera el límite de memoria cableada a GPU por defecto (aproximadamente el 75 % de la RAM), por lo que hay que elevar el límite con sudo sysctl iogpu.wired_limit_mb o usar las opciones memory-guard y paged-SSD de oMLX, con margen limitado para contexto largo.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el artefacto está pensado para Apple Silicon con oMLX.
- Opciones de despliegue: exclusivamente oMLX 0.8.7 o superior con runtime Mistral Large 5; transformers y vLLM no pueden cargar esta arquitectura y otros motores MLX solo funcionan si implementan mistral_large5.
- Latencia y throughput: no disponibles; la cabeza MTP habilita decodificación especulativa en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agreen49/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95,2B totales / 6,7B activos | 1M | 4 bits y 8 bits afín, visión BF16 | mistral-5-ecosystem-open-weight-license | oMLX 0.8.7+ en Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | MXFP4 en expertos, BF16 en el resto | mistral-5-ecosystem-open-weight-license | Modelo base; benchmarks en su model card |
| ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless | 95,2B totales / 6,7B activos | 1M | MLX sin nuevas aproximaciones | no disponible | Apple Silicon con MLX |

## Limitaciones y advertencias

- No es lossless: el lanzamiento original usa MXFP4 en expertos enrutados y BF16 en el resto, mientras que este build introduce bancos de expertos en 4 bits afín y tensores sensibles en 8 bits afín. Para un repack sin nuevas aproximaciones existe ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless.
- Dependencia total de oMLX 0.8.7 o superior con runtime Mistral Large 5; transformers y vLLM no cargan esta arquitectura.
- En Mac de 64 GB el peso supera el límite cableado por defecto y el margen de contexto largo es reducido; el cálculo de KV-cache para las 8 capas de atención completa solo aparece como cota superior BF16 sin medir.
- Calibración parcial: 48 expertos con conteo cero quedaron excluidos y 128 muestras fueron procesadas, lo que puede afectar a expertos poco activados en dominios distintos del conjunto de calibración.
- Licencia mistral-5-ecosystem-open-weight-license: se debe revisar el texto de LICENSE.md antes de cualquier uso comercial, ya que las condiciones de uso no están detalladas en la información proporcionada.
- Riesgo de alucinación y sesgos: no se dispone de evaluaciones publicadas específicas para este artefacto.
- Repo con 0 descargas y 0 likes en el momento de la consulta; conviene validar la reproducibilidad frente al modelo base.
- El tamaño del recuento de parámetros no está verificado según los metadatos de Hugging Face; no debe inferirse VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agreen49/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repack MLX lossless: https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless
- Motor oMLX: https://github.com/jundot/omlx
