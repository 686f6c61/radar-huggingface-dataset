# amitkumariitm/DINOv3-Comma2k19-Temporal-V2

## Resumen

DINOv3-Comma2k19-Temporal-V2 es un modelo de investigación publicado por el usuario de Hugging Face amitkumariitm que predice trayectorias de vehículo a partir de imágenes de cámara y un historial de poses. Se construye sobre el backbone vision transformer ViT-B/16 de DINOv3 de Meta (checkpoint `facebook/dinov3-vitb16-pretrain-lvd1689m`), cuyos bloques transformer permanecen congelados, mientras que las cabezas visuales y la red de trayectoria sí se entrenan. El modelo consume cuatro fotogramas (índices de cámara -10, -2, -1 y 0) junto con 20 puntos XY históricos a 10 Hz y produce ocho puntos de ruta futuros (adelante e izquierda, en metros) entre 0,5 y 4 segundos.

El problema que aborda es la predicción de trayectoria egocéntrica para conducción autónoma sobre el conjunto de datos Comma2k19. La relevancia de esta versión radica en la comparativa abierta frente a baselines cinemáticos: el predictor con cuatro fotogramas y movimiento logra un ADE de 1,0811 m y un FDE de 2,9249 m en el test original, frente a 1,2901 m y 3,5714 m de un baseline de aceleración constante. El repositorio se distribuye como 9 archivos Safetensors (tres semillas para cada uno de tres predictores: solo movimiento, un fotograma y temporal) y el backbone DINOv3 se descarga aparte.

