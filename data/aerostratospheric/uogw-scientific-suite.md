# aerostratospheric/uogw-scientific-suite

## Resumen

UOGW Scientific Suite es un conjunto de modelos de clasificacion tabular empaquetados con scikit-learn y serializados en joblib, publicado por Aerostratospheric (Midwest Stratospheric Data Systems), una organizacion sin animo de lucro de Illinois. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de machine learning clasico orientado a la deteccion de anomalias atmosfericas y al calculo de indices como el heat index a partir de datos tabulares de la familia UOGW (Unified Open Global Weather) y del archivo historico de anomalias GIR.

El repositorio se reentrena automaticamente mediante GitHub Actions a partir del paquete UOGW en vivo y del archivo historico de anomalias, con la ultima marca temporal de entrenamiento registrada el 13 de diciembre de 2026. El paquete ocupa aproximadamente 0,3 GB y se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribucion.

Su relevancia es acotada y muy especifica: sirve como herramienta de cribado (screening) para investigacion atmosferica, no como producto oficial de prediccion o alerta meteorologica. No dispone de benchmarks publicos en la informacion disponible, cero descargas y un unico like, lo que indica un artefacto de nicho en fase temprana de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Machine learning clasico sobre scikit-learn (pipeline serializado con joblib); algoritmo concreto no disponible |
| Parametros totales | No aplica (modelo tabular, no neuronal); no disponible el numero de estimadores o arboles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial); numero y tipo de features no disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos en formatos cuantizables tipo GGUF o safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (serializacion de scikit-learn); repo de 0,3 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Por la libreria declarada (sklearn) y el pipeline (tabular-classification), se trata de un estimador de scikit-learn o un Pipeline/ColumnTransformer serializado con joblib, probablemente orientado a clasificacion de anomalias atmosfericas y a la derivacion de indices termicos. No se especifica si emplea arboles (RandomForest, GradientBoosting), modelos lineales u otro estimador, ni el numero de features de entrada.

El entrenamiento es automatico y recurrente: GitHub Actions reentrena el modelo a partir del paquete UOGW en vivo y del archivo historico de anomalias de GIR. Los datasets declarados son `aerostratospheric/uogw` y `aerostratospheric/gir`. No se documenta el volumen de tokens (no aplica), el numero de muestras, la composicion del dataset, ni si hubo validacion cruzada, calibracion o ajuste de hiperparametros. La model card remite a `metrics.json` para las puntuaciones de holdout mas recientes, pero dichas metricas no se incluyen en la informacion proporcionada.

## Capacidades

- Clasificacion tabular de registros atmosfericos, orientada a la deteccion de anomalias.
- Calculo o clasificacion relacionada con el heat index y variables termicas.
- Procesamiento de datos meteorologicos estructurados de la familia UOGW y del archivo GIR.
- Reentrenamiento automatizado periodico (daily retrain) mediante CI/CD con GitHub Actions.
- Integracion directa en entornos Python mediante scikit-learn y joblib.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no aplica generacion de texto.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Cribado de anomalias atmosfericas en investigacion: el modelo clasifica registros tabulares de la red UOGW para senalar observaciones atipicas antes de un analisis manual, gracias a su integracion directa con el pipeline de datos de origen.
- Precalculo de indices termicos: se puede invocar en un pipeline de Python para derivar heat index u otros indices a partir de estaciones meteorologicas, sustituyendo calculos manuales por un estimador entrenado.
- Monitorizacion de series historicas GIR: al estar entrenado con el archivo historico de anomalias, permite etiquetar nuevos registros contra el patron historico y detectar desviaciones.
- Validacion de calidad de datos meteorologicos: como clasificador tabular, puede marcar registros sospechosos (saltos, valores fuera de rango) antes de ingerirlos en bases de datos operativas.
- Prototipado rapido en cuadernos de investigacion: al ser un artefacto joblib de scikit-learn, se carga con `joblib.load` en cualquier entorno Python con sklearn, sin necesidad de GPU ni infraestructura de inferencia especializada.
- Integracion en pipelines de CI/CD cientificos: el reentrenamiento automatico diario permite que un sistema de investigacion consuma siempre la version mas reciente del modelo sin intervencion manual.
- Docencia y reproducibilidad: sirve como ejemplo de ciclo de vida completo (datos, entrenamiento automatico, publicacion en Hugging Face) para cursos de ciencia de datos aplicada a meteorologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `metrics.json` con las puntuaciones de holdout, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en CPU convencional; el limite practico es la RAM necesaria para cargar el artefacto joblib (repo de 0,3 GB, por lo que la huella en memoria sera del orden de cientos de MB).
- Opciones de despliegue: carga directa con `joblib.load` en Python; integracion en servicios FastAPI, Flask o scripts por lotes; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible; dependera del estimador concreto y del tamano del lote de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificacion tabular atmosferica empaquetada en scikit-learn) con los que contrastar parametros, contexto, rendimiento o licencia. El modelo hermano `aerostratospheric/gir-open-tier-suite` del mismo autor podria servir como referencia interna, pero no se dispone de sus especificaciones.

## Limitaciones y advertencias

- La model card declara explicitamente que es "research screening only": no es un producto oficial de prediccion ni de alerta meteorologica y no debe usarse para decisiones operativas o de seguridad.
- No se documenta el algoritmo interno, el numero de features ni las metricas de holdout, lo que dificulta evaluar su calidad antes de usarlo.
- Riesgo de sesgo derivado de los datos de entrenamiento (UOGW y GIR), cuya composicion y cobertura geografica no se detallan; podria no generalizar fuera de las regiones cubiertas.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas o sobreconfiadas en registros fuera de distribucion.
- Solo se declara soporte de ingles; la entrada es tabular, por lo que la limitacion linguistica afecta a la documentacion y etiquetas, no a la inferencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a Aerostratospheric; es necesario citar la fuente y no eliminar los avisos de credito.
- El reentrenamiento automatico diario implica que el comportamiento del modelo puede cambiar entre versiones sin un versionado semantico explicito; conviene fijar una revision concreta en produccion.
- Repositorio con cero descargas y un unico like: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Modelo hermano: https://huggingface.co/aerostratospheric/gir-open-tier-suite
- Repositorio GitHub: https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Organizacion en GitHub: https://github.com/Midwest-Stratospheric
- Organizacion en Hugging Face: https://huggingface.co/aerostratospheric
- Web de Aerostratospheric: https://www.midwestsds.com/
- Sobre la organizacion: https://midwestsds.com/about.html
- xDataHub: https://midwestsds.com/msds-data-hub.html
- Pagina Defense GIR: https://midwestsds.com/aerostratospheric-defense-gir.html
- Contacto: https://midwestsds.com/contact/
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Dataset GIR: https://huggingface.co/datasets/aerostratospheric/gir
