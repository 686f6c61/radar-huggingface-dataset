# nadijfer/RF-Leaf-Freshness

## Resumen

RF-Leaf-Freshness es un clasificador de bosque aleatorio (Random Forest) desarrollado por nadijfer para la clasificación del estado fisiológico de hojas de plantas en tres clases: sana (Sehat), amarilleando (Menguning) y seca (Kering). Se trata de un proyecto académico de la asignatura de Procesamiento Digital de Imágenes y Visión por Computador (PCD-CV / CIF61339) de la Facultad de Ciencias de la Computación de la Universitas Brawijaya (Indonesia), entrenado con un conjunto de datos propio recogido en el campus.

El modelo no es una red neuronal profunda, sino un pipeline clásico de scikit-learn que combina un preprocesamiento de imagen específico (escalado por relación de aspecto, corrección gamma adaptativa, filtro bilateral, CLAHE y segmentación Otsu) con la extracción de 28 características hechas a mano: 12 de color en espacios HSV y CIE-LAB y 16 de textura mediante GLCM y LBP. Sobre esas características se entrena un Random Forest de 300 árboles con profundidad máxima 6.

Su relevancia es limitada pero ilustrativa: demuestra que un enfoque clásico de visión por computador con ingeniería de características puede alcanzar un F1 macro del 92,70 % en una tarea de clasificación de hojas, con una latencia de inferencia de aproximadamente 0,93 ms por imagen, lo que lo hace extremadamente ligero y desplegable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn Pipeline) con extracción de características clásica |
| Parametros totales | No disponible (no es una red neuronal; 300 árboles, profundidad máxima 6) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación tabular, no generativo) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, id (etiquetas de clase en indonesio: Sehat, Menguning, Kering) |
| Licencia | MIT |
| Formato de pesos | Bundle `.pkl` (joblib) que contiene el pipeline y metadatos; incluye script `inference.py` |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de visión por computador clásico en dos etapas. La primera etapa es el preprocesamiento de imagen (versión `v2` del pipeline PCD): redimensionado manteniendo relación de aspecto con lado largo de 800 píxeles, corrección gamma adaptativa basada en luminancia L* con objetivo 0,716, filtro bilateral, ecualización adaptativa de histograma con límites de contraste (CLAHE) y segmentación de región de interés mediante umbralización de Otsu. La segunda etapa extrae 28 características por imagen: 12 de color (espacios HSV y CIE-LAB) y 16 de textura (matriz de coocurrencia de niveles de gris, GLCM, y patrones binarios locales, LBP).

Sobre ese vector de 28 características se entrena un Random Forest con hiperparámetros consensuados: `n_estimators=300`, `max_depth=6`, `max_features='sqrt'` y `min_samples_leaf=2`. El conjunto de entrenamiento final consta de 619 imágenes preprocesadas con el pipeline `v2`, derivadas de 127 fotos primarias tomadas en el campus de la UB. La evaluación se realizó con validación cruzada anidada de 5 pliegues estratificada por grupo (`StratifiedGroupKFold` con `groups=parent_id`) para evitar fuga de datos entre imágenes derivadas de la misma foto original. No se menciona uso de RLHF, DPO ni técnicas de aprendizaje profundo.

## Capacidades

- Clasificación de imágenes de hojas en tres estados fisiológicos: Sehat (sana), Menguning (amarilleando) y Kering (seca).
- Salida de probabilidades por clase mediante `predict_proba`, además de la etiqueta predicha.
- Extracción automática de características de color (HSV, CIE-LAB) y textura (GLCM, LBP) integrada en el pipeline de inferencia.
- Preprocesamiento de imagen incluido en el flujo de inferencia (redimensionado, gamma adaptativa, filtro bilateral, CLAHE, segmentación Otsu).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No tiene capacidades multilingües más allá de las etiquetas de clase en indonesio e inglés.
- No dispone de modo de razonamiento ni capacidades de visión general: solo clasificación de hojas.

## Casos de uso

- Monitorización agrícola automatizada: el modelo puede clasificarse hojas capturadas por cámaras en campo para detectar signos tempranos de amarilleamiento o sequedad, gracias a su latencia de ~0,93 ms por imagen y a su bajo coste computacional.
- Sistemas de riego y fertilización inteligentes: integrado en un pipeline de visión que analiza hojas periódicamente, permite activar alertas cuando aumenta la proporción de hojas en estado Menguning o Kering.
- Aplicaciones móviles de jardinería: al ser un modelo de menos de 1 MB y con inferencia en milisegundos, puede ejecutarse en dispositivos de gama baja o en el navegador tras extraer las características.
- Control de calidad en viveros: clasificación rápida de lotes de plantas para separar ejemplares sanos de los que presentan estrés hídrico o nutricional.
- Investigación académica en visión clásica: sirve como línea base reproducible para comparar enfoques de características hechas a mano frente a redes neuronales convolucionales en tareas de clasificación de hojas.
- Docencia en procesamiento digital de imágenes: el pipeline completo (preprocesamiento, extracción de características, clasificación) es un ejemplo didáctico de un flujo clásico de visión por computador con validación anti-fuga.
- Sistemas embebidos de bajo consumo: al no requerir GPU, puede desplegarse en Raspberry Pi o microcontroladores con Python para monitorización continua en invernaderos.

## Benchmarks y rendimiento

Resultados publicados en la model card, obtenidos mediante validación cruzada anidada de 5 pliegues estratificada por grupo (`StratifiedGroupKFold` con `groups=parent_id`):

| Metrica | Valor |
|---|---|
| Macro F1-Score | 92,70 ± 4,70 % |
| Accuracy | 92,89 ± 4,57 % |
| Latencia de inferencia | ~0,93 ms / imagen |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un Random Forest de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Opciones de despliegue: ejecución directa con Python y scikit-learn 1.6.1, joblib, OpenCV, scikit-image y numpy; el bundle `.pkl` se descarga desde Hugging Face con `huggingface_hub`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: ~0,93 ms por imagen en inferencia; el throughput depende del hardware de CPU y del coste del preprocesamiento de imagen (OpenCV), que no se detalla en la model card.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos en la información proporcionada. Como referencia cualitativa, el enfoque es comparable a otros clasificadores clásicos de características hechas a mano (SVM, k-NN, Gradient Boosting) sobre características de color y textura, pero no hay datos de rendimiento de esos alternativas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-Leaf-Freshness | 300 árboles, profundidad 6 | No aplica | F1 macro 92,70 % | MIT | Hugging Face |
| Alternativas clásicas (SVM, k-NN) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto de entrenamiento procede exclusivamente del campus de la Universitas Brawijaya (127 fotos primarias, 619 imágenes preprocesadas), por lo que el modelo puede no generalizar a otras especies de plantas, condiciones de iluminación o entornos distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución (hojas de otras especies, fondos complejos, iluminación atípica).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las etiquetas de clase están en indonesio (Sehat, Menguning, Kering) y la documentación en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo depende de un pipeline de preprocesamiento específico (versión `v2`) y de la extracción exacta de 28 características; cualquier cambio en el preprocesamiento o en el orden de las características puede degradar el rendimiento. La versión de scikit-learn está fijada a 1.6.1, lo que puede causar incompatibilidades con versiones distintas. El tamaño del conjunto de datos es reducido y la varianza del F1 (±4,70 %) es considerable, lo que sugiere cierta inestabilidad entre pliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadijfer/RF-Leaf-Freshness
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
