# anasrz/keras-bio-esm2-t12-35m

## Resumen

ESM-2 de 35 millones de parametros convertido a Keras 3 nativo por el usuario anasrz. Se trata de una traduccion de los pesos originales de `facebook/esm2_t12_35M_UR50D` desde PyTorch a un formato multi-backend que funciona indistintamente sobre TensorFlow, PyTorch y JAX. El modelo original es un protein masked language model entrenado por Meta AI sobre secuencias de aminoacidos en formato UniRef50, disenado para aprender representaciones estructurales y funcionales de proteinas.

La relevancia de esta version concreta no esta en el modelo en si (que es un ESM-2 pequeno de la familia original de 2022), sino en su empaquetado: permite ejecutar un modelo de lenguaje de proteinas dentro del ecosistema Keras 3 sin dependencias de PyTorch, lo que facilita su integracion en pipelines de TensorFlow o JAX y su despliegue en entornos donde solo se dispone de un backend concreto. Es un artefacto de infraestructura mas que un modelo nuevo.

Con 12 capas transformer y aproximadamente 35 millones de parametros, es la variante mas ligera de la familia ESM-2 publicada por Meta, pensada para tareas de embeddings de proteinas, prediccion de mutaciones y anotacion funcional donde el coste computacional es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) para masked language modeling sobre proteinas |
| Parametros totales | 35 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el original admite hasta 1024 residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias de aminoacidos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | nativo Keras 3 (multi-backend: TensorFlow, PyTorch, JAX); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es ESM-2 (Evolutionary Scale Modeling 2), un transformer encoder de tipo BERT con 12 capas, atencion multi-cabeza y embeddings rotatorios, entrenado con el objetivo de masked language modeling sobre secuencias de proteinas de UniRef50. La version de 35M corresponde a la variante `esm2_t12_35M_UR50D` de Meta AI, publicada en 2022 junto con el articulo "Language models of protein sequences at the scale of evolution enable accurate structure prediction".

Esta conversion concreta no aporta entrenamiento nuevo: se limita a reimplementar la arquitectura en Keras 3 y cargar los pesos originales. La innovacion es de ingenieria (compatibilidad multi-backend y API `keras_bio.hub.pull`), no cientifica. No se documenta en la informacion disponible si se aplico RLHF, fine-tuning adicional ni cambios en el dataset original.

## Capacidades

- Generacion de embeddings densos de secuencias de proteinas para representacion y similitud.
- Masked language modeling: predice aminoacidos enmascarados en una secuencia.
- Prediccion de efectos de mutacion (zero-shot) mediante comparacion de likelihoods.
- Anotacion funcional y clasificacion de proteinas a partir de embeddings.
- Extraccion de representaciones por capa para tareas downstream (transfer learning).
- Ejecucion multi-backend: mismo modelo corre en TensorFlow, PyTorch o JAX sin cambiar el codigo de usuario.
- No soporta tool calling, agentes, vision ni audio.
- No es un modelo de lenguaje natural: no procesa texto en ningun idioma.

## Casos de uso

- Extraccion de embeddings de proteinas para busqueda de similitud y clustering: se pasa cada secuencia por el encoder y se usa el vector de la capa 12 (o pooled) como representacion para indexar en una base vectorial.
- Prediccion zero-shot de mutaciones: se calcula la diferencia de log-likelihood entre la secuencia wild-type y la mutante para priorizar variantes en estudios de ingenieria de proteinas.
- Clasificacion funcional con fine-tuning ligero: se congela el encoder y se entrena una cabeza lineal sobre embeddings para predecir familia proteica o localizacion subcelular.
- Integracion en pipelines de TensorFlow/Keras existentes: al ser Keras 3 nativo, se puede insertar como capa dentro de un modelo mayor sin salir del ecosistema TF.
- Prototipado rapido en entornos JAX: permite usar el modelo dentro de `jax.jit` y diferenciacion automatica para experimentos de diseno de proteinas.
- Despliegue en entornos sin PyTorch: util en infraestructura donde solo se dispone de TensorFlow Serving o de un runtime JAX.
- Ensenanza y demos: su tamano (35M) permite ejecutarlo en CPU o en GPU consumer para talleres y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias ni comparaciones; los numeros de referencia del ESM-2 35M original (por ejemplo, en tareas de prediccion de estructura o perplejidad en UniRef50) no se reproducen en esta ficha por no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (35M parametros equivalen a ~140 MB de pesos; con activaciones y overhead, cabe holgadamente en cualquier GPU).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo esta sobredimensionado para ellas.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; `keras_bio.hub.pull` para carga directa; TF Serving o un servidor FastAPI con el backend elegido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera procesamiento de miles de secuencias por segundo en GPU y decenas por segundo en CPU para secuencias de longitud moderada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anasrz/keras-bio-esm2-t12-35M (este) | 35M | no disponible | MIT | Hugging Face, Keras 3 |
| facebook/esm2_t12_35M_UR50D | 35M | 1024 residuos | MIT | Hugging Face, PyTorch |
| facebook/esm2_t30_150M_UR50D | 150M | 1024 residuos | MIT | Hugging Face, PyTorch |
| facebook/esm2_t33_650M_UR50D | 650M | 1024 residuos | MIT | Hugging Face, PyTorch |

La diferencia frente a las variantes de Meta es exclusivamente el formato (Keras 3 multi-backend frente a PyTorch) y el mantenedor (anasrz frente a Meta AI). El rendimiento deberia ser identico al original si la conversion es fiel, pero no se aportan pruebas de equivalencia numerica en la informacion disponible.

## Limitaciones y advertencias

- Modelo de proteinas, no de lenguaje: no procesa texto, no responde preguntas y no soporta chat.
- Alucinacion en sentido estricto no aplica, pero las predicciones de mutacion y anotacion funcional pueden ser incorrectas y no deben usarse como unica evidencia en decision clinica o biotecnologica.
- Sesgos de datos: entrenado sobre UniRef50, hereda los sesgos de composicion del dataset (sobrerrepresentacion de ciertas familias y organismos).
- No se documenta verificacion de equivalencia numerica frente al modelo original de Meta; conviene validar antes de usarlo en produccion.
- Repositorio sin descargas ni likes y creado recientemente: sin senales de adopcion ni mantenimiento comunitario.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo original de Meta (tambien MIT) y citar el paper de ESM-2.
- Sin informacion sobre cuantizacion ni formatos GGUF/ONNX: el despliegue esta atado al ecosistema Keras 3.
- Longitud de contexto no confirmada en esta conversion; asumir el limite del original (1024 residuos) con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasrz/keras-bio-esm2-t12-35m
- Modelo original de Meta: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Paper ESM-2 (Lin et al., 2022): https://www.science.org/doi/10.1126/science.ade2574
- Repositorio oficial de ESM en GitHub: https://github.com/facebookresearch/esm
- Documentacion de Keras 3: https://keras.io/keras_3/
