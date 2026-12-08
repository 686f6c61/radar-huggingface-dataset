# Bizuayeu/Sage-S2.1-Flash-Mixed-NVFP4

## Resumen

Sage-S2.1-Flash Mixed NVFP4 es un checkpoint derivado y cuantizado del modelo multimodal `internlm/Sage-S2.1-Flash`, publicado por el usuario Bizuayeu. No se trata de un lanzamiento oficial de Shanghai AI Laboratory, InternLM, Z.AI ni NVIDIA, sino de una reempaquetado de precisión mixta pensado específicamente para servir el modelo en dos sistemas GB10 (clase DGX Spark). El modelo base tiene la forma de GLM-5.3-Flash: 45 capas más una capa de borrador MTP, con 288 expertos enrutados por capa a partir de la capa 3, lo que lo convierte en un transformer de mezcla de expertos (MoE) de gran escala con 342.874.152.234 parámetros totales.

La innovación principal de este checkpoint es la estrategia de cuantización mixta: los expertos enrutados de las capas 3 a 44 y de la capa MTP se almacenan en NVFP4 (códigos E2M1 de 4 bits con escalas E4M3 cada 16 pesos), mientras que la atención MLA y los expertos compartidos conservan los bytes FP8 del lanzamiento oficial, las MLP densas de las capas 0 a 2 usan MXFP8, y la atención KDA, `lm_head`, embeddings, router y la torre de visión permanecen en BF16. Esto reduce el checkpoint de 643 GB en BF16 a 183,8 GB, permitiendo su despliegue en dos GB10 con un reparto TP=2.

