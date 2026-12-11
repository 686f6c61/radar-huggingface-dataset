# ariadgolf/golf-tee-box-detector

## Resumen

Ariad Golf Tee Box Detector es un modelo de segmentación semántica de imágenes aéreas especializado en la detección de tee boxes (zonas de salida) en campos de golf. Lo desarrolla Ariad, el equipo detrás de la web de mapas de campos de golf ariad.golf, y se distribuye como un fine-tune del modelo de segmentación de campos de golf v4 del mismo autor. El objetivo es concreto: localizar con precisión la plataforma de salida de cada hoyo sobre ortofotografía multiespectral de cuatro bandas (rojo, verde, azul e infrarrojo cercano) a 0,3 metros por píxel.

Técnicamente es una U-Net con encoder ResNet-34 implementada con Segmentation Models PyTorch, con 24.459.238 parámetros y un peso en FP32 de aproximadamente 0,1 GB. El modelo no funciona solo: se acompaña de una regla de aceptación determinista (`tee_rule.py`) que filtra las detecciones dudosas combinando criterios geométricos, de textura, de resolución nativa y de coherencia con el green del hoyo. El autor reporta que, sin la regla, solo el 63% de las cajas detectadas eran realmente tees, mientras que con la regla y sobre imágenes de resolución nativa de 0,3 m la tasa de acierto sube al 98,4% en un test pre-registrado.