El conjunto de datos de entrenamiento se compone de 30.105 ventanas extraídas de 52 grabaciones, con validaciones y tests separados que incluyen un test "fresco" de 1.512 ventanas de 4 grabaciones retenidas. La licencia es `dinov3-license` de Meta, orientada a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer ViT-B/16 (DINOv3 congelado) con cabezas de normalización visuales y red MLP de trayectoria |
| Parametros totales | no disponible (backbone ViT-B/16 aparte; las cabezas entrenadas no especifican conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 fotogramas RGB de 160x320 + 20 puntos XY históricos a 10 Hz |
| Tipos de cuantizacion | no disponible (pesos en Safetensors, entrenamiento con BF16 autocast) |
| Idiomas soportados | no aplica (modelo de visión, no de texto) |
| Licencia | dinov3-license (Meta); ver enlace en model card |
| Formato de pesos | Safetensors (9 archivos; backbone DINOv3 separado en .pth) |

## Arquitectura y entrenamiento

El modelo reutiliza el ViT-B/16 de DINOv3 como extractor congelado. Sobre las cuatro imágenes de entrada (índices de cámara -10, -2, -1 y 0) se aplican cabezas de normalización visual inicializadas desde DINOv3, y la representación resultante se pasa a una red de trayectoria que también recibe los 20 puntos XY históricos (hasta 2 segundos de pasado a 10 Hz). Se predicen ocho waypoints (adelante e izquierda) en un horizonte de 0,5 a 4 s. Hay tres variantes entrenadas: solo movimiento, un fotograma + movimiento, y cuatro fotogramas + movimiento; cada una con tres semillas (42, 43, 44) seleccionadas por mínimo ADE de validación y promediadas en la inferencia. Los bloques transformer permanecen sin cambios durante el ajuste.

El entrenamiento usa 30.105 ventanas de 52 grabaciones de Comma2k19 con BF16 autocast sobre una GPU L40S. La validación consta de 182 ventanas y hay dos conjuntos de test: uno original de 182 ventanas previamente evaluadas y uno "fresco" de 1.512 ventanas provenientes de 4 grabaciones retenidas antes del entrenamiento. No se menciona RLHF, DPO ni técnicas de alineación; el modelo es puramente supervisado. No se documenta el número de tokens/iteraciones ni la composición exacta más allá de las cifras anteriores.

## Capacidades

- Predicción de trayectoria egocéntrica: genera 8 waypoints futuros (coordenadas adelante/izquierda) en metros para un horizonte de 0,5 a 4 s.
- Fusión multimodal: combina 4 fotogramas RGB (160x320) con 20 puntos XY históricos a 10 Hz.
- Variantes comparables: solo movimiento, un fotograma + movimiento y cuatro fotogramas + movimiento.
- Ensamblado por semillas: promedio de 3 semillas por predictor.
- No soporta tool calling, function calling, agentes, razonamiento textual ni capacidades multilingües (es un modelo de visión, no de lenguaje).
- Inferencia en CPU sin necesidad del backbone separado (usando el caché de features).

## Casos de uso

- Investigación en predicción de trayectorias: comparar el aporte de información visual temporal frente a baselines cinemáticos (aceleración constante, velocidad constante) en Comma2k19.
- Análisis de datos de conducción: predecir el camino futuro del vehículo a partir de logs de cámara y pose para anotar o filtrar secuencias en pipelines de investigación.
- Evaluación de modelos de percepción: usar el ADE/FDE por grabación del archivo `scores.json` para estudiar el error en distintos tipos de carretera (el propio autor advierte que es cobertura solo de autopista).
- Benchmark de ablación temporal: emplear las variantes de 1 y 4 fotogramas para cuantificar la ganancia visual en el error de predicción.
- Prototipado académico: servir de línea base reproducible (código en GitHub, features y pesos públicos) para nuevas propuestas de predicción de trayectoria.
- Estudio de encoders fundacionales: evaluar cómo un ViT-B/16 DINOv3 congelado, con cabezas ligeras entrenadas, rinde en una tarea geométrica de conducción.
- Generación de trayectorias sintéticas para simulación offline: alimentar simuladores de tráfico con las predicciones del modelo (siempre fuera de lazo cerrado y sin uso en control real).

## Benchmarks y rendimiento

Resultados de error en lazo abierto (ABE y FDE medidos en metros; menor es mejor) según la model card:

| Modelo | Test original ADE | Test original FDE | Test fresco ADE | Test fresco FDE |
|---|---:|---:|---:|---:|
| Velocidad constante, 0,5 s | 3,0391 | 7,1790 | 1,8967 | 4,4599 |
| Velocidad constante, 0,1 s | 2,6886 | 6,5815 | 1,6760 | 4,0803 |
| Aceleración constante, 0,5 s | 1,2901 | 3,5714 | 0,8875 | 2,4345 |
| Aceleración constante, 1 s | 1,3338 | 3,6446 | 0,9127 | 2,4819 |
| Solo movimiento | 1,1464 | 3,0988 | 0,8342 | 2,2458 |
| Un fotograma + movimiento | 1,1012 | 2,9767 | 0,8516 | 2,2746 |
| Cuatro fotogramas + movimiento | 1,0811 | 2,9249 | 0,8199 | 2,1875 |

Cada fila aprendida promedia tres semillas (42, 43 y 44). En el test original la versión V1 alcanzaba 3,1174 m ADE y 7,3423 m FDE; V2 cambia simultáneamente tamaño de datos, entradas de movimiento, modelo, resolución y tamaño del ensamblado, por lo que no es una comparación aislada.

## Requisitos de hardware

- Inferencia en CPU: el script `evaluate.py` funciona en CPU usando el caché de features y sin cargar el backbone.
- Entrenamiento: BF16 autocast sobre una NVIDIA L40S; no se detallan requisitos exactos de VRAM.
- La model card no publica estimaciones de VRAM ni GPU recomendadas para el backbone ViT-B/16 aparte.
- Para frames crudos se necesita además el checkpoint `checkpoint.pth` de Meta (ViT-B/16 LVD-1689M) y torch 2.6.0 con torchvision 0.21.0.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (es un modelo de visión con red ligera, no un LLM). El despliegue natural es inferencia local con PyTorch usando `infer.predict` con entrada `[batch,4,160,320,3]` uint8 RGB e historial `[batch,20,2]`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto/entrada | Error (ADE/FDE original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-Comma2k19-Temporal-V2 (4 frames + motion) | ViT-B/16 DINOv3 congelado + red de trayectoria | 4 frames 160x320 + 20 XY | 1,0811 / 2,9249 | dinov3-license | Safetensors en HF, código en GitHub |
| DINOv3-Comma2k19-Temporal-V2 (motion only) | Red de trayectoria sin visión | 20 XY | 1,1464 / 3,0988 | dinov3-license | Mismo repo |
| Baseline aceleración constante 0,5 s | Cinemático | 20 XY | 1,2901 / 3,5714 | no aplica | Implementación en código |
| Baseline velocidad constante 0,5 s | Cinemático | 20 XY | 3,0391 / 7,1790 | no aplica | Implementación en código |
| DINOv3-Comma2k19-Temporal V1 | Versión previa | varía | 3,1174 / 7,3423 | dinov3-license | Referenciada en la model card |

No se documentan comparaciones con otros modelos de predicción de trayectoria de la literatura (por ejemplo, recientes baselines de imágenes end-to-end) en la información disponible.

## Limitaciones y advertencias

- El propio autor indica que las ventanas se solapan y están correlacionadas, por lo que las métricas pueden sobreestimar el rendimiento real.
- Cobertura solo de autopista: el modelo no se ha validado en carreteras urbanas ni curvas complejas.
- Errores de estimación de pose y selección de clips en movimiento limitan la interpretación.
- No hay validación en lazo cerrado; las cifras proceden de predicción en lazo abierto.
- El autor advierte explícitamente: no usar el modelo para control de vehículos.
- Licencia `dinov3-license` de Meta: revisar restricciones de uso comercial y redistribución (enlace en la model card).
- El repo tiene 0 descargas y 0 likes; es una publicación privada de investigación sin comunidad establecida.
- El modelo no procesa texto ni tiene capacidades de razonamiento lingüístico.
- No se detalla cuantización ni despliegue en formatos optimizados (TensorRT, ONNX), lo que limita su uso en producción embebida.
- La model card no proporciona el conteo de parámetros de las cabezas entrenadas ni el del backbone más allá de identificarlo como ViT-B/16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitkumariitm/DINOv3-Comma2k19-Temporal-V2
- Dataset de features: https://huggingface.co/datasets/amitkumariitm/DINOv3-Comma2k19-Temporal-V2-data
- Modelo base DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Código y protocolo (rama v2): https://github.com/amitkumariitmadras/dinov3-comma2k19/tree/v2
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