El modelo es relevante porque demuestra una vía práctica para servir un MoE multimodal de más de 340.000 millones de parámetros en hardware de consumo profesional (DGX Spark), con una fidelidad respecto a BF16 medida en KL 0,0426 y un 93,56% de acuerdo top-1. Su licencia MIT facilita la experimentación, aunque su dependencia exclusiva del motor TensorFold limita las opciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y KDA, 45 capas + capa MTP; forma de GLM-5.3-Flash |
| Parametros totales | 342.874.152.234 |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (ventana configurada en TP=2 según la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 en bloques 128×128 (MLA y expertos compartidos), MXFP8 (MLP densas capas 0-2), BF16 (KDA, lm_head, embeddings, router, torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (133 archivos safetensors de 144 totales) |

## Arquitectura y entrenamiento

El modelo base Sage-S2.1-Flash sigue la arquitectura de GLM-5.3-Flash: un transformer MoE con 45 capas y una capa de borrador MTP (multi-token prediction), con 288 expertos enrutados por capa a partir de la capa 3. La atención combina MLA (multi-head latent attention) en 11 capas y la capa MTP con KDA (atención con decodificación selectiva) en 34 capas, e incluye una torre de visión para entrada de imagen. Los expertos enrutados de las capas 3 a 44 concentran el 94,7% de los pesos en BF16, lo que justifica que sean el objetivo principal de la cuantización a 4 bits.

Este checkpoint concreto no ha sido entrenado ni reentrenado: es una derivación puramente de cuantización. Los expertos enrutados se cuantizaron desde BF16 sin datos de calibración ni suavizado, eligiendo para cada bloque de 16 pesos la escala E4M3 con el menor error cuadrático entre 25 valores vecinos. Las partes FP8 son los bytes del lanzamiento oficial (revisión `716e6436905650b7be93e1b7dedfb0bb95afd3a3`), que a su vez son el redondeo de los pesos BF16 sobre sus propias escalas, sin reentrenamiento. Las MLP densas se rehicieron en MXFP8 desde BF16 para que el loader de TensorFold las acepte. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con una ventana de contexto de 40.960 tokens en la configuración TP=2 documentada.
- Entrada de imagen: la torre de visión está incluida en BF16 y se verificó respuesta correcta con imágenes de hasta 2.016 píxeles por lado en TP=2.
- Tool calling / function calling: la model card indica que las llamadas a herramientas pasaron una prueba de ida y vuelta, con una puntuación de 94 a 97 en tool-eval-bench 3.0.0.
- Razonamiento multi-paso y uso como agente, implícito en la arquitectura MoE con capa MTP y en el soporte de tool calling verificado.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales: capa MTP para decodificación especulativa (drafts), atención híbrida MLA + KDA.
- No incluye el proyector de entrada científica del repositorio fuente (carpeta `projectors/` ausente).

## Casos de uso

- Despliegue en clúster de dos GB10 para investigación: el checkpoint está diseñado para TP=2 en dos DGX Spark, con 92,51 GiB de modelo en la primera máquina y 8,6-8,7 GiB libres en cada una, lo que permite experimentar con un MoE de 342.000 millones de parámetros en hardware de sobremesa profesional.
- Asistente conversacional multimodal con contexto largo: la ventana de 40.960 tokens y la torre de visión permiten gestionar conversaciones multi-turno que incluyan imágenes de hasta 2.016 píxeles por lado, útil para soporte técnico con capturas de pantalla.
- Agente con tool calling en pipelines internos: la puntuación de 94-97 en tool-eval-bench 3.0.0 y la prueba de ida y vuelta de llamadas a herramientas lo hacen adecuado para orquestación de tareas con APIs externas en entornos controlados.
- Evaluación de técnicas de cuantización: al ser un checkpoint derivado con precisión mixta documentada (NVFP4, FP8, MXFP8, BF16), sirve como referencia para estudiar el impacto de la cuantización en un MoE de gran escala, con métricas de fidelidad publicadas (KL 0,0426, top-1 93,56%).
- Prototipado de razonamiento multi-paso: la capa MTP permite decodificación especulativa con drafts, útil para experimentar con latencia en tareas de razonamiento encadenado.
- Servicio de generación de texto en local con TensorFold: con 19,9 tok/s sin drafts y 6,7 s hasta el primer token en un prompt frío de 9.600 tokens, es viable para cargas de trabajo interactivas de baja concurrencia en un laboratorio.
- Investigación en visión-lenguaje: la torre de visión en BF16 permite tareas image-text-to-text sin cuantización en esa rama, adecuada para experimentos que requieran fidelidad visual.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KL divergence vs BF16 | 0,0426 | PyTorch, 128 documentos |
| Acuerdo top-1 vs BF16 | 93,56% | PyTorch, 128 documentos |
| NLL respecto a BF16 | +1,05% | PyTorch, 128 documentos |
| tool-eval-bench 3.0.0 | 94-97 | TP=2, prueba de tool calling |
| Throughput (sin drafts) | 19,9 tok/s | TP=2 en dos GB10 |
| Time to first token | 6,7 s | Prompt frío de 9.600 tokens, TP=2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 183,8 GB de checkpoint en disco; en TP=2, la primera máquina aloja 92,51 GiB de modelo y quedan 8,6-8,7 GiB libres en cada máquina en el peor caso.
- GPU recomendadas: dos sistemas GB10 (clase DGX Spark) para TP=2. No cabe en una sola GB10.
- Consumer GPU: no es viable en RTX 4090 ni similares por el tamaño del modelo y la necesidad de reparto TP.
- Opciones de despliegue: exclusivamente TensorFold release 1.2.9 (y `main` en `077998f7d9`). No se probó ningún otro loader; las escalas de los expertos enrutados se almacenan como `csf_32x2_v1` y la mezcla de formas se declara en la tabla `MIXED_PRECISION` de ModelOpt, que solo TensorFold lee. La guía del modelo fuente cubre LMDeploy, vLLM y SGLang, pero solo para los lanzamientos oficiales.
- Latencia y throughput: 19,9 tok/s sin drafts en TP=2; 6,7 s hasta el primer token de un prompt frío de 9.600 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Sage-S2.1-Flash Mixed NVFP4 (este) | 342.874.152.234 | 40.960 | Mixta NVFP4/FP8/MXFP8/BF16 | MIT | 2× GB10, TensorFold |
| internlm/Sage-S2.1-Flash (BF16) | no disponible | no disponible | BF16 (643 GB) | MIT | no disponible |
| internlm/Sage-S2.1-Flash-FP8 | no disponible | no disponible | FP8 (328,5 GB) | MIT | LMDeploy, vLLM, SGLang |
| Bizuayeu/Sage-S2.1-Flash Jammed XSFP4 | no disponible | no disponible | XSFP4 con calibración | MIT | Requiere cambios en TensorFold no publicados |

El checkpoint BF16 y el FP8 oficial son las referencias directas: este derivado ocupa 183,8 GB frente a 643 GB y 328,5 GB respectivamente, a costa de una fidelidad medida de KL 0,0426 y un 93,56% de acuerdo top-1. La variante Jammed XSFP4 aplica escalas cada 32 pesos y suavizado calibrado, pero a fecha 2026-11-20 requiere dos cambios en TensorFold que ningún release incorpora.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Shanghai AI Laboratory, InternLM, Z.AI ni NVIDIA; es un derivado de la comunidad sin soporte del autor original.
- Dependencia exclusiva de TensorFold 1.2.9: otros loaders no leen las escalas `csf_32x2_v1` ni la tabla `MIXED_PRECISION`, por lo que vLLM, llama.cpp, Ollama, TGI o LMDeploy no están soportados para este checkpoint.
- No cabe en una sola GB10: en TP=2 la primera máquina ya aloja 92,51 GiB de modelo.
- No incluye el proyector de entrada científica (carpeta `projectors/` ausente del repositorio fuente).
- La cuantización NVFP4 de los expertos enrutados se hizo sin datos de calibración ni suavizado, lo que puede degradar la calidad en dominios alejados de la distribución de los 128 documentos de evaluación.
- Solo se midió fidelidad de texto; la entrada de imagen se verificó cualitativamente pero no se midió.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en idiomas distintos del inglés si el modelo base no los cubre.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala, sin mitigaciones documentadas en la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT permite uso comercial, pero la ausencia de garantías del autor derivado y la dependencia de un motor concreto deben evaluarse en producción.
- El rendimiento de 19,9 tok/s sin drafts limita su uso en cargas de alta concurrencia o baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Mixed-NVFP4
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Modelo base FP8: https://huggingface.co/internlm/Sage-S2.1-Flash-FP8
- Variante Jammed XSFP4: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Jammed-XSFP4
- Motor TensorFold: no disponible (release 1.2.9 y `main` en `077998f7d9`, sin URL en la información proporcionada)
- Paper, blog o demo: no disponible
