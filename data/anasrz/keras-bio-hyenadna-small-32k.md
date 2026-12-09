# anasrz/keras-bio-hyenadna-small-32k

## Resumen

HyenaDNA small 32k es un modelo de lenguaje genómico de largo alcance convertido a Keras 3 nativo con soporte multi-backend (TensorFlow, PyTorch y JAX). El modelo original procede de LongSafari (`LongSafari/hyenadna-small-32k-seqlen-hf`) y esta adaptacion la publica el usuario anasrz bajo el paraguas de la libreria `keras-bio`, orientada a modelos biologicos en el ecosistema Keras.

La relevancia de este modelo radica en su arquitectura Hyena, que sustituye la atencion cuadratica del transformer por operadores de convolucion implicita de largo alcance, permitiendo procesar secuencias de ADN de hasta 32.000 tokens (bases) con un coste computacional subcuadratico. Esto lo hace adecuado para tareas genomicas que requieren contexto extenso, como la prediccion de elementos regulatorios o la anotacion de variantes.

La publicacion es reciente (diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que se trata de una conversion de disponibilidad temprana. No se dispone de informacion sobre el pipeline de la tarea ni de los idiomas soportados, aunque por su naturaleza biologica no aplica el concepto de idioma natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hyena (convolucion implicita de largo alcance, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (bases de ADN) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias genomicas); idiomas naturales no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos Keras nativos presumiblemente, sin confirmar) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura HyenaDNA, que combina convoluciones implicitas de largo alcance con capas de proyeccion lineal para modelar dependencias en secuencias muy largas sin el coste cuadratico de la atencion. La variante "small" con contexto de 32k esta disenada para tareas de modelado de lenguaje genomico autorregresivo (causal LM) sobre secuencias de ADN.

La conversion a Keras 3 permite ejecutar el mismo modelo sobre TensorFlow, PyTorch y JAX sin cambios en el codigo, lo que facilita su integracion en pipelines existentes y su despliegue en distintos backends de hardware. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. Tampoco se documentan innovaciones adicionales mas alla de la propia arquitectura Hyena.

## Capacidades

- Modelado de lenguaje causal sobre secuencias de ADN (prediccion de la siguiente base).
- Procesamiento de contexto genomico largo de hasta 32.000 bases, adecuado para regiones regulatorias y elementos distales.
- Extraccion de representaciones (embeddings) de secuencias genomicas para tareas downstream.
- Ejecucion multi-backend: TensorFlow, PyTorch y JAX mediante Keras 3.
- Carga directa mediante `HyenaDNAForCausalLM.from_pretrained` o `keras_bio.hub.pull`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Anotacion de elementos regulatorios: el modelo puede procesar ventanas de hasta 32.000 bases para predecir regiones promotoras o enhancers, aprovechando su contexto largo para capturar interacciones distales.
- Prediccion de efectos de variantes: dado un fragmento genomico con una variante, el modelo puede estimar el impacto en la probabilidad de la secuencia, util en estudios de asociacion.
- Modelado de lenguaje genomico para preentrenamiento: sirve como base para fine-tuning en tareas especificas como clasificacion de secuencias o prediccion de expresion genica.
- Extraccion de embeddings para busqueda de similitud genomica: las representaciones internas pueden usarse para agrupar secuencias funcionalmente relacionadas.
- Investigacion en arquitecturas eficientes: al ser una implementacion Keras 3 multi-backend, es util para comparar rendimiento entre TensorFlow, PyTorch y JAX en cargas biologicas.
- Prototipado rapido en entornos Keras: equipos que ya trabajan con Keras pueden integrar el modelo sin cambiar de stack, usando `keras_bio.hub.pull` para cargarlo en una linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se especifica el numero de parametros).
- GPU recomendadas: no disponible; al ser un modelo "small" de 32k de contexto, es probable que quepa en GPUs consumer, pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga via `keras_bio`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-hyenadna-small-32k | no disponible | 32.000 bases | Hyena (Keras 3) | Apache 2.0 | Hugging Face (0 descargas) |
| LongSafari/hyenadna-small-32k-seqlen-hf | no disponible | 32.000 bases | Hyena (original) | no disponible | Hugging Face |
| Nucleotide Transformer (InstaDeep) | no disponible | variable (hasta 1.000 bases tipico) | Transformer | no disponible | Hugging Face |

La comparativa se limita a la arquitectura y el contexto, ya que no hay datos de rendimiento publicados para esta conversion. El modelo original de LongSafari es la referencia directa; la version Keras 3 anade portabilidad multi-backend pero no cambia la arquitectura subyacente.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan sesgos; al operar sobre ADN, los sesgos potenciales estarian en la composicion del dataset de entrenamiento original, no detallada.
- Riesgo de alucinacion: como modelo de lenguaje causal, puede generar secuencias plausibles pero biologicamente invalidas; no debe usarse como unica fuente en decisiones clinicas.
- Contexto limitado a 32.000 bases; secuencias mayores requieren truncamiento o segmentacion.
- No aplica soporte multilingue en el sentido de idiomas naturales.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo original de LongSafari antes de redistribuir.
- El repo tiene 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que el tamano es minimo; conviene verificar la integridad de los archivos antes de usarlo.
- No hay informacion sobre cuantizacion ni formatos alternativos (GGUF, etc.), lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-hyenadna-small-32k
- Modelo original: https://huggingface.co/LongSafari/hyenadna-small-32k-seqlen-hf
- Libreria keras-bio: no disponible (no se proporciona enlace en la informacion)
- Paper de HyenaDNA: no disponible en la informacion proporcionada
- Repositorio de Keras 3: no disponible en la informacion proporcionada
