# kitsune-models/japanese-register-router

## Resumen

El modelo `kitsune-models/japanese-register-router` es un clasificador de texto en japones cuyo unico objetivo es distinguir entre peticiones formuladas con registro cortes (keigo, "polite") y registro informal ("casual"). Lo desarrolla el usuario `kitsune-models` y se publica bajo licencia Apache-2.0. No es una red neuronal ni un transformer: es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de orden 2 a 4, entrenado con scikit-learn y serializado como JSON portable.

Su relevancia practica es limitada y muy acotada: se presenta explicitamente como un prototipo ligero de enrutamiento de registro linguistico, util como primera etapa en pipelines de preprocesado o como ejemplo de modelo sin dependencias para entornos restringidos. La inferencia solo requiere Python 3, sin red ni librerias de terceros, lo que lo hace trivial de desplegar en cualquier entorno.

El contexto es minimo (no aplica en un clasificador de este tipo) y el tamano efectivo es de kilobytes, no de parametros neuronales. La evaluacion publicada se limita a 6 ejemplos de test retenidos, con accuracy reportada de 1.0, cifra que el propio autor advierte que no constituye evidencia de generalizacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos), entrenado con scikit-learn (alpha=0.5) |
| Parametros totales | No disponible (modelo no neuronal; parametros serializados como JSON) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de frase corta; no se documenta limite) |
| Tipos de cuantizacion | No disponible (no aplica; pesos JSON de precision completa) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF, no compatible con pipelines de Transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de orden 2 a 4, entrenado con scikit-learn usando un suavizado de Laplace con alpha=0.5. Los parametros ajustados se serializan como JSON portable, de modo que la inferencia se ejecuta con Python 3 puro, sin red ni dependencias de terceros. No es un checkpoint de Transformer y no es compatible con las pipelines automaticas de Transformers.

Los datos de entrenamiento provienen del dataset `kitsune-models/japanese-register-router-data`, descrito como ejemplos de texto ilustrativos de autoria propia. No se documenta el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplican a este tipo de modelo). El autor indica que se retuvieron dos ejemplos por clase para test, lo que da un conjunto de evaluacion de 6 ejemplos en total.

## Capacidades

- Clasificacion binaria de registro linguistico en japones: etiquetas `polite` (cortes) y `casual` (informal).
- Prediccion sobre un unico campo de texto mediante la API `Model().predict({'text': ...})`.
- Funcionamiento sin conexion de red y sin dependencias de terceros (solo Python 3).
- Serializacion ligera en JSON, apta para entornos con restricciones de instalacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al japones; no se documenta soporte de otros idiomas.

## Casos de uso

- Enrutamiento de peticiones en un asistente conversacional japones: el clasificador decide si la respuesta debe generarse en keigo o en registro informal, enviando la peticion al prompt o plantilla adecuada. Es adecuado por su latencia minima y su nula dependencia de infraestructura.
- Preprocesado en pipelines de atencion al cliente: etiquetar tickets o mensajes entrantes segun su registro para priorizar o asignar a agentes con el tono apropiado.
- Filtro previo en sistemas de moderacion o normalizacion de estilo: detectar mensajes excesivamente informales en contextos donde se espera cortesia formal.
- Componente de ejemplo o baseline en investigacion sobre registro linguistico japones: sirve como referencia trivial contra la que comparar clasificadores neuronales.
- Despliegue en entornos embebidos o air-gapped: al requerir solo Python 3 y un fichero JSON, puede integrarse en sistemas sin acceso a red ni a librerias de machine learning.
- Pruebas de integracion y CI: su inferencia determinista y sin dependencias lo hace util para validar pipelines de clasificacion antes de sustituirlo por un modelo de produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Accuracy | 1.0 | 6 ejemplos retenidos del mismo dominio ilustrativo |
| Ejemplos de test | 6 | Dos por clase |
| Prediccion de ejemplo | `polite` | Entrada: "ご連絡いただけますか" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor advierte que la accuracy de 1.0 sobre 6 ejemplos no es evidencia de generalizacion en el mundo real.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no usa GPU.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier maquina con Python 3, incluidos dispositivos de bajos recursos.
- Opciones de despliegue: ejecucion directa del modulo `inference.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (Naive Bayes sobre n-gramas de caracteres) se espera latencia de microsegundos a milisegundos por peticion en CPU, aunque no se documenta ninguna medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitsune-models/japanese-register-router | Naive Bayes sobre n-gramas de caracteres | No disponible (JSON) | No aplica | Apache-2.0 | Hugging Face |
| Clasificadores de registro basados en transformers (p. ej. BERT japones ajustado) | Transformer encoder | Cientos de millones | 512 tokens tipicamente | Variable | Hugging Face |
| Reglas heuristicas o listas de formas corteses | Basado en reglas | No aplica | No aplica | Variable | Implementacion propia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El conjunto de evaluacion es de solo 6 ejemplos, dos por clase, extraidos del mismo dominio ilustrativo que el entrenamiento; la accuracy de 1.0 no es evidencia de generalizacion.
- El modelo se entrena con datos sinteticos de autoria propia; puede no reflejar la distribucion real del japones escrito por usuarios.
- Entradas fuera de los rangos y tematicas documentadas pueden producir predicciones poco fiables.
- El autor desaconseja explicitamente su uso para decisiones consecuenciales sin validacion independiente.
- No soporta otros idiomas distintos del japones.
- No es compatible con las pipelines automaticas de Transformers, lo que limita su integracion en ecosistemas estandar de Hugging Face.
- Aunque la licencia Apache-2.0 permite uso comercial, la calidad del modelo no esta validada para produccion.
- Riesgo de sesgo derivado de la generacion sintetica de ejemplos: la distribucion de estilos puede no cubrir variantes dialectales, niveles de formalidad intermedios ni jerga.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificacion erronea silenciosa en entradas atipicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kitsune-models/japanese-register-router
- Dataset de entrenamiento: https://huggingface.co/datasets/kitsune-models/japanese-register-router-data
- Referencia externa sin relacion tecnica con el modelo (resultado de busqueda sobre el termino "kitsune"): https://mythicalcreaturesandbeasts.com/kitsune/
