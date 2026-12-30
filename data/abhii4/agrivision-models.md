# abhii4/AgriVision-Models

## Resumen
AgriVision-Models es un repositorio de artefactos entrenados publicado por el usuario abhii4 (Abhi) que da soporte a AgriVision, una aplicación web de predicción agrícola. No es un modelo de lenguaje, sino un conjunto de dos modelos de clasificación: un Random Forest para predicción de enfermedades de cultivos a partir de variables ambientales (suelo, meteorología y tipo de cultivo) y una red neuronal convolucional (CNN) para clasificación de enfermedades a partir de imágenes de hojas. El repositorio usa la librería Keras y almacena los artefactos en TensorFlow/Keras, Scikit-learn y Joblib.

El modelo resuelve un problema acotado: proporcionar predicciones de salud de cultivos en un backend Flask que descarga los artefactos desde Hugging Face en tiempo de ejecución. La relevancia es limitada y de nicho: se trata de un proyecto experimental o educativo con 62 descargas y 0 likes, sin model card técnica extensa, sin idiomas declarados y sin benchmarks publicados. El repositorio ocupa 1,0 GB, lo que sugiere pesos de CNN y artefactos auxiliares.

La ficha describe los dos componentes tal como aparecen en la model card del autor. Todos los datos no mencionados explícitamente se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos modelos: Random Forest (clasificación multiclase tabular) y CNN (clasificación de imágenes) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Keras/TensorFlow, Scikit-learn y Joblib (artefactos del repositorio) |

## Arquitectura y entrenamiento
El componente ambiental es un Random Forest de Scikit-learn para clasificación multiclase que recibe 19 características: nitrógeno, fósforo y potasio; pH y temperatura del suelo; humedad y lluvia; temperatura, humedad, nubosidad, velocidad del viento, lluvia acumulada y varianza de temperatura; y variables indicadoras de cultivo (maíz, patata, arroz, caña de azúcar, tomate y trigo). La salida es la enfermedad predicha y una puntuación de confianza.

El componente de imágenes es una CNN entrenada para clasificar imágenes de hojas de cultivo y devolver la categoría de enfermedad y una puntuación de confianza. La model card no detalla la arquitectura concreta (capas, bloques convolucionales, número de clases), el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas como aumento de datos, regularización o ajuste fino. No se menciona RLHF, DPO ni entrenamiento por refuerzo, lo cual es coherente con la naturaleza de clasificación de estos modelos. El backend integrado en Flask realiza la carga del modelo, el preprocesamiento de entradas y la generación de respuestas de predicción.

## Capacidades
- Predicción de enfermedades de cultivos a partir de 19 variables ambientales (suelo, meteorología y tipo de cultivo).
- Clasificación de enfermedades en imágenes de hojas de cultivo mediante CNN.
- Salida con categoría de enfermedad y puntuación de confianza en ambos modelos.
- Integración con un backend Flask que descarga los artefactos desde Hugging Face en tiempo de ejecución.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión más allá de la clasificación de hojas.

## Casos de uso
- Asistencia agronómica en aplicaciones web: el backend recibe datos de suelo y meteorología y devuelve una predicción de enfermedad con confianza, útil para avisos tempranos en explotaciones agrícolas.
- Diagnóstico de hojas mediante fotografía: un agricultor sube una imagen de hoja y el modelo CNN devuelve la categoría de enfermedad y la confianza, como apoyo en aplicaciones móviles o web.
- Monitorización de parcelas con datos meteorológicos: integrando las 19 variables en un pipeline periódico se pueden generar alertas de riesgo de enfermedad por cultivo.
- Proyectos educativos y de investigación: sirve como base reproducible para estudiar clasificación tabular y de imágenes en el dominio agrícola.
- Prototipos de agricultura de precisión: permite construir una API Flask que combine ambos modelos para ofrecer una evaluación rápida del estado del cultivo.
- Sistemas de recomendación de tratamiento preliminar: la puntuación de confianza ayuda a priorizar inspecciones presenciales por parte de expertos agrícolas.
- Integración en pipelines de datos agrarios: los artefactos Joblib/Keras se pueden cargar en scripts de análisis para clasificar registros históricos de suelo y clima.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1, matriz de confusión ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB, por lo que la CNN y los artefactos pueden cargarse en memoria de CPU o en GPU consumer con varios GB de VRAM.
- GPU recomendadas: no disponible; por el tamaño del repositorio es probable que funcione en GPUs consumer como RTX 3060/4090, aunque no se documenta.
- Cabida en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, pero no se especifica.
- Opciones de despliegue: backend Flask con TensorFlow/Keras, Scikit-learn y Joblib; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriVision-Models | Random Forest + CNN | no disponible | no aplica | MIT | Hugging Face, 62 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias
- La model card indica explícitamente que las predicciones son estimaciones generadas por IA y no deben considerarse diagnósticos agrícolas confirmados.
- La precisión puede variar según la calidad de la entrada, las limitaciones del dataset, las condiciones ambientales y las variedades de cultivo.
- No se documentan sesgos conocidos, pero al no haber benchmarks ni detalles del dataset no es posible evaluar su robustez.
- No se declaran idiomas soportados; el modelo no es lingüístico y su salida depende de la implementación del backend.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas con confianza sobreestimada.
- Restricciones de licencia: MIT permite uso comercial, pero la model card recomienda consultar a expertos agrícolas antes de tomar decisiones de tratamiento.
- El proyecto tiene un único autor, pocas descargas y no presenta una documentación técnica exhaustiva, lo que limita su madurez para producción.

## Enlaces
- Hugging Face: https://huggingface.co/abhii4/AgriVision-Models
- Repositorio GitHub: https://github.com/abhii-4/AgriVision
- Aplicación en vivo: https://agrivisionagriculture.vercel.app
- Backend API: https://agrivision-backend-3lyu.onrender.com
