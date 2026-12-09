# anasrz/keras-bio-chemberta-77m-mlm

## Resumen
ChemBERTa-77M-MLM es un modelo de lenguaje enmascarado (masked language modeling) especializado en representaciones de moleculas expresadas como cadenas SMILES. Este repositorio concreto es una conversion del modelo original `DeepChem/ChemBERTa-77M-MLM` a Keras 3 nativo, con soporte multi-backend (TensorFlow, PyTorch y JAX), publicada por el usuario anasrz bajo la libreria `keras-bio`.

El modelo resuelve el problema de obtener representaciones densas y contextualizadas de moleculas para tareas de quimioinformatica y descubrimiento de farmacos: prediccion de propiedades fisicoquimicas, filtrado virtual, similitud molecular y clasificacion de bioactividad. Su valor practico reside en que permite ejecutar un encoder molecular preentrenado dentro del ecosistema Keras sin depender de PyTorch como framework unico.

La relevancia actual del repositorio es mas de infraestructura que de modelado: no introduce una arquitectura nueva, sino que reempaqueta un checkpoint ya existente (aproximadamente 77 millones de parametros, de ahi el sufijo del nombre) en un formato nativo de Keras 3. El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el artefacto esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-style) para masked language modeling sobre SMILES |
| Parametros totales | 77M (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: notacion SMILES, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Keras 3 nativo (multi-backend: TensorFlow, PyTorch, JAX); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
La model card indica que se trata de un modelo ChemBERTa-77M-MLM, es decir, un transformer encoder con objetivo de enmascarado de tokens entrenado sobre cadenas SMILES. La arquitectura subyacente corresponde al checkpoint original de DeepChem, que sigue el diseno de RoBERTa adaptado al vocabulario de notacion molecular. El repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del corpus SMILES utilizado ni si hubo etapas de ajuste fino supervisado.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en la portabilidad: la conversion a Keras 3 permite cargar el modelo con `ChemBERTaForMaskedLM.from_pretrained(...)` o mediante `keras_bio.hub.pull(...)`, y ejecutarlo sobre TensorFlow, PyTorch o JAX sin cambiar el codigo de la aplicacion. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO, que no aplican a un encoder MLM de dominio molecular.

## Capacidades
- Generacion de embeddings contextuales para moleculas representadas en formato SMILES.
- Relleno de tokens enmascarados (masked language modeling) sobre secuencias SMILES, util para preentrenamiento y aumentacion de datos.
- Extraccion de caracteristicas para modelos downstream de prediccion de propiedades moleculares (solubilidad, toxicidad, lipofilia, bioactividad).
- Calculo de similitud semantica entre moleculas en el espacio latente.
- Ejecucion multi-backend (TensorFlow, PyTorch, JAX) gracias a la implementacion en Keras 3.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo de instrucciones.
- No soporta vision, audio ni capacidades multilingues en lenguaje natural.

## Casos de uso
- Filtrado virtual en descubrimiento de farmacos: generar embeddings de una libreria de compuestos SMILES y entrenar un clasificador ligero encima para priorizar candidatos antes de sintesis o ensayos in vitro.
- Prediccion de propiedades ADMET: usar las representaciones del encoder como features de entrada en modelos de regresion para absorcion, distribucion, metabolismo, excrecion y toxicidad.
- Busqueda de similitud molecular: indexar embeddings de una base de compuestos y recuperar los mas proximos a una molecula consulta para identificar analogos estructurales.
- Aumentacion de datos en quimioinformatica: enmascarar tokens SMILES y predecir variantes validas para ampliar datasets pequenos de moleculas etiquetadas.
- Integracion en pipelines Keras existentes: equipos que ya trabajan con Keras 3 pueden incorporar el encoder sin introducir PyTorch como dependencia adicional, gracias al soporte multi-backend.
- Reproducibilidad en investigacion: cargar el checkpoint con una unica llamada `keras_bio.hub.pull(...)` para comparar resultados entre TensorFlow, PyTorch y JAX sobre el mismo modelo.
- Prototipado educativo: estudiar el comportamiento de un MLM sobre notacion SMILES en entornos academicos con infraestructura Keras ya desplegada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: un modelo de 77M de parametros en precision FP32 ocupa aproximadamente 0.3 GB de pesos; en FP16 alrededor de 0.15 GB. La VRAM total depende del tamano de batch y de la longitud de secuencia SMILES, pero deberia mantenerse por debajo de 1-2 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento de clasificadores downstream sobre los embeddings, una RTX 3090 o A100 acelera el proceso pero no es imprescindible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser Keras 3 nativo, se puede servir con TensorFlow Serving, TorchServe (backend PyTorch de Keras), o exportar a ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-chemberta-77m-mlm | 77M | no disponible | SMILES molecular | MIT | Hugging Face (repo de 0.0 GB) |
| DeepChem/ChemBERTa-77M-MLM | 77M | no disponible | SMILES molecular | no disponible en esta ficha | Hugging Face (modelo original) |
| ChemBERTa-77M-MTR | 77M | no disponible | SMILES molecular (multi-task) | no disponible en esta ficha | Hugging Face (DeepChem) |
| MolBERT | no disponible | no disponible | SMILES molecular | no disponible en esta ficha | Hugging Face |

La diferencia principal frente al checkpoint original de DeepChem es el framework: el original esta en PyTorch/Hugging Face Transformers, mientras que esta version esta reimplementada en Keras 3 con soporte multi-backend. El rendimiento numerico deberia ser equivalente al del modelo original si la conversion es fiel, pero no se aportan metricas que lo confirmen.

## Limitaciones y advertencias
- El repositorio tiene un tamano de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar subidos o que el artefacto esta incompleto; conviene verificar la integridad antes de usarlo en produccion.
- No se han publicado resultados de benchmarks que validen la fidelidad de la conversion respecto al checkpoint original de DeepChem.
- Es un encoder MLM, no un modelo generativo: no puede mantener conversaciones, ejecutar instrucciones ni razonar de forma multi-paso.
- El dominio es exclusivamente notacion SMILES; no procesa lenguaje natural ni otros formatos quimicos como InChI o SDF de forma nativa.
- Riesgo de alucinacion en el sentido de generar SMILES invalidos si se usa para muestrear secuencias; el uso recomendado es como extractor de features, no como generador.
- Sesgos potenciales heredados del corpus de entrenamiento original (posible sobrerrepresentacion de ciertas familias quimicas), no documentados en esta model card.
- La licencia MIT del repositorio aplica a la conversion; conviene verificar la licencia del checkpoint original de DeepChem antes de uso comercial.
- No se documenta el vocabulario, la longitud maxima de secuencia ni el tokenizador, lo que dificulta la reproducibilidad sin consultar el codigo de `keras-bio`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-chemberta-77m-mlm
- Modelo original: https://huggingface.co/DeepChem/ChemBERTa-77M-MLM
- Libreria keras-bio: no disponible en la informacion proporcionada
- Paper de ChemBERTa: no disponible en la informacion proporcionada
- Repositorio de DeepChem: no disponible en la informacion proporcionada
