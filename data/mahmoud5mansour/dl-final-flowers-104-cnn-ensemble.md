# Mahmoud5Mansour/dl-final-flowers-104-cnn-ensemble

## Resumen

`dl-final-flowers-104-cnn-ensemble` es un conjunto (ensemble) de clasificación de imágenes floral desarrollado por Mahmoud5Mansour y publicado en Hugging Face. Combina cuatro instancias de una misma CNN pequena, entrenadas de forma independiente con semillas, dropout, tamano de lote y tasa de aprendizaje distintos, cuyas salidas softmax se promedian para producir la prediccion final. El modelo resuelve la tarea de clasificación de 104 especies de flores (dataset Flowers-104) y se distribuye bajo licencia MIT en formato PyTorch.

El interés del repositorio es principalmente académico y de referencia: ilustra una técnica clásica de ensamblado por promedio de probabilidades sobre modelos pequenos, con resultados modestos (44,32 % de accuracy en test, 0,2822 de macro F1 y 75,35 % de top-5) que reflejan la dificultad de la tarea con una arquitectura ligera. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental mas que un modelo listo para producción.

No se dispone de detalles sobre el numero de parametros, la arquitectura exacta de la CNN ni el regimen de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequena (cuatro instancias independientes combinadas por promedio de softmax); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints) |

## Arquitectura y entrenamiento

El modelo es un ensemble de cuatro CNN pequenas entrenadas de forma independiente sobre el dataset Flowers-104. Cada miembro difiere en la semilla de inicializacion, el dropout, el tamano de lote y la tasa de aprendizaje: m1 con semilla 42 (42,97 % de accuracy), m2 con semilla 123 (38,66 %), m3 con semilla 2024 (43,75 %) y m4 con semilla 7 (40,73 %). La prediccion final se obtiene promediando las salidas softmax de los cuatro miembros.

Los checkpoints provienen del notebook de Kaggle `mahmoud5mansour/dl-final-cnn-ensemble-flowers`. No se documenta el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales mas alla del dropout. El rendimiento del ensemble en test es de 44,32 % de accuracy, 0,2822 de macro F1 y 75,35 % de top-5.

## Capacidades

- Clasificacion de imagenes en 104 clases de flores (dataset Flowers-104).
- Salida de probabilidades softmax por clase, promediadas entre los cuatro miembros del ensemble.
- Capacidad de ranking top-5 (75,35 % en test), util para recuperacion de candidatos.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking), vision generativa ni audio.

## Casos de uso

- Clasificacion botanica en aplicaciones educativas: el modelo puede etiquetar fotografias de flores entre 104 especies, y su top-5 permite mostrar al usuario las cinco especies mas probables cuando la confianza es baja.
- Prototipado de pipelines de vision por computador: sirve como referencia para comparar tecnicas de ensamblado por promedio de softmax frente a modelos individuales en tareas de clasificacion fina.
- Filtrado preliminar en catalogos de imagenes: con un 75,35 % de top-5, puede actuar como primera etapa para reducir el espacio de busqueda antes de un clasificador mas costoso.
- Investigacion sobre robustez de ensembles: permite estudiar el efecto de variar semillas, dropout y tasas de aprendizaje en el rendimiento de CNNs pequenas.
- Material docente sobre aprendizaje profundo: los cuatro checkpoints y sus metricas individuales facilitan explicar la varianza entre entrenamientos y el beneficio del ensamblado.
- Baseline en competiciones de Kaggle sobre Flowers-104: reproduce el notebook de origen y sirve como punto de partida para mejoras con arquitecturas mayores o transferencia de aprendizaje.

## Benchmarks y rendimiento

| Metrica | Ensemble | m1 (seed 42) | m2 (seed 123) | m3 (seed 2024) | m4 (seed 7) |
|---|---|---|---|---|---|
| Accuracy | 44,32 % | 42,97 % | 38,66 % | 43,75 % | 40,73 % |
| Macro F1 | 0,2822 | no disponible | no disponible | no disponible | no disponible |
| Top-5 accuracy | 75,35 % | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de una CNN pequena, es previsible que quepa en cualquier GPU consumer, pero no se documenta el tamano de los checkpoints.
- GPU recomendadas: no disponible. Por el tamano reducido de la arquitectura, es razonable esperar ejecucion en GPUs consumer como RTX 3060 o superiores, aunque no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente si, dado que el repositorio ocupa 0,0 GB y la CNN es pequena; no confirmado en la informacion disponible.
- Opciones de despliegue: PyTorch (formato nativo de los checkpoints). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl-final-flowers-104-cnn-ensemble | no disponible | no aplica | 44,32 % accuracy, 0,2822 macro F1, 75,35 % top-5 | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: 44,32 % de accuracy y 0,2822 de macro F1 indican que el modelo comete errores frecuentes en la clasificacion de 104 clases; el top-5 (75,35 %) es mas util que la prediccion top-1.
- Sesgos conocidos: no disponible; no se documenta el balance de clases ni la composicion del dataset Flowers-104 utilizado.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases visualmente similares.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveat para produccion: el repositorio no registra descargas ni likes y no incluye documentacion sobre preprocesado de entrada, normalizacion ni resolucion de imagen esperada, lo que dificulta su integracion directa sin revisar el notebook de origen.
- El tamano del repo es 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que son muy pequenos; conviene verificar la integridad de los checkpoints antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud5Mansour/dl-final-flowers-104-cnn-ensemble
- Notebook de Kaggle de origen: `mahmoud5mansour/dl-final-cnn-ensemble-flowers` (referenciado en la model card; no se proporciona URL directa)
- Dataset Flowers-104: no se proporciona enlace en la informacion disponible
