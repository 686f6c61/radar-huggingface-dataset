# mangaba-ai/Mangaba-RaioX-Torax

## Resumen

Mangaba-RaioX-Torax es un clasificador binario de radiografías de tórax pediátricas que distingue entre imagen normal y presencia de neumonía. Lo desarrolla Mangaba AI, un proyecto en constitución liderado por Dheiver Santos, y se construye como un ajuste fino del modelo multimodal biomédico BiomedCLIP de Microsoft (ViT-B/16 con codificador de texto PubMedBERT). El modelo resuelve una tarea acotada de cribado asistido: dada una radiografía, devuelve una probabilidad de neumonía calibrada mediante un umbral configurable.

Técnicamente no es un modelo generativo ni un LLM, sino un clasificador de imagen derivado de un CLIP: se reutiliza el codificador visual de BiomedCLIP, se ajustan sus cuatro últimos bloques y se añade una cabeza lineal de dos clases inicializada a partir de los embeddings de texto del propio modelo base. El conjunto completo de pesos ocupa unos 86,2 millones de parámetros (0,3 GB en safetensors), lo que permite inferencia en CPU o en GPU de consumo.

Su relevancia es doble: por un lado, demuestra que un ajuste ligero de un CLIP biomédico puede mejorar de forma sustancial la detección de neumonía respecto al modelo base sin entrenamiento (AUC 0,982 frente a 0,922 en el test oficial); por otro, publica intervalos de confianza y advierte explícitamente de que no es un dispositivo médico. La licencia MIT y el formato abierto facilitan su reproducción, aunque el alcance clínico está limitado a población pediátrica de un único hospital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP biomédico: ViT-B/16 (codificador de imagen) + PubMedBERT (codificador de texto), con cabeza lineal de 2 clases |
| Parametros totales | 86.192.898 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en fp32/fp16 según el checkpoint; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 |
| Pipeline | image-classification |
| Tamaño del repo | 0,3 GB |
| Resolución de entrada | 224 × 224 (heredada de ViT-B/16 del modelo base) |
| Dataset de entrenamiento | hf-vision/chest-xray-pneumonia (Kermany et al., CC BY 4.0) |

## Arquitectura y entrenamiento

El modelo parte de BiomedCLIP, un CLIP entrenado con pares imagen-texto biomédicos (PubMedBERT como codificador de texto y ViT-B/16 como codificador visual). Sobre esa base se descongelan únicamente los cuatro últimos bloques del transformer visual, la norma final y la proyección, con una tasa de aprendizaje de 1e-5; la cabeza de clasificación de dos clases se entrena con tasa 1e-3 y se inicializa a partir de los vectores de texto del propio CLIP, lo que aprovecha el alineamiento imagen-texto previo en lugar de partir de pesos aleatorios.

Los datos de entrenamiento son 5.216 radiografías de tórax del conjunto de Kermany et al. (CC BY 4.0), con un 10 % separado para validación. El ajuste se realizó durante cinco épocas, con lote de 32, pérdida ponderada por clase para compensar el desbalance, y aumentación ligera (recorte y rotación). Según la model card, el entrenamiento completo llevó aproximadamente 30 minutos en un Mac con chip M5, lo que da una idea de la ligereza del procedimiento. El checkpoint publicado contiene el codificador visual completo (con los bloques ajustados) más la cabeza lineal en `model.safetensors`, y se carga mediante `open_clip_torch` reconstruyendo el backbone desde `config.json`.

## Capacidades

- Clasificación binaria de radiografías de tórax en las categorías normal y neumonía.
- Salida de probabilidad calibrable: el umbral por defecto es 0,5 y el autor recomienda reajustarlo con imágenes del propio centro para equilibrar sensibilidad y especificidad.
- Aprovechamiento del alineamiento imagen-texto de BiomedCLIP para inicializar la cabeza de clasificación.
- Inferencia ligera: 86,2 millones de parámetros, ejecutable en CPU o GPU de consumo.
- Carga e integración mediante `open_clip_torch` y `safetensors`, con un snippet de uso documentado en la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen.
- Capacidades multilingües limitadas a la metadata (pt/en); la tarea en sí no depende del idioma.

## Casos de uso

