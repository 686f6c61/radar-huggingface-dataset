# AIhdproduction/Flurseg

## Resumen

Flurseg es un modelo de segmentación semántica de vista cenital (top-down) desarrollado por AIhdproduction para imaginería de dron, ortofoto y teléfono móvil. Asigna cada píxel a una de 11 clases orientadas a la cartografía de superficies urbanas y de obra: terreno, superficie pavimentada, vegetación baja, árbol, edificio, vehículo, construcción, bordillo, marca vial y tapa de servicios, además de una clase "otro". Se construye sobre el checkpoint `tue-mps/eomt-dinov3-ade-semantic-large-512`, un EoMT con backbone DINOv3-Large y cabeza preentrenada en ADE20K.

El modelo se obtiene por destilación de conocimiento desde SAM 3: SAM 3 generó las pseudoetiquetas iniciales, que fueron revisadas, corregidas y refinadas manualmente antes de ajustar el estudiante EoMT-DINOv3. La ventaja operativa es que el estudiante requiere una sola pasada hacia delante por tesela, frente a las múltiples pasadas con prompt de texto de SAM 3, lo que se traduce en una inferencia aproximadamente 7,6 veces más rápida según la evaluación del autor.

Es relevante para flujos de fotogrametría y clasificación de nubes de puntos, con integración documentada en Agisoft Metashape AI Classifier. El repositorio ocupa 2,5 GB y la licencia es la DINOv3 License, heredada del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EoMT (Encoder-only Mask Transformer) con backbone DINOv3-Large |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentación por ventana deslizante de 768 px con stride 384 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors |
| Clases de salida | 11 (other, ground, paved_surface, low_vegetation, tree, building, vehicle, construction, curb, road_marking, utility_cover) |
| Resolución de entrada | ventana de 768 px, stride 384 px, sin reescalado de imágenes grandes |
| Normalización | ImageNet mean [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225], RGB escalado a 0-1 |

## Arquitectura y entrenamiento

Flurseg es un transformer de segmentación EoMT (Encoder-only Mask Transformer, Kerssies et al., CVPR 2025) con backbone DINOv3-Large (Simeoni et al., Meta AI, 2025). El checkpoint base `tue-mps/eomt-dinov3-ade-semantic-large-512` incorpora una cabeza preentrenada en ADE20K, sobre la que se ajusta el modelo final para las 11 clases del dominio aéreo y urbano. La inferencia se realiza por ventana deslizante: ventana de 768 px con stride de 384 px, acumulando las puntuaciones por clase de las ventanas solapadas y tomando el argmax por píxel.

El entrenamiento sigue un esquema de destilación desde SAM 3. SAM 3 actuó como profesor de etiquetas generando pseudoetiquetas iniciales con prompts de texto por clase; esas máscaras fueron revisadas, corregidas y refinadas manualmente para reducir el error del profesor. La versión v1 se entrenó durante 40.000 pasos sobre esas etiquetas refinadas. La versión v2 corresponde a una primera ronda de autoentrenamiento (self-training), con máscaras de la ronda 1 fusionadas a partir de las predicciones de v1 y de SAM 3; el autor la marca como experimental y no superior a v1 en el test independiente. Los pesos de SAM 3 no se distribuyen y los datos de entrenamiento tampoco.

## Capacidades

- Segmentación semántica densa por píxel en 11 clases sobre imaginería cenital (dron, ortofoto, teléfono apuntando hacia abajo).
- Inferencia en una sola pasada por tesela, sin necesidad de prompts de texto ni de múltiples pasadas, a diferencia de SAM 3.
- Procesamiento de imágenes de gran tamaño mediante ventana deslizante con acumulación de puntuaciones por clase.
- Distinción de clases finas y poco frecuentes: bordillo, marca vial y tapa de servicios.
- Integración con Agisoft Metashape AI Classifier para clasificar nubes de puntos y exportar LAS 1.4 clasificado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual de segmentación.
- Sin capacidades multilingües ni de generación de texto.

