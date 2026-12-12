# CSBL-at-Korea-University/mamba2-distill-evo2-7b-8k

## Resumen

mamba2-distill-evo2-7b-8k es un modelo publicado en Hugging Face por el grupo CSBL (Computational Synthetic Biology Lab) de la Universidad de Corea. Por el nombre se deduce que se trata de un modelo de 7.000 millones de parametros basado en la arquitectura Mamba-2, destilado a partir de Evo 2 (el modelo genomico de gran escala desarrollado por Arc Institute) y con una ventana de contexto de 8.000 tokens. El prefijo "distill" indica que el modelo se ha entrenado mediante destilacion de conocimiento desde un modelo profesor de mayor tamano hacia una arquitectura de espacio de estados (SSM) mas eficiente.

La propuesta resulta relevante porque combina dos tendencias recientes: por un lado, las arquitecturas SSM como Mamba-2, que ofrecen coste de inferencia lineal respecto a la longitud de secuencia frente a la atencion cuadratica de los transformers; por otro, la aplicacion de estas arquitecturas al dominio genomico, donde las secuencias de ADN son extremadamente largas y los modelos de atencion resultan costosos. Un modelo de 7B en formato Mamba-2 con contexto de 8k podria procesar secuencias biologicas con menor huella de memoria que un transformer equivalente.

No obstante, la model card publicada esta practicamente vacia: solo contiene la declaracion de licencia Apache 2.0, sin descripcion, sin datos de entrenamiento, sin benchmarks ni instrucciones de uso. Cualquier dato tecnico adicional debe considerarse no disponible hasta que el autor publique documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (SSM), segun el nombre del modelo; no confirmado en la model card |
| Parametros totales | 7B (inferido del sufijo "7b"; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.000 tokens (inferido del sufijo "8k") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Segun la nomenclatura del repositorio, el modelo emplearia una arquitectura Mamba-2, es decir, un modelo de espacio de estados estructurado con matrices de transicion escalares y multiplicacion paralela en bloques, que reduce el coste computacional a lineal en la longitud de secuencia. El sufijo "distill" sugiere un proceso de destilacion de conocimiento, presumiblemente desde Evo 2 (modelo genomico de Arc Institute) hacia esta variante de 7B, lo que implicaria un entrenamiento sobre secuencias de ADN y posiblemente datos de texto biologico asociado.

El sufijo "evo2" refuerza la hipotesis de que el modelo profesor es Evo 2 y que el dominio de entrenamiento es genomico. Sin embargo, la model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni detalles del procedimiento de destilacion (temperatura, funcion de perdida, capas alineadas). Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion y modelado de secuencias, presumiblemente orientado a secuencias genomicas (ADN) dado el origen Evo 2.
- Posible capacidad de scoring de variantes y prediccion de efectos funcionales, si hereda las funciones del modelo profesor; no confirmado.
- Ventana de contexto de 8.000 tokens, adecuada para fragmentos genomicos de tamano medio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Analisis de fragmentos genomicos: procesar ventanas de hasta 8.000 nucleotidos para tareas de clasificacion o scoring, aprovechando el coste lineal de Mamba-2 en secuencias largas.
- Investigacion en arquitecturas SSM aplicadas a biologia: servir como punto de partida para experimentos de destilacion y comparacion frente a transformers genomicos.
- Prototipado academico: al estar bajo Apache 2.0 y tener 7B parametros, es viable ejecutarlo en infraestructura de laboratorio para validar hipotesis antes de escalar a modelos mayores.
- Generacion de secuencias sinteticas de ADN en entornos controlados de investigacion, siempre que se valide empiricamente la calidad de las muestras.
- Fine-tuning especifico de tareas genomicas (promotores, enhancers, splicing) sobre el checkpoint base, dado el tamano manejable del modelo.
- Evaluacion comparativa de eficiencia: medir throughput y consumo de memoria frente a transformers de tamano similar en cargas de secuencias largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14 GB para 7B parametros, mas overhead de estados SSM y cache de secuencia.
- VRAM estimada en cuantizacion 8 bits: en torno a 7-8 GB; en 4 bits: en torno a 4-5 GB (estimaciones genericas para 7B, no verificadas para esta arquitectura).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y fine-tuning; RTX 4090 (24 GB) o RTX 3090 para inferencia en FP16.
- Cabe en GPU consumer: previsiblemente si, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantizacion, siempre que existan kernels Mamba-2 compatibles.
- Opciones de despliegue: vLLM y llama.cpp incluyen soporte parcial de Mamba/Mamba-2; la compatibilidad con este checkpoint concreto no esta confirmada. TGI no soporta Mamba de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| mamba2-distill-evo2-7b-8k | 7B (inferido) | 8k (inferido) | Mamba-2 (inferido) | Apache 2.0 | Sin documentacion ni benchmarks |
| Evo 2 (Arc Institute) | no disponible | no disponible | Transformer (StripedHyena en Evo 1) | no disponible | Modelo profesor probable; genomico |
| Mamba-2 7B (referencia) | 7B | variable | Mamba-2 | Apache 2.0 | Base arquitectonica; sin dominio genomico |
| Nucleotide Transformer | 50M-2.5B | hasta 12k | Transformer | varias | Modelos genomicos comparables en dominio |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible.

## Limitaciones y advertencias

- La model card esta vacia: no hay garantia documentada sobre datos de entrenamiento, sesgos, ni procedencia del corpus.
- Riesgo elevado de alucinacion en cualquier uso generativo, especialmente en dominio biologico donde las secuencias inventadas pueden parecer plausibles.
- No se ha verificado que los pesos sean cargables ni que la arquitectura declarada coincida con el contenido del repositorio.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la ausencia de documentacion sobre el dataset de entrenamiento impide evaluar riesgos de contaminacion o licencias de terceros en los datos.
- No se debe emplear en aplicaciones clinicas o de diagnostico sin validacion independiente y supervision experta.
- La ventana de 8k puede ser insuficiente para genomas completos o regiones regulatorias extensas.

## Enlaces

- Hugging Face: https://huggingface.co/CSBL-at-Korea-University/mamba2-distill-evo2-7b-8k
- Evo 2 (Arc Institute), referencia del modelo profesor: https://arcinstitute.org/news/evo-2
- Paper de Mamba-2 (Dao y Gu): https://arxiv.org/abs/2405.21060
- Repositorio oficial de Mamba: https://github.com/state-spaces/mamba