- Cribado asistido en radiología pediátrica: el modelo prioriza la sensibilidad (99,0 % en el test oficial), por lo que puede usarse como primera pasada para marcar radiografías sospechosas y priorizar la revisión del radiólogo, siempre con confirmación humana.
- Triaje en entornos con recursos limitados: al ejecutarse en CPU o GPU de consumo y pesar 0,3 GB, puede desplegarse en estaciones de trabajo modestas para prefiltrar estudios antes de la lectura especializada.
- Investigación en imagen médica: sirve como línea base reproducible (licencia MIT, pesos abiertos, script de carga documentado) para comparar estrategias de ajuste fino de CLIP biomédicos en tareas de clasificación binaria.
- Docencia y formación: permite ilustrar el comportamiento de un clasificador con umbral ajustable y mostrar la diferencia entre sensibilidad y especificidad en un contexto clínico realista.
- Validación de pipelines de datos: útil para probar cadenas de preprocesado (redimensionado a 224×224, normalización, conversión a RGB) antes de integrar modelos más complejos.
- Auditoría de sesgo y equidad: al estar entrenado con datos de un único hospital (Guangzhou, China), puede emplearse para estudiar cómo se degrada el rendimiento al transferir a otras poblaciones o equipos, midiendo de nuevo sensibilidad y especificidad.
- Prototipado de herramientas de apoyo a la decisión: integrable en un servicio que devuelva probabilidad y etiqueta, con registro de umbral y versión del modelo para trazabilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test oficial del conjunto (624 radiografías, 390 con neumonía), sin imágenes de ese test en el entrenamiento. Intervalos de confianza del 95 % por remuestreo.

| Modelo | Acierto | AUC | Sensibilidad | Especificidad |
|---|---|---|---|---|
| BiomedCLIP sin entrenamiento (texto) | 84,1 % | 0,922 | 81,5 % | 88,5 % |
| Mangaba-RaioX-Torax (umbral 0,5) | 89,9 % (87,5–92,3) | 0,982 (0,974–0,989) | 99,0 % | 74,8 % |

El umbral de 0,5 está orientado a no dejar pasar neumonías, a costa de una especificidad más baja (74,8 %). El autor indica que para otro equilibrio debe reajustarse el umbral con imágenes del propio servicio. No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 86,2 millones de parámetros; en la práctica, unos pocos cientos de MB con precisión reducida y overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `open_clip_torch` con `safetensors` (flujo documentado por el autor); al ser un clasificador de imagen, no aplican vLLM, TGI o llama.cpp. Puede servirse con FastAPI, TorchServe o un contenedor propio.
- Latencia y throughput estimados: no disponibles de forma oficial; el entrenamiento de cinco épocas en un Mac M5 en unos 30 minutos sugiere una inferencia del orden de milisegundos por imagen en hardware moderno, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mangaba-RaioX-Torax | 86,2 M | Clasificación binaria de neumonía en radiografía | 224×224 | AUC 0,982; sens. 99,0 %; esp. 74,8 % | MIT | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la información | CLIP imagen-texto biomédico (zero-shot) | 224×224 | AUC 0,922 en el mismo test (sin ajuste) | MIT | Hugging Face |
| Clasificadores CNN típicos sobre chest-xray-pneumonia (p. ej. ResNet/VGG) | variable | Clasificación binaria de neumonía | variable | no disponible en la información | variable | múltiples repositorios |

La comparación directa con otros clasificadores específicos de neumonía no está disponible en la información proporcionada; el único contraste documentado es frente al modelo base sin ajuste.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente para investigación y cribado asistido, siempre con revisión de un médico.
- Sesgo de dominio: entrenado con imágenes pediátricas de un único hospital (Guangzhou, China); en adultos o con otros equipos el rendimiento debe medirse de nuevo.
- Solo dos clases: no distingue neumonía bacteriana de viral ni detecta otras patologías.
- Especificidad moderada en el umbral por defecto (74,8 %), lo que implica falsos positivos; requiere calibración del umbral por centro.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea fuera de distribución.
- Licencia MIT para los pesos ajustados, con la salvedad de que el modelo base mantiene la licencia de sus autores (MIT según la model card); conviene verificar los términos del dataset de Kermany et al. (CC BY 4.0) para uso comercial.
- La titularidad del proyecto está registrada a nombre del fundador hasta la constitución de la empresa, lo que puede afectar a la formalización de licencias en producción.
- No se documentan cuantizaciones oficiales ni cifras de latencia/throughput, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-RaioX-Torax
- Modelo base: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Dataset: https://huggingface.co/datasets/hf-vision/chest-xray-pneumonia
- Informe del autor: https://www.mangaba.ia.br/artigos/raio-x-torax-biomedclip-ajustado
- Sitio de Mangaba AI: https://mangaba.ia.br
