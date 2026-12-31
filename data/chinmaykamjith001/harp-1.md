# chinmaykamjith001/harp-1

## Resumen

HARP-1 (Hazard-Aware Risk Predictor) es un modelo de visión por computador que asigna una puntuación de riesgo de 0 a 100 a objetos cotidianos fotografiados, indicando cuánto peligro implicaría que un robot se los entregara a una persona. Lo desarrolla el usuario de Hugging Face chinmaykamjith001 y se distribuye como un head MLP de 1,3 millones de parámetros montado sobre un backbone DINOv3 ViT-H+/16 congelado de aproximadamente 840 millones de parámetros.

El modelo aborda el problema de la percepción de seguridad en interacción humano-robot: en lugar de invocar un VLM grande en cada consulta (lento y costoso), destila ese juicio en un clasificador ligero que procesa una imagen de 256 px y devuelve un score continuo. Se entrena con 9.923 imágenes etiquetadas por Claude Haiku 5.5 y se evalúa contra valoraciones humanas del dataset HRI-Objects.

Es relevante porque, según el autor, es el primer modelo abierto que puntúa riesgo de entrega robot-objeto desde una sola imagen, con latencia de 46 ms por imagen en una GPU de portátil y una correlación de Spearman de 0,713 con las valoraciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT (DINOv3 ViT-H+/16 congelado) + head MLP sobre token de clase y media de tokens de parche |
| Parametros totales | ~840M (backbone) + 1,3M (head) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de 256 px en el lado largo, redimensionada y rellenada a cuadrado) |
| Tipos de cuantizacion | no disponible (el autor recomienda bf16 o fp32; fp16 produce NaN) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | other: código y head bajo MIT; backbone DINOv3 bajo DINOv3 License (restricciones en usos militares y de armas) |
| Formato de pesos | PyTorch (`harp1_head.pt`); el backbone se carga desde su repositorio con acceso restringido |

## Arquitectura y entrenamiento

HARP-1 utiliza un backbone DINOv3 ViT-H+/16 congelado (aproximadamente 840M de parámetros, cargado desde el repositorio con acceso restringido `facebook/dinov3-vith16plus-pretrain-lvd1689m`) y un head MLP de 1,3M de parámetros que opera sobre el token de clase concatenado con la media de los tokens de parche. La imagen se redimensiona por el lado largo a 256 px y se rellena hasta formar un cuadrado. Durante el entrenamiento el head predice además cinco subpuntuaciones auxiliares (sharp, heavy, fragile, hot, other), que no se emplean en inferencia.

El conjunto de entrenamiento consta de 9.923 imágenes de objetos individuales (8.000 fotos de producto de ABO y 1.923 recortes de Open Images, incluyendo objetos peligrosos y neutros), cada una puntuada de 0 a 100 por Claude Haiku 5.5 promediando tres muestras. La evaluación se realiza contra valoraciones humanas (no contra el profesor) usando 112 objetos de cocina del dataset HRI-Objects (Leusmann et al., CHI EA 2023), con medias humanas de "danger to robot"; un conjunto de desarrollo separado de 41 objetos se usó solo para calibración. El conjunto de test se ejecutó una única vez, después de fijar todas las decisiones.

## Capacidades

- Regresión de riesgo de 0 a 100 sobre una imagen de un único objeto.
- Clasificación de imágenes (pipeline `image-classification`) con salida continua de peligro.
- Predicción auxiliar de cinco subpuntuaciones (sharp, heavy, fragile, hot, other) solo durante el entrenamiento; no disponibles en inferencia.
- Calibración opcional (pendiente 0,964, intercepto 9,99) para corregir la media baja sin alterar el orden de las puntuaciones.
- Procesamiento por lotes (batch 32 reduce la latencia a 17 ms/imagen).
- Sin capacidades de texto, visión general, tool calling, agentes ni multilingüismo: es un predictor visual especializado.

## Casos de uso

- Planificación de agarre y entrega en robots de servicio: el robot puntúa el objeto antes de la transferencia para decidir si requiere dos manos, velocidad reducida o supervisión humana, gracias a los 46 ms por imagen en batch 1.
- Filtrado previo en pipelines de interacción humano-robot: HARP-1 actúa como primera etapa barata y solo los objetos con score alto se envían a un VLM grande o a un operador, reduciendo el coste de ~0,00014 USD por llamada al profesor.
- Evaluación de riesgos en logística de cocina y manipulación de alimentos: con 112 objetos de cocina en el conjunto de test, el modelo está directamente calibrado para ese dominio.
- Control de calidad en despliegues robóticos: el score continuo permite registrar y auditar decisiones de entrega en producción.
- Investigación en HRI: como baseline abierto para comparar métodos de estimación de peligro percibido frente a valoraciones humanas del dataset HRI-Objects.
- Sistemas de seguridad en entornos domésticos asistenciales: alertas cuando un objeto supera un umbral de riesgo, siempre como capa complementaria y nunca como única salvaguarda.
- Prototipado rápido en GPU de consumo o portátil: 1,6-1,9 GB de VRAM en bf16 permiten desplegarlo en un portátil con RTX 3500 Ada.

