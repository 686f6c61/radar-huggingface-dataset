# nakas/gpttrace-video-v8

## Resumen

GPTTrace-video-v8 es un clasificador binario de vídeo desarrollado por el usuario nakas que distingue vídeos reales de vídeos generados por IA. Cubre generadores texto-a-vídeo e imagen-a-vídeo del periodo 2024-2026, incluyendo Sora 2, Veo 3.1, Kling 2.x-4, Seedance, Hailuo, Wan 2.x, Vidu, Pika y Runway, además de clips re-codificados o pasados por aplicaciones de mensajería. El modelo se publica bajo licencia CC BY-SA 4.0 y se distribuye principalmente en formato ONNX.

La arquitectura parte del backbone Perception Encoder PE-Core-L/14 (ViT-L/14, 330,9 millones de parámetros) iniciado desde el detector de imagen gpttrace-img-v7 y afinado por completo a resolución de 448 px. Sobre el backbone se añade una cabeza por fotograma y un transformer temporal de 4 capas que procesa características por fotograma y características de velocidad de parche (diferencias de tokens de parche entre fotogramas consecutivos).

El modelo es relevante por su enfoque de despliegue práctico: ofrece una versión ONNX completa de 1,3 GB y una versión solo por fotograma de unos 630 MB pensada para navegadores con WebGPU o WebAssembly, con umbrales congelados antes de cualquier benchmark público y protocolo de evaluación documentado con intervalos de confianza bootstrap.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Perception Encoder PE-Core-L/14) con cabeza por fotograma y transformer temporal de 4 capas |
| Parámetros totales | 330.892.098 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa 16 fotogramas por clip) |
| Tipos de cuantización | fp32 (modelo completo ONNX), fp16 en pesos para la variante por fotograma (cómputo en fp32) |
| Idiomas soportados | no disponible (clasificación de vídeo, independiente del idioma) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 completo y fp16w por fotograma) |

## Arquitectura y entrenamiento

El modelo se construye sobre Perception Encoder PE-Core-L/14, un ViT-L/14 con resolución de entrada de 448 px, partiendo de los pesos del detector de imagen gpttrace-img-v7 y aplicando un ajuste fino completo. La cabeza combina una predicción por fotograma con un transformer temporal de 4 capas que consume tanto las características por fotograma como las características de velocidad de parche, es decir, las diferencias entre tokens de parche de fotogramas consecutivos. La salida es un logit por clip y 16 logits por fotograma; la puntuación principal es `frames`, la mediana de los logits por fotograma, elegida sobre datos de calibración antes de ejecutar cualquier benchmark público.

El entrenamiento se realizó únicamente con clips de conjuntos de datos cuya licencia permite uso comercial, según las reglas documentadas en la sección de datos de entrenamiento de la model card, y con el dataset nakas/gpttrace-video-v1. Se definieron dos umbrales congelados antes de evaluar benchmarks públicos: `served` = 2,0797 (configuración de producto, con un 3 % o menos de vídeos reales marcados en los bancos de calibración) y `balanced` = −0,0452 (punto de igual error, para métricas de tipo accuracy). La model card no detalla el número de tokens ni la composición exacta del dataset más allá de la referencia al conjunto de datos y a las restricciones de licencia.

## Capacidades

