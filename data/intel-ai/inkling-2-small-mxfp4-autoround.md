# intel-ai/Inkling-2-Small-MXFP4-AutoRound

## Resumen
Inkling-2-Small-MXFP4-AutoRound es un checkpoint cuantizado en MXFP4 del modelo multimodal thinkingmachines/Inkling-2-Small, desarrollado por Intel (organizacion intel-ai) dentro del proyecto Quant Radar usando Intel neural-compressor (rama feat/inc-auto-quant) y AutoRound 0.17.0. El modelo base es un transformer MoE con arquitectura Inkling2ForConditionalGeneration de 48 capas, 384 expertos y top-8 por capa, con pipeline image-text-to-text (acepta imagen y texto como entrada y genera texto).

Esta variante aplica una conversion "on-par": transforma unicamente los modulos de expertos NVFP4 de las capas 0-39 a MXFP4 (formato mxfp4-pack-quantized de compressed-tensors, grupo de 32 con escalas E8M0), manteniendo intactos los expertos MXFP8 de las capas 40-47 y todos los modulos no-expertos en BF16/FP32 (atención, router MoE, embeddings y vision). La conversión es model-free (iters=0, tipo RTN), por lo que no requiere calibración de datos.

Es relevante porque demuestra un flujo reproducible de cuantizacion interoperable para despliegue de modelos MoE multimodales en hardware Blackwell, con auditoria de exportacion completa (1610 tensores, 24 shards, 0 discrepancias). No obstante, el soporte en vLLM 0.36.0 es parcial: como el runtime solo admite NVFP4 y MXFP8 para expertos, el checkpoint se carga con upcast sin perdida a MXFP8 y la computa se ejecuta en MXFP8 en lugar de FP4 nativo W4A4. El repo, sin embargo, ocupa 349,03 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Inkling2ForConditionalGeneration), 48 capas, 384 expertos, top-8 por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4, grupo 32, simetrico, escalas E8M0 uint8) en expertos de capas 0-39; MXFP8 (F8_E4M3) en capas 40-47; BF16/FP32 en modulos no-expertos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized, 24 shards) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Inkling2ForConditionalGeneration, una variante MoE multimodal orientada a image-text-to-text. El backbone Linguo esta compuesto por 48 capas con 384 expertos y enrutado top-8 en cada capa. Cada capa incluye proyecciones de atencion (wq_du, wk_dv, wo_ud, wv_dv, wr_du), gate_attn, attn_sink_proj, convoluciones (k_sconv, v_sconv, attn_sconv), router mlp.gate y, en la parte visual, modulos model.visual.* para procesar imagenes.

El checkpoint derivado no ha sido entrenado: es el resultado de una re-cuantizacion model-free de AutoRound 0.17.0 sobre el checkpoint original. Los expertos NVFP4 de las capas 0-39 (80 tensores w13_weight y w2_weight) se han convertido a MXFP4 con un patron RTN (iters=0) con pesos y activaciones de 4 bits flotantes, grupo simetrico de 32 y escalas E8M0. Las capas 40-47 conservan el formato original del modelo base, que era MXFP8. El modelo base no era BF16: su layout nativo ya usaba NVFP4 en 0-39 y MXFP8 en 40-47. La auditoria de exportacion confirma 80/80 tensores MXFP4 correctos, 16/16 tensores MXFP8 retenidos y 1418 tensores no-expertos protegidos sin discrepancias. Se excluyo el draft head <etiquetas think> de DSpark/MTP (mtp.safetensors), por lo que la decodificacion especulativa queda desactivada. No se registran datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, y tampoco mediciones de divergencia KL porque la herramienta qda-kl no estaba disponible.

## Capacidades
- Generacion de texto y procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento y conversacion multi-turno (etiquetas de chat en el modelo taggeado como conversational).
- Capacidades linguisticas y multilingues no documentadas en la informacion disponible.
- Soporte de tool calling / function calling no documentado.
- Soporte de agentes y razonamiento multi-paso no documentado.
- Capacidad de thinking mode no documentada.
- Capacidades de codigo, matematicas y vision generica no verificadas en la informacion disponible.

