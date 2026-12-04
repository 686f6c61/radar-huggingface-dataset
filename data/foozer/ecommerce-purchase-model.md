# Foozer/ecommerce-purchase-model

## Resumen

`Foozer/ecommerce-purchase-model` es un artefacto publicado en Hugging Face que contiene un *model bundle* serializado con `joblib` para predecir si una sesión de visitante en una tienda en línea terminará en compra. No se trata de un modelo de lenguaje ni de una red neuronal profunda: la model card describe un clasificador de tipo Random Forest entrenado con scikit-learn 1.6.1, acompañado de un escalador ajustado, metadatos de features, opciones de categorías y valores por defecto de entrada. El repositorio incluye además una aplicación local Gradio (en formato `.py` y `.ipynb`) que sirve de interfaz para introducir los valores de la sesión y obtener la predicción con sus probabilidades.

El interés del artefacto es, por tanto, práctico y educativo: ejemplifica el empaquetado y despliegue local de un modelo tabular clásico dentro de una interfaz Gradio, más que una contribución algorítmica. El autor advierte explícitamente de que el flujo de entrenamiento original puede presentar fuga de datos (*data leakage*), por lo que las métricas no deben tomarse como resultados finales sin reentrenar con preprocesamiento y evaluación seguros frente a fuga.

El modelo no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face, el repositorio ocupa 0.0 GB y no registra descargas ni *likes* en el momento de la consulta. La fecha de creación y actualización indicada es 2026-12-04.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) sobre features tabulares de sesión |
| Parámetros totales | no disponible (no aplica; modelo de árboles) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`models/model_bundle.joblib`), exportado con scikit-learn 1.6.1 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificar un Random Forest empaquetado junto con un escalador ajustado (*fitted scaler*), metadatos de features ordenadas, columnas numéricas, categorías de mes y tipo de visitante, y valores por defecto de entrada. El *bundle* es autocontenido: la aplicación espera encontrar el modelo, el escalador y la lista ordenada de features en un único archivo `joblib`, de modo que la inferencia reproduce exactamente el preprocesamiento del entrenamiento.

No se especifican en la información disponible el número de árboles, la profundidad máxima, el criterio de división, el volumen del dataset de entrenamiento, la composición de variables ni si hubo validación cruzada. El autor advierte de que el flujo de entrenamiento original puede tener problemas de fuga de datos y recomienda reentrenar con preprocesamiento y evaluación seguros antes de usar las métricas como resultado definitivo. La compatibilidad de carga está ligada a scikit-learn 1.6.1: versiones distintas pueden emitir avisos y `joblib` no garantiza compatibilidad entre versiones.

## Capacidades

- Clasificación binaria de sesiones de comercio electrónico en compra / no compra.
- Estimación de probabilidad de compra y de no compra para cada instancia introducida.
- Interfaz Gradio local con controles generados a partir de los metadatos del *bundle* (features numéricas, mes, tipo de visitante).
- Visualización comparativa de las probabilidades predichas mediante gráfico.
- Ejecución como script independiente (`Ecommerce_Local_Gradio_App.py`) o como cuaderno Jupyter (`Ecommerce_Local_Gradio_App.ipynb`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular.

## Casos de uso

- **Priorización de sesiones en tiempo real**: integrar el *bundle* en un servicio interno que reciba las features de la sesión y devuelva la probabilidad de compra para ordenar la cola de atención o de remarketing. Es adecuado por su bajo coste computacional y su naturaleza determinista.
- **Análisis exploratorio en cuadernos**: cargar el `.ipynb` para reproducir el flujo de inferencia sobre lotes de sesiones históricas y comparar la distribución de probabilidades con la tasa real de conversión.
- **Prototipado de interfaces de scoring**: usar la app Gradio como maqueta para que equipos de negocio introduzcan valores de sesión y vean la predicción sin escribir código, antes de construir una API definitiva.
- **Docencia y demostración de MLOps básico**: el proyecto ilustra el empaquetado de modelo + escalador + metadatos en un único artefacto `joblib` y su consumo desde una interfaz local, útil como ejemplo formativo.
- **Validación de pipelines de features**: comprobar que las features ordenadas y los valores por defecto del *bundle* coinciden con los del sistema de producción antes de promover el modelo.
- **Pruebas de compatibilidad de versiones**: verificar en un entorno controlado si el *bundle* exportado con scikit-learn 1.6.1 carga sin avisos en la versión activa, como paso previo a un reentrenamiento.
- **Simulación de escenarios what-if**: modificar el mes o el tipo de visitante en la interfaz para observar cómo cambia la probabilidad estimada, con la advertencia de que el modelo no establece causalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de accuracy, precision, recall, F1, AUC ni matrices de confusión, y advierte de que las métricas del entrenamiento original podrían estar contaminadas por fuga de datos.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo es un Random Forest tabular y se ejecuta en CPU.
- **GPU recomendadas**: ninguna; no requiere aceleración por GPU.
- **Consumer GPU**: irrelevante para la inferencia; cualquier CPU moderna es suficiente.
- **Memoria RAM**: no disponible en la información; depende del tamaño del *bundle* (el repositorio ocupa 0.0 GB, lo que sugiere un artefacto pequeño).
- **Opciones de despliegue**: ejecución local con Python y Gradio (`python Ecommerce_Local_Gradio_App.py`), o carga directa del `joblib` desde cualquier script Python con scikit-learn 1.6.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles; al ser un Random Forest sobre features tabulares, se espera latencia de milisegundos por instancia en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores tabulares de predicción de compra) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- **Fuga de datos**: el autor señala que el flujo de entrenamiento original puede presentar *data leakage*; las métricas no deben considerarse definitivas sin reentrenamiento y evaluación seguros.
- **Sin licencia declarada**: no se especifica licencia en los metadatos de Hugging Face, lo que impide confirmar si el uso comercial está permitido. Conviene contactar con el autor antes de cualquier uso en producción.
- **Compatibilidad de versiones**: el *bundle* se exportó con scikit-learn 1.6.1; cargarlo con otra versión puede generar avisos y `joblib` no garantiza compatibilidad entre versiones.
- **Ausencia de métricas**: no hay benchmarks ni métricas publicadas, por lo que no es posible evaluar su calidad predictiva a priori.
- **No causal**: la model card advierte de que las estimaciones no garantizan resultados y que modificar un atributo de la sesión no implica causalmente una compra.
- **Ámbito limitado**: es un clasificador tabular específico de un dataset de e-commerce no documentado; no generaliza a otros dominios ni tareas.
- **Sin soporte multilingüe ni de texto**: no procesa lenguaje natural; los idiomas y el pipeline no están declarados.
- **Artefacto sin mantenimiento aparente**: 0 descargas y 0 *likes* en el momento de la consulta; no hay evidencia de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/Foozer/ecommerce-purchase-model
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
