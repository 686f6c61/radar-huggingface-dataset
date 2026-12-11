# jordanespress/smart-bin-sorter

## Resumen

Smart Bin Sorter v2 es un clasificador de imágenes que identifica el material de un residuo doméstico (cartón, vidrio, metal, papel, plástico o basura) a partir de una fotografía y lo asocia al contenedor correspondiente. Lo desarrolla el equipo formado por Jordan Piluso, Rameswaran Sinnarajah, Carlos Lao y Jiayuan James Zhou en el marco del proyecto AIG130 de Seneca Polytechnic, y se publica en Hugging Face bajo licencia MIT.

El modelo no es un transformer entrenado desde cero, sino un clasificador de imágenes construido con AutoGluon AutoML sobre el backbone CaFormer (caformer_b36.sail_in22k_ft_in1k), afinado sobre el conjunto de datos TrashNet. El pipeline de MLOps que lo acompaña selecciona automáticamente el modelo y solo publica una nueva versión si supera una puerta de calidad definida (macro-F1 mínimo de 0,85, recall mínimo por clase de 0,7, mejora mínima de 0,005 y latencia máxima de 250 ms por imagen).

Es relevante como ejemplo de extremo a extremo de un clasificador de residuos listo para producción ligera: declara 0,9605 de accuracy y 0,9484 de macro-F1 sobre un split de test fijo de 380 fotografías, con un coste de inferencia de unos 13,8 ms por imagen. Su alcance es deliberadamente acotado: una imagen por artículo, seis clases y un mapeo de contenedores externalizado en un fichero aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes basado en CaFormer (caformer_b36.sail_in22k_ft_in1k), seleccionado y entrenado mediante AutoGluon AutoML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de una imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida es un identificador de clase, no texto libre) |
| Licencia | MIT |
| Formato de pesos | no disponible (empaquetado de AutoGluon; distribución vía `snapshot_download` con revisión `v2`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de seis clases construido sobre el backbone CaFormer b36 preentrenado en ImageNet-22k y afinado (sail_in22k_ft_in1k). La selección del modelo final la realiza un pipeline de AutoGluon AutoML, que compara candidatos y aplica una puerta de calidad antes de registrar la versión en el repositorio. No se documenta en la información disponible el número de épocas, la estrategia de aumento de datos ni el esquema exacto de ajuste fino.

Los datos de entrenamiento provienen de TrashNet (2.527 fotografías, seis clases, licencia MIT) descargado del Hugging Face Hub, con un split estratificado fijo de 1.768 imágenes de entrenamiento, 379 de validación y 380 de test. La puerta de calidad exige macro-F1 mínimo de 0,85, recall mínimo por clase de 0,7, mejora mínima de 0,005 respecto a la versión anterior y latencia máxima de 250 ms por imagen; cada decisión queda registrada en `gate_history.csv`. No se indica en la información disponible si hubo RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en seis clases de material: cardboard, glass, metal, paper, plastic y trash.
- Asociación de la clase detectada a un contenedor de reciclaje mediante un fichero de mapeo externo (`bins.json`), separado del modelo.
- Inferencia rápida: aproximadamente 13,8 ms por fotografía según la model card.
- Gestión de incertidumbre en la aplicación: cuando la confianza baja del 60 %, la app muestra el aviso "check your local rules".
- Preprocesamiento en la app: recorte a un cuadrado objetivo y comprobación previa de que hay un artículo en la imagen.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Clasificación automática de residuos en aplicaciones móviles: el usuario fotografía un objeto y el modelo devuelve el material y el contenedor sugerido; los 13,8 ms por imagen permiten respuesta interactiva en el dispositivo o en un servicio ligero.
- Puntos de reciclaje con cámara: integración en estaciones de recogida selectiva que capturan una foto del residuo y activan la compuerta del contenedor correspondiente, usando el mapeo de `bins.json` adaptado a las reglas locales.
- Educación ambiental: herramienta didáctica que explica a qué contenedor va cada objeto, con el aviso de confianza baja cuando el modelo no está seguro.
- Etiquetado asistido de imágenes de residuos: preetiquetar lotes de fotografías para revisión humana antes de incorporarlas a un conjunto de entrenamiento mayor.
- Auditoría de flujos de reciclaje: análisis por lotes de fotografías recogidas en campañas para estimar la composición de materiales y detectar errores de separación.
- Filtro previo en sistemas de visión más amplios: primera etapa que descarta o enruta imágenes según el material antes de un análisis más costoso.
- Prototipado rápido de clasificadores con AutoGluon: sirve como referencia de pipeline AutoML con puerta de calidad y registro de versiones para equipos que quieran replicar el flujo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9605 |
| Macro-F1 | 0,9484 |
| Latencia por imagen | ~13,8 ms |

Recall por clase en el conjunto de test:

| Clase | Recall |
|---|---|
| cardboard | 0,967 |
| glass | 0,974 |
| metal | 0,984 |
| paper | 0,978 |
| plastic | 0,959 |
| trash | 0,750 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,4 GB, lo que da una idea del orden de magnitud de los pesos.
- GPU recomendadas: no especificadas; un backbone CaFormer b36 es manejable en GPUs de gama media, aunque no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por el tamaño del repositorio (0,4 GB) es plausible, pero no se puede afirmar sin datos del autor.
- Opciones de despliegue: AutoGluon (librería declarada), con descarga de pesos vía `huggingface_hub.snapshot_download` usando la revisión `v2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 13,8 ms por imagen según la model card; el throughput no se especifica.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad) para establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Dominio de datos restringido: TrashNet contiene fotografías con fondos blancos lisos; las fotos reales con fondos cargados o con personas son más difíciles, y la app intenta mitigarlo recortando a un cuadrado y comprobando que hay un artículo.
- Clase "trash" claramente más débil: recall de 0,750 frente a valores superiores a 0,95 en el resto de clases, lo que aumenta los errores en residuos no reciclables o ambiguos.
- Un solo artículo por foto: los objetos de materiales mixtos (por ejemplo, un vaso de café con tapa de plástico) pueden clasificarse mal.
- Reglas de contenedor dependientes de la ciudad: el mapeo está en `bins.json` y no forma parte del modelo; la app avisa de que se consulten las normas locales cuando la confianza es inferior al 60 %.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de clasificación errónea con confianza alta en imágenes fuera de distribución.
- Sesgos conocidos: no documentados en la información disponible; el conjunto TrashNet tiene una composición y procedencia limitadas que pueden no representar otros contextos geográficos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset TrashNet y del backbone CaFormer subyacente.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`.
- Sin datos de usuarios almacenados por la app, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanespress/smart-bin-sorter
- Dataset TrashNet en Hugging Face: https://huggingface.co/datasets/garythung/trashnet
- AutoGluon: https://auto.gluon.ai/
- Backbone CaFormer (timm): https://huggingface.co/timm/caformer_b36.sail_in22k_ft_in1k
