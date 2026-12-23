# axiomorph-research/Axiomorph-Detect-v2

## Resumen

Axiomorph-Detect-v2 es un clasificador de texto bidireccional de 1.031 millones de parámetros desarrollado por axiomorph-research, especializado en la detección de texto generado por IA y en la localización de fragmentos mixtos (humano + IA) dentro de un mismo documento. Parte del encoder ModernBERT `jhu-clsp/ettin-encoder-1b` y se distribuye bajo licencia Apache-2.0 con pesos en safetensors, sin necesidad de `trust_remote_code`.

El modelo cubre tres idiomas (inglés, alemán y checo) con una ventana de contexto de 8.192 tokens y una salida binaria (`0 -> human`, `1 -> ai`) más umbrales calibrados de tres vías (ALLOW / ESCALATE / BLOCK) incluidos en `detect_v2_conformal_cal_v1.json`. Su relevancia actual radica en que mantiene tasas de falsos positivos sobre texto humano cercanas al 0 % en varios dominios (código fuente, checo, OOD-GPT) mientras mejora de forma sustancial la detección en texto parafraseado y en documentos híbridos diluidos.

La versión v2 sacrifica un margen mínimo en los splits limpios de RAID respecto a v1 a cambio de ganancias grandes en texto parafraseado (+40,1 pp en TPR@1%FPR), dominios fuera de distribución MAGE (+25,0 pp), prosa en alemán y checo, y localización fina de spans en documentos mixtos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional), base `jhu-clsp/ettin-encoder-1b` |
| Parametros totales | 1.031.267.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16, FP32, ONNX INT8, 4-bit (group 64) |
| Idiomas soportados | en, de, cs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT derivado por fine-tuning de `jhu-clsp/ettin-encoder-1b`, con tarea de clasificación de secuencia (`text-classification`) y dos etiquetas de salida. La ventana nativa es de 8.192 tokens, aunque la evaluación publicada se realizó con `max_length=1024` en `bfloat16`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (en un encoder de clasificación no sería el mecanismo habitual). Sí se documenta el marco de utilidad `axiomorph.utility.v1`, que incluye calibración de temperatura (`T = 1.186`) y sesgo de Platt (`+0.254`) para producir umbrales conformales de tres vías: `margin <= -2.5703` → ALLOW, `-2.5703 < margin <= +0.4961` → ESCALATE, `margin > +0.4961` → BLOCK. También se reporta paridad de precisión BF16↔FP32 del 100 % (max |ΔP| = 0.0051) y paridad de cuantización ONNX INT8 y 4-bit sin cambios de predicción.

## Capacidades

- Detección binaria de texto generado por IA en prosa, texto parafraseado, documentación técnica y código fuente.
- Localización fina de spans mixtos humano/IA dentro de un documento, con granularidades de párrafo, ventana de 128 tokens (stride 64) y ventana de 64 tokens (stride 32).
- Procesamiento en una sola pasada de documentos híbridos diluidos de hasta 2.048 tokens con ~15 % de contenido IA.
- Clasificación multilingüe en inglés, alemán y checo.
- Umbrales calibrados de tres vías (ALLOW / ESCALATE / BLOCK) para integrar en flujos de decisión con abstención.
- Estabilidad de predicción del 99,7 % frente a perturbaciones de formato (espacios, puntuación, mayúsculas, extracción de documentos).
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito; es un clasificador puro.

## Casos de uso

- Moderación de contenido en plataformas educativas: el modelo puede puntuar ensayos y trabajos con umbrales calibrados para decidir entre aprobar, escalar a revisión humana o marcar como IA, aprovechando el 0 % de FPR humano en varios dominios.
- Detección de código generado por IA en revisiones de repositorios: con AUROC de 0,9741 en el split de código fuente de RAID y 0,52 % de H-FPR@0,5, puede integrarse en pipelines de revisión para señalar commits o ficheros sospechosos.
- Análisis forense de documentos híbridos: la localización por ventanas de 64 tokens (span AUROC 0,9997, span F1 0,9926) permite identificar qué párrafos concretos de un informe técnico fueron generados por IA y cuáles son humanos.
- Verificación de contenido en redacciones multilingües: cubre inglés, alemán y checo con AUROC de 0,9970 y 0,9950 respectivamente, útil en medios con secciones en esos idiomas.
- Filtrado de datos para entrenamiento: puede usarse como señal de calidad para descartar o marcar texto sintético antes de incorporarlo a un corpus de preentrenamiento o fine-tuning.
- Auditoría de documentación técnica y README: el modelo distingue prosa generada de prosa humana en documentación, con umbrales BLOCK que evitan falsos positivos sobre texto humano.
- Sistemas de defensa en profundidad anti-plagio: combinado con otros detectores, el modo ESCALATE permite derivar casos ambiguos a revisión humana sin bloquear automáticamente.

## Benchmarks y rendimiento

Evaluación en `bfloat16`, `max_length=1024`, sobre splits de test sin solapamiento:

