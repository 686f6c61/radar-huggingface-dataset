# kurzemnieks/dpflow-onnx

## Resumen

DPFlow (ONNX) es una exportación a formato ONNX del modelo DPFlow, una red neuronal para estimación de flujo óptico (*optical flow*) presentada en CVPR 2025 por Henrique Morimitsu, Xiaobin Zhu, Roberto M. Cesar Jr., Xiangyang Ji y Xu-Cheng Yin. El modelo calcula, para cada píxel de un fotograma de vídeo, cuánto se desplaza hacia el fotograma siguiente, devolviendo un campo de flujo de dos canales (desplazamiento horizontal y vertical en píxeles). Esta exportación concreta la mantiene el usuario `kurzemnieks` y está pensada para la integración del modelo en ReComp, un compositor de vídeo que emplea el nodo *Optical Flow*.

La arquitectura es un *dual-pyramid framework* adaptativo (de ahí las siglas DPFlow) que combina una pirámide de correlación con una pirámide de características, permitiendo estimar correspondencias a múltiples resoluciones de forma eficiente. Los pesos están entrenados sobre los conjuntos de datos sintéticos FlyingChairs y FlyingThings3D, y no se han publicado resultados de benchmarks de evaluación específicos para esta exportación.

El interés práctico de esta ficha radica en que se trata de un artefacto de despliegue listo para producción (un único fichero ONNX de 46,8 MB, opset 16, float32) con licencia Apache 2.0, verificado frente a la implementación original en PyTorch con una discrepancia máxima inferior a 0,00005 píxeles. Es relevante para desarrolladores que necesitan flujo óptico en pipelines de vídeo sin depender de PyTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-pyramid framework adaptativo (vision transformer / convolucional híbrido según el paper DPFlow) |
| Parametros totales | no disponible (el fichero ONNX pesa 46.824.932 bytes en float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa pares de fotogramas, H y W múltiplos de 32) |
| Tipos de cuantizacion | float32 (opset 16); no disponible otras precisiones en el repositorio |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`dpflow.onnx`, opset 16, float32) |

Datos adicionales del fichero publicados en la model card: SHA-256 `c6f5f78630b439e8e87c97e4c09be062157f046dc1c5500dc7c8d83348b20bcf`, derivado de `hmorimitsu/ptlflow` en el commit `43cdc2b5fc7228e7090009a66e8e28e0b48e31ba`, a partir de los pesos `dpflow-things-2012b5d6.ckpt`. Entrada `frames`: float32 `[1, 6, H, W]` (dos fotogramas RGB concatenados, valores 0 a 1, codificados para visualización). Salida `flow`: float32 `[1, 2, H, W]` en píxeles.

## Arquitectura y entrenamiento

DPFlow es un estimador de flujo óptico basado en un marco de doble pirámide: una pirámide de correlación (que modela la similitud entre píxeles) y una pirámide de características (que modela representaciones semánticas), combinadas de forma adaptativa según el par de fotogramas. En la exportación ONNX se han aplicado dos cambios respecto al original: (1) la matriz de correlación completa píxel-a-píxel (que ocuparía unos 4 GB para un par de 1080p) no se materializa como tabla única, sino que los valores que consume el decodificador se calculan sobre la marcha; (2) se emplean tres niveles de pirámide en todos los tamaños. Los pesos en sí no se modifican.

El entrenamiento se realizó sobre FlyingChairs y FlyingThings3D, dos conjuntos de datos sintéticos de imágenes renderizadas (no hay mención a RLHF, DPO ni ajuste con datos reales en la información disponible). La fidelidad de la exportación se comprobó frente a PyTorch con ONNX Runtime en CPU, sin diferencias superiores a 0,00005 píxeles en fotogramas sintéticos de 320x192 y 640x384.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas consecutivos de vídeo.
- Salida de campo de flujo de dos canales en píxeles (horizontal y vertical) a la resolución de entrada.
- Procesamiento de pares de imágenes RGB con dimensiones múltiplo de 32 (por ejemplo, 320x192, 640x384, 1920x1080).
- Ejecución en ONNX Runtime sin dependencia de PyTorch en inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de audio ni de generación de texto.
- No dispone de modo *thinking* ni etiquetas think.

## Casos de uso

