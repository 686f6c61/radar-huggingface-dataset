# berkimren/deepecomar-mediterranean-fish-yolo26s-640-v1

## Resumen

DeepECOMAR Mediterranean Fish YOLO26s 640 v1 es un detector de objetos basado en Ultralytics YOLO26s, entrenado por el usuario berkimren para localizar y clasificar 25 clases de peces mediterráneos (22 taxones y 3 clases auxiliares) en imágenes subacuáticas. Se parte de pesos preentrenados en COCO y se afina a 640 px durante hasta 100 épocas en una única GPU sobre el conjunto de datos DEEPECOMAR, compuesto por 1.516 imágenes y 17.949 cajas.

El modelo resuelve el problema de la monitorización biológica no invasiva mediante cámaras subacuáticas, un escenario con baja visibilidad, movimiento y dominancia de fondos. Es relevante ahora porque la versión publicada sirve como línea base reproducible para trabajos de visión marina: sus métricas son modestas (mAP@50 de 29,9 % y mAP@50-95 de 16,9 %), por lo que el propio autor recomienda tratarlo como punto de partida y no como un detector final.

No es un modelo de lenguaje: no tiene parámetros totales publicados en formato de miles de millones, ni ventana de contexto, ni capacidades generativas. La información técnica se limita a los parámetros arquitectónicos propios de un YOLO de la variante "s" a resolución de 640 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (variante s, single-stage detector) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | best.pt (formato de pesos Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia Ultralytics YOLO26 en su variante "s" (small), que devuelve cajas delimitadoras y etiquetas de clase para las 25 categorías del dataset. La resolución de inferencia y entrenamiento es de 640 px y la librería declarada es `ultralytics`. No se proporcionan datos sobre el número de parámetros, el backbone concreto, la cabeza de detección ni innovaciones técnicas específicas de esta versión.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta hasta 100 épocas en una única GPU sobre la plataforma EVREN. Los datos son el conjunto DEEPECOMAR (DOI 10.5281/zenodo.7534425, CC BY 4.0), con 1.516 imágenes y 17.949 cajas; las tres clases más frecuentes son Chromis chromis (3.584 cajas), Diplodus sargus (2.773) y Diplodus vulgaris (1.262), y las clases auxiliares son fish_unidentified (3.298), small_fish (667) y lens_stain (794). Se eliminaron 74 imágenes duplicadas exactas y 2 cajas de ancho casi nulo, se corrigieron erratas en nombres de clase y se sustituyó el split aleatorio original por un split por día de grabación (1.073/216/227). El autor advierte que algunas especies tienen muy pocos ejemplos y pueden faltar en algún split; no se reporta uso de RLHF/DPO, técnicas de destilación ni aumento de datos específico.

## Capacidades

- Detección de objetos subacuáticos con localización y clasificación en 25 clases de peces mediterráneos.
- Inferencia sobre imágenes individuales con API de Ultralytics (`model.predict(..., imgsz=640)`).
- Clases auxiliares para manejar artefactos y ambigüedad: `fish_unidentified`, `small_fish` y `lens_stain`.
- No dispone de capacidades de texto, razonamiento, generación de código, matemáticas, visión descriptiva, audio ni soporte de tool calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingües ni de etiquetas think.

## Casos de uso

- Monitorización biológica con cámaras subacuáticas: el modelo puede ejecutarse sobre grabaciones aportadas desde estaciones de observación y etiquetar especies dominantes como Chromis chromis, Diplodus sargus y Seriola dumerili, con fiabilidad razonable en las clases con más anotaciones (AP@50 de 81,3 %, 68,4 % y 81,3 % respectivamente).
- Línea base reproducible para investigación: sirve como referencia para comparar arquitecturas, ya que el autor ofrece los números de validación completos por clase sobre un split por día de grabación.
- Detección de presencia/ausencia en estudios de censo: con precisión del 56,4 % y recall del 26,8 %, puede utilizarse filtrado de falsos positivos junto a revisión humana para confirmar presencia de especies comunes.
- Pre-etiquetado asistido: como primer paso de anotación, el modelo propone cajas que un biólogo corrige, acelerando la etiqueta de nuevas imágenes del mismo dominio.
- Identificación de artefactos de cámara: la clase `lens_stain` alcanza AP@50 del 72,1 %, por lo que puede emplearse para discriminar manchas de lente de objetos reales.
- Procesamiento por lotes de archivo: al ser un YOLO ligero a 640 px, puede ejecutarse en CPU o en GPU consumer para pasar grandes volúmenes de imágenes de campañas y generar índices indexables.
- Experimentos de selección de modelo: comparar el YOLO26s con variantes YOLO8/11 o con detección especializada en el mismo dataset antes de una campaña de producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por Hugging Face):

| Metrica | Valor |
|---|---|
| box mAP@50 | 29,9 % (0.29872) |
| box mAP@50-95 | 16,9 % (0.16909) |
| Precision | 56,4 % |
| Recall | 26,8 % |