| Benchmark | desklib/ai-text-detector-v1.01 | fakespot-ai/roberta-base | Axiomorph-Detect-v1 | Axiomorph-Detect-v2 |
|---|---|---|---|---|
| RAID Val All (AUROC / TPR@1%FPR) | 0,9698 / 73,2 % | 0,9817 / 81,9 % | 0,9876 / 89,8 % | 0,9836 / 88,2 % (0,84 % H-FPR) |
| RAID Clean (AUROC / TPR@1%FPR) | 0,9877 / 90,8 % | 0,9903 / 89,7 % | 0,9936 / 95,6 % | 0,9921 / 94,7 % (0,49 % H-FPR) |
| RAID Adversarial (TPR@1%FPR) | 68,4 % | 78,8 % | 87,9 % | 91,1 % |
| RAID Paraphrased (AUROC / TPR@1%FPR) | 0,9670 / 70,9 % | 0,9849 / 78,1 % | 0,9696 / 46,4 % | 0,9831 / 86,5 % |
| RAID Source Code (AUROC / H-FPR@0,5) | 0,5210 / 99,6 % | 0,6994 / 89,7 % | 0,9841 / 0,31 % | 0,9741 / 0,52 % |
| RAID German (AUROC / H-FPR@0,5) | 0,9421 / 12,7 % | 0,9504 / 4,3 % | 0,9952 / 0,00 % | 0,9970 / 0,57 % (93,8 % @ 1 %) |
| RAID Czech (AUROC / H-FPR@0,5) | 0,9403 / 14,7 % | 0,9119 / 8,9 % | 0,9894 / 0,00 % | 0,9950 / 0,09 % (92,8 % @ 1 %) |
| MAGE OOD-GPT (AUROC / TPR@1%FPR) | 0,9876 / 86,4 % | 0,9789 / 82,1 % | 0,9689 / 63,8 % | 0,9884 / 88,8 % (0,00 % H-FPR) |

Localización de documentos híbridos (20 %–80 % de párrafos IA insertados en documentos humanos):

| Granularidad | Document AUROC / F1 | Span AUROC / F1 | Pure-Human Span FPR |
|---|---|---|---|
| Párrafo directo | 1,0000 / 1,0000 | 0,9997 / 0,9851 | 0,00 % |
| Ventana 128 tokens (stride 64) | 1,0000 / 0,9492 | 0,9877 / 0,9565 | 0,00 % |
| Ventana 64 tokens (stride 32) | 0,9018 / 0,9333 | 0,9997 / 0,9926 | 0,00 % |

Evaluación independiente multi-familia (54 modelos comerciales y open-weight frente a texto humano en dominios general, académico, creativo y técnico): AUROC 0,9973, TPR@1%FPR 90,6 %, con 0,00 % de FPR humano a `P(AI) = 0,80`. En documentos híbridos diluidos de 2.048 tokens (~15 % IA), el FPR humano puro es 0,00 % (media `P(AI) = 0,036`) y las puntuaciones medias de prefijo/sufijo IA suben a 0,993 y 0,519.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,1 GB en BF16 (pesos de 1,031 M de parámetros), ~1,1 GB en ONNX INT8 y ~0,6–0,8 GB en 4-bit group 64. La memoria real depende de la longitud de secuencia y del tamaño de batch; con 8.192 tokens y batch grande puede superar los 4 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para BF16 a secuencias moderadas; A100, H100 o L40S para despliegues de alto throughput; RTX 4090 y RTX 3090 son suficientes para batches amplios.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs integradas o CPU con cuantización INT8.
- Opciones de despliegue: `transformers` (≥4.48.0) con `pipeline("text-classification")`, ONNX Runtime (INT8), `text-embeddings-inference` y endpoints compatibles según los tags del Hub. No se menciona soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RAID Val All AUROC | RAID Paraphrased TPR@1%FPR | Licencia |
|---|---|---|---|---|---|
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | 0,9698 | 70,9 % | no disponible |
| fakespot-ai/roberta-base | no disponible | no disponible | 0,9817 | 78,1 % | no disponible |
| Axiomorph-Detect-v1 | no disponible | no disponible | 0,9876 | 46,4 % | Apache-2.0 |
| Axiomorph-Detect-v2 | 1.031 M | 8.192 | 0,9836 | 86,5 % | Apache-2.0 |

Frente a los detectores basados en RoBERTa, Axiomorph-Detect-v2 gana de forma clara en texto parafraseado y en idiomas no ingleses, y mantiene tasas de falsos positivos humanas muy bajas en código fuente y checo. Frente a v1, mejora la detección adversarial y parafraseada, la localización de spans y el comportamiento en dominios fuera de distribución.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un detector estadístico, puede presentar sesgos por dominio, estilo o idioma más allá de los tres idiomas soportados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el FPR humano puede subir a 1,83 % en texto parafraseado MAGE y a 0,25 %–0,50 % en RAID-test, autores humanos retenidos, prosa corta y alemán.
- Limitaciones de contexto e idioma: solo inglés, alemán y checo; documentos fuera de esos idiomas o con mezclas no están cubiertos. La ventana es de 8.192 tokens, pero la evaluación publicada usa 1.024 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base `jhu-clsp/ettin-encoder-1b` también es Apache-2.0.
- Caveats para producción: ningún detector estadístico es inmune a reescritura adversarial, borradores coautorizados o dominios fuera de distribución. El propio autor recomienda usarlo como una señal dentro de flujos de defensa en profundidad y no como veredicto único. Los umbrales calibrados dependen de la versión `axiomorph.utility.v1`; recalibrar si se cambia la cuantización o el preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Detect-v2
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluación: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
