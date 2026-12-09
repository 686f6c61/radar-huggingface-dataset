# anasrz/keras-bio-dnabert-6

## Resumen

`anasrz/keras-bio-dnabert-6` es una conversion del modelo DNABERT de 6-mer (`zhihan1996/DNA_bert_6`) a Keras 3 nativo, con soporte multi-backend (TensorFlow, PyTorch y JAX). Se trata de un modelo de lenguaje enmascarado (masked language model) especializado en secuencias genomicas, no en texto natural: trabaja sobre tokenizaciones de ADN divididas en k-mers de longitud 6. El autor del repositorio es `anasrz` y la libreria asociada es `keras-bio`, un ecosistema que empaqueta modelos biologicos en formato Keras 3.

La relevancia de esta ficha es acotada y conviene ser transparente: el repositorio no presenta pipeline declarado, no tiene descargas ni likes, no declara idiomas y su model card es minima (apenas un ejemplo de uso). El valor principal es la portabilidad: permite cargar un DNABERT clasico dentro del ecosistema Keras 3 sin depender de PyTorch/Hugging Face Transformers, lo que facilita su integracion en pipelines multi-backend y su exportacion a distintos runtimes.

El tamano del repositorio es de aproximadamente 0,4 GB, coherente con un transformer BERT-base en precision completa. No se dispone de informacion publicada sobre el numero exacto de parametros, contexto maximo ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (masked language model) sobre k-mers de ADN de longitud 6 |
| Parametros totales | no disponible (repo de ~0,4 GB, compatible con BERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | pesos Keras 3 nativos (multi-backend: TensorFlow, PyTorch, JAX); no se indica GGUF ni safetensors |
| Libreria | keras-bio |
| Tokenizacion | k-mer de 6 nucleotidos |
| Backends soportados | TensorFlow, PyTorch, JAX (Keras 3) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DNABERT, un transformer encoder con objetivo de masked language modeling adaptado a secuencias de ADN. En lugar de tokenizar palabras, el modelo segmenta la secuencia genomica en k-mers contiguos de longitud 6 (por ejemplo, `ACGTAC`), de modo que el vocabulario queda formado por las combinaciones de 6 nucleotidos. El modelo original `zhihan1996/DNA_bert_6` fue preentrenado sobre el genoma humano con dicha tokenizacion; esta version es una conversion de pesos, no un reentrenamiento.

La innovacion tecnica de este repositorio no esta en el modelado sino en la implementacion: los pesos se han portado a Keras 3 nativo, lo que permite ejecutar el mismo modelo sobre TensorFlow, PyTorch o JAX cambiando unicamente el backend. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales en la informacion proporcionada.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de ADN tokenizadas en 6-mers (prediccion de nucleotidos enmascarados).
- Extraccion de representaciones contextuales de secuencias genomicas para tareas downstream (clasificacion de promotores, sitios de union, etc.).
- Ejecucion multi-backend: el mismo objeto se puede instanciar sobre TensorFlow, PyTorch o JAX mediante Keras 3.
- Carga directa mediante la clase `DNABERTForMaskedLM` o mediante `keras_bio.hub.pull`.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se ha documentado capacidad multilingue en el sentido de lenguaje natural; su dominio es exclusivamente secuencial/genomico.

## Casos de uso

- Prediccion de nucleotidos enmascarados: dado un fragmento de ADN con posiciones ocultas, el modelo estima la distribucion sobre los 6-mers candidatos, util para analisis de motivos y regiones conservadas.
- Extraccion de embeddings genomicos: usar las representaciones internas como features para clasificadores downstream (por ejemplo, deteccion de promotores o enhancers) entrenados con scikit-learn o cabezas ligeras.
- Integracion en pipelines Keras 3 multi-backend: permite incorporar el modelo a un flujo existente en TensorFlow, PyTorch o JAX sin reescribir la capa de inferencia.
- Prototipado rapido en investigacion genomica: al cargarse con una sola llamada (`keras_bio.hub.pull`), sirve para experimentos exploratorios sobre secuencias sin montar un stack completo de Transformers.
- Fine-tuning de tareas de clasificacion de secuencias: la cabeza `DNABERTForMaskedLM` y las representaciones del encoder pueden adaptarse a tareas supervisadas con conjuntos etiquetados de ADN.
- Educacion y docencia: ejemplo compacto de como portar un modelo biologico a Keras 3 y comparar el comportamiento entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (~0,4 GB) y la arquitectura tipo BERT-base, la inferencia en precision completa requiere del orden de 1-2 GB de memoria, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: no documentadas; por el perfil del modelo, una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para inferencia.
- Cabe en GPU consumer: previsiblemente si, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anasrz/keras-bio-dnabert-6 | no disponible (~BERT-base) | no disponible | MIT | Hugging Face (keras-bio) | Conversion Keras 3 multi-backend |
| zhihan1996/DNA_bert_6 (original) | no disponible (~BERT-base) | no disponible | no disponible en esta ficha | Hugging Face (Transformers) | Modelo de referencia del que se deriva |
| Nucleotide Transformer (InstaDeep) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face | Familia de modelos genomicos de mayor escala; comparacion no verificada |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, contexto maximo, tokenizador exacto ni metricas, lo que limita la evaluacion rigurosa.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en produccion ni validacion por la comunidad.
- El modelo trabaja sobre k-mers de 6; secuencias con nucleotidos ambiguos (N, IUPAC) pueden requerir preprocesado adicional no documentado.
- Riesgo de alucinacion en el sentido de predicciones de alta confianza sobre posiciones enmascaradas sin base biologica; debe validarse experimentalmente.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo original `zhihan1996/DNA_bert_6` antes de redistribuir pesos derivados.
- No apto para texto natural ni tareas multilingues; su dominio es exclusivamente genomico.
- No se documenta cuantizacion ni formatos de despliegue eficiente (GGUF, ONNX), lo que puede limitar el despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-dnabert-6
- Modelo original: https://huggingface.co/zhihan1996/DNA_bert_6
