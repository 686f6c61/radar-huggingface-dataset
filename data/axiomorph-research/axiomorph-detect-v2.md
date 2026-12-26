# axiomorph-research/Axiomorph-Detect-v2

## Resumen

Axiomorph-Detect-v2 es un clasificador de texto basado en ModernBERT, desarrollado por axiomorph-research, disenado para detectar texto generado por IA, codigo fuente sintetico y contenido mixto (humano y maquina) incluso despues de parafraseo, ediciones adversariales o insercion de fragmentos dentro de documentos humanos autenticos. Deriva del modelo base jhu-clsp/ettin-encoder-1b (verificado con un encodificador de 1B parametros) y suma sobre el una cabeza de clasificacion de dos etiquetas (`human`/`ai`) con umbrales calibrados de tres vias (`ALLOW`, `ESCALATE`, `BLOCK`).

El modelo ocupa un espacio practico importante: los detectores clasicos de texto IA caen significativamente bajo parafraseo y edicion adversarial, mientras que los modelos generativos modernos hacen que el contenido mixto (parrafos humanos salpimentados con IA) sea cada vez mas habitual en documentacion tecnica, redaccion asistida y pipelines de codigo. Axiomorph-Detect-v2 reporta 91,1% TPR@1%FPR en RAID Adversarial y 86,5% TPR@1%FPR en RAID Paraphrased, manteniendo FPR de humano cercanos a cero en aleman (0,57% H-FPR@0,5), checo (0,09%) y codigo fuente (0,52%), y localizando spans IA dentro de documentos mixtos con 0,00% de falsos positivos en spans puramente humanos.

Con 8.192 tokens de contexto, pesos en safetensors, licencia Apache-2.0 y `trust_remote_code=False`, es un candidato directo para despliegue en vLLM, TEI o ONNX Runtime en entornos donde el texto aparece mezclado con codigo y varios idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidirectional, base jhu-clsp/ettin-encoder-1b) con cabeza de clasificacion de secuencia |
| Parametros totales | 1.031.267.330 (~1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, BF16, ONNX INT8 y 4-bit group-64 (comportamiento consistente reportado) |
| Idiomas soportados | Ingles, aleman y checo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,1 GB) |

## Arquitectura y entrenamiento

Axiomorph-Detect-v2 es un fine-tune de clasificacion sobre jhu-clsp/ettin-encoder-1b, un encoder ModernBERT de ~1B parametros orientado a texto. El modelo procesa una secuencia con `AutoModelForSequenceClassification` (o via pipeline `text-classification`) y emite logits de dos clases: `0 -> human` y `1 -> ai`. La ventana de contexto de 8.192 tokens permite clasificar documentos largos en una sola pasada, aunque las evaluaciones reportadas se ejecutaron con `max_length=1024` y `bfloat16`.

El repo incluye un fichero de calibracion (`detect_v2_conformal_cal_v1.json`) con umbrales conformales `ALLOW`, `ESCALATE` y `BLOCK` bajo dos perfiles (`balanced` y `strict_fpr_1pct`), lo que separa decisiones seguras de decisiones en las que el modelo prefiere abstenerse. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset (fuentes, mezcla de generadores) ni si se empleo RLHF o DPO en el proceso de optimizacion del clasificador; esos datos no estan disponibles en la informacion proporcionada.

Las innovaciones tecnicas destacadas por el autor son: resistencia a parafraseo y ediciones adversariales, una cabeza de localizacion de spans que permite detectar fragmentos IA intercalados en documentos humanos, y tres puntos de operacion calibrados (`ALLOW`/`ESCALATE`/`BLOCK`) que sustituyen la decision binaria por una abstención controlada cuando la confianza es insuficiente.

## Capacidades

