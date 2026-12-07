# eidolon-labs/story-genre-router

## Resumen

Eidolon Labs: Story premise genre tagging (repositorio `eidolon-labs/story-genre-router`) es un clasificador de texto muy ligero desarrollado por Eidolon Labs que asigna una etiqueta de genero amplio a premisas ficticias cortas escritas en ingles. No es un modelo neuronal ni un Transformer: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4 gramos) entrenado con scikit-learn con suavizado alpha=0.5, cuyos parametros ajustados se serializan como JSON portable.

Su relevancia es acotada y de naturaleza prototipica. El propio autor lo describe como un "pequeno prototipo" con un conjunto de evaluacion de solo 8 ejemplos retenidos, todos ellos redactados de forma independiente y con dos ejemplos por clase, por lo que las metricas reportadas no constituyen evidencia de generalizacion en entornos reales. Su interes practico reside en la simplicidad operativa: la inferencia requiere unicamente Python 3, sin red ni dependencias de terceros, y no es compatible con los pipelines automaticos de Transformers.

El modelo esta pensado exclusivamente para ingles y para la tarea concreta de etiquetado de genero literario sobre premisas breves. Cualquier uso fuera de ese dominio documentado (textos largos, otros idiomas, generos no contemplados) debe considerarse no fiable segun las propias advertencias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos), entrenado con scikit-learn |
| Parametros totales | no disponible (parametros serializados como JSON portable; no se publica recuento) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (clasificador de premisas cortas; sin ventana definida) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable con los parametros ajustados (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de longitud 2 a 4, ajustado con scikit-learn y suavizado de Laplace con alpha=0.5. Los parametros resultantes del ajuste se serializan en un fichero JSON portable, de modo que la inferencia se ejecuta con Python 3 puro, sin acceso a red ni dependencias de terceros. El modelo no es compatible con los pipelines automaticos de Transformers y no emplea atencion, embeddings neuronales ni capas transformer.

El entrenamiento se realizo sobre el dataset `eidolon-labs/story-genre-router-data`, compuesto por ejemplos de texto ilustrativos redactados de forma independiente por el autor. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO (no aplicables a este tipo de clasificador). La evaluacion se hizo sobre ejemplos retenidos del mismo dominio ilustrativo, excluidos del entrenamiento, con dos ejemplos por clase retenidos.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de genero amplio a premisas ficticias cortas en ingles.
- Etiquetado de genero literario: el ejemplo documentado devuelve `mystery` para la premisa "a detective investigates a missing heirloom".
- Inferencia sin dependencias: funciona con Python 3 puro, sin red ni librerias de terceros.
- Portabilidad: los parametros se distribuyen como JSON, lo que facilita su inspeccion y despliegue en entornos restringidos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Etiquetado de premisas en un prototipo de catalogacion literaria: dado un conjunto de premisas cortas en ingles, el modelo devuelve un genero amplio que puede usarse como metadato inicial en un pipeline de organizacion de ideas o borradores.
- Filtrado preliminar en herramientas de escritura creativa: integrado en un editor o bloc de notas, permite sugerir un genero al autor mientras redacta una premisa breve, sin coste de infraestructura al ejecutarse en Python puro.
- Demostracion docente de clasificacion de texto: sirve como ejemplo minimo de Naive Bayes con n-gramas de caracteres, inspeccionable en JSON, para explicar el funcionamiento de un clasificador sin entrar en modelos neuronales.
- Prueba de concepto en entornos sin red: al no requerir dependencias ni conexion, puede desplegarse en sistemas aislados para validar una idea de clasificacion antes de invertir en un modelo mayor.
- Generacion de datos sinteticos etiquetados: puede usarse como etiquetador auxiliar de premisas generadas sinteticamente para construir un corpus inicial de genero, siempre con revision humana posterior.
- Componente de enrutamiento en un sistema mayor: en una arquitectura de varios modulos, puede actuar como router simple que dirija una premisa corta hacia el generador o plantilla correspondiente a su genero, con la advertencia de que su fiabilidad fuera del dominio ilustrativo no esta demostrada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 1.0 |
| Ejemplos de test | 8 |
| Ejemplo de prediccion | mystery |

Los resultados proceden de un conjunto de evaluacion de solo 8 ejemplos retenidos del mismo dominio ilustrativo que el entrenamiento, con dos ejemplos por clase. El propio autor advierte que estas metricas no son evidencia de generalizacion en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no usa GPU.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU con Python 3.
- Cabe en cualquier maquina con Python 3, incluidos entornos embebidos y sistemas sin acelerador.
- Opciones de despliegue: ejecucion directa con Python 3 mediante el modulo `inference` del repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con pipelines automaticos de Transformers.
- Latencia y throughput estimados: no disponibles; al ser un clasificador Naive Bayes sobre n-gramas de caracteres, la inferencia es de coste muy bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eidolon-labs/story-genre-router | Naive Bayes multinomial sobre n-gramas de caracteres | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Clasificadores de texto con Transformers (p. ej. variantes de BERT) | Transformer encoder | cientos de millones | 512 tokens tipicamente | variable | Hugging Face |
| Clasificadores lineales tipo TF-IDF + regresion logistica | Bolsa de palabras / n-gramas | no aplica | no disponible | variable | multiples librerias |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales. No disponible para una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El autor califica el modelo como prototipo pequeno y advierte explicitamente que las metricas no son evidencia de generalizacion real.
- La evaluacion se basa en solo 8 ejemplos retenidos del mismo dominio ilustrativo, con dos ejemplos por clase.
- Entradas fuera de los rangos o temas documentados pueden producir predicciones poco fiables.
- Solo soporta ingles; no hay capacidades multilingues.
- No debe usarse para decisiones consecuenciales sin validacion independiente.
- No es compatible con pipelines automaticos de Transformers ni con los formatos de pesos habituales (safetensors, GGUF).
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es la clasificacion erronea, no la generacion de texto.
- La licencia Apache-2.0 permite uso comercial, pero las advertencias del autor sobre fiabilidad limitan su idoneidad en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidolon-labs/story-genre-router
- Dataset de entrenamiento: `eidolon-labs/story-genre-router-data` (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
