# liminal-intelligence/transition-router

## Resumen

Transition-router es un clasificador de texto ligero publicado por liminal-intelligence cuyo objetivo es identificar eventos de transicion operativa en texto en ingles, como por ejemplo una migracion de base de datos. No es un modelo Transformer: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de orden 2 a 4, entrenado con scikit-learn con suavizado alpha=0.5 y serializado como JSON portable. El repositorio se presenta explicitamente como un prototipo ilustrativo, no como un modelo de proposito general.

La relevancia de esta ficha es acotada y conviene ser transparente: el modelo tiene 0 descargas, 18 likes, una evaluacion sobre solo 8 ejemplos de test y una precision reportada de 1.0 que el propio autor califica como no concluyente. Su interes practico esta en el patron de despliegue (inferencia en Python puro sin dependencias de red ni de terceros) y en servir como referencia de clasificacion de intenciones muy barata, no en competir con modelos de lenguaje.

No se dispone de informacion sobre tamano en parametros, ventana de contexto, idiomas distintos del ingles ni formatos de pesos tipo safetensors o GGUF, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (orden 2 a 4), entrenado con scikit-learn |
| Parametros totales | no disponible (los parametros ajustados se serializan como JSON portable) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (clasificador de texto, sin ventana definida) |
| Tipos de cuantizacion | no disponible (no aplica a este tipo de modelo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable generado por scikit-learn; no compatible con pipelines automaticos de Transformers |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial que opera sobre n-gramas de caracteres de longitud 2 a 4. El entrenamiento se realizo con scikit-learn usando suavizado alpha=0.5, y los parametros ajustados se serializan en JSON en lugar de un checkpoint de red neuronal. La inferencia requiere unicamente Python 3, sin acceso a red ni dependencias de terceros, lo que elimina la necesidad de frameworks como PyTorch o Transformers en produccion.

El conjunto de entrenamiento asociado es `liminal-intelligence/transition-router-data`, compuesto por ejemplos de texto ilustrativos escritos de forma independiente por el autor, con dos ejemplos por clase reservados para test. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo coherente con la naturaleza del modelo. La innovacion tecnica, si puede llamarse asi, es la portabilidad extrema del artefacto: un fichero JSON y un script de inferencia sin dependencias.

## Capacidades

- Clasificacion de texto en ingles para identificar eventos de transicion operativa (por ejemplo, la etiqueta `migration` para entradas como "migrate the legacy catalog to a new database").
- Prediccion de etiqueta unica mediante la interfaz `Model().predict({'text': ...})`.
- Ejecucion en Python 3 puro, sin red ni dependencias de terceros.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento, vision, audio ni etiquetas think.
- Capacidad multilingue: no disponible; solo se declara ingles.
- No es compatible con pipelines automaticos de Transformers.

## Casos de uso

- Enrutado de tickets de soporte: clasificar la descripcion de una incidencia en categorias operativas (migracion, despliegue, rollback) antes de asignarla a un equipo, aprovechando que la inferencia no requiere red ni dependencias y puede ejecutarse en el mismo proceso del backend.
- Etiquetado previo en pipelines de datos: como paso de triaje barato que marque eventos de transicion en registros de cambios o notas de operaciones, delegando el analisis fino a un modelo mayor solo en los casos marcados.
- Prototipado rapido de clasificadores internos: usar el repositorio y su dataset como plantilla para entrenar clasificadores Naive Bayes sobre n-gramas con dominios propios, dado que el flujo completo (entrenamiento, serializacion JSON, inferencia) es reproducible sin infraestructura de GPU.
- Despliegue en entornos restringidos: escenarios sin acceso a red, contenedores minimos o sistemas embebidos donde instalar PyTorch o Transformers no es viable; el modelo solo necesita Python 3.
- Filtrado de ruido en colas de eventos: descartar o agrupar mensajes que no corresponden a transiciones operativas antes de pasarlos a un sistema de monitorizacion, reduciendo coste de procesamiento posterior.
- Docencia y evaluacion de metodologia: ejemplo didactico de clasificacion de texto con scikit-learn y de las limitaciones de las metricas sobre conjuntos de test minusculos (8 ejemplos, precision 1.0).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1.0 | Sobre 8 ejemplos de test retenidos del mismo dominio ilustrativo |
| Ejemplos de test | 8 | Dos ejemplos por clase |
| Prediccion de ejemplo | `migration` | Documentada en la model card |

El autor advierte explicitamente que estas metricas no son evidencia de generalizacion en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. Los parametros se cargan como JSON en memoria del proceso Python.
- GPU recomendadas: ninguna; la inferencia es en CPU.
- Cabe en cualquier maquina con Python 3, incluidos entornos sin GPU y contenedores minimos.
- Opciones de despliegue: script de inferencia propio incluido en el repositorio (`from inference import Model`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con pipelines automaticos de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del clasificador (n-gramas de caracteres y Naive Bayes) cabe esperar latencias de orden de microsegundos a milisegundos por peticion en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| transition-router (liminal-intelligence) | Naive Bayes sobre n-gramas de caracteres | no disponible (JSON portable) | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 18 likes |
| Clasificadores lineales de scikit-learn (p. ej. LogisticRegression, ComplementNB) | Modelos lineales sobre bolsa de palabras o n-gramas | no disponible | no disponible | BSD-3-Clause (scikit-learn) | Biblioteca estandar, ampliamente usada |
| Modelos de clasificacion basados en Transformers pequenos (p. ej. DistilBERT) | Transformer encoder | del orden de decenas de millones | 512 tokens tipicamente | variable segun modelo | Hugging Face, amplia adopcion |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparacion se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Prototipo declarado por el autor: las metricas (accuracy 1.0 sobre 8 ejemplos) no demuestran generalizacion real.
- Entrenado solo con ejemplos ilustrativos escritos por el autor, con dos ejemplos por clase en test; el dataset es minimo.
- Solo soporta ingles; entradas en otros idiomas o fuera de los temas documentados pueden producir predicciones poco fiables.
- Riesgo de alucinacion en el sentido de asignar una etiqueta operativa a texto que no describe ninguna transicion, al no existir un mecanismo de absteccion documentado.
- No debe usarse para decisiones consecuentes sin validacion independiente, segun la propia model card.
- No es compatible con pipelines automaticos de Transformers ni con los formatos de pesos habituales (safetensors, GGUF), lo que limita su integracion en stacks estandar.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminal-intelligence/transition-router
- Dataset de entrenamiento: https://huggingface.co/datasets/liminal-intelligence/transition-router-data
- Repositorio del autor: https://huggingface.co/liminal-intelligence
- scikit-learn (framework de entrenamiento): https://scikit-learn.org
- Referencia linguistica sin relacion con el modelo (resultado de busqueda): https://www.lalanguefrancaise.com/dictionnaire/definition/liminal