- Clasificacion de texto binaria (`human` vs `ai`) sobre pasajes cortos y documentos largos (hasta 8.192 tokens).
- Deteccion de texto generado por IA en ingles, aleman y checo, con tasas de falso positivo cercanas a cero en los benchmarks reportados.
- Deteccion de codigo fuente generado por IA (RAID Source Code AUROC 0,9741, H-FPR@0,5 0,52%, 0,00% BLOCK FPR).
- Localizacion de spans IA dentro de documentos mixtos humano+IA, por parrafo o por ventana deslizante de 128 o 64 tokens con stride mitad.
- Salida calibrada de tres vias (`ALLOW`/`ESCALATE`/`BLOCK`) mediante umbrales conformales proporcionados en el repo.
- Estabilidad frente a variaciones de formato superficial (espacios en blanco, puntuacion, mayusculas y extraccion de documentos).
- Consistencia de clasificacion entre FP32, BF16, ONNX INT8 y 4-bit group-64.
- No es un modelo generativo: no produce texto, no hace tool calling ni soporta agentes o razonamiento multi-paso.

## Casos de uso

- Moderacion de contenido en plataformas de publicacion: clasificar articulos, comentarios y noticias antes de su difusion, usando el umbral `BLOCK` calibrado a 1% FPR para contener falsos positivos sobre contenido humano legitimo.
- Revision academica y editorial: marcar parrafos sospechosos de generacion automatica en manuscritos y confirmar con `ESCALATE` los casos ambiguos, evitando acusaciones automaticas sobre textos dudosos.
- Integracion en pipelines de CI/CD sobre repositorios de codigo: detectar contribuciones de codigo sintetico en revisiones de pull requests o en envios a proyectos open source usando el modelo en modo lotes a granularidad de parche.
- Deteccion de fraude documental en servicios financieros o legales: analizar contratos, memorandos y letras de reclamacion para localizar secciones generadas por IA mezcladas con texto humano.
- Periodismo y verificacion de hechos: priorizar piezas sospechosas de contenido generativo en flujos de desinformacion multilingue (EN/DE/CS) antes de pasar a revision humana.
- Clasificacion de contenido en foros y comunidades multilingues: cubrir aleman y checo junto con ingles sin desplegar un detector distinto por idioma.
- Auditoria de codigo y documentacion tecnica generados con asistentes: identificar bloques de codigo y parrafos de documentacion que provienen de un LLM para cumplir politicas internas.

## Benchmarks y rendimiento

Evaluacion reportada por el autor, cold desde safetensors en `bfloat16` y `max_length=1024`, con splits de test sin solapamiento y comparada con `desklib/ai-text-detector-v1.01`, `fakespot-ai/roberta-base` y `Axiomorph-Detect-v1`:

| Suite | desklib/ai-text-detector-v1.01 | fakespot-ai/roberta-base | Axiomorph-Detect-v1 | Axiomorph-Detect-v2 |
|---|---|---|---|---|
| RAID Val All (AUROC / TPR@1%FPR) | 0,9698 / 73,2% | 0,9817 / 81,9% | 0,9876 / 89,8% | 0,9836 / 88,2% (0,84% H-FPR) |
| RAID Clean (AUROC / TPR@1%FPR) | 0,9877 / 90,8% | 0,9903 / 89,7% | 0,9936 / 95,6% | 0,9921 / 94,7% (0,49% H-FPR) |
| RAID Adversarial (TPR@1%FPR) | 68,4% | 78,8% | 87,9% | 91,1% |
| RAID Paraphrased (AUROC / TPR@1%FPR) | 0,9670 / 70,9% | 0,9849 / 78,1% | 0,9696 / 46,4% | 0,9831 / 86,5% |
| RAID Source Code (AUROC / H-FPR@0,5) | 0,5210 / 99,6% | 0,6994 / 89,7% | 0,9841 / 0,31% | 0,9741 / 0,52% (0,00% BLOCK FPR) |
| RAID German (AUROC / H-FPR@0,5) | 0,9421 / 12,7% | 0,9504 / 4,3% | 0,9952 / 0,00% | 0,9970 / 0,57% (93,8% @ 1%) |
| RAID Czech (AUROC / H-FPR@0,5) | 0,9403 / 14,7% | 0,9119 / 8,9% | 0,9894 / 0,00% | 0,9950 / 0,09% (92,8% @ 1%) |
| MAGE OOD-GPT (AUROC / TPR@1%FPR) | 0,9876 / 86,4% | 0,9789 / 82,1% | 0,9689 / 63,8% | 0,9884 / 88,8% (0,00% H-FPR) |