## Casos de uso

- Clasificación de nubes de puntos fotogramétricas: el modelo se ejecuta sobre las ortofotos generadas en Agisoft Metashape y las etiquetas resultantes se proyectan sobre la nube para exportar un LAS 1.4 clasificado, sustituyendo la clasificación manual de terreno, edificios y vegetación.
- Cartografía de obra y seguimiento de avance: la clase `construction` junto con `vehicle` y `building` permite medir superficies de obra, acopios y maquinaria en vuelos periódicos de dron, con una sola pasada por tesela que abarata el procesamiento por campaña.
- Inventario de superficies urbanas: las clases `paved_surface`, `ground`, `low_vegetation` y `tree` permiten calcular ratios de impermeabilización, cobertura vegetal y superficie pavimentada en municipios a partir de ortofotos.
- Mantenimiento de infraestructuras viarias: las clases `road_marking` y `curb` permiten detectar y cuantificar señalización horizontal y bordillos, aunque el autor advierte que son clases finas con peor rendimiento que las frecuentes.
- Inventario de mobiliario y servicios: la clase `utility_cover` permite localizar tapas de registro y alcantarillado en ortofotos de alta resolución para tareas de mantenimiento de redes.
- Análisis con imágenes de teléfono: el modelo admite capturas cenitales con smartphone, útil para inspecciones puntuales de solares o cubiertas sin necesidad de vuelo de dron.
- Preetiquetado para anotación humana: al ser un estudiante rápido (6,0 s por imagen frente a 45,6 s de SAM 3 en la evaluación del autor), sirve como generador de borradores en pipelines de anotación que luego se corrigen manualmente.

## Benchmarks y rendimiento

Evaluación independiente del autor sobre 9 imágenes nuevas con licencia libre (3 de dron, 3 de ortofoto, 3 de teléfono) no presentes en el entrenamiento. La verdad de referencia es la preetiqueta de SAM 3 corregida manualmente por el autor; se miden todos los píxeles con GT distinto de 255.

| Modelo | Pixel acc | mIoU | Tiempo por imagen |
|---|---|---|---|
| SAM 3 | 0,960 | 0,833 | 45,6 s |
| Flurseg v1 | 0,913 | 0,732 | 6,0 s |
| Flurseg v2 | 0,907 | 0,717 | 6,0 s |

El autor advierte de dos caveats: la verdad de referencia deriva de máscaras de SAM 3 corregidas, por lo que favorece al profesor, y 9 imágenes son insuficientes para separar v1 de v2. En la partición de validación, v1 reporta un mIoU de 0,6459 medido contra las etiquetas refinadas de esa partición; el valor de 0,9792 de v2 no es comparable porque se mide contra máscaras fusionadas de la propia ronda 1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 2,5 GB en safetensors, lo que da una cota inferior orientativa para los pesos en precisión original.
- GPU recomendadas: no disponible de forma explícita; el ejemplo de la model card usa `.cuda()` sin especificar modelo de GPU.
- Encaje en GPU de consumo: no confirmado por el autor; por tamaño de pesos (2,5 GB) es plausible en GPUs de consumo con suficiente VRAM para la ventana de 768 px, pero no hay dato publicado.
- Opciones de despliegue: librería `transformers` con la clase `EomtDinov3ForUniversalSegmentation`; integración documentada con Agisoft Metashape AI Classifier. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,0 s por imagen en la evaluación del autor, frente a 45,6 s de SAM 3, es decir, aproximadamente 7,6 veces más rápido. No se especifica el hardware empleado en esa medición.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | mIoU (test del autor) | Tiempo por imagen | Licencia |
|---|---|---|---|---|---|---|
| Flurseg v1 | EoMT + DINOv3-Large, destilado | 11 | ventana 768 px, stride 384 px | 0,732 | 6,0 s | DINOv3 License |
| SAM 3 | Segmentación con prompts de texto | abierta por concepto | múltiples pasadas con prompt | 0,833 | 45,6 s | no distribuida en este repo |
| EoMT-DINOv3-ADE-Large-512 (base) | EoMT + DINOv3-Large | 150 (ADE20K) | 512 px | no disponible | no disponible | MIT (EoMT) con backbone DINOv3 |

