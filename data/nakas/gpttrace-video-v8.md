# nakas/gpttrace-video-v8

## Resumen

GPTTrace AI-video detector v8 es un clasificador binario de vídeo desarrollado por el usuario nakas en Hugging Face. Su función es distinguir vídeos reales de vídeos generados por IA, cubriendo generadores texto-a-vídeo e imagen-a-vídeo del periodo 2024-2026 como Sora 2, Veo 3.1, Kling 2.x-4, Seedance, Hailuo, Wan 2.x, Vidu, Pika y Runway. También está diseñado para detectar clips reencodeados o que han pasado por aplicaciones de mensajería.

El modelo parte del backbone Perception Encoder PE-Core-L/14 de Meta (licencia Apache-2.0), afinado a resolución 448 px desde el detector de imágenes gpttrace-img-v7 del mismo autor. Sobre las características por fotograma añade una cabeza temporal de 4 capas de transformer que procesa tanto features por fotograma como features de velocidad de parches (diferencias entre fotogramas consecutivos).

La relevancia del modelo reside en su enfoque de licencia: v8 se entrena solo con clips cuyos datasets permiten uso comercial, y sus pesos se publican bajo CC BY-SA 4.0. Con 330,9 millones de parámetros, ofrece inferencia ONNX en GPU de aproximadamente 2 segundos por clip y dispone de un grafo por fotograma para ejecución en navegador vía WebGPU sin subir el vídeo a ningún servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (PE-Core-L/14) con cabeza temporal de 4 capas de transformer |
| Parametros totales | 330.892.098 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de vídeo, 16 fotogramas por clip) |
| Tipos de cuantizacion | fp32 (modelo completo), fp16 en pesos con cómputo fp32 (grafo por fotograma) |
| Idiomas soportados | no disponible (modelo multimodal vídeo, no lingüístico) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo combina un backbone Perception Encoder PE-Core-L/14 preentrenado, afinado en su totalidad a 448 px, con una cabeza por fotograma y un transformer temporal de 4 capas. El transformer temporal consume las features por fotograma y features de velocidad de parches, que son las diferencias de tokens de parche entre fotogramas consecutivos. La salida consta de un logit por clip y 16 logits por fotograma; la puntuación primaria es `frames`, la mediana de los logits por fotograma, elegida sobre datos de calibración antes de ejecutar cualquier benchmark público.

El entrenamiento utiliza el dataset nakas/gpttrace-video-v1, restringido a clips cuyos datasets permiten uso comercial. El muestreo de fotogramas es específico: 8 fotogramas consecutivos a la tasa nativa del clip partiendo del centro, más 8 fotogramas a 4 fps centrados en el clip, con redimensionado del lado corto a 448 y recorte central de 448×448. Se congelaron dos umbrales antes de puntuar benchmarks públicos: `served` = 2,0797 (configuración de producto, con un 3 % o menos de falsos positivos en los bancos de vídeo real de la mitad de calibración) y `balanced` = −0,0452 (punto de igual error). No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación binaria de vídeo: distingue vídeo real de vídeo generado por IA con una puntuación por clip y 16 puntuaciones por fotograma.
- Detección de generadores texto-a-vídeo e imagen-a-vídeo de 2024-2026: Sora 2, Veo 3.1, Kling 2.x-4, Seedance, Hailuo, Wan 2.x, Vidu, Pika y Runway.
- Robustez ante reencodeado: mantiene rendimiento en copias H.264 CRF 23, ≤720p y 24 fps, y en clips pasados por aplicaciones de mensajería.
- Inferencia en navegador: el grafo `frames_fp16w.onnx` ejecuta la parte por fotograma en WebGPU o WebAssembly, sin subir el vídeo a un servidor.
- Salida calibrada con dos umbrales operativos (`served` y `balanced`) para distintos compromisos entre falsos positivos y falsos negativos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de vídeo, no un modelo generativo.

## Casos de uso

- Moderación de plataformas de vídeo: integrado como filtro previo a la publicación, el modelo marca clips sospechosos de ser generados por IA usando el umbral `served`, que limita los falsos positivos sobre vídeo real a un 3 % o menos en calibración.
- Verificación periodística: un redactor puede puntuar un vídeo viral con `detector.py` y obtener la puntuación `frames` junto con el veredicto, con inferencia en GPU de unos 2 segundos por clip.
- Detección en el navegador del usuario: gracias al grafo por fotograma en WebGPU, una web puede analizar un vídeo local sin subirlo, útil para herramientas de privacidad o extensiones de navegador.
- Monitorización de contenido en redes sociales: el modelo cubre clips reencodeados y pasados por aplicaciones de mensajería, escenario habitual en la difusión de deepfakes en cadenas de reenvío.
- Investigación en detección de deepfakes: los pesos safetensors y el código de entrenamiento (`code/train.py`, `code/v8_model.py`) permiten reentrenar o evaluar sobre nuevos generadores.
- Filtrado en pipelines de ingestión de datasets: descartar clips sintéticos antes de entrenar modelos generativos de vídeo, evitando contaminación del corpus.
- Cumplimiento normativo: auditorías de contenido generado por IA en entornos donde se exige etiquetado, usando la licencia CC BY-SA 4.0 compatible con uso comercial bajo sus términos.

