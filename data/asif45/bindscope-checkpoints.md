# asif45/bindscope-checkpoints

## Resumen

Bindscope-checkpoints es un repositorio de pesos de PyTorch que contiene tres checkpoints de reproducción del modelo Perceiver CPI, una red de atención cruzada anidada diseñada para predecir la afinidad de unión entre un compuesto químico (representado como SMILES) y una proteína (representada como secuencia de aminoácidos). El autor del repositorio es asif45, y los pesos se entrenaron en el contexto de un proyecto de reproducción estudiantil (equipo G1497, KMCE) con un presupuesto de cómputo reducido.

No se trata de un modelo de lenguaje: es un modelo de regresión especializado en drug discovery, concretamente en la predicción de interacción compuesto-proteína (CPI). La relevancia de este repositorio es doble: por un lado, ofrece checkpoints listos para usar de una arquitectura publicada (Perceiver CPI) sobre tres conjuntos de datos de referencia (Davis, KIBA y Metz); por otro, documenta de forma transparente las limitaciones de una reproducción con recursos limitados, lo que resulta útil para investigadores que necesiten una línea base rápida antes de invertir en entrenamientos completos.

El repositorio ocupa 0,1 GB y contiene únicamente los ficheros `model.pt` de cada dataset, sin el código de inferencia, que debe obtenerse del repositorio original de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver CPI: red de atencion cruzada anidada con codificador de compuesto (ECFP + D-MPNN) y codificador de proteina (CNN 1D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; entrada = SMILES + secuencia de aminoacidos) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original de PyTorch) |
| Idiomas soportados | no aplica (modelo de regresion molecular, no linguistico) |
| Licencia | other (consultar terminos en el repositorio; el codigo original de PerceiverCPI tiene su propia licencia) |
| Formato de pesos | PyTorch (`model.pt`) |
| Tamano del repositorio | 0,1 GB |
| Datasets de entrenamiento | Davis, KIBA, Metz (un checkpoint por dataset) |
| Metrica | MSE y CI (concordance index) |

## Arquitectura y entrenamiento

Perceiver CPI combina dos codificadores independientes. El compuesto se representa mediante fingerprints ECFP y una red D-MPNN (Directed Message Passing Neural Network), mientras que la proteína se procesa con una CNN 1D sobre la secuencia de aminoácidos. Las representaciones de ambos codificadores se combinan mediante un mecanismo de atención cruzada anidada (nested cross-attention) que modela las interacciones locales entre fragmentos del compuesto y residuos de la proteína antes de producir un valor escalar de afinidad.

El entrenamiento de estos checkpoints se realizó con un presupuesto reducido: una sola partición (fold 0, semilla 0) y un único modelo por dataset, frente a los 5 folds y el ensemble de 3 del artículo original. El número de épocas fue de 50 para Davis, 50 para Metz y 35 para KIBA (el artículo usa 150); el entrenamiento de KIBA se truncó por el límite de GPU por sesión de Colab. El código utilizado es el de los autores originales, sin modificaciones. No se aplicaron extensiones planificadas como el codificador proteico ESM-2 ni codificadores de compuesto preentrenados.

## Capacidades