La comparación con SAM 3 no es neutral: la verdad de referencia del test deriva de máscaras de SAM 3 corregidas, lo que favorece al profesor. El modelo base EoMT-DINOv3-ADE-Semantic-Large-512 se ofrece como referencia arquitectónica, pero no hay métricas publicadas en esta información para comparar directamente en el dominio aéreo.

## Limitaciones y advertencias

- La métrica reportada mide acuerdo con pseudoetiquetas de SAM 3, no con verdad de referencia verificada de forma independiente; el autor indica que todas las máscaras se revisaron y mejoraron manualmente, lo que reduce pero no elimina el sesgo del profesor.
- Las clases finas y poco frecuentes (`curb`, `road_marking`, `utility_cover`) siguen siendo más difíciles que las frecuentes y pueden rendir peor que SAM 3 pese al refinado manual.
- La imaginería de entrenamiento procede mayoritariamente de Suiza y otros países europeos (Noruega, Francia, Alemania, Países Bajos, España, Luxemburgo, Suecia), con pocas ortofotos de Nueva Zelanda, EE. UU. y otras regiones; el rendimiento puede degradarse en otras geografías y sensores.
- Diseñado para vistas cenitales (dron, ortofoto, teléfono mirando hacia abajo); no está pensado para vistas oblicuas o de calle.
- Riesgo de alucinación entendido como asignación errónea de clase en píxeles ambiguos, especialmente en bordes entre clases y en objetos pequeños.
- No se deben reescalar imágenes grandes: hay que usar ventana deslizante de 768 px con stride 384 px y acumular puntuaciones; ignorar esta recomendación degrada la calidad.
- Licencia DINOv3 License (no MIT): conviene revisar sus términos antes de uso comercial, ya que el backbone DINOv3 impone condiciones. El checkpoint base EoMT es MIT, pero el modelo final hereda la licencia DINOv3.
- Los pesos de SAM 3 y los datos de entrenamiento no se distribuyen; la reproducibilidad completa del pipeline no es posible solo con este repositorio.
- v2 es experimental y no supera a v1 en el test independiente; el autor recomienda v1.
- Solo 9 imágenes en el test independiente: insuficiente para conclusions robustas sobre diferencias entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIhdproduction/Flurseg
- Carpeta v1 (recomendada): https://huggingface.co/AIhdproduction/Flurseg/tree/main/v1
- Carpeta v2 (experimental): https://huggingface.co/AIhdproduction/Flurseg/tree/main/v2
- Evaluación y protocolo: https://huggingface.co/AIhdproduction/Flurseg/tree/main/evaluation
- Configuración de SAM 3: https://huggingface.co/AIhdproduction/Flurseg/blob/main/evaluation/SAM3_SETUP.md
- Avisos de terceros y atribución de datos: https://huggingface.co/AIhdproduction/Flurseg/blob/main/NOTICE.md
- Licencia DINOv3: https://huggingface.co/AIhdproduction/Flurseg/blob/main/LICENSE
- Metashape AI Classifier (quick start): https://github.com/AIhdproduction/Metashape-AI-Classifier#quick-start
- Modelo base EoMT-DINOv3-ADE-Semantic-Large-512: https://huggingface.co/tue-mps/eomt-dinov3-ade-semantic-large-512
- Paper DINOv3 (Simeoni et al., Meta AI, 2025): no disponible enlace directo en la información proporcionada
- Paper EoMT (Kerssies et al., "Your ViT is Secretly an Image Segmentation Model", CVPR 2025): no disponible enlace directo en la información proporcionada
- Paper SAM 3 (Meta AI, "SAM 3: Segment Anything with Concepts", 2025): no disponible enlace directo en la información proporcionada