Localizacion de documentos mixtos (20%-80% de parrafos IA intercalados en documentos humanos):

| Granularidad | AUROC / F1 documento | AUROC / F1 span | FPR span puramente humano |
|---|---|---|---|
| Parrafo directo | 1,0000 / 1,0000 | 0,9997 / 0,9851 | 0,00% |
| Ventana 128 tokens (stride 64) | 1,0000 / 0,9492 | 0,9877 / 0,9565 | 0,00% |
| Ventana 64 tokens (stride 32) | 0,9018 / 0,9333 | 0,9997 / 0,9926 | 0,00% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,1 GB en BF16/FP16 para los pesos sin contar activaciones; ~4-5 GB en FP32; ~1-1,5 GB en cuantizacion 4-bit o ONNX INT8 con overhead de runtime y batch razonable.
- GPU recomendadas: NVIDIA A100, H100, L40S, A10/A40 para produccion; T4 o L4 sirven con cuantizacion y batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090, y con cuantizacion en RTX 3060/4060 de 8 GB; en CPU via ONNX Runtime o llama.cpp-adaptado (no soportado de forma nativa para ModernBERT en llama.cpp).
- Opciones de despliegue: transformers (>=4.48.0) con `pipeline` y `AutoModelForSequenceClassification`, Text Embeddings Inference (tag `text-embeddings-inference` en el repo), ONNX Runtime (INT8), vLLM no es aplicable de forma directa por ser un encoder de clasificacion, Ollama no soportado de forma nativa.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAID Clean AUROC | RAID Adversarial TPR@1%FPR | RAID Paraphrased TPR@1%FPR | RAID Source Code AUROC | Licencia |
|---|---|---|---|---|---|---|---|
| Axiomorph-Detect-v2 | ~1,03B | 8.192 | 0,9921 | 91,1% | 86,5% | 0,9741 | Apache-2.0 |
| Axiomorph-Detect-v1 | no disponible | no disponible | 0,9936 | 87,9% | 46,4% | 0,9841 | no disponible en la info |
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | 0,9877 | 68,4% | 70,9% | 0,5210 | no disponible en la info |
| fakespot-ai/roberta-base | no disponible | no disponible | 0,9903 | 78,8% | 78,1% | 0,6994 | no disponible en la info |

Axiomorph-Detect-v2 destaca en robustez adversarial y en codigo fuente, mientras v1 mantiene una ligera ventaja en RAID Clean y en code AUROC; en parafraseo, v2 supera ampliamente a v1 (86,5% frente a 46,4%).

## Limitaciones y advertencias

- Los detectores estadisticos de texto no son inmunes a reescritura adversarial, borradores coescritos por humano e IA, ni a dominios fuera de distribucion; debe usarse como una senal dentro de un flujo de defensa en profundidad.
- El modelo esta entrenado y evaluado para ingles, aleman y checo; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El sesgo especifico del modelo no esta cuantificado en la informacion disponible; los benchmarks reportados son los del autor y no han sido replicados de forma independiente.
- Riesgo de alucinacion: no aplica en sentido generativo (no produce texto), pero si existe riesgo de falsos positivos sobre textos humanos poco convencionales o muy editados.
- Sesgo por dominio: el rendimiento en generos no representados en RAID y MAGE (por ejemplo, poesia, jerga tecnica muy especifica o transcriptciones orales) es desconocido.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, siempre que se mantengan los avisos de copyright y la atribucion correspondiente; se recomienda revisar las condiciones del modelo base jhu-clsp/ettin-encoder-1b.
- En produccion, los umbrales de decision deben calibrarse sobre la distribucion real de datos, no reutilizar los umbrales por defecto sin validacion previa; el fichero `detect_v2_conformal_cal_v1.json` proporciona dos perfiles (`balanced` y `strict_fpr_1pct`) pero no cubre todas las distribuciones.
- Requiere `transformers >= 4.48.0`; versiones anteriores no cargaran el modelo correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Detect-v2
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Demo (Space): https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-Demo
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- Contacto: feedback@axiomorph-research.org, evals@axiomorph-research.org
