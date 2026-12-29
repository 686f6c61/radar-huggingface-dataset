# Andesprit/dayconductor-stats-classifier

## Resumen

Day Conductor stats classifier es un modelo de clasificación de texto multietiqueta desarrollado por Andesprit, pensado para el juego Day Conductor. Su función es leer el nombre de una tarea o hábito completado y estimar qué cinco atributos (fuerza, inteligencia, constitución, destreza y carisma) entrena esa actividad. El problema que resuelve es concreto: asignar puntos de estadísticas a tareas escritas por el usuario sin necesidad de categorización manual, en cinco idiomas (inglés, español, portugués, francés y alemán).

El modelo se construye sobre el encoder multilingüe sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (Apache 2.0), al que se añaden pooling medio y una capa lineal de cinco salidas, todo fine-tuned. La salida es un vector de cinco valores en [0, 1] tras aplicar sigmoide, con umbral de decisión en 0,3 según el autor. Se exporta a ONNX con la tabla de embeddings en int8 y el resto en float32, lo que da un archivo de 182 MB y unos 10 ms por nombre en un núcleo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12) con pooling medio y capa lineal de 5 salidas |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 tokens (incluido el token de fin) |
| Tipos de cuantizacion | ONNX con embeddings en int8 y resto en float32 |
| Idiomas soportados | Ingles, espanol, portugues, frances, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, 182 MB) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (Apache 2.0) y añade pooling medio seguido de una capa lineal de cinco salidas. Todo el conjunto se fine-tunea conjuntamente para la clasificación multi-etiqueta de nombres de tareas y hábitos.

Los datos de entrenamiento consisten en unos 10.900 nombres de tareas inventados, además de patrones de frase rellenos con listas de palabras, en los cinco idiomas soportados. Las etiquetas y los textos fueron generados por un modelo de IA, sin datos de usuarios reales. La exportación a ONNX mantiene en int8 únicamente la tabla de embeddings y en float32 el resto de los pesos.

## Capacidades

- Clasificación multi-etiqueta de nombres de tareas y hábitos en cinco categorías: fuerza, inteligencia, constitución, destreza y carisma.
- Salida de cinco probabilidades independientes en [0, 1] tras sigmoide, gestionando tareas que entrenan varias categorías o ninguna.
- Acepta el nombre de la tarea solo o con el formato `nombre de tarea | area de vida`.
- Multilingüe en inglés, español, portugués, francés y alemán.
- Inferencia ligera en CPU: aproximadamente 10 ms por nombre en un núcleo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Gamificación de aplicaciones de productividad: el modelo asigna puntos de estadísticas automáticamente al nombre de una tarea completada, evitando que el usuario tenga que clasificarla a mano.
- Seguimiento de hábitos en apps móviles: integrado en el backend, convierte "corrí 5 km" o "estudié una hora" en incrementos de fuerza o inteligencia de forma consistente.
- Clasificación por lotes en pipelines ETL: al ejecutarse en ONNX con ~10 ms por nombre en un núcleo, permite procesar miles de registros históricos para analizar distribución de hábitos.
- Filtrado de tareas no entrenantes: el umbral de 0,3 en todas las etiquetas permite descartar compras o tareas del hogar y no penalizar la puntuación.
- Soporte multilingüe en aplicaciones de bienestar: el modelo procesa entradas en español, inglés, portugués, francés y alemán sin cambiar de modelo.
- Prototipado rápido de sistemas de recomendación de hábitos: la salida vectorial de cinco dimensiones sirve como representación compacta de cada actividad para generar sugerencias de tareas complementarias.
- Integración en entornos sin GPU: al requerir solo CPU y un archivo ONNX de 182 MB, encaja en servidores de bajo coste o dispositivos embebidos.

## Benchmarks y rendimiento

Evaluación sobre 300 nombres inventados por un agente de IA distinto del de entrenamiento, usados una sola vez tras el entrenamiento final:

| Idioma | Acierto |
|---|---|
| Ingles | 96,7% (58/60) |
| Espanol | 96,7% (58/60) |
| Portugues | 100% (60/60) |
| Frances | 98,3% (59/60) |
| Aleman | 86,7% (52/60) |
| Total | 95,7% (287/300) |

Nueve de los 300 nombres también aparecían en el entrenamiento; sin ellos, el modelo entrenado obtuvo 279 de 291 (95,9%) antes de la exportación. Velocidad: aproximadamente 10 ms por nombre en un núcleo de CPU.

## Requisitos de hardware

- VRAM estimada: 0 (el modelo está pensado para inferencia en CPU; en GPU usaría menos de 1 GB).
- GPU recomendadas: ninguna específica; cualquier GPU, incluso integrada, es suficiente.
- Cabe en GPU de consumo: sí, en todas; también en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa como archivo `model.onnx` en un servidor. No se indican otros formatos como GGUF o vLLM.
- Latencia y throughput: ~10 ms por nombre en un núcleo de CPU, según la model card.
- Tamaño del repositorio: 0,2 GB (archivo ONNX de 182 MB).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `paraphrase-multilingual-MiniLM-L12-v2` es un encoder multilingüe Apache 2.0 de tamaño similar, pero orientado a similitud de frases y no a clasificación multi-etiqueta de cinco categorías concretas; no hay datos comparativos de rendimiento en la información disponible.

## Limitaciones y advertencias

- Listas de la compra y tareas del hogar a veces reciben puntos cuando deberían quedarse por debajo del umbral, especialmente en alemán.
- Solo se ha probado con nombres inventados, no con nombres reales de usuarios.
- Solo se han probado los cinco idiomas indicados, con peor rendimiento en alemán (86,7%).
- Riesgo de sobreajuste a las expresiones de entrenamiento y al estilo generado por IA.
- La licencia Apache 2.0 permite uso comercial con atribución y avisos, pero aparece como restricción implícita la obligación de mantener avisos de copyright y licencia.
- El autor advierte que el modelo ordena nombres de tareas para un juego y no debe usarse para juzgar personas ni su salud.
- No hay datos sobre sesgos demográficos ni sobre calibración de probabilidades aparte del umbral 0,3 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andesprit/dayconductor-stats-classifier
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
