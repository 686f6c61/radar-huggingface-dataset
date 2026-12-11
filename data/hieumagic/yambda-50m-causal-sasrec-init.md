# HieuMagic/yambda-50m-causal-sasrec-init

## Resumen

Yambda-50M Strictly Causal SASRec Initializer es un conjunto de pesos de inicializacion para un modelo de recomendacion secuencial basado en la arquitectura SASRec (Self-Attentive Sequential Recommendation). Lo publica el usuario HieuMagic en Hugging Face y no es un modelo de lenguaje generativo, sino un inicializador de las tablas de embeddings de items y posiciones que se usaria como punto de partida para entrenar un recomendador secuencial. El repositorio ocupa 0,2 GB y contiene unicamente dos tensores: la tabla de embeddings de items en BF16 con forma `[870661, 128]` y la tabla de embeddings posicionales en FP32 con forma `[256, 128]`.

El modelo se entrena exclusivamente sobre la particion publica de 50 millones de escuchas del dataset `yandex/yambda` (arXiv:2505.22238), respetando un corte estrictamente causal: solo se usan eventos con `timestamp < 25.823.600` y un catalogo de 870.660 items. El autor declara que no se ha accedido a ningun dato futuro ni a la particion Global Temporal Split (`>= 25.913.600`), lo que evita fuga de informacion temporal en la evaluacion.

Es relevante para investigadores en sistemas de recomendacion que quieran reproducir experimentos sobre Yambda con un punto de partida limpio y sin contaminacion temporal, y para quienes necesiten un inicializador de embeddings de items a escala de 870.000 entidades con dimension 128. No es un modelo utilizable para generacion de texto, razonamiento ni ninguna tarea de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SASRec (Self-Attentive Sequential Recommendation) |
| Parametros totales | no disponible (el repo solo contiene tablas de embeddings: 870.661 x 128 en BF16 y 256 x 128 en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 posiciones (dimension de `pos_emb.weight`) |
| Tipos de cuantizacion | BF16 (embeddings de items), FP32 (embeddings posicionales); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores PyTorch (`item_emb.weight`, `pos_emb.weight`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

SASRec es un transformer autoregresivo de recomendacion secuencial que modela la siguiente interaccion a partir del historial de items del usuario mediante self-attention. En este repositorio solo se distribuyen las tablas de embeddings (items y posiciones), no el cuerpo del transformer ni la cabeza de prediccion, por lo que se trata de un inicializador parcial y no de un modelo completo listo para inferencia.

El entrenamiento se realiza exclusivamente sobre la particion de 50 millones de escuchas de `yandex/yambda`, con un corte causal estricto en `TRAIN_END = 25.823.600` y un catalogo de ajuste de 870.660 items. El autor documenta los hashes SHA-256 del checkpoint FP32 de origen (`7004a171...a030dced`) y del inicializador BF16 (`119c6540...fa9215`) para verificacion de integridad. No se especifican en la informacion disponible el numero de tokens o interacciones exactas de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Modelado de secuencias de interacciones de usuario para recomendacion de siguiente item.
- Inicializacion de embeddings de items a escala de 870.661 entidades con dimension 128.
- Embeddings posicionales para secuencias de hasta 256 posiciones.
- Punto de partida reproducible para entrenar un SASRec completo sobre Yambda sin fuga temporal.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo linguistico).

## Casos de uso

- Reproduccion de experimentos sobre Yambda: usar el inicializador como punto de partida para entrenar un SASRec completo y comparar resultados con el split causal estricto, evitando fuga de informacion temporal.
- Baseline de recomendacion secuencial: cargar las tablas de embeddings y anadir un cuerpo transformer y una cabeza de prediccion para obtener un recomendador de siguiente escucha.
- Investigacion en evaluacion temporal: el corte causal documentado permite construir pipelines de evaluacion donde el conjunto de test queda estrictamente despues del entrenamiento.
- Transferencia a dominios de streaming musical: los embeddings de items aprendidos sobre 50 millones de escuchas sirven como inicializacion para fine-tuning en catalogos musicales propios con vocabulario compatible.
- Verificacion de integridad de artefactos: los hashes SHA-256 publicados permiten auditar la cadena de procedencia entre el checkpoint FP32 y el inicializador BF16 en pipelines de MLOps.
- Estudio de sesgos de popularidad en recomendacion: analizar la distribucion de los embeddings de items para detectar concentracion en items populares dentro del catalogo de 870.660 entidades.
- Docencia y prototipado: por su tamano reducido (0,2 GB) y licencia Apache 2.0, es adecuado para practicas de sistemas de recomendacion secuencial en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para cargar los embeddings: aproximadamente 0,2 GB (870.661 x 128 en BF16 mas 256 x 128 en FP32), sin contar el cuerpo del transformer que el usuario deba anadir.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para cargar los tensores; para entrenar el SASRec completo se recomienda al menos una RTX 3090 o A100 segun el tamano de batch y la longitud de secuencia.
- Cabe en GPU consumer: si, con amplio margen para los embeddings; el requisito real dependera del cuerpo del modelo que se anada.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un recomendador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yambda-50M Causal SASRec Init (este) | embeddings de 870.661 x 128 + 256 x 128 | 256 posiciones | Apache 2.0 | Hugging Face |
| SASRec original (paper) | no disponible | configurable | codigo de referencia | repositorio de paper |
| BERT4Rec | no disponible | configurable | codigo de referencia | repositorio de paper |
| Otros inicializadores Yambda | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene tablas de embeddings, no el cuerpo del transformer ni la cabeza de prediccion; no puede usarse para inferencia directa sin anadir arquitectura.
- El catalogo de items esta fijado a 870.661 entidades del split de entrenamiento de Yambda; no generaliza a items fuera de ese vocabulario.
- La longitud de secuencia esta limitada a 256 posiciones por el tamano de `pos_emb.weight`.
- Riesgo de sesgo de popularidad y de exposicion heredado del dataset Yambda, que refleja el comportamiento de una plataforma musical concreta.
- Aunque el corte es estrictamente causal, cualquier evaluacion debe respetar el mismo `TRAIN_END` para evitar fuga temporal; el autor declara no haber accedido al Global Temporal Split.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de uso del dataset `yandex/yambda` subyacente.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- No hay informacion sobre calibracion, estabilidad del entrenamiento ni sensibilidad a hiperparametros.

## Enlaces

- Hugging Face: https://huggingface.co/HieuMagic/yambda-50m-causal-sasrec-init
- Dataset Yambda: https://huggingface.co/datasets/yandex/yambda
- Paper Yambda: https://arxiv.org/abs/2505.22238
