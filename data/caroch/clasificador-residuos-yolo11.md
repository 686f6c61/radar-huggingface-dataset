# CAROCH/clasificador-residuos-yolo11

## Resumen

El clasificador de residuos reciclables de CAROCH es un modelo de visión por computador basado en YOLO11n-cls (variante de clasificación de imágenes de la familia YOLO11 de Ultralytics), exportado a ONNX. Forma parte del módulo de clasificación de una tesis de maestría en inteligencia artificial de la Universidad de La Salle titulada *YOLO + NeRF / 3D Gaussian Splatting para la clasificación y localización 3D de residuos sólidos reciclables*. El modelo resuelve una tarea acotada: dada la imagen recortada de un residuo, asignarle una de cinco categorías (cartón, metal, papel, plástico flexible, plástico rígido).

El repositorio publica dos variantes entrenadas con YOLO11n-cls: un modelo base con la configuración por defecto y un segundo modelo con clases balanceadas, dropout y tasa de aprendizaje coseno. Ambas toman entradas de 224x224 píxeles y devuelven un vector de cinco probabilidades. El modelo recomendado por el autor es el primero, con una exactitud del 83,0 % y un F1 macro de 0,662 sobre 5.597 recortes de prueba.

Su relevancia es acotada pero concreta: no es un modelo de propósito general, sino un componente de un sistema de visión para plantas de reciclaje, publicado con licencia CC BY 4.0 y con métricas por clase y umbral de revisión manual documentados. Resulta útil como punto de partida reproducible para tareas de clasificación de residuos en contexto industrial o académico, siempre teniendo en cuenta el fuerte desbalanceo de clases del dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-cls (clasificación de imágenes, CNN, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos publicados en ONNX float32) |
| Idiomas soportados | es (etiquetas de clase en castellano) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`zw_m1_yolo11n.onnx`, `zw_m2_yolo11n.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación de imágenes derivada de YOLO11n-cls, la variante nano de la línea YOLO11 de Ultralytics orientada a clasificación (no a detección). La entrada se normaliza a `float32 [N, 3, 224, 224]` con el lado corto redimensionado a 224 px, recorte central y valores en el rango [0, 1]. La salida es un tensor `[N, 5]` con probabilidades en el orden `['carton', 'metal', 'papel', 'plastico_flexible', 'plastico_rigido']`.

El entrenamiento se realizó sobre recortes por objeto del dataset ZeroWaste-f (fotogramas de una planta de reciclaje real, CC BY 4.0), agrupados en las cinco categorías. El papel se extrajo de ventanas del fondo de la cinta transportadora, ya que el dataset no incluye anotación propia para esa clase. La variante 2 introduce balanceo de clases, dropout y programación de tasa de aprendizaje coseno; según el autor, la variante 1 (configuración por defecto) obtiene mejores resultados globales. No se especifican en la información disponible el número de épocas, el tamaño del conjunto de entrenamiento, ni si se aplicaron técnicas de aumento de datos más allá de las estándar de Ultralytics.

## Capacidades

- Clasificación de imágenes de residuos en cinco categorías: cartón, metal, papel, plástico flexible y plástico rígido.
- Salida de probabilidades por clase, lo que permite aplicar umbrales de confianza y flujos de revisión manual.
- Inferencia mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- Script de inferencia (`inferencia.py`) que descarga el modelo desde el Hub y clasifica una imagen local.
- Integración con el ecosistema Hugging Face (descarga vía `huggingface_hub`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto: es exclusivamente un clasificador de imágenes.
- Capacidad multilingüe limitada a las etiquetas de clase en castellano; no procesa texto.

## Casos de uso

- Clasificación en cinta transportadora de plantas de reciclaje: el modelo recibe recortes de objetos segmentados por un detector previo y asigna una categoría, permitiendo separar cartón, papel y plásticos en un flujo automatizado. Encaja por su entrada de 224x224 y su inferencia ONNX ligera.
- Módulo de un pipeline de localización 3D: tal como se plantea en la tesis de origen, la clasificación alimenta un sistema NeRF / 3D Gaussian Splatting que reconstruye y localiza los residuos en el espacio, útil para robótica de manipulación.
- Triaje asistido con revisión humana: aplicando el umbral de confianza del 60 % indicado por el autor, las predicciones dudosas se derivan a un operario, lo que reduce el coste de revisión frente a una clasificación manual completa.
- Prototipado académico y docencia: el repositorio incluye metadatos, script de inferencia y métricas por clase, lo que lo hace reproducible para prácticas de visión por computador y evaluación de modelos desbalanceados.
- Auditoría de calidad de residuos: clasificar muestras de un lote para estimar la proporción de impropios (por ejemplo, plástico flexible mezclado con cartón) antes de la venta del material recuperado.
- Despliegue en dispositivos de borde: al ser un modelo nano exportado a ONNX, puede ejecutarse en CPU o en GPUs de gama baja en entornos con recursos limitados, como cámaras industriales con cómputo embebido.
- Investigación sobre desbalanceo de clases: la comparación entre las dos variantes (base frente a balanceada) sirve como caso de estudio de técnicas de balanceo en datasets con clases minoritarias extremas (metal con solo 63 muestras de prueba).

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre 5.597 recortes de prueba de ZeroWaste-f sin duplicados:

| Modelo | Exactitud | F1 macro | AUC macro |
|---|---:|---:|---:|
| Modelo 1 (YOLO11n base, recomendado) | 83,0 % | 0,662 | 0,9493 |
| Modelo 2 (YOLO11n balanceado) | 80,2 % | 0,661 | 0,9469 |

Comparación estadística entre ambos: prueba de McNemar con p = 6,72e-09.

Desglose por clase del modelo 1:

| Clase | n | Precisión | Recall | F1 | AUC |
|---|---:|---:|---:|---:|---:|
| Cartón | 3396 | 0,907 | 0,915 | 0,911 | 0,9556 |
| Metal | 63 | 0,511 | 0,365 | 0,426 | 0,9595 |
| Papel | 591 | 0,742 | 0,794 | 0,767 | 0,9723 |
| Plástico flexible | 1236 | 0,721 | 0,744 | 0,732 | 0,9273 |
| Plástico rígido | 311 | 0,578 | 0,405 | 0,476 | 0,9319 |

No se han publicado resultados comparativos con otros modelos de clasificación de residuos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un YOLO11n-cls en ONNX float32 con entrada 224x224, la huella es reducida y cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: ONNX Runtime (vía `onnxruntime`), Hugging Face Hub para descarga de pesos, y el script `inferencia.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAROCH/clasificador-residuos-yolo11 | Clasificación de residuos (5 clases) | no disponible (YOLO11n-cls) | Imagen 224x224 | CC BY 4.0 | Hugging Face |
| YOLO11n-cls (Ultralytics, preentrenado ImageNet) | Clasificación de imágenes genérica | no disponible en la información | Imagen 224x224 | AGPL-3.0 / comercial | Ultralytics |
| Clasificadores TrashNet / ZeroWaste (literatura) | Clasificación de residuos | variable | Imagen variable | variable | No disponible en la información |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Fuerte desbalanceo de clases: cartón concentra 3.396 de las 5.597 muestras de prueba, mientras que metal solo tiene 63. El F1 de metal (0,426) y de plástico rígido (0,476) es bajo y poco fiable.
- El papel no tiene anotación propia en ZeroWaste-f; se tomó de ventanas del fondo de la cinta, lo que puede introducir sesgos en esa clase.
- Los objetos de categorías no contempladas (vidrio, orgánicos) se asignan a la clase más parecida, generando predicciones incorrectas sin señal de rechazo. El autor recomienda revisar manualmente las predicciones con confianza inferior al 60 %.
- Riesgo de sobreajuste al dominio: el modelo se entrenó con fotogramas de una planta de reciclaje concreta; su generalización a otras instalaciones, iluminaciones o cámaras no está validada.
- No es un modelo generativo: no hay riesgo de alucinación textual, pero sí de clasificaciones erróneas con alta confianza en clases minoritarias.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar las obligaciones de atribución al integrarlo en productos.
- Sin datos publicados sobre parámetros totales, tamaño del conjunto de entrenamiento ni proceso de validación cruzada, lo que limita la reproducibilidad completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CAROCH/clasificador-residuos-yolo11
- Aplicación web (Space): https://huggingface.co/spaces/CAROCH/clasificador-residuos
- Ultralytics YOLO11 (framework base): https://github.com/ultralytics/ultralytics
- Dataset ZeroWaste-f (referenciado en la model card, CC BY 4.0): no disponible el enlace directo en la información proporcionada
- ONNX Runtime: https://onnxruntime.ai/
