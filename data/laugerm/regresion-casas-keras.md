# LaugerM/regresion-casas-keras

## Resumen

`LaugerM/regresion-casas-keras` es un modelo de regresion tabular de caracter pedagogico publicado en Hugging Face por el usuario LaugerM, en el marco del Seminario de Actualizacion del IFTS N.º 18 (docente: Cynthia M. Villagra). No es un modelo de lenguaje ni una red neuronal profunda: es un perceptron de una sola capa (`Dense(1)`) precedido de una capa de normalizacion, es decir, una regresion lineal multiple implementada con Keras 3. Su proposito es demostrar el flujo completo de entrenamiento y exportacion en formato nativo `.keras`.

El modelo predice el precio de una vivienda (en miles de US$) a partir de tres variables de entrada: superficie en metros cuadrados (`m2`, entre 35 y 120), presencia de balcon (`balcon`, 0 o 1) y presencia de ascensor (`ascensor`, 0 o 1). Se entrena sobre un dataset sintetico de 200 registros (160 de entrenamiento, 40 de evaluacion) generado con semilla fija en el script `train.py`.

Su relevancia es exclusivamente didactica: sirve como referencia minima reproducible para comparar la misma tarea resuelta con Keras, scikit-learn y PyTorch, y para ilustrar como la capa `Normalization` de Keras absorbe la media y el desvio de los datos dentro del propio artefacto `model.keras`, evitando tener que normalizar manualmente en inferencia. No debe confundirse con un modelo generativo ni usarse fuera del aula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Sequential` con capa `Normalization` + capa `Dense(1)` (regresion lineal multiple) |
| Parametros totales | 3 pesos + 1 bias (4 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (no se documentan; el modelo es de precision completa) |
| Idiomas soportados | es (documentacion y model card en castellano; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.keras` (formato nativo de Keras 3; incluye arquitectura, pesos, normalizacion y configuracion de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es un `Sequential` de Keras 3 compuesto por una capa `Normalization` seguida de una capa `Dense(1)`. La capa de normalizacion se ajusta con `adapt()` sobre los datos de entrenamiento y aprende la media y el desvio tipico de cada una de las tres variables de entrada; al formar parte del grafo del modelo, esos estadisticos quedan serializados dentro de `model.keras`. La capa `Dense(1)` aplica una combinacion lineal de las entradas normalizadas, resultando en tres pesos y un bias.

El entrenamiento es supervisado, con funcion de perdida de error cuadratico medio (`mse`), optimizador SGD con tasa de aprendizaje 0,1 y 200 epocas. El backend utilizado es PyTorch, aunque el modelo tambien funciona con TensorFlow. No se emplean tecnicas de RLHF, DPO ni decodificacion especulativa, por tratarse de un problema de regresion y no de generacion de texto. El dataset es sintetico, generado con semilla fija en `train.py`, con 200 registros de los cuales 160 se destinan a entrenamiento y 40 a evaluacion.

## Capacidades

- Regresion tabular sobre tres variables de entrada (`m2`, `balcon`, `ascensor`) para producir un unico valor continuo (`precio` en miles de US$).
- Normalizacion integrada: la capa `Normalization` permite pasar datos en bruto sin preprocesar manualmente.
- Exportacion en formato nativo `.keras`, que empaqueta arquitectura, pesos, normalizacion y configuracion de entrenamiento en un solo archivo.
- Compatibilidad con backend PyTorch y TensorFlow bajo Keras 3.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de regresion lineal con Keras: el modelo sirve como ejemplo minimo reproducible para explicar el ciclo `adapt()` -> `fit()` -> `save()` -> `load_model()` en un curso introductorio de machine learning.
- Comparativa entre frameworks: al resolver la misma tarea que los ejemplos de scikit-learn y PyTorch, permite contrastar como cada libreria gestiona la normalizacion (integrada en Keras frente a guardada aparte en PyTorch).
- Prueba de infraestructura de serializacion: util para verificar que un entorno con Keras 3 (backend PyTorch o TensorFlow) puede cargar y ejecutar un `.keras` sin dependencias adicionales.
- Referencia de pipeline tabular end-to-end: `train.py` y `predict.py` documentan el flujo completo desde la generacion de datos sinteticos hasta la inferencia, reutilizable como plantilla para problemas de regresion mas complejos.
- Validacion de entornos docentes: dado su tamano minimo (4 parametros), se ejecuta en cualquier CPU sin GPU, lo que lo hace adecuado para aulas con hardware limitado.
- Ejemplo de licencia permisiva: al estar bajo MIT, puede copiarse y modificarse libremente en materiales de formacion o repositorios de ejercicios.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de evaluacion de 40 casas no vistas durante el entrenamiento:

| Metrica | Resultado |
|---|---|
| MAE | 3,10 miles de US$ |
| R² | 0,989 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje y esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo cabe en CPU y no requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, en cualquiera, aunque no es necesario.
- Opciones de despliegue: Keras 3 con backend PyTorch o TensorFlow; carga mediante `keras.saving.load_model("model.keras")`. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo (4 parametros) la inferencia es del orden de microsegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LaugerM/regresion-casas-keras` | 4 (3 pesos + bias) | no aplica | MAE 3,10; R² 0,989 (40 muestras) | MIT | Hugging Face |
| Ejemplo de regresion con scikit-learn (misma tarea) | no disponible | no aplica | no disponible | no disponible | Referenciado en la model card, sin enlace |
| Ejemplo de regresion con PyTorch (misma tarea) | no disponible | no aplica | no disponible | no disponible | Referenciado en la model card, sin enlace |

Los dos ejemplos alternativos se mencionan en la model card como equivalentes funcionales, pero no se proporcionan enlaces, identificadores ni metricas comparables. No se dispone de datos suficientes para una comparativa cuantitativa con modelos publicos de regresion tabular.

## Limitaciones y advertencias

- Fines exclusivamente educativos: los datos son sinteticos y no representan precios reales de vivienda.
- Dominio restringido: solo conoce casas de 35 a 120 m²; extrapolar fuera de ese rango produce predicciones sin garantia.
- Orden de columnas obligatorio: la entrada debe ser `[m2, balcon, ascensor]`; el modelo recibe un array, no una tabla con nombres de columnas.
- Dependencia de version: requiere Keras 3; el formato `.keras` no se abre con TensorFlow/Keras 2.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de sobreajuste conceptual si se usa como referencia para problemas con mas variables o relaciones no lineales.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el uso en produccion con datos reales requeriria reentrenamiento con datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaugerM/regresion-casas-keras
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