## Benchmarks y rendimiento

| Modelo | Spearman vs humanos (IC 95 %) | MAE |
|---|---|---|
| HARP-1 | 0,713 (0,587-0,811) | 11,9 bruto, 10,5 calibrado |
| Profesor: Claude Haiku 5.5 (256 px) | 0,796 (0,703-0,863) | 12,5 |

HARP-1 conserva aproximadamente el 90 % de la concordancia del profesor con los humanos; la diferencia es borderline significativa (bootstrap pareado, IC 95 % de la diferencia entre -0,17 y -0,01). Entre HARP-1 y Haiku la correlación es ρ = 0,86 sobre estos objetos.

Métricas de velocidad (RTX 3500 Ada de portátil, bf16, extremo a extremo): 46 ms/imagen en batch 1, 17 ms/imagen en batch 32, 1,6-1,9 GB de memoria GPU. El coste de una llamada a Haiku en el etiquetado fue de aproximadamente 0,00014 USD por imagen. La velocidad en CPU no está medida.

## Requisitos de hardware

- VRAM estimada: 1,6-1,9 GB en bf16 (medido en RTX 3500 Ada de portátil); no se reportan cifras para fp32 ni para cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM en bf16 o fp32; el autor midió en NVIDIA RTX 3500 Ada. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, dado el consumo de 1,6-1,9 GB medido; el backbone debe cargarse desde el repositorio con acceso restringido tras aceptar la licencia DINOv3.
- Opciones de despliegue: script propio `harp1.py` en PyTorch (modos de una imagen o `--loop`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican al tratarse de un modelo de visión con backbone congelado).
- Latencia y throughput: 46 ms/imagen en batch 1 y 17 ms/imagen en batch 32 (bf16, extremo a extremo, RTX 3500 Ada); CPU no medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento vs humanos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HARP-1 | Predictor de riesgo visual | ~840M backbone + 1,3M head | Imagen 256 px | Spearman 0,713; MAE 10,5 calibrado | MIT (código/head) + DINOv3 License (backbone) | Hugging Face, backbone con acceso restringido |
| Claude Haiku 5.5 (profesor) | VLM generalista | no disponible | Imagen 256 px | Spearman 0,796; MAE 12,5 | propietaria | API comercial |
| Otros modelos abiertos de riesgo en HRI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor afirma que, según su conocimiento, HARP-1 es el primer modelo abierto que puntúa riesgo de entrega robot-objeto desde una sola imagen; no se han identificado alternativas abiertas comparables en la información disponible.

## Limitaciones y advertencias

- Solo imagen: no ve estado, contenido ni contexto; objetos peligrosos por razones no visuales (cerillas, tenedores, cazuelas) reciben puntuaciones demasiado bajas. El profesor comete los mismos errores.
- Extremo superior débil: para objetos que los humanos puntúan con 60 o más, HARP-1 promedia 47 frente a 68 de los humanos; el conjunto de entrenamiento tiene pocos objetos peligrosos que no sean cuchillas.
- Sobrepuntúa algunos objetos inofensivos (un escurridor de platos, una papelera).
- No debe usarse con personas ni animales; solo se probó con objetos de cocina y no con imágenes reales de cámaras de robots.
- El conjunto de test de 112 objetos implica intervalos de confianza amplios.
- Mide peligro percibido por personas, no es una garantía de seguridad: no debe usarse como única salvaguarda.
- Licencia: el backbone DINOv3 incluye restricciones para usos militares y de armas; las imágenes de entrenamiento no se redistribuyen (ABO CC BY 4.0, Open Images CC BY 2.0).
- Precisión numérica: usar bf16 o fp32; fp16 produce NaN en este backbone.
- Riesgo de alucinación/sesgo: no se documentan sesgos específicos más allá de los errores sistemáticos descritos en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinmaykamjith001/harp-1
- Backbone base: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Dataset de evaluación HRI-Objects (Leusmann et al., CHI EA 2023): referencia citada en la model card, sin URL en la información disponible.
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