- **Estabilización de vídeo y postproducción**: el compositor ReComp lo integra en su nodo *Optical Flow* para deformar capas por cuadro; la salida de flujo permite warping píxel a píxel y suavizado de movimiento.
- **Interpolación de fotogramas**: generando el flujo entre el fotograma t y t+1 y aplicando warp inverso se pueden sintetizar cuadros intermedios para elevar la tasa de refresco en pipelines de vídeo.
- **Eliminación de movimiento de cámara (detección de *shake*)**: agrupando el flujo en bloques y ajustando un modelo de homografía se obtiene un estabilizador rápido sin depender de features.
- **Seguimiento visual y *object tracking***: propagando regiones semilla a través del flujo se pueden seguir objetos en secuencias de vídeo con coste bajo.
- **Análisis biométrico de movimiento**: en vídeos de laboratorio (células, animales, partículas) el flujo proporciona campos de velocidad sin etiquetado.
- **Generación de vídeo y control de movimiento**: como condición de movimiento en modelos de generación de vídeo (controlnet-like), aportando un campo de flujo denso a partir del vídeo fuente.
- **Compresión de vídeo y análisis de escena**: estimar movimiento residual para segmentación temporal o para depuración de pipelines de codec.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la fidelidad de la exportación ONNX frente a PyTorch en CPU: discrepancia máxima de 0,00005 píxeles en 320x192 y 640x384. Para las métricas de flujo habituales (EPE, F1-all) habría que consultar el paper original de CVPR 2025 y la implementación de referencia en `hmorimitsu/ptlflow`, que no se incluyen en esta información.

## Requisitos de hardware

- VRAM estimada: el peso del modelo en float32 ocupa unos 46,8 MB en disco. La memoria de activaciones escala con la resolución y el número de niveles de pirámide; el original a 1080p materializaba una tabla de correlación de 4 GB, pero esta exportación evita esa tabla calculando sobre la marcha. No se han publicado cifras de VRAM exactas.
- GPU recomendadas: no hay datos publicados. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es suficiente para modelos de 46 MB; sería ejecutable en GPUs de gama baja.
- Cabe en GPU de consumo: con toda probabilidad sí (GTX/RTX de 4 GB o más), dado el tamaño reducido del modelo, aunque no hay cifras oficiales de memoria para resolución 1080p.
- Despliegue: ONNX Runtime (CPU o CUDA), integración en ReComp, o exportación adicional a TensorRT u otros runtimes ONNX. No se menciona soporte en vLLM (no es un modelo de lenguaje), llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencias del mismo dominio, cabría citar RAFT, FlowNet2 y PWC-Net, pero esta información no aporta parámetros, contexto, rendimiento ni disponibilidad de esos modelos; se indica "no disponible".

## Limitaciones y advertencias

- Los pesos originales se entrenaron únicamente en FlyingChairs y FlyingThings3D, ambos renderizados: pueden generalizar peor en escenas reales con iluminación compleja, oclusiones o movimiento no rígido, aunque la model card no reporta métricas de validación.
- No se publican sesgos conocidos ni evaluaciones de robustez.
- La salida está pensada para entrada RGB en flotante de 0 a 1, con H y W múltiplos de 32; entradas de otras resoluciones deben redimensionarse previamente.
- La exportación ha verificado la fidelidad numérica en CPU, pero no el comportamiento en GPU ni el rendimiento en inferencia; la importación en ONNX Runtime en GPU puede requerir claves adicionales.
- La licencia Apache 2.0 permite uso comercial con atribución y conservación de avisos; el autor del export no está respaldado por los autores originales del paper, quienes no avalan esta exportación.
- No dispone de segmentación, ni de salida de confianza, ni de manejo de oclusiones; el filtrado y la validación de flujo quedan del lado del usuario.
- Es un artefacto orientado a ReComp; otros usos pueden necesitar preprocesado específico (formato de entrada exacto `[1, 6, H, W]`).

## Enlaces

- Hugging Face: https://huggingface.co/kurzemnieks/dpflow-onnx
- Repositorio ReComp (compositor): https://github.com/kurzemnieks/recomp
- Implementación de referencia de DPFlow (ptlflow): https://github.com/hmorimitsu/ptlflow
- Paper original: DPFlow: Adaptive Optical Flow Estimation with a Dual-Pyramid Framework, CVPR 2025 (autores: Henrique Morimitsu, Xiaobin Zhu, Roberto M. Cesar Jr., Xiangyang Ji, Xu-Cheng Yin)