## Casos de uso
- Descripcion y analisis de imagenes: al ser image-text-to-text, el modelo puede recibir imagenes y generar descripciones o respuestas sobre su contenido, aprovechando los modulos visuales BF16 protegidos del checkpoint.
- Investigacion de cuantizacion en hardware Blackwell: el checkpoint sirve como referencia reproducible para comparar el rendimiento de MXFP4 frente a NVFP8 y MXFP8 en un MoE de 384 expertos con la toolchain de Intel neural-compressor y AutoRound.
- Validacion de interoperabilidad compressed-tensors: el export completo con 24 shards y auditoria intensiva permite verificar que un pipeline de conversion no rompe tensores no-expertos ni cambia dtypes protegidos.
- Procesamiento de documentos con imagenes y texto en entornos con VRAM muy limitada: la representación MXFP4 reduce el footprint de pesos a ~4 bits por elemento en los expertos, util cuando la memoria es el cuello de botella.
- Evaluacion comparativa de modelos cuantizados en lm-eval 0.4.13: el checkpoint esta adaptado al entorno vllm 0.36.0 y transformers 5.27.1, lo que facilita su inclusion en pipelines de benchmarks.
- Punto de partida para conversion a GGUF o otros formatos: el checkpoint MXFP4 sirve como fuente para generar variantes de inferencia en llama.cpp u otros runtimes, previa validacion de precision.
- Base para fine-tuning de bajo rango: los modulos no-expertos permanecen en BF16, lo que facilita aplicar LoRA sobre atencion y vision sin tocar los expertos cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El campo eval-results figura en las etiquetas del repositorio, pero la model card no incluye tablas de MMLU, HumanEval, GSM8K ni otras metricas. Tampoco se publicaron mediciones de divergencia KL ni de flip-rate por ausencia de qda-kl.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 349,03 GiB en disco (374.768.275.544 bytes), lo que indica una huella en memoria muy superior a la de un modelo de 7-8B. No inferir el tamano del modelo a partir de este dato.
- GPU recomendadas: en la configuracion medida se usaron 8 x NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120) con TP=8, obligatorio segun el layout de memoria de los expertos.
- Cabida en GPU consumer: no hay evidencia de que quepa en una RTX 4090 o similar, dada la huella de disco y el requisito de TP=8.
- Opciones de despliegue: vLLM 0.36.0 (con patch 0002 que hace upcast de MXFP4 a MXFP8 al cargar), transformers 5.27.1 y compressed-tensors; llama.cpp u Ollama no soportadas en la documentacion disponible.
- Latencia y throughput: no disponibles; la ejecucion en GPU fue en MXFP8 (no FP4 nativo W4A4) por limitacion del runtime, por lo que las cifras no representan un despliegue FP4 nativo.
- Requiere la rama feat/inc-auto-quant de intel/neural-compressor instalada para reproducir la cuantizacion.

## Comparativa con modelos similares

| Modelo | Formato de cuantizacion | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| intel-ai/Inkling-2-Small-MXFP4-AutoRound | MXFP4 + MXFP8 parcial, no-expertos BF16 | no disponible | apache-2.0 | Hugging Face, vLLM 0.36.0 con patch | 349,03 GiB en disco; TP=8 obligatorio |
| thinkingmachines/Inkling-2-Small (base) | NVFP4 (0-39) + MXFP8 (40-47), BF16 no-expertos | no disponible | no disponible | Hugging Face | Modelo de referencia; incluye draft head DSpark/MTP |
| Otros modelos en categoría MoE multimodal de este tamaño | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias
- Riesgo de alucinacion: no evaluado en la model card; no hay datos de benchmarks que cuantifiquen la degradacion de calidad tras la conversion RTN model-free a MXFP4.
- Sesgos conocidos: no documentados.
- Sin datos de idiomas soportados ni de contexto maximo; no asumir cobertura multilingue.
- Restriccion de licencia: apache-2.0 en este checkpoint, pero la licencia y condiciones de uso del modelo base thinkingmachines/Inkling-2-Small no se documentan en la fuente; verificar antes de uso comercial.
- Computa en MXFP8, no FP4 nativo: vLLM 0.36.0 solo admite NVFP4 y MXFP8 para expertos; el upcast en carga anula parte del ahorro de precision y no permite ejecutar GEMM W4A4 nativo.
- Decodificacion especulativa desactivada: el draft head DSpark/MTP (mtp.safetensors, 82 tensores) no esta incluido en el export.
- Sin mediciones de divergencia KL ni flip-rate: no hay evidencia publicada del impacto de la cuantizacion en la calidad de salida.
- Requiere patch 0002 especifico de vLLM y la rama no estable feat/inc-auto-quant de neural-compressor para reproducir el flujo; no es un despliegue out-of-the-box.
- Requisito de tensor parallelism de 8 GPUs Blackwell en la configuracion medida; no hay evidencia de funcionamiento en configuraciones menores.
- La auditoria de exportacion confirma integridad de tensores y dtypes, pero no valida calidad funcional del modelo cuantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/intel-ai/Inkling-2-Small-MXFP4-AutoRound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de Intel neural-compressor: https://github.com/intel/neural-compressor
- Repositorio de AutoRound: https://github.com/intel/auto-round
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Referencia de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
