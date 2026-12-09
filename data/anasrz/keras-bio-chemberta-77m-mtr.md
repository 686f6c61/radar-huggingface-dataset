# anasrz/keras-bio-chemberta-77m-mtr

## Resumen

ChemBERTa-77M-MTR es un modelo de lenguaje quimico (chemical language model) basado en la arquitectura RoBERTa, especializado en la representacion de moleculas codificadas como cadenas SMILES y en la regresion multi-tarea de propiedades moleculares. El modelo original fue desarrollado por DeepChem como parte de la familia ChemBERTa, y esta version concreta es una conversion a Keras 3 nativo multi-backend (TensorFlow, PyTorch y JAX) realizada por el usuario anasrz bajo el identificador `anasrz/keras-bio-chemberta-77m-mtr`.

El modelo resuelve el problema de predecir multiples propiedades fisicoquimicas y farmacologicas de moleculas a partir de su estructura, una tarea central en el descubrimiento de farmacos y en la quimica computacional. La variante "MTR" corresponde a multi-task regression, es decir, una cabeza de regresion que produce simultaneamente predicciones para varias propiedades objetivo. El sufijo 77M indica aproximadamente 77 millones de parametros, lo que lo situa en la gama de modelos ligeros aptos para inferencia en CPU y GPU de consumo.

Su relevancia actual radica en la portabilidad: al estar implementado en Keras 3 multi-backend, puede ejecutarse sobre TensorFlow, PyTorch o JAX sin cambios de codigo, lo que facilita su integracion en pipelines existentes de quimioinformatica. No obstante, el repositorio presenta un tamano de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar efectivamente publicados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder), con cabeza de regresion multi-tarea |
| Parametros totales | Aproximadamente 77 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio quimico, opera sobre SMILES) |
| Licencia | MIT |
| Formato de pesos | Pesos nativos Keras 3 (multi-backend); no disponible el detalle del formato exacto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de ChemBERTa-77M-MTR de DeepChem, un encoder transformer basado en RoBERTa con aproximadamente 77 millones de parametros, preentrenado sobre cadenas SMILES de grandes bases de datos moleculares (tipicamente PubChem y colecciones relacionadas). El preentrenamiento emplea objetivos de modelado de lenguaje enmascarado adaptados al vocabulario de tokens SMILES. Sobre esa base se anade una cabeza de regresion multi-tarea que predice simultaneamente varias propiedades moleculares, entrenada sobre conjuntos de datos con etiquetas experimentales.

La innovacion de esta version concreta no reside en la arquitectura, sino en la portabilidad: la conversion a Keras 3 multi-backend permite ejecutar el mismo grafo computacional sobre TensorFlow, PyTorch o JAX. No se dispone de informacion detallada sobre el numero exacto de tokens de preentrenamiento, la composicion del dataset de ajuste fino, ni sobre el uso de RLHF o DPO (poco habituales en modelos de regresion quimica).

## Capacidades

- Generacion de representaciones vectoriales (embeddings) de moleculas a partir de cadenas SMILES.
- Regresion multi-tarea de propiedades moleculares: el modelo produce predicciones simultaneas para varias propiedades fisicoquimicas o farmacologicas.
- Procesamiento de lenguaje quimico: tokenizacion y modelado de secuencias SMILES.
- Ejecucion multi-backend: el mismo modelo corre sobre TensorFlow, PyTorch y JAX mediante Keras 3.
- Integracion en pipelines de quimioinformatica via la API `keras_bio.hub.pull`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Cribado virtual de moleculas: el modelo permite estimar propiedades de grandes librerias quimicas representadas como SMILES, priorizando candidatos antes de sintesis o ensayos experimentales.
- Prediccion de propiedades ADMET: regresion multi-tarea para estimar absorcion, distribucion, metabolismo, excrecion y toxicidad de compuestos en fases tempranas del descubrimiento de farmacos.
- Priorizacion en drug discovery: uso de las predicciones multi-tarea para ordenar compuestos candidatos por perfil farmacologico estimado.
- Extraccion de embeddings para modelos downstream: las representaciones generadas pueden alimentar clasificadores, modelos de similitud molecular o tecnicas de clustering quimico.
- Integracion en pipelines multi-framework: al ser Keras 3 multi-backend, puede incorporarse en entornos que ya usan TensorFlow, PyTorch o JAX sin reescribir la infraestructura.
- Investigacion reproducible en quimioinformatica: la licencia MIT y la portabilidad facilitan su uso en estudios academicos y prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 77 millones de parametros, la inferencia en precision FP32 requiere del orden de 0.3-0.5 GB de memoria para los pesos, mas overhead de activaciones; en FP16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 estan sobredimensionadas para este tamano, que tambien cabe holgadamente en GPUs de gama media y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en CPU para lotes pequenos.
- Opciones de despliegue: al ser Keras 3, se ejecuta nativamente sobre TensorFlow, PyTorch o JAX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-chemberta-77m-mtr | ~77M | No disponible | Regresion multi-tarea molecular | MIT | Repositorio con 0 descargas y 0.0 GB |
| DeepChem/ChemBERTa-77M-MTR | ~77M | No disponible | Regresion multi-tarea molecular | No disponible | Modelo original en Hugging Face |
| ChemBERTa-77M-MLM | ~77M | No disponible | Modelado de lenguaje enmascarado sobre SMILES | No disponible | Disponible en Hugging Face |

La diferencia principal frente al modelo original de DeepChem es la implementacion en Keras 3 multi-backend, que aporta portabilidad entre frameworks. El modelo MLM de la misma familia no incluye cabeza de regresion y requiere ajuste fino para tareas predictivas.

## Limitaciones y advertencias

- El repositorio indica un tamano de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar efectivamente disponibles; conviene verificar antes de depender de el.
- Modelo de dominio especifico (quimica): no es adecuado para tareas generales de lenguaje natural.
- Riesgo de alucinacion y extrapolacion: las predicciones de propiedades fuera del dominio de entrenamiento pueden ser poco fiables.
- Sesgos derivados de los datos de entrenamiento: las predicciones heredan los sesgos y la cobertura del dataset original de DeepChem.
- No se documenta la longitud de contexto ni el vocabulario exacto de tokenizacion SMILES, lo que limita la planificacion de entradas largas.
- Aunque la licencia es MIT, el modelo deriva de ChemBERTa de DeepChem; conviene revisar las condiciones del modelo original para uso comercial.
- No se documentan benchmarks ni metricas de rendimiento, por lo que la calidad predictiva no puede validarse a partir de la informacion disponible.
- La API depende de la libreria `keras-bio`, que debe estar instalada y en una version compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasrz/keras-bio-chemberta-77m-mtr
- Modelo original de DeepChem: https://huggingface.co/DeepChem/ChemBERTa-77M-MTR
- Repositorio DeepChem: https://github.com/deepchem/deepchem
- Keras 3: https://keras.io/keras_3/
