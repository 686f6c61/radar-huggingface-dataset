# keikiC/HybridHOT

## Resumen

HybridHOT es un modelo de segmentación de imagen especializado en la tarea de segmentación de contacto persona-objeto (Human-Object Contact, HOT) de grano fino. Lo desarrollan Qihui Chen, Junwen Chen y Keiji Yanai, y se presentó en la conferencia ACCV 2026. El modelo parte del codificador ViT Sapiens2-0.4B de Meta (facebook/sapiens2-seg-0.4b) y le acopla un decodificador propio entrenado de extremo a extremo para identificar con precisión las regiones donde el cuerpo humano entra en contacto físico con objetos.

El problema que resuelve es la localización precisa de zonas de contacto en imágenes, una tarea relevante para análisis de interacción humano-entorno, robótica de manipulación, animación y estudios ergonómicos. A diferencia de una segmentación semántica genérica, HybridHOT incorpora priors centrados en el ser humano para refinar los límites del contacto, que suelen ser regiones pequeñas y ambiguas.

El repositorio (3,3 GB) contiene dos pares de checkpoints, uno para el subconjunto HOT-Annotated y otro para HOT-Generated, cada uno con un fichero de codificador y otro de decodificador en formato PyTorch (.pth). La licencia es restrictiva: solo para investigación científica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (codificador Sapiens2-0.4B) con decodificador de segmentación propio |
| Parametros totales | 0,4B en el codificador; total del modelo no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Sapiens2 License + HOT Dataset License (solo investigación no comercial) |
| Formato de pesos | PyTorch (.pth), codificador y decodificador por separado |
| Tarea | Segmentación de contacto persona-objeto (image-segmentation) |
| Modelo base | facebook/sapiens2-seg-0.4b |
| Tamano del repo | 3,3 GB |
| Checkpoints | HOT-A (encoder/decoder epoch 7), HOT-G (encoder/decoder epoch 20) |

## Arquitectura y entrenamiento

El modelo emplea como codificador el ViT Sapiens2-0.4B, un transformer de visión de Meta preentrenado para tareas centradas en el cuerpo humano, inicializado desde facebook/sapiens2-seg-0.4b. Sobre ese codificador se acopla un decodificador específico de HybridHOT que produce la máscara de contacto persona-objeto. El codificador se entrena de extremo a extremo junto con el decodificador, con aumento de datos, según se detalla en el artículo.

El entrenamiento se realiza sobre el dataset HOT, en sus dos variantes: HOT-Annotated (anotaciones manuales) y HOT-Generated (datos generados). Los checkpoints publicados corresponden a la época 7 para HOT-A y a la época 20 para HOT-G. La model card no especifica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste por preferencias; esos datos deben consultarse en el artículo de ACCV 2026.

## Capacidades

- Segmentación de imagen de grano fino orientada a regiones de contacto entre personas y objetos.
- Localización de zonas de contacto ambiguas o pequeñas gracias a priors centrados en el ser humano.
- Dos variantes de pesos según el régimen de datos: anotación manual (HOT-A) y datos generados (HOT-G).
- Integración con el ecosistema Sapiens2 para tareas de visión centradas en el cuerpo humano.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de segmentación.
- No se documentan modos de razonamiento, visión general ni audio.

## Casos de uso

- Análisis de interacción humano-entorno en investigación: permite cuantificar qué partes del cuerpo tocan qué objetos en un conjunto de imágenes, útil para estudios de comportamiento y ergonomía.
- Robótica de manipulación: la máscara de contacto puede informar a un planificador de agarre sobre las regiones donde la mano interactúa con el objeto, mejorando la selección de puntos de prensión.
- Animación y síntesis de personajes: la detección de zonas de contacto facilita la corrección de penetraciones y la coherencia física en escenas generadas.
- Anotación asistida de datasets de visión: el modelo puede preetiquetar regiones de contacto para acelerar el etiquetado manual en pipelines de datos.
- Análisis de vídeo deportivo o de actividades físicas: identificación de contactos cuerpo-objeto (raqueta, balón, herramienta) para métricas de rendimiento.
- Evaluación de modelos generativos de imagen: la máscara de contacto sirve como criterio cuantitativo para medir la plausibilidad física de imágenes sintéticas.
- Investigación en seguridad y ergonomía industrial: detección de puntos de contacto persona-herramienta en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo de ACCV 2026 para las métricas reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un codificador ViT de 0,4B y pesos en FP32, el repo de 3,3 GB sugiere un consumo moderado, apto para GPU de gama media-alta.
- GPU recomendadas: no especificadas; por tamaño del codificador, una RTX 3090/4090 o una A100 serían suficientes para inferencia en FP32 o FP16.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8-16 GB de VRAM, aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: los pesos son .pth de PyTorch y el repo usa la librería sapiens2; el despliegue estándar es mediante el código del repositorio de GitHub (https://github.com/KeikiChen/HybridHOT). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridHOT | 0,4B (codificador) | Segmentación de contacto persona-objeto | no aplica | Solo investigación no comercial | Hugging Face + GitHub |
| facebook/sapiens2-seg-0.4b | 0,4B | Segmentación corporal (Sapiens2) | no aplica | Sapiens2 License | Hugging Face |
| Otros modelos de HOT | no disponible | Segmentación de contacto persona-objeto | no aplica | no disponible | no disponible |

La comparativa con alternativas específicas de segmentación de contacto persona-objeto no está disponible en la información proporcionada; el referente más directo es el modelo base Sapiens2, del que HybridHOT hereda el codificador y la licencia.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos solo pueden usarse para investigación científica no comercial, al derivar del Sapiens2 License y del HOT Dataset License.
- Usos prohibidos por la licencia Sapiens2: vigilancia, procesamiento biométrico, identificación de individuos y creación de deepfakes.
- El modelo está especializado en una única tarea (segmentación de contacto persona-objeto); no es un modelo de propósito general.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en las máscaras de contacto, especialmente en regiones ocluidas o con objetos poco representados en el dataset HOT.
- Posibles sesgos derivados de la composición del dataset HOT (demografía, tipos de objetos, contextos de captura), no documentados en la model card.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- Para producción comercial sería necesario obtener licencias adicionales de los titulares de Sapiens2 y del dataset HOT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keikiC/HybridHOT
- Repositorio de código: https://github.com/KeikiChen/HybridHOT
- Modelo base Sapiens2-seg-0.4B: https://huggingface.co/facebook/sapiens2-seg-0.4b
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Dataset HOT: https://hot.is.tuebingen.mpg.de
- Licencia del dataset HOT: https://hot.is.tuebingen.mpg.de/license.html
