# fedeceri/cochlea-calcium-waves-binary-segmentation-unet3d

## Resumen

El modelo `cochlea-calcium-waves-binary-segmentation-unet3d` es una U-Net 3D implementada con MONAI y PyTorch para la segmentación semántica binaria de ondas de calcio en películas de microscopía de dos fotones de un solo canal. Lo desarrolla el usuario `fedeceri` y se distribuye con licencia Apache 2.0. El modelo resuelve un problema muy concreto de análisis de imagen biomédica: separar la señal de onda de calcio del fondo en volúmenes espacio-temporales de cóclea neonatal marcada con GCaMP.

A diferencia de los modelos de lenguaje, aquí no hay parámetros de contexto ni vocabulario: la entrada es un stack 3D en orden `(tiempo, alto, ancho)` y la salida es una máscara binaria (`0` fondo, `1` onda de calcio), con la opción de generar etiquetas de instancia mediante componentes conexas. El modelo se entrenó con películas de fluorescencia de dos fotones de cócleas de ratón neonatal in vivo, con máscaras 3D curadas manualmente a partir de una segmentación inicial basada en Voronoi-Otsu.

Es relevante para laboratorios de neurobiología auditiva y para investigadores que necesitan automatizar el análisis de dinámica de calcio en tejido coclear, un dominio donde las herramientas genéricas de segmentación no capturan bien la componente temporal de las ondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MONAI 3D U-Net (definida en `config.yml`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; entrada 3D `(tiempo, alto, ancho)`) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), archivo `best_model_binary_v2_cawaves.pth` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D de MONAI, configurada en el archivo `config.yml` del repositorio. La entrada es una película de microscopía de un solo canal en orden `(tiempo, altura, anchura)`, que puede suministrarse como stack TIFF o como directorio OME-Zarr. La salida es una máscara binaria de onda de calcio y, opcionalmente, un volumen de probabilidades y etiquetas de instancia obtenidas por componentes conexas.

El entrenamiento se realizó con películas de fluorescencia de dos fotones de cócleas de ratón neonatal marcadas con GCaMP, con máscaras 3D de ondas de calcio curadas manualmente a partir de una segmentación basada en Voronoi-Otsu. La model card no especifica el número de volúmenes de entrenamiento, el número de épocas, la función de pérdida ni si hubo aumento de datos. La inferencia usa ventana deslizante (sliding-window): el movie completo y la salida ensamblada permanecen en CPU mientras las ventanas se procesan en el acelerador seleccionado.

## Capacidades

- Segmentación semántica binaria 3D de ondas de calcio en películas de microscopía de dos fotones.
- Procesamiento de stacks temporales completos en orden `(tiempo, alto, ancho)`.
- Soporte de entrada en TIFF y en OME-Zarr.
- Salida de máscara binaria, volumen de probabilidades y etiquetas de instancia por componentes conexas.
- Post-proceso opcional para ordenar temporalmente las regiones conectadas y convertirlas en etiquetas de instancia.
- Inferencia con ventana deslizante para volúmenes grandes sin cargar todo en GPU.
- No soporta tool calling, agentes, texto, visión general ni capacidades multilingües: es un modelo especializado de imagen.

## Casos de uso

- Análisis automatizado de dinámica de calcio en cóclea: el modelo segmenta ondas de calcio en películas de dos fotones y permite cuantificar su aparición, propagación y duración sin anotación manual frame a frame.
- Cribado de experimentos farmacológicos: procesar por lotes películas de cócleas tratadas con distintos compuestos y comparar la frecuencia y extensión de ondas de calcio entre condiciones.
- Estudio del desarrollo auditivo neonatal: analizar series temporales largas de cócleas de ratón para caracterizar patrones de actividad espontánea en etapas tempranas.
- Generación de etiquetas de instancia para seguimiento: usar la salida `labels` para identificar ondas individuales y hacer seguimiento temporal de cada evento.
- Integración en pipelines de análisis de imagen: el script `infer_binary.py` acepta TIFF u OME-Zarr y puede encadenarse con herramientas de cuantificación posteriores.
- Reproducibilidad de publicaciones: el modelo y el código permiten replicar el análisis de segmentación descrito en el artículo asociado sobre cóclea neonatal.
- Docencia y formación: servir como ejemplo práctico de U-Net 3D con MONAI para segmentación espacio-temporal en microscopía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de Dice, IoU, precisión, recall ni comparaciones cuantitativas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de las ventanas configuradas en `config.yml` y del tamaño del volumen de entrada.
- GPU recomendadas: no especificadas. Al ser una U-Net 3D de MONAI, es compatible con GPUs NVIDIA con CUDA; una GPU consumer moderna (por ejemplo, RTX 3060 o superior) es probablemente suficiente para ventanas de tamaño moderado, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: probablemente sí para ventanas pequeñas, pero no confirmado por el autor.
- Opciones de despliegue: script propio `infer_binary.py` con PyTorch y MONAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras U-Net 3D, Cellpose, StarDist u otras herramientas de segmentación de microscopía.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado solo con cócleas de ratón neonatal marcadas con GCaMP; no se espera que generalice a otros tejidos, marcadores o modalidades de microscopía.
- Dependencia del dominio: el rendimiento puede degradarse con cambios en el protocolo de imagen, el microscopio o la preparación de la muestra.
- Riesgo de falsos positivos y negativos en regiones de bajo contraste o con movimiento, no cuantificado en la model card.
- No hay métricas publicadas de validación, por lo que la calidad real en datos nuevos es desconocida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con pesos de tamaño de repositorio de 0.0 GB según Hugging Face (posiblemente los pesos no estén subidos o el tamaño reportado sea inexacto).
- El modelo no procesa texto ni lenguaje natural; no debe evaluarse con criterios de modelos de lenguaje.
- No se especifican sesgos demográficos ni de otro tipo, pero al ser un modelo biológico preclínico su relevancia clínica directa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/fedeceri/cochlea-calcium-waves-binary-segmentation-unet3d
- Repositorio GitHub: https://github.com/fedeceri85/cochlea-calcium-waves-binary-segmentation-unet3d
- Artículo asociado (Nature Communications): https://www.nature.com/articles/s41467-024-55519-w