Su relevancia es de nicho pero clara: automatiza una tarea de digitalización cartográfica de campos de golf que de otro modo requiere revisión manual, y lo hace con un modelo pequeño que corre en GPU de consumo. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (Segmentation Models PyTorch) |
| Parámetros totales | 24.459.238 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 512 × 512 píxeles) |
| Tipos de cuantización | no disponible (pesos distribuidos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (la model card está en inglés; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32) |
| Entrada | 4 bandas: rojo, verde, azul, infrarrojo cercano, en ese orden, uint8 0–255 |
| Escala de imagen | 0,3 metros de suelo por píxel |
| Tamaño de tile en inferencia | 512 × 512 píxeles (entrenado con 384 × 384) |
| Salida | 6 logits por píxel sin normalizar; clase 2 es tee |
| Clases | 0 fondo, 1 green, 2 tee, 3 fairway, 4 bunker, 5 agua |
| Modelo base | ariadgolf/golf-course-segmentation (v4) |
| Normalización | `(raw_pixel - mean) / std` con valores de `preprocessor_config.json`; no dividir por 255 |

## Arquitectura y entrenamiento

La red es una U-Net estándar con encoder ResNet-34 preentrenado, implementada mediante la librería Segmentation Models PyTorch. Recibe tiles de cuatro canales (RGB + NIR) y produce seis mapas de logits por píxel correspondientes a las clases background, green, tee, fairway, bunker y water. El fine-tune se centra exclusivamente en la clase tee; el resto de clases hereda el comportamiento del modelo v4 base.

El entrenamiento partió de un warm start desde el modelo v4 de segmentación de campos de golf. Se usaron 7.221 tiles de entrenamiento y 835 de validación procedentes de 2.610 campos, durante 8 épocas, a 0,3 m por píxel y con etiquetas adicionales de tee. No se documenta el número total de tokens ni composición del dataset más allá de esas cifras, ni se menciona RLHF, DPO ni técnicas de alineación (no aplican a un modelo de segmentación). La innovación destacable no está en la red sino en el sistema que la rodea: la regla de aceptación `tee_rule.py`, que combina resolución nativa mínima, área, forma tipo pad, probabilidad media, textura y coherencia con el green y el scorecard para descartar cajas dudosas.

## Capacidades

- Segmentación semántica de seis clases sobre ortofotografía aérea multiespectral de cuatro bandas.
- Detección específica de tee boxes con probabilidad por píxel (clase 2).
- Inferencia sobre tiles de 512 × 512 píxeles a 0,3 m por píxel en proyección Web Mercator.
- Regla de aceptación determinista que filtra detecciones dudosas combinando geometría, textura y contexto del hoyo.
- Integración con información auxiliar opcional (green del hoyo, greens de otros hoyos, líneas de juego y longitudes de scorecard) que solo puede descartar cajas, nunca confirmarlas.
- Carga directa vía `smp.from_pretrained` sin necesidad de `trust_remote_code`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.

## Casos de uso

- Cartografía automática de campos de golf: dado un conjunto de ortofotos NAIP o similar a 0,3 m, el modelo localiza las plataformas de salida de cada hoyo y la regla descarta falsos positivos, alimentando la generación de mapas y yardage books como los que publica ariad.golf.
- Punto de partida para el trazado de rutas de hoyo: una vez aceptada la caja de tee, se usa como origen para calcular la ruta hacia el green y las distancias intermedias.
- Control de calidad de bases de datos de campos: contrastar tees ya digitalizados manualmente con las detecciones del modelo para detectar errores u omisiones en inventarios existentes.
- Actualización de mapas tras reformas: al reejecutar el detector sobre ortofotos nuevas, se identifican tees movidos o reconstruidos sin revisión manual exhaustiva.
- Filtrado previo en pipelines de anotación: la regla acepta aproximadamente un tercio de las localizaciones candidatas, lo que reduce el volumen de revisión humana a las cajas de alta confianza.
- Investigación en segmentación de imagery aérea multiespectral: el par red + regla sirve como caso de estudio de cómo una regla determinista bien diseñada mejora drásticamente la precisión efectiva de un modelo pequeño.
- Despliegue en GPU de consumo para procesamiento por lotes de ortofotos regionales, dado el reducido tamaño del modelo (0,1 GB en FP32).

## Benchmarks y rendimiento

Los resultados provienen de revisiones ciegas de renders aéreos realizados por un modelo de visión por IA (el revisor veía la caja y el green del hoyo, no el scorecard ni veredictos previos). No son ground truth topográfico. Los agregados completos están en `evaluation.json`.

**Test de desarrollo.** 200 localizaciones candidatas retenidas en AZ, CO, GA, IA y OR, la mitad previamente revisadas como tees y la mitad como no tees.

| Detector | Cajas | Juzgadas como tee (excluyendo dudosas) |
|---|---:|---:|
| Modelo de segmentación v4 | 153 | 69% |
| Esta red, todas las cajas, sin regla | 157 | 63% |
| Esta red + regla, cualquier resolución | 58 | 91% |
| Esta red + regla, solo resolución nativa 0,3 m | 45 | 97,4% (38 de 39) |
| Esta red + regla, solo imágenes de 0,6 m | 13 | 57% |

**Test de confirmación.** La información proporcionada se interrumpe al inicio de esta sección, por lo que no se dispone de los resultados completos. El autor cita en el resumen una tasa del 98,4% de cajas aceptadas juzgadas como tee del hoyo previsto en el test pre-registrado sobre imágenes de resolución nativa de 0,3 m.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para tiles de 512 × 512 (modelo de 24,5 M de parámetros y 0,1 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama baja.
- Cabe holgadamente en GPU de consumo; también puede ejecutarse en CPU para procesamiento por lotes no crítico en latencia.
- Opciones de despliegue: PyTorch nativo con Segmentation Models PyTorch, exportación a ONNX o TorchScript no documentada pero viable; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ariad Golf Tee Box Detector | U-Net + ResNet-34 | 24,5 M | Tiles 512 × 512, 4 bandas, 0,3 m/px | Apache 2.0 | Hugging Face |
| Ariad Golf Course Segmentation v4 (modelo base) | U-Net + ResNet-34 | no disponible | Tiles multiespectrales | Apache 2.0 | Hugging Face |
| Segmentación genérica con SAM (Meta) | Transformer (ViT) promptable | 600 M+ (ViT-H) | Imágenes RGB de propósito general | Apache 2.0 | Hugging Face / Meta |
| U-Net ResNet-34 estándar (SMP) | U-Net + ResNet-34 | ~24 M | Imágenes RGB genéricas | Apache 2.0 | PyTorch Hub / SMP |

La comparación con SAM es solo orientativa: SAM es un modelo fundacional de segmentación promptable de propósito general, mucho mayor y no especializado en imagery multiespectral ni en clases de campos de golf. El modelo base v4 de Ariad es el competidor más directo, ya que comparte arquitectura y dataset, pero está orientado a greens, fairways y bunkers en lugar de tees.

## Limitaciones y advertencias

- El modelo por sí solo no es fiable: sin la regla de aceptación, solo el 63% de las cajas detectadas eran tees en el test de desarrollo.
- Depende críticamente de la resolución nativa: sobre imágenes de 0,6 m la tasa de acierto cae al 57%, y la regla rechaza explícitamente cualquier imagen más gruesa que 30 cm (una imagen de 0,6 m remuestreada a 0,3 m sigue contando como 60).
- Requiere imágenes de cuatro bandas con el infrarrojo cercano en la cuarta posición; no funciona con RGB de tres canales ni con el canal alfa en esa posición.
- La normalización debe hacerse con los valores de `preprocessor_config.json` y sin dividir por 255 previamente; un preprocesado incorrecto degrada la salida sin aviso.
- Los resultados reportados provienen de revisiones ciegas realizadas por un modelo de visión por IA, no de ground truth topográfico; deben interpretarse con cautela.
- La regla de aceptación descarta aproximadamente dos tercios de las localizaciones candidatas, por lo que el recall efectivo es bajo aunque la precisión sea alta.
- El modelo solo está entrenado para la clase tee; para greens, fairways y bunkers debe usarse el modelo v4 base.
- No se documentan sesgos geográficos más allá de que el test de desarrollo cubre AZ, CO, GA, IA y OR (Estados Unidos); el rendimiento en otras regiones o tipos de campo no está medido.
- Riesgo de alucinación en sentido figurado: puede producir cajas con alta probabilidad sobre superficies que se parecen a un tee (zonas de tierra compactada, áreas de práctica) y la regla de textura y forma mitiga pero no elimina estos casos.
- Licencia Apache 2.0 permite uso comercial; el autor agradece un enlace a ariad.golf pero no lo exige.
- El repositorio no incluye imágenes, datos de entrenamiento ni registros de revisión, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ariadgolf/golf-tee-box-detector
- Modelo base v4: https://huggingface.co/ariadgolf/golf-course-segmentation
- Web del autor: https://www.ariad.golf
- Librería Segmentation Models PyTorch: https://github.com/qubvel/segmentation_models.pytorch
- Resultados de evaluación (referenciado en la model card): `evaluation.json` dentro del repositorio