Resultados por clase en validación (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Seriola dumerili | 81,3 % | 61,0 % | 81,2 % |
| lens_stain | 72,1 % | 69,1 % | 72,0 % |
| Diplodus sargus | 68,4 % | 40,8 % | 80,0 % |
| Pomatomus saltator | 62,3 % | 77,0 % | 53,3 % |
| Mugilidae | 54,7 % | 58,9 % | 56,5 % |
| Lithognathus mormyrus | 45,2 % | 57,6 % | 41,4 % |
| Chromis chromis | 42,4 % | 50,5 % | 48,4 % |
| Diplodus vulgaris | 37,1 % | 46,0 % | 39,8 % |
| Oblada melanura | 19,9 % | 21,5 % | 32,3 % |
| Diplodus sp | 14,8 % | 20,5 % | 22,1 % |
| Diplodus annularis | 10,8 % | 18,6 % | 11,7 % |
| Symphodus sp | 10,4 % | 23,0 % | 12,5 % |
| fish_unidentified | 8,4 % | 15,8 % | 19,9 % |
| Coris julis | 4,8 % | 0,0 % | 0,0 % |
| Sparus aurata | 4,7 % | 0,0 % | 0,0 % |
| small_fish | 2,1 % | 100,0 % | 0,0 % |
| Labridae | 0,0 % | 100,0 % | 0,0 % |
| Mullus sp | 0,0 % | 0,0 % | 0,0 % |
| Sarpa salpa | 0,0 % | 100,0 % | 0,0 % |
| Sphyraena sp | 0,0 % | 0,0 % | 0,0 % |
| Dentex dentex | 0,0 % | 100,0 % | 0,0 % |
| Serranus scriba | 0,0 % | 0,0 % | 0,0 % |
| Diplodus puntazzo | 0,0 % | 100,0 % | 0,0 % |
| Serranus cabrilla | 0,0 % | 0,0 % | 0,0 % |
| Epinephelus marginatus | 0,0 % | 100,0 % | 0,0 % |

No hay benchmarks comparativos frente a YOLO8, YOLO11 u otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; para un YOLO de variante "s" a 640 px la inferencia suele oscilar entre 1 y 3 GB en FP16, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU sobre la plataforma EVREN sin especificar el modelo.
- GPU consumer: no disponible de forma validada; por tipo de arquitectura, cabe esperar que sea ejecutable en GPU de gama media y baja, pero la información proporcionada no lo confirma.
- Opciones de despliegue: inferencia con la librería Ultralytics a través de `ultralytics.YOLO` cargando `best.pt` descargado con `huggingface_hub`; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO, TFLite ni soporte en vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deepecomar-mediterranean-fish-yolo26s-640-v1 | Detector YOLO26s | no disponible | 640 px | mAP@50 29,9 % / mAP@50-95 16,9 % (dataset DEEPECOMAR) | AGPL-3.0 (pesos) / CC BY 4.0 (datos) | Hugging Face |
| YOLO26s preentrenado en COCO | Detector YOLO26s | no disponible | 640 px | no comparable en este dominio | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otras variantes YOLO (v8/v11) ajustadas a DEEPECOMAR | Detector | no disponible | 640 px | no disponible | AGPL-3.0 (Ultralytics) | no disponible |
| Modelos de detección de peces genéricos | Detector | no disponible | no disponible | no disponible | variable | no disponible |

La comparación cuantitativa con alternativas concretas no está disponible porque el autor no publica resultados de otros modelos sobre el mismo conjunto.

## Limitaciones y advertencias

- Rendimiento bajo reconocido: el autor indica explícitamente que las puntuaciones son bajas y que el modelo debe tratarse como línea base, no como detector final.
- Recall del 26,8 %: se pierde una mayoría importante de對象es reales; cualquier uso en producción requiere revisión humana o entrenamiento adicional.
- 9 de las 25 clases tienen AP@50 de 0,0 % (Coris julis, Sparus aurata, small_fish, Labridae, Mullus sp, Sarpa salpa, Sphyraena sp, Dentex dentex, Serranus scriba, Diplodus puntazzo, Serranus cabrilla y Epinephelus marginatus entre las reportadas con 0 % o valores cercanos); varios taxones muy escasos no son detectados.
- Desempeño muy desigual por clase: Seriola dumerili (81,3 %) y Diplodus sargus (68,4 %) son fiables, mientras que Diplodus annularis (10,8 %) o Symphodus sp (10,4 %) son marginales.
- Algunas especies tienen muy pocos ejemplos y pueden faltar en algún split; el split por día de grabación reduce la fuga pero también agrava la escasez en validación/test.
- Riesgo de alucinación de detecciones: precisiones con recall cero (por ejemplo, 100 % de precision con 0 % de recall en varias clases) indican umbrales o clases inestables que conviene calibrar.
- Licencia AGPL-3.0 en los pesos por haberse generado con Ultralytics YOLO; el uso comercial exige licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y requieren citar a Catalán, I., & Alvarez-Ellacuria, A. (2023), Zenodo DOI 10.5281/zenodo.7534425.
- El modelo no ha sido validado por Hugging Face (métricas con `verified: false`) y no se han publicado análisis de sesgos, robustez a condiciones de turbidez, cambios de iluminación ni dominios de cámara distintos al de entrenamiento.
- No se documentan cuantizaciones, exportaciones ni límites de contexto aplicables, por tratarse de un modelo de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/deepecomar-mediterranean-fish-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/deepecomar-mediterranean-fish-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.7534425
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/akdeniz-balik-turu-tespiti-sualti-kamerasi-de-yolo26s
- Referencia de Ultralytics YOLO: no disponible en la información proporcionada.