- Clasificación binaria de vídeo real frente a vídeo generado por IA, con una puntuación principal (`frames`) y 16 puntuaciones por fotograma.
- Detección de contenido generado por generadores texto-a-vídeo e imagen-a-vídeo de 2024-2026 (Sora 2, Veo 3.1, Kling 2.x-4, Seedance, Hailuo, Wan 2.x, Vidu, Pika, Runway).
- Robustez ante re-codificación (H.264 CRF 23, hasta 720p, 24 fps) y ante clips pasados por aplicaciones de mensajería.
- Inferencia en GPU vía ONNX Runtime (unos 2 s por clip incluyendo decodificación) y en CPU (unos 55 s por clip).
- Variante por fotograma para navegador con WebGPU o WebAssembly, con contrato de entrada documentado y sonda de autocomprobación en `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de vídeo.
- Capacidades multilingües: no aplicables; la tarea es independiente del idioma del contenido.

## Casos de uso

- Moderación de plataformas de vídeo: integración del ONNX fp32 en un servicio de subida para marcar clips sospechosos de ser generados por IA antes de su publicación, usando el umbral `served` para limitar falsos positivos sobre vídeo real.
- Verificación periodística: análisis de clips virales recibidos por canales de mensajería, aprovechando la robustez documentada frente a re-codificación y el paso por aplicaciones de mensajería.
- Detección en el navegador: uso de la variante `frames_fp16w.onnx` con WebGPU para clasificar fotogramas en el cliente sin enviar el vídeo al servidor, útil en herramientas de fact-checking o extensiones.
- Automatización de pipelines de confianza y seguridad: puntuación por lotes de grandes volúmenes de vídeo con GPU (unos 2 s por clip) para priorizar revisiones humanas según la puntuación `frames`.
- Investigación en detección de deepfakes: uso del modelo como línea base o componente de ensembles, dado que expone logits por fotograma y una tabla comparativa completa en `GATE.md`.
- Control de calidad en generación de contenido: verificación de que los clips sintéticos producidos por un pipeline propio se detectan correctamente, usando los clips de prueba de `e2e/` con puntuaciones de referencia.
- Filtrado de datasets: descarte de vídeos generados por IA en la construcción de conjuntos de datos de entrenamiento para otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo: split de test oficial, muestra fija de hasta 60 clips IA por subconjunto de generador y 300 clips reales por subconjunto real, intervalos de confianza bootstrap del 95 %, cada clip puntuado como original y como copia re-codificada):

| Benchmark | Métrica | Mejor publicado | v8 (originales) | v8 (re-codificado) |
|---|---|---|---|---|
| AIGVDBench | AUC abierto / cerrado | 0,939 / 0,958 (CaDet) | 0,999 / 0,998 | 0,998 / 0,999 |
| DF26 | AUROC agrupado / abierto / cerrado | 0,785 / 0,782 / 0,790 (CaDet) | 0,970 / 0,951 / 0,999 | 0,950 / 0,928 / 0,984 |
| GenBuster-200K | Acc ID / OOD / Wild | 0,867 / 0,878 / 0,775 (BusterX) | 0,985 / 0,987 / 0,973 | 0,952 / 0,957 / 0,947 |
| GenBuster++ | bAcc | 0,827 (BusterX++) | 0,983 | 0,972 |
| GenVideo (val) | AUC macro | 0,991 (CMTA) | 0,992 (IC solapados) | 0,990 |
| GenVideo (val) | AP macro | 0,987 (CMTA) | 0,983 (por debajo, IC solapados) | 0,977 |
| GenVideo (val) | TPR @ 0,1 % FPR | 0,852 (SPLIT) | 0,893 | 0,821 |
| ViF-Bench | bAcc | 0,910 (Skyra) | 0,911 (IC solapados) | 0,878 |
| ViF-Bench | F1 | 0,903 (Skyra) | 0,896 (por debajo, IC solapados) | 0,853 |
| RA-Bench | bAcc cerrado / AUC abierto | 0,749 (Skyra) / 0,642 (ForgeLens) | 0,923 / 0,997 | 0,895 / 0,983 |
| CivicBench | AUC | 0,941 | 1,000 | 0,999 |
| Magic | mAcc / mAP | 0,832 / 0,933 | 0,912 / 0,993 | 0,841 / 0,973 |
| OmniFake (OOD) | Acc / F1 | 0,860 / 0,825 (Omni-Fake-R1) | 0,974 / 0,955 | 0,905 / 0,853 |
| VidProM | AUC / AP / Acc (6 generadores) | 0,966 / 0,964 / 0,865 (MTOR) | 0,999 / 0,982 / 0,915 | 0,996 / 0,954 |

## Requisitos de hardware

- VRAM estimada: el ONNX fp32 de 1,3 GB requiere aproximadamente 2-3 GB de VRAM para inferencia con lotes pequeños; la variante por fotograma de 630 MB cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); para servicio de producción se recomienda una GPU dedicada tipo A100, H100 o RTX 4090 por throughput, aunque el modelo es pequeño.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060 o superiores; también en GPUs integradas vía WebGPU en navegador con la variante por fotograma.
- Opciones de despliegue: ONNX Runtime (GPU o CPU), navegadores con WebGPU o WebAssembly mediante `frames_fp16w.onnx`, y PyTorch con `code/v8_model.py` sobre `model.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vídeo).
- Latencia y throughput: unos 2 s por clip en GPU incluyendo decodificación; unos 55 s por clip en CPU. El script `detector.py` requiere ffmpeg.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| GPTTrace-video-v8 | Clasificador de vídeo IA | 330,9 M | 16 fotogramas a 448 px | AIGVDBench AUC 0,999; GenBuster-200K Acc 0,985 | CC BY-SA 4.0 |
| CaDet | Detector de vídeo IA | no disponible | no disponible | AIGVDBench AUC 0,939; DF26 AUROC 0,785 | no disponible |
| BusterX / BusterX++ | Detector de vídeo IA | no disponible | no disponible | GenBuster-200K Acc 0,867; GenBuster++ bAcc 0,827 | no disponible |
| Skyra | Detector de vídeo IA | no disponible | no disponible | ViF-Bench bAcc 0,910; RA-Bench bAcc 0,749 | no disponible |

Los datos de los modelos comparables provienen únicamente de la tabla de benchmarks publicada en la model card de GPTTrace-video-v8; no se dispone de información adicional sobre sus arquitecturas, tamaños o licencias.

## Limitaciones y advertencias

- El modelo es un clasificador binario: no explica el motivo de la clasificación ni localiza regiones manipuladas más allá de los logits por fotograma.
- Los umbrales están calibrados para los bancos de calibración del autor; en dominios muy distintos (cámaras de vigilancia, vídeo médico, animación) el rendimiento puede degradarse y conviene recalibrar.
- Los benchmarks se evaluaron sobre muestras fijas (hasta 60 clips IA por generador y 300 reales por subconjunto), con intervalos de confianza bootstrap del 95 %; algunas victorias son empates estadísticos (GenVideo AUC, ViF-Bench bAcc) y en otras métricas el modelo queda por debajo del mejor publicado (GenVideo AP, ViF-Bench F1).
- Riesgo de falsos positivos sobre vídeo real muy procesado, con filtros o efectos; el umbral `served` está diseñado para mantener los falsos positivos en un 3 % o menos en los bancos de calibración, no en cualquier dominio.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir bajo la misma licencia las obras derivadas y a atribuir; revisar las implicaciones antes de integrarlo en productos propietarios.
- El entrenamiento se limitó a datasets con licencia que permite uso comercial; la cobertura de generadores futuros no está garantizada.
- En CPU la inferencia es lenta (unos 55 s por clip); para servicio en CPU hay que reducir el número de fotogramas puntuados.
- No se documentan sesgos demográficos ni de contenido; al ser un clasificador de vídeo, los sesgos dependerán de la distribución del dataset de entrenamiento, no detallada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakas/gpttrace-video-v8
- Detector de imagen base: https://huggingface.co/nakas/gpttrace-img-v7
- Backbone Perception Encoder PE-Core-L/14: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
- Dataset de entrenamiento: https://huggingface.co/datasets/nakas/gpttrace-video-v1
