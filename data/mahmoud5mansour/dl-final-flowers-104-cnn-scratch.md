# Mahmoud5Mansour/dl-final-flowers-104-cnn-scratch

## Resumen

`dl-final-flowers-104-cnn-scratch` es un clasificador de imagenes de flores basado en una CNN de estilo VGG entrenada desde inicializacion aleatoria (sin pesos preentrenados). Lo publica el usuario Mahmoud5Mansour en Hugging Face y procede de un checkpoint de un cuaderno de Kaggle (`mahmoud5mansour/dl-final-cnn-lr-1e-4`). El modelo resuelve la tarea de clasificacion de imagenes sobre el conjunto Flowers-104, con 104 clases de flores.

El entrenamiento se realizo durante 15 epocas con tasa de aprendizaje 1e-4, tamano de lote 64, dropout de 0.3 y entrada de 192 px. Los resultados reportados en el conjunto de test son modestos: 36,93 % de accuracy, 0,1495 de macro F1 y 69,50 % de top-5. Su relevancia es limitada y de caracter academico o experimental: sirve como referencia de un baseline CNN entrenado desde cero, no como un modelo listo para produccion. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de estilo VGG (convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (no se detalla el formato exacto de los ficheros) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional de estilo VGG, segun la model card, entrenada desde inicializacion aleatoria. El autor indica los hiperparametros empleados: 15 epocas, tasa de aprendizaje 1e-4, lote de 64, dropout de 0.3 y resolucion de entrada de 192 px. No se especifica el numero de capas, canales, parametros totales ni la composicion exacta del conjunto de entrenamiento.

El checkpoint proviene del cuaderno de Kaggle `mahmoud5mansour/dl-final-cnn-lr-1e-4`. No se documenta el uso de tecnicas de aumento de datos, regularizacion adicional, optimizador concreto, ni si se aplico algun esquema de ajuste fino posterior. Tampoco se menciona ninguna innovacion tecnica destacable.

## Capacidades

- Clasificacion de imagenes en 104 clases de flores (conjunto Flowers-104).
- Salida de probabilidades por clase, apta para calcular top-1 y top-5.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No incluye modo de razonamiento (etiquetas think), vision adicional, audio ni otras modalidades.

## Casos de uso

- Clasificacion experimental de flores en proyectos docentes: el modelo sirve como ejemplo de una CNN entrenada desde cero para ilustrar el flujo completo de entrenamiento, evaluacion y publicacion de un checkpoint en Hugging Face.
- Baseline de referencia en investigacion: permite comparar el rendimiento de arquitecturas preentrenadas (por ejemplo, ResNet o ViT con transferencia) frente a un entrenamiento desde cero con los mismos datos.
- Prototipado rapido de pipelines de `image-classification`: al estar etiquetado con el pipeline de Hugging Face, puede cargarse para validar el formato de entrada y salida en una aplicacion de demostracion.
- Deteccion de errores en conjuntos de datos: sus 104 salidas permiten analizar que clases de flores concentran mas confusiones mediante la matriz de confusion.
- Pruebas de infraestructura de inferencia: un modelo pequeno de vision resulta util para verificar despliegues en CPU o GPU sin requerir recursos elevados.
- Filtrado preliminar en catalogos botanicos internos: con un accuracy de 36,93 % y top-5 de 69,50 %, solo es adecuado como sugerencia de candidatos en una revision humana, nunca como decision automatica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test) | 36,93 % |
| Macro F1 (test) | 0,1495 |
| Top-5 accuracy (test) | 69,50 % |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una CNN pequena de estilo VGG con entrada de 192 px, es previsible que quepa en cualquier GPU consumer, aunque no se aporta cifra concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente si, por el tamano reducido del modelo y del repositorio (0,0 GB), aunque no se confirma en la informacion.
- Opciones de despliegue: carga mediante PyTorch y el pipeline `image-classification` de Hugging Face; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una CNN de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl-final-flowers-104-cnn-scratch | no disponible | no aplica | 36,93 % accuracy, 0,1495 macro F1, 69,50 % top-5 | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: 36,93 % de accuracy y 0,1495 de macro F1 sobre 104 clases indican una capacidad de generalizacion limitada; el macro F1 sugiere un fuerte desequilibrio entre clases.
- Entrenado desde inicializacion aleatoria y solo 15 epocas, lo que probablemente limita la calidad de las representaciones aprendidas.
- No se documentan sesgos especificos, pero al entrenarse sobre Flowers-104 puede heredar los sesgos de ese conjunto (condiciones de iluminacion, fondo y especies representadas).
- Riesgo de alucinacion en el sentido de asignar una clase con alta confianza a imagenes que no son flores o de especies no cubiertas.
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero conviene revisar las condiciones del conjunto Flowers-104 para el uso de los datos.
- No apto para produccion sin validacion adicional; se recomienda como baseline o herramienta educativa.
- No se especifica el formato exacto de los pesos ni los requisitos de version de PyTorch, lo que puede complicar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud5Mansour/dl-final-flowers-104-cnn-scratch
- Cuaderno de Kaggle de origen (referenciado en la model card): `mahmoud5mansour/dl-final-cnn-lr-1e-4` (no se proporciona URL directa en la informacion disponible)
