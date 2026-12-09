# anasrz/keras-bio-hyenadna-tiny-1k

## Resumen

`anasrz/keras-bio-hyenadna-tiny-1k` es una conversion a Keras 3 nativo (multi-backend: TensorFlow, PyTorch y JAX) del modelo genómico HyenaDNA en su variante tiny con longitud de contexto de 1024 tokens, originalmente publicado por LongSafari bajo el identificador `LongSafari/hyenadna-tiny-1k-seqlen-hf`. Lo desarrolla el usuario anasrz y se distribuye bajo licencia Apache 2.0 a traves de la libreria `keras-bio`, un ecosistema para modelos biologicos en Keras.

El modelo no es un LLM de texto: es un modelo de lenguaje causal entrenado sobre secuencias de ADN que emplea el operador Hyena (convoluciones implicitamente long-range combinadas con filtrado de elementos) en lugar de atencion cuadratica. Esto le permite procesar secuencias genomicas largas con un coste computacional lineal respecto a la longitud de contexto, una ventaja clave para tareas de genomica como prediccion de elementos regulatorios o clasificacion de variantes.

La relevancia de esta ficha concreta reside en la portabilidad: al estar reimplementado en Keras 3, puede ejecutarse sobre tres backends distintos sin cambiar el codigo, lo que facilita su integracion en pipelines de investigacion ya existentes en TensorFlow, PyTorch o JAX. El repositorio es de tamano practicamente nulo (0.0 GB) y no registra descargas ni likes en el momento de la consulta, lo que sugiere que se trata de una publicacion reciente o de escasa difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyenaDNA (convoluciones long-range tipo Hyena, transformer alternativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (1k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras 3 nativo (multi-backend: TensorFlow, PyTorch, JAX); formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

HyenaDNA sustituye la atencion por capas Hyena: una combinacion de convoluciones largas implicitamente parametrizadas y filtros de elementos (element-wise gating) que logran un coste subcuadratico y permiten modelar dependencias de largo alcance en secuencias de ADN. La variante tiny con contexto 1k es la mas pequena de la familia HyenaDNA y esta pensada para experimentacion rapida y tareas de contexto corto-medio. La model card no detalla el numero exacto de parametros, la composicion del corpus de entrenamiento ni si se aplicaron tecnicas de ajuste fino como RLHF (no aplicable en este dominio) o entrenamiento supervisado adicional.

La innovacion principal de esta publicacion es la conversion a Keras 3 con soporte multi-backend, que preserva el comportamiento del modelo original de LongSafari mientras permite ejecutarlo indistintamente sobre TensorFlow, PyTorch o JAX. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento (numero de tokens, genomas incluidos) ni sobre procesos de destilacion o decodificacion especulativa.

## Capacidades

- Modelado de lenguaje causal sobre secuencias de ADN (prediccion del siguiente nucleotido).
- Extraccion de representaciones (embeddings) de secuencias genomicas para tareas downstream.
- Clasificacion de secuencias y variantes genomicas mediante ajuste fino.
- Prediccion de elementos regulatorios y regiones funcionales del genoma.
- Procesamiento de contexto de hasta 1024 pares de bases en una sola pasada.
- Ejecucion multi-backend (TensorFlow, PyTorch, JAX) sin cambios de codigo.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM de texto.
- No dispone de capacidades multilingues ni de vision/audio.

## Casos de uso

- Prediccion de elementos regulatorios: el modelo puede clasificar regiones de ADN de hasta 1024 pb para identificar promotores o enhancers, aprovechando su capacidad de capturar dependencias de largo alcance sin coste cuadratico.
- Clasificacion de variantes genomicas: ajustando una cabeza de clasificacion sobre los embeddings del modelo se pueden evaluar variantes SNP y su posible impacto funcional en ventanas de contexto de 1 kb.
- Anotacion de secuencias en pipelines bioinformaticos: integrado via `keras_bio.hub.pull`, permite incorporar un modelo genomico preentrenado a flujos existentes en TensorFlow o JAX sin reescribir el codigo.
- Investigacion en modelos de lenguaje biologico: sirve como baseline ligero para comparar arquitecturas Hyena frente a transformers en tareas de genomica.
- Generacion de secuencias sinteticas de ADN: al ser un modelo causal, puede muestrear secuencias plausibles para experimentos de diseno in silico.
- Prototipado rapido en entornos con recursos limitados: su tamano tiny y contexto de 1k permiten iterar en GPU de consumo o incluso CPU para pruebas iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano tiny y contexto de 1k, se espera que quepa holgadamente en GPU de consumo, aunque no se confirman cifras.
- GPU recomendadas: no disponible; cualquier GPU con soporte para TensorFlow, PyTorch o JAX deberia ser suficiente.
- Cabe en GPU de consumo: muy probablemente si (variante tiny, contexto 1k), sin datos oficiales.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-hyenadna-tiny-1k | no disponible (tiny) | 1024 | HyenaDNA en Keras 3 | Apache 2.0 | Hugging Face |
| LongSafari/hyenadna-tiny-1k-seqlen-hf | no disponible (tiny) | 1024 | HyenaDNA original (PyTorch) | no disponible en esta ficha | Hugging Face |
| Nucleotide Transformer (variantes) | cientos de millones a miles de millones | variable | Transformer | variable segun variante | Hugging Face |

## Limitaciones y advertencias

- Modelo de dominio biologico: no es un LLM de texto y no debe usarse para generacion de lenguaje natural.
- Contexto limitado a 1024 pares de bases; secuencias mas largas requieren truncado o ventaneo.
- No se documentan sesgos especificos, pero el rendimiento dependera del sesgo del corpus genomico de entrenamiento original (posible sobrerrepresentacion de genomas humanos de referencia).
- Riesgo de alucinacion en la generacion de secuencias: las secuencias sinteticas deben validarse experimentalmente.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por la comunidad en el momento de la consulta.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia del modelo original de LongSafari antes de usos comerciales.
- No se documentan requisitos de hardware ni benchmarks, lo que dificulta estimar su rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-hyenadna-tiny-1k
- Modelo original: https://huggingface.co/LongSafari/hyenadna-tiny-1k-seqlen-hf
