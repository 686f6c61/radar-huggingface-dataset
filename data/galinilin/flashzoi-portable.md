# galinilin/flashzoi-portable

## Resumen

Flashzoi-portable es una adaptacion del modelo genomico Flashzoi (Hingerl et al., *Bioinformatics* 2025) que elimina la dependencia de FlashAttention-2, permitiendo su ejecucion en GPUs T4, CPU y Mac. El modelo original predice coberturas de RNA-seq y otras tracks genomicas a partir de 524 kb de ADN, de forma similar a Borzoi pero hasta tres veces mas rapido. El problema que resuelve esta version es la portabilidad: FlashAttention-2 exige GPUs NVIDIA Ampere o superiores, lo que dejaba el modelo original inutilizable en hardware mas antiguo o en entornos sin GPU.

La adaptacion sustituye la atencion original por `scaled_dot_product_attention` de PyTorch, manteniendo los mismos pesos (grouped-query attention, rotary embeddings en las primeras 128 dimensiones de cada cabeza y la misma escala de softmax). Incluye los pesos en fp16 (394 MB frente a 788 MB) y un grafo ONNX fp32 completo (769 MB) para onnxruntime. El modelo tiene 197.104.459 parametros y una ventana de entrada fija de 524.288 pares de bases.

Es relevante para investigadores en genomica que necesitan inferencia en hardware modesto o sin PyTorch, y para reproducir resultados de Borzoi/Flashzoi en entornos como Google Colab con T4. No esta evaluado para uso clinico ni para tareas fuera de la investigacion en regulacion genica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Borzoi con grouped-query attention y rotary embeddings; atencion via scaled_dot_product_attention |
| Parametros totales | 197.104.459 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 pares de bases (entrada fija) |
| Tipos de cuantizacion | fp32 (original y ONNX), fp16 (safetensors) |
| Idiomas soportados | no aplica (modelo genomico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), ONNX (fp32), PyTorch |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Flashzoi, que a su vez deriva de la arquitectura Borzoi. Procesa una secuencia one-hot de ADN de 524.288 posiciones con cuatro canales (A, C, G, T) y produce una salida de 7.611 tracks x 6.144 bins de 32 pb (cobertura log1p). La atencion original de Flashzoi emplea FlashAttention-2; esta version la reimplementa con `scaled_dot_product_attention` de PyTorch, preservando grouped-query attention, rotary embeddings en las primeras 128 dimensiones de cada cabeza y la escala de softmax original. El parche se aplica a `borzoi-pytorch` antes de construir el modelo.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni procedimiento de ajuste (RLHF/DPO) en la informacion proporcionada; los pesos proceden del modelo base `johahi/flashzoi-replicate-0`. La innovacion tecnica principal es la portabilidad: el mismo calculo en hardware no Ampere, con verificacion de equivalencia funcional (Pearson r mediana 0,978 frente a Borzoi, superior a la concordancia entre dos replicas de Borzoi, 0,957).

## Capacidades

- Prediccion de cobertura RNA-seq y otras tracks genomicas a partir de secuencia de ADN.
- Salida de 7.611 tracks humanos en 6.144 bins de 32 pb.
- Calculo de scores de efecto de variantes (variant effect scores) por comparacion de predicciones.
- Inferencia en fp32 y fp16 (autocast) con equivalencia practica (r 1,000).
- Ejecucion via PyTorch o via ONNX Runtime (CPU o GPU) sin dependencia de PyTorch.
- Entrada de una sola secuencia de exactamente 524.288 pb por llamada en el grafo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales.

## Casos de uso

- Investigacion en regulacion genica: el modelo predice cobertura de RNA-seq y tracks asociadas desde secuencia de ADN, adecuado para estudiar elementos reguladores y expresion genica en ventanas de 524 kb.
- Priorizacion de variantes: comparando la salida del modelo con secuencia de referencia y con la variante, se obtienen scores de efecto que ayudan a priorizar variantes no codificantes en estudios de asociacion.
- Reproduccion de resultados de Borzoi/Flashzoi en hardware modesto: al funcionar en T4, CPU o Mac, permite replicar experimentos en entornos sin GPUs Ampere, con r mediana 0,978 frente a Borzoi.
- Docencia y formacion: el grafo ONNX y las instrucciones de uso permiten desplegar el modelo en aulas o portatiles sin configurar CUDA ni flash-attn.
- Integracion en pipelines de analisis sin PyTorch: la version ONNX permite incorporar la prediccion en flujos basados en onnxruntime, util en entornos con restricciones de dependencias.
- Prototipado rapido en Google Colab: con una T4 y fp16 autocast se procesa una ventana de 524 kb en 0,43 s con 2,7 GB de memoria pico, lo que facilita experimentos iterativos.
- Analisis de accesibilidad de la cromatina y otras tracks: las 7.611 salidas permiten estudiar multiples ensayos genomicos de forma simultanea desde una sola secuencia.