- Predicción de afinidad de unión compuesto-proteína a partir de un SMILES y una secuencia de aminoácidos.
- Regresión escalar sobre la escala de etiquetas del dataset de entrenamiento correspondiente.
- Tres checkpoints independientes, uno por dataset (Davis, KIBA, Metz), cada uno especializado en su distribución.
- Evaluación de ranking mediante concordance index (CI) además del error cuadrático medio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Filtrado virtual temprano en drug discovery: dado un conjunto de candidatos SMILES y una diana proteica, usar el checkpoint de Davis para priorizar compuestos antes de ensayos experimentales, aprovechando que es la reproducción con mejor MSE (0,437).
- Línea base para comparación de arquitecturas: investigadores que desarrollen variantes de Perceiver CPI pueden usar estos checkpoints como referencia rápida sin reentrenar desde cero, teniendo en cuenta que son de una sola fold.
- Docencia y reproducción de resultados: el repositorio documenta explícitamente el presupuesto de cómputo y las desviaciones respecto al artículo, lo que lo hace útil como material didáctico sobre reproducibilidad en ML aplicado.
- Pruebas de integración de pipelines de quimioinformática: validar el flujo SMILES → codificador → predicción con pesos reales antes de sustituirlos por modelos entrenados a mayor escala.
- Análisis de dominio cruzado con fines exploratorios: el checkpoint de Davis permite probar transferencia a PDBbind, aunque con CI de 0,477, por lo que solo sirve para depuración de pipelines, no para decisiones científicas.
- Estudio de calibración y ruido entre ejecuciones: la comparación entre los resultados del artículo y los de esta reproducción (diferencias de ~0,06 MSE atribuidas a ruido) permite analizar la sensibilidad del modelo a la semilla y al número de épocas.

## Benchmarks y rendimiento

Resultados en test, Novel Pair, fold 0, según la model card:

| Dataset | Paper MSE / CI | Checkpoints MSE / CI |
|---|---|---|
| Davis | 0,463 / 0,638 | 0,437 / 0,612 |
| KIBA | 0,522 / 0,638 | 0,887 / 0,625 |
| Metz | 0,658 / 0,675 | 0,788 / 0,668 |
| Davis → PDBbind (cross-domain) | 4,612 / 0,532 | 4,623 / 0,477 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (0,1 GB para tres checkpoints) sugiere que un único checkpoint cabe holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es pequeño y no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: inferencia directa con PyTorch y el código de PerceiverCPI (repositorio de los autores); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE (Davis) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bindscope-checkpoints (Perceiver CPI) | no disponible | no aplica | 0,437 (fold 0) | other | Hugging Face |
| Perceiver CPI original (paper) | no disponible | no aplica | 0,463 (5 folds, ensemble de 3) | según repositorio original | GitHub de los autores |
| DeepDTA | no disponible | no aplica | no disponible en esta ficha | no disponible | pública |
| GraphDTA | no disponible | no aplica | no disponible en esta ficha | no disponible | pública |

No se dispone de datos de benchmarks de DeepDTA ni GraphDTA en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda limitada al artículo original de Perceiver CPI.

## Limitaciones y advertencias

- Una sola fold y un solo modelo por dataset: las diferencias de aproximadamente 0,06 MSE respecto al artículo están dentro del ruido entre ejecuciones, por lo que estos números no constituyen una reproducción fiel de los resultados con 5 folds y ensemble de 3.
- KIBA es débil: su MSE de test (0,887) es peor que predecir siempre la media de entrenamiento (0,612), así que las predicciones sobre KIBA deben tratarse con baja confianza.
- El CI en dominio cruzado con PDBbind es de 0,477, por debajo de 0,5, lo que indica que el ranking no es mejor que el azar para este checkpoint.
- Cada modelo predice en la escala de etiquetas de su propio dataset (por ejemplo, Davis tiene un suelo de 5,0 y KIBA ronda 11-12); las predicciones no son comparables entre datasets.
- Entrenados solo con Davis, KIBA o Metz respectivamente; no validados para decisiones reales de drug discovery.
- Licencia "other": es imprescindible revisar los términos antes de cualquier uso comercial, y también la licencia del código original de PerceiverCPI del que dependen los pesos.
- El repositorio no incluye el código de inferencia; sin él, los checkpoints no son utilizables directamente.
- Riesgo de alucinación en sentido figurado: el modelo puede producir predicciones con aparente precisión numérica en regiones fuera de la distribución de entrenamiento sin señal de incertidumbre.
- No hay información sobre sesgos de composición del dataset ni sobre el rendimiento en quimiotipos poco representados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asif45/bindscope-checkpoints
- Código original de PerceiverCPI: https://github.com/dmis-lab/PerceiverCPI
