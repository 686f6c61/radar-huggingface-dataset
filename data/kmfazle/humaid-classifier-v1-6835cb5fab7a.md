# kmfazle/humaid-classifier-v1-6835cb5fab7a

## Resumen

HumAID Classifier v1 es un clasificador de texto basado en TF-IDF y regresion logistica, empaquetado con scikit-learn y publicado en Hugging Face por el usuario kmfazle. Su proposito es la clasificacion de mensajes relacionados con desastres naturales, entrenado sobre el conjunto de datos HumAID (QCRI/HumAID-all) en su revision `93470f414471ae7464f4080b8a5a2b4f0f3226f5`.

El modelo se presenta como una linea base ("baseline") para practicas de investigacion no comercial en el ambito de respuesta a desastres. No es un modelo de lenguaje generativo ni una red neuronal profunda: es un pipeline clasico de procesamiento de lenguaje natural con extraccion de caracteristicas TF-IDF seguida de una regresion logistica multiclase. Con 1000 ejemplos de entrenamiento y 7788 de validacion, alcanza una precision de validacion de 0,5661 y un F1 macro de 0,5227.

Su relevancia radica en su simplicidad y bajo coste computacional: puede ejecutarse en CPU sin GPU y sirve como referencia reproducible para comparar modelos mas complejos en tareas de clasificacion de desastres. El autor lo restringe explicitamente a investigacion privada no comercial y advierte de que no debe usarse como unica base para decisiones de respuesta a emergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (etiqueta de uso: investigacion no comercial) |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque clasico de aprendizaje automatico supervisado: extraccion de caracteristicas mediante TF-IDF sobre el texto de entrada y clasificacion con regresion logistica. La libreria declarada es scikit-learn y el artefacto se serializa en formato joblib, lo que implica que no contiene pesos neuronales ni requiere frameworks de inferencia como PyTorch o TensorFlow.

El entrenamiento se realizo sobre el conjunto HumAID (QCRI/HumAID-all) tras un proceso de limpieza que elimino registros vacios, duplicados exactos y etiquetas conflictivas. Se muestrearon hasta 100 ejemplos por categoria con semilla 42, resultando en 1000 ejemplos de entrenamiento. La validacion consta de 7788 ejemplos y excluye solapamiento exacto de texto con el conjunto de entrenamiento; el split de test no fue modificado. El autor advierte de que pueden permanecer tweets casi duplicados y errores de anotacion en los datos.

## Capacidades

- Clasificacion de texto en categorias relacionadas con desastres naturales (etiquetado multiclase).
- Procesamiento de mensajes cortos, tipicamente tweets, gracias a la representacion TF-IDF.
- Inferencia en CPU sin necesidad de GPU.
- Ejecucion ligera mediante `joblib.load` y `model.predict`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se declaran idiomas soportados).

## Casos de uso

- Clasificacion de tweets de desastres en investigacion academica: el modelo permite etiquetar mensajes de crisis en categorias predefinidas como linea base reproducible para comparar con modelos neuronales o transformers en estudios sobre respuesta a desastres.
- Prototipado rapido de pipelines de analisis de crisis: al cargarse con joblib en pocos milisegundos, sirve para validar la viabilidad de un flujo de clasificacion de mensajes antes de invertir en modelos mas complejos.
- Filtrado previo en sistemas de monitorizacion social: puede actuar como primera etapa para separar mensajes potencialmente relevantes de ruido en flujos de Twitter durante eventos de emergencia, siempre con revision humana posterior.
- Docencia y formacion en NLP: su simplicidad (TF-IDF + regresion logistica) lo hace adecuado para explicar conceptos de extraccion de caracteristicas, entrenamiento supervisado y evaluacion con F1 macro.
- Evaluacion de tecnicas de limpieza de datos: el proceso documentado de eliminacion de duplicados y etiquetas conflictivas sirve como ejemplo practico de preprocesamiento reproducible con semilla fija.
- Comparacion de arquitecturas en tareas de clasificacion de desastres: su rendimiento (accuracy 0,5661, F1 macro 0,5227) constituye una referencia cuantitativa para medir mejoras de modelos mas avanzados sobre el mismo dataset HumAID.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion | 0,5661 |
| F1 macro | 0,5227 |
| Ejemplos de entrenamiento | 1000 |
| Ejemplos de validacion | 7788 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo ejecutable en CPU).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` y `model.predict` en Python; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de TF-IDF + regresion logistica, la inferencia es de baja latencia en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumAID Classifier v1 | no disponible (TF-IDF + regresion logistica) | no disponible | Accuracy 0,5661; F1 macro 0,5227 | no disponible (uso: investigacion no comercial) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte de que pueden permanecer tweets casi duplicados y errores de anotacion en los datos de entrenamiento y validacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas; el modelo nunca debe usarse como unica base para decisiones de respuesta a emergencias.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto; el entrenamiento se realizo sobre mensajes cortos tipo tweet.
- Restricciones de licencia: la licencia no esta disponible; la etiqueta indica uso para investigacion privada no comercial. Debe revisarse los terminos y la atribucion del dataset fuente (QCRI/HumAID-all) antes de compartir.
- Caveat para produccion: el modelo no ha sido validado para trabajo de seguridad privada y su rendimiento (F1 macro 0,5227) es limitado, por lo que requiere supervision humana en cualquier aplicacion real.
- Seguridad de carga: solo deben cargarse artefactos joblib de repositorios de confianza, ya que la deserializacion puede ejecutar codigo arbitrario.

## Enlaces

- Hugging Face: https://huggingface.co/kmfazle/humaid-classifier-v1-6835cb5fab7a
- Dataset HumAID: https://huggingface.co/datasets/QCRI/HumAID-all
