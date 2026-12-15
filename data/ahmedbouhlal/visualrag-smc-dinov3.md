# AhmedBouhlal/visualrag-smc-dinov3

## Resumen

VisualRAG-Trader es un modelo de visión por computador especializado en el análisis de gráficos de velas japonesas (candlestick) con volumen, desarrollado por AhmedBouhlal. Se basa en un Vision Transformer `vit_base_patch16_dinov3.lvd1689m` afinado para dos tareas simultáneas: clasificación multi-etiqueta de 9 patrones de Smart Money Concepts (SMC) —estructura alcista/bajista, Fair Value Gaps, barridos de liquidez, zonas de oferta y demanda, BOS, CHoCH y rangos de consolidación— y generación de embeddings de 256 dimensiones para búsqueda por similitud visual (VisualRAG).

El modelo se entrenó sobre 120.000 gráficos históricos estandarizados de 96 velas OHLCV, indexados en 5 clústeres de patrones obtenidos mediante UMAP y HDBSCAN. La propuesta resulta relevante porque permite detectar estructuras de mercado directamente desde píxeles, sin necesidad de un pipeline de reglas heurísticas sobre datos OHLCV, y además habilita la recuperación de configuraciones históricas visualmente similares para análisis comparativo.

El repositorio ocupa 0,3 GB, emplea la librería `timm` y se distribuye bajo licencia MIT. No requiere token de Meta para cargar el backbone, ya que las instrucciones de inferencia construyen el modelo con `pretrained=False` y cargan los pesos afinados desde el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer `vit_base_patch16_dinov3.lvd1689m` (timm), últimos 4 bloques transformer + norm final afinados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | `dinov3_smc_best.pt` (PyTorch) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer DINOv3 en su variante base con parches de 16x16 (`vit_base_patch16_dinov3.lvd1689m`), del que se afinan los últimos 4 bloques transformer y la normalización final. Sobre las características extraídas se montan dos cabezas: una cabeza de proyección métrica `Linear(feat_dim -> feat_dim) -> GELU -> Dropout(0.1) -> Linear(feat_dim -> 256) -> L2 Normalize` que produce embeddings de 256 dimensiones normalizados L2, y una cabeza de clasificación multi-etiqueta `Linear(feat_dim -> 9)` con salida sigmoide para las 9 clases SMC.

El entrenamiento combina dos funciones de pérdida: una pérdida contrastiva supervisada multi-etiqueta con negativos duros, ponderada por el solapamiento Jaccard de las etiquetas SMC, y una pérdida BCE ponderada para la clasificación. La entrada son gráficos estandarizados de 96 velas OHLCV con volumen, redimensionados de 512x512 a 256x256 RGB con interpolación bicúbica. Las aumentaciones son conservadoras (solo jitter leve de brillo y contraste): no se aplican volteos horizontales ni verticales porque invertirían el eje temporal o la estructura alcista/bajista. El conjunto de entrenamiento comprende 120.000 gráficos históricos indexados en 5 clústeres de patrones UMAP+HDBSCAN.

## Capacidades

- Clasificación multi-etiqueta de 9 patrones SMC directamente desde la imagen del gráfico: `Bullish_Structure`, `Bearish_Structure`, `FVG_Present`, `Liquidity_Sweep`, `Supply_Zone`, `Demand_Zone`, `BOS`, `CHoCH` y `Consolidation_Range`.
- Generación de embeddings de 256 dimensiones L2-normalizados para búsqueda por similitud coseno (VisualRAG).
- Recuperación de configuraciones históricas visual y estructuralmente similares.
- Detección de Fair Value Gaps activos (3 velas, >= 1,25 x ATR_14 en las últimas 30 velas).
- Detección de barridos de liquidez (mecha que perfora un swing high/low de al menos 15 barras por >= 0,25 x ATR_14 y cierra de vuelta dentro).
- Identificación de zonas de oferta y demanda con base compacta y desplazamiento >= 2,2 x ATR_14.
- Detección de Break of Structure (BOS) y Change of Character (CHoCH).
- No soporta tool calling, agentes ni generación de texto: es un modelo puramente visual de clasificación y recuperación.

## Casos de uso

- **Escaneo automatizado de patrones SMC en carteras de divisas**: el modelo procesa capturas de gráficos de 96 velas y devuelve las probabilidades de las 9 clases SMC, permitiendo filtrar activos con FVG activo, BOS reciente o barrido de liquidez sin implementar reglas sobre OHLCV.
- **Recuperación de configuraciones históricas análogas (VisualRAG)**: dado un gráfico actual, se calcula su embedding de 256 dimensiones y se buscan por similitud coseno los 5-10 gráficos históricos más parecidos del índice de 120.000, útil para estudiar cómo evolucionaron configuraciones pasadas.
- **Generación de alertas de cambio de carácter (CHoCH)**: la clase CHoCH alcanza F1 de 0,8696 en BTCUSD zero-shot, lo que permite construir alertas de posible reversión de tendencia con umbrales de probabilidad calibrados.
- **Análisis de zonas de oferta y demanda en tiempo real**: con F1 de 0,9347 y 0,9246 en supply y demand zone respectivamente sobre BTCUSD zero-shot, el modelo es adecuado para marcar zonas operativas en gráficos de múltiples timeframes.
- **Clasificación de régimen de mercado (tendencia vs. consolidación)**: la combinación de `Bullish_Structure`, `Bearish_Structure` y `Consolidation_Range` permite etiquetar el régimen actual y alimentar estrategias de asignación de riesgo.
- **Validación cruzada de señales algorítmicas**: los embeddings y las etiquetas SMC pueden usarse como features adicionales o como filtro de confirmación en sistemas de trading cuantitativo ya existentes.
- **Investigación en análisis técnico basado en visión**: el modelo sirve como base para estudiar la correlación entre patrones visuales y rendimiento futuro, o para transferir el enfoque a otros mercados (el modelo generaliza zero-shot de Forex a cripto).