## Benchmarks y rendimiento

Resultados publicados en la model card, con umbrales fijados antes de las evaluaciones y muestreo de hasta 60 clips IA por subconjunto de generador y 300 clips reales por subconjunto real.

| Benchmark | Metrica | Mejor publicado | v8 (originales) | v8 (reencodeado) |
|---|---|---|---|---|
| AIGVDBench | AUC open / closed | 0,939 / 0,958 (CaDet) | 0,999 / 0,998 | 0,998 / 0,999 |
| DF26 | AUROC pooled / open / closed | 0,785 / 0,782 / 0,790 (CaDet) | 0,970 / 0,951 / 0,999 | 0,950 / 0,928 / 0,984 |
| GenBuster-200K | Acc ID / OOD / Wild | 0,867 / 0,878 / 0,775 (BusterX) | 0,985 / 0,987 / 0,973 | 0,952 / 0,957 / 0,947 |
| GenBuster++ | bAcc | 0,827 (BusterX++) | 0,983 | 0,972 |
| GenVideo (val) | AUC macro | 0,991 (CMTA) | 0,992 (IC solapados) | 0,990 |
| GenVideo (val) | AP macro | 0,987 (CMTA) | 0,983 (IC solapados) | 0,977 |
| GenVideo (val) | TPR @ 0,1 % FPR | 0,852 (SPLIT) | 0,893 | 0,821 |
| ViF-Bench | bAcc | 0,910 (Skyra) | 0,911 (IC solapados) | 0,878 |
| ViF-Bench | F1 | 0,903 (Skyra) | 0,896 (IC solapados) | 0,853 |
| RA-Bench | bAcc closed / AUC open | 0,749 (Skyra) / 0,642 (ForgeLens) | 0,923 / 0,997 | 0,895 / 0,983 |
| CivicBench | AUC | 0,941 | 1,000 | 0,999 |

La tabla completa está en `GATE.md` del repositorio. Los intervalos de confianza bootstrap al 95 % acompañan a cada métrica en el documento original.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX fp32 ocupa 1,3 GB en disco y requiere aproximadamente 2-3 GB de VRAM en GPU para inferencia; el grafo por fotograma fp16 ocupa unos 630 MB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA) o WebGPU; una RTX 4090 o superior ofrece margen amplio, aunque el modelo es lo bastante pequeño para GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para el grafo completo; el grafo por fotograma cabe en navegadores con WebGPU.
- Opciones de despliegue: ONNX Runtime (GPU o CPU), WebGPU/WebAssembly en navegador, PyTorch con safetensors, y el script `detector.py` con ffmpeg para muestreo de fotogramas.
- Latencia: aproximadamente 2 segundos por clip en GPU (incluyendo decodificación) y unos 55 segundos por clip en CPU; para servir en CPU se recomienda puntuar menos fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTTrace v8 (este) | 330,9 M | 16 fotogramas a 448 px | AIGVDBench AUC 0,999; DF26 AUROC 0,970 | CC BY-SA 4.0 | Hugging Face, ONNX y safetensors |
| CaDet | no disponible | no disponible | AIGVDBench AUC 0,939; DF26 AUROC 0,785 | no disponible | referencia en benchmarks |
| BusterX / BusterX++ | no disponible | no disponible | GenBuster-200K Acc 0,867; GenBuster++ bAcc 0,827 | no disponible | referencia en benchmarks |
| Skyra | no disponible | no disponible | ViF-Bench bAcc 0,910; RA-Bench bAcc 0,749 | no disponible | referencia en benchmarks |

Los datos de los modelos comparables provienen únicamente de la tabla de benchmarks de la model card; no se dispone de sus especificaciones de parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se restringe a clips con licencia que permite uso comercial, lo que puede excluir generadores o dominios infrarrepresentados en esos datasets y sesgar la detección hacia los generadores cubiertos.
- Riesgo de falsos positivos: el umbral `served` se calibró para marcar como mucho un 3 % de vídeo real en los bancos de calibración, pero el rendimiento en dominios no vistos puede degradarse.
- Rendimiento en CPU: 55 segundos por clip hace inviable el servicio en tiempo real sin GPU o sin reducir el número de fotogramas.
- Cobertura temporal: el modelo cubre generadores de 2024-2026; generadores posteriores o no incluidos en el dataset pueden escapar a la detección.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribuir al autor; conviene revisar las obligaciones antes de integrarlo en productos propietarios.
- Dependencia de ffmpeg y del protocolo de muestreo exacto (8 fotogramas consecutivos al centro más 8 a 4 fps): desviarse de este preprocesado puede alterar las puntuaciones.
- El modelo base PE-Core-L/14 es Apache-2.0, pero los pesos afinados se distribuyen bajo CC BY-SA 4.0, lo que condiciona la redistribución de derivados.
- No es un modelo generativo ni lingüístico: no admite instrucciones en lenguaje natural ni razonamiento; su única salida son logits de clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakas/gpttrace-video-v8
- Demo en navegador (Space): https://huggingface.co/spaces/nakas/gpttrace-ai-video-detector
- Detector de imágenes previo: https://huggingface.co/nakas/gpttrace-img-v7
- Backbone Perception Encoder: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
- Dataset de entrenamiento: https://huggingface.co/datasets/nakas/gpttrace-video-v1