## Benchmarks y rendimiento

| Comparacion | Ventanas | r mediana | r minima |
|---|---|---|---|
| Dos replicas de Borzoi entre si | 8 | 0,957 | no disponible |
| Este port de Flashzoi frente a Borzoi | 8 | 0,978 | no disponible |
| Pesos fp16 frente a fp32 originales | 2 | 1,000 | 1,000 |
| ONNX fp32 frente a PyTorch fp32 | 2 | 1,000 | 1,000 |

| Configuracion | Segundos por ventana de 524 kb | Memoria GPU pico |
|---|---|---|
| PyTorch, T4, fp32 | 1,40 | 3,5 GB |
| PyTorch, T4, fp16 autocast | 0,43 | 2,7 GB |
| ONNX fp32, T4 (CUDA) | 2,05 | no disponible |
| ONNX fp32, CPU (Colab, 2 vCPU) | 80 | no aplica |

Las comprobaciones se realizaron sobre ventanas de hg38 chr19 de 524.288 pb y 7.611 tracks, con Pearson r por track sobre los 6.144 bins de cobertura log1p. El port no se ha comparado bit a bit con el kernel FlashAttention-2 original, que requiere una GPU mas nueva que la T4 empleada.

## Requisitos de hardware

- VRAM estimada: 2,7 GB en fp16 autocast y 3,5 GB en fp32 sobre T4.
- GPU recomendadas: cualquier GPU con soporte de PyTorch o onnxruntime; validado en NVIDIA T4.
- Cabe en GPUs de consumo: si, con al menos 3,5 GB de VRAM en fp32 (por ejemplo, RTX 3060 o superiores).
- Opciones de despliegue: PyTorch con `borzoi-pytorch` y el parche `flashzoi_sdpa.py`; onnxruntime (CPU o CUDA) con el grafo ONNX fp32.
- Latencia: 1,40 s por ventana en T4 fp32; 0,43 s en T4 fp16 autocast; 2,05 s en T4 con ONNX CUDA; 80 s por ventana en CPU de 2 vCPU.
- Throughput: aproximadamente 2,3 ventanas/s en T4 fp16 autocast (derivado de 0,43 s por ventana).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (pb) | Concordancia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galinilin/flashzoi-portable | 197.104.459 | 524.288 | r 0,978 frente a Borzoi | MIT | Hugging Face |
| johahi/flashzoi-replicate-0 | no disponible | 524.288 | modelo base | MIT | Hugging Face |
| Borzoi (Linder et al. 2025) | no disponible | 524.288 | referencia | MIT | repositorio publico |

Flashzoi-portable mantiene los pesos del modelo base y anade portabilidad; frente a Borzoi, la concordancia supera la que dos replicas de Borzoi muestran entre si. No se dispone de datos de parametros ni benchmarks adicionales de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No evaluado para uso clinico ni para tareas distintas de la investigacion en regulacion genica.
- El grafo ONNX acepta exactamente 524.288 pb y una sola secuencia por llamada, sin batching.
- No se ha comparado bit a bit con el kernel FlashAttention-2 original; la equivalencia se verifico funcionalmente (r mediana 0,978 frente a Borzoi).
- El grafo ONNX en fp16 no se incluye porque su concordancia fue inferior (r minima 0,994).
- La inferencia en CPU es lenta (80 s por ventana en 2 vCPU), poco adecuada para volumen alto.
- Posibles sesgos genomicos heredados del entrenamiento de Flashzoi/Borzoi, no documentados en la informacion disponible.
- Riesgo de predicciones poco fiables fuera de las regiones o ensayos representados en los datos de entrenamiento originales.
- Licencia MIT permite uso comercial, pero se recomienda citar Flashzoi (Hingerl et al. 2025) y Borzoi (Linder et al. 2025).

## Enlaces

- Hugging Face: https://huggingface.co/galinilin/flashzoi-portable
- Modelo base: https://huggingface.co/johahi/flashzoi-replicate-0
- Repositorio borzoi-pytorch: https://github.com/johahi/borzoi-pytorch
- Paper de Borzoi: https://doi.org/10.1038/s41588-024-02053-6
- Referencia de Flashzoi: Hingerl et al., *Bioinformatics* 2025 (sin URL directa en la informacion proporcionada)