## Benchmarks y rendimiento

Validación in-distribution sobre Forex (baseline congelado frente a modelo afinado):

| Metrica | Frozen Baseline | Fine-Tuned | Delta |
|---|---:|---:|---:|
| Recall@1 | 0,4238 | 0,7742 | +0,3504 |
| Recall@5 | 0,7515 | 0,9360 | +0,1845 |
| Recall@10 | 0,8487 | 0,9595 | +0,1108 |
| mAP@10 | 0,4986 | 0,8098 | +0,3112 |
| Macro-F1 | — | 0,8438 | — |

Generalización zero-shot out-of-distribution sobre BTCUSD (3.403 gráficos, entrenado solo con Forex):

| Metrica | BTCUSD Zero-Shot |
|---|---:|
| Macro-F1 | 0,8348 |
| Micro-F1 | 0,8939 |
| mAP (clases) | 0,8902 |
| Macro ROC-AUC | 0,9703 |
| Retrieval Recall@1 | 0,8428 |
| Retrieval Recall@5 | 0,9636 |
| Retrieval mAP@10 | 0,8653 |

Desglose por clase en BTCUSD zero-shot:

| Clase | Support | Precision | Recall | F1 | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|
| Bullish_Structure | 1.238 | 0,9651 | 0,9830 | 0,9740 | 0,9987 | 0,9978 |
| Bearish_Structure | 1.199 | 0,9705 | 0,9867 | 0,9785 | 0,9990 | 0,9982 |
| FVG_Present | 1.547 | 0,8297 | 0,8500 | 0,8397 | 0,9279 | 0,9215 |
| Liquidity_Sweep | 358 | 0,3184 | 0,8128 | 0,4575 | 0,9003 | 0,5441 |
| Supply_Zone | 2.108 | 0,9456 | 0,9241 | 0,9347 | 0,9771 | 0,9856 |
| Demand_Zone | 2.128 | 0,9420 | 0,9079 | 0,9246 | 0,9703 | 0,9816 |
| BOS | 1.521 | 0,9456 | 0,9599 | 0,9527 | 0,9933 | 0,9918 |
| CHoCH | 464 | 0,7926 | 0,9634 | 0,8696 | 0,9918 | 0,9534 |
| Consolidation_Range | 156 | 0,4593 | 0,7949 | 0,5822 | 0,9745 | 0,6381 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; el backbone es un ViT base (tamaño de repo 0,3 GB), por lo que la inferencia en FP32 debería caber holgadamente en GPUs consumer de 8 GB o incluso en CPU para lotes pequeños, aunque no se publican cifras.
- **GPU recomendadas**: no disponible; por el tamaño del modelo, una RTX 3090/4090 o GPUs de datacenter (A100, H100) serían suficientes para lotes grandes, pero no se especifican recomendaciones.
- **Cabe en consumer GPU**: previsiblemente sí (el repo pesa 0,3 GB), aunque no se confirma en la documentación.
- **Opciones de despliegue**: carga vía `timm` y PyTorch; el repositorio incluye un script `inference.py` y un notebook `quickstart_tutorial.ipynb` para carga directa desde Hugging Face Hub con `hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El modelo se presenta como una solución específica de clasificación SMC sobre gráficos financieros; no se identifican alternativas comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisualRAG-Trader (DINOv3 SMC) | no disponible | no aplica (visión, 256x256) | Macro-F1 0,8438 (Forex), 0,8348 (BTCUSD zero-shot) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Clases con bajo rendimiento**: `Liquidity_Sweep` (F1 0,4575, precision 0,3184) y `Consolidation_Range` (F1 0,5822, precision 0,4593) muestran precisión baja en BTCUSD zero-shot; conviene calibrar umbrales por clase antes de usarlas en producción.
- **Entrenamiento solo en Forex**: el modelo se entrenó exclusivamente con pares de divisas; la generalización a cripto es zero-shot y podría degradarse en otros mercados (acciones, materias primas) no evaluados.
- **Dependencia del formato de entrada**: espera gráficos estandarizados de 96 velas OHLCV con volumen, redimensionados a 256x256 RGB; desviaciones en el formato, número de velas o estilo visual pueden afectar el rendimiento.
- **Sin volteos en aumentación**: el modelo asume orientación temporal correcta (izquierda a derecha) y estructura alcista/bajista; gráficos invertidos o espejados producirán predicciones erróneas.
- **Riesgo de alucinación en clasificación**: al ser un clasificador multi-etiqueta con salida sigmoide, puede activar clases con probabilidad moderada en gráficos ambiguos; se recomienda umbral >= 0,5 y revisión humana en decisiones de trading.
- **Sin componente textual ni multilingüe**: no procesa texto, no soporta tool calling ni agentes; su uso se limita a visión.
- **Licencia MIT**: permite uso comercial sin restricciones, pero no se ofrece garantía ni soporte del autor.
- **Repositorio con 0 descargas y 1 like**: modelo muy reciente y poco validado por la comunidad; conviene evaluar con datos propios antes de adoptarlo.
- **Advertencia financiera**: el modelo detecta patrones técnicos, no predice precios; su uso en trading conlleva riesgo de pérdidas y no constituye asesoramiento financiero.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedBouhlal/visualrag-smc-dinov3
- Notebook de inicio rápido: https://huggingface.co/AhmedBouhlal/visualrag-smc-dinov3/blob/main/quickstart_tutorial.ipynb
- Script de inferencia: `inference.py` en el repositorio de Hugging Face
- Pesos: `dinov3_smc_best.pt` en el repositorio de Hugging Face
