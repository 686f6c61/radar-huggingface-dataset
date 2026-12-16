# divyasivasreek/waste-multi-classification-model

## Resumen

Waste Multi-Class Classification es un modelo de clasificacion de imagenes desarrollado por divyasivasreek (Divyasivasree K) que identifica residuos en cuatro categorias: metal, organico, papel y plastico. Se trata de una red neuronal convolucional (CNN) entrenada con TensorFlow y Keras, empaquetada junto a una aplicacion Gradio para demostracion interactiva en Hugging Face Spaces.

El modelo resuelve un problema de segregacion automatica de residuos: dado un archivo de imagen, devuelve la categoria predicha y una puntuacion de confianza en porcentaje. Es relevante como ejemplo de pipeline de vision por computador aplicado a gestion de residuos y como base para proyectos de ciudades inteligentes, aunque su alcance es limitado (cuatro clases, sin datos publicados de entrenamiento ni evaluacion).

El repositorio ocupa aproximadamente 0,1 GB y no incluye informacion sobre arquitectura concreta, numero de parametros, tamano del dataset ni metricas de rendimiento. La model card declara licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) implementada en TensorFlow/Keras; capas y profundidad no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | no disponible (el repo ocupa 0,1 GB; se mencionan TensorFlow/Keras, pero no se especifica el formato exacto del artefacto) |

## Arquitectura y entrenamiento

La model card indica que se trata de una CNN entrenada con TensorFlow y Keras. No se especifica el numero de capas, el tipo de bloques convolucionales, la resolucion de entrada, el uso de tecnicas como batch normalization, dropout o data augmentation, ni si se parte de un backbone preentrenado (por ejemplo, ResNet, MobileNet o EfficientNet) o de una arquitectura propia desde cero.

Tampoco se documentan el numero de imagenes de entrenamiento, la composicion del dataset, el balance entre las cuatro clases (metal, organico, papel y plastico), el proceso de validacion ni si se aplico algun tipo de regularizacion o ajuste fino. El flujo de inferencia descrito en la model card consiste en convertir la imagen a un array, aplicar preprocesamiento y normalizacion, ejecutar la CNN y mostrar la categoria predicha junto a la confianza.

## Capacidades

- Clasificacion de imagenes de residuos en cuatro categorias: metal, organico, papel y plastico.
- Devuelve la categoria predicha y un porcentaje de confianza.
- Interfaz web Gradio para subir una imagen y obtener la prediccion.
- Preprocesamiento de imagen integrado (conversion a array y normalizacion).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de razonamiento extendido.
- No incluye vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de residuos en puntos de recogida: el modelo recibe una imagen capturada por una camara y devuelve la categoria (metal, organico, papel o plastico) con su confianza, lo que permite orientar al usuario hacia el contenedor correcto.
- Prototipos de aplicaciones de reciclaje: integrado en una app movil o web con Gradio, sirve para validar la idea de un asistente de reciclaje domestico antes de invertir en un modelo mas robusto.
- Educacion ambiental: como herramienta de demostracion en talleres o aulas para mostrar como una CNN clasifica imagenes reales de residuos y que limitaciones tiene.
- Monitorizacion en plantas de reciclaje (fase piloto): con camaras fijas y un pipeline de captura, puede emplearse para etiquetar imagenes de prueba y evaluar la viabilidad de una solucion de vision antes de escalar.
- Etiquetado asistido de datasets: el modelo puede preetiquetar imagenes de residuos en cuatro clases y reducir el trabajo manual de anotacion, revisando despues las predicciones de baja confianza.
- Proyectos de ciudad inteligente: como componente de un sistema de gestion de residuos que combine sensores y camaras para estimar la composicion de los residuos recogidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,1 GB, por lo que el modelo es pequeno y previsiblemente cabe en CPU y en GPU consumer de gama baja, pero no se confirma el tamano exacto de los pesos.
- GPU recomendadas: no disponible; al ser una CNN pequena, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio (0,1 GB), aunque no se especifica.
- Opciones de despliegue: aplicacion Gradio incluida (app.py, SDK Gradio 5.0.0); tambien puede servirse con TensorFlow Serving o como API propia con TensorFlow/Keras. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de categoria (clasificacion de imagenes de residuos con CNN), existirian otros proyectos comunitarios en Hugging Face, pero no se han aportado datos verificables para establecer una comparativa con parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waste Multi-Class Classification (divyasivasreek) | no disponible | no aplica | no disponible | MIT (segun model card) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos publicados sobre el dataset de entrenamiento, el balance de clases ni la precision del modelo, por lo que no es posible evaluar su fiabilidad en produccion.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: una CNN entrenada con un dataset desconocido puede asignar una categoria con alta confianza a imagenes fuera de distribucion (residuos no contemplados, iluminacion adversa, fondos complejos).
- Solo cubre cuatro categorias (metal, organico, papel, plastico); no reconoce vidrio, electronicos, textiles ni residuos mixtos.
- No se especifica la resolucion de entrada ni el preprocesamiento exacto, lo que dificulta reproducir la inferencia fuera de la app Gradio incluida.
- La licencia MIT se declara en la model card, pero la metadata de Hugging Face no incluye campo de licencia; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- No hay informacion sobre sesgos: el rendimiento puede variar segun el tipo de camara, la iluminacion y el origen geografico de las imagenes.
- El modelo no es multilingue ni tiene capacidades de texto; las etiquetas de salida estan en ingles.
- No se han publicado benchmarks ni una evaluacion independiente; cualquier uso en produccion requeriria una validacion propia con datos representativos del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/divyasivasreek/waste-multi-classification-model
- Resultado de busqueda web (no relacionado con el modelo, descartado por irrelevante): https://fastercapital.com/content/Community-based-finance--Building-Stronger-Economies--The-Role-of-Community-based-Finance.html
