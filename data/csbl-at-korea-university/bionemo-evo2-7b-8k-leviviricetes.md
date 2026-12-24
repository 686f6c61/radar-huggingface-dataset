# CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes

## Resumen

`bionemo-evo2-7b-8k-leviviricetes` es un modelo de lenguaje de 7.000 millones de parametros publicado por el grupo CSBL de la Korea University bajo el identificador `CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes`. Por su nomenclatura, deriva del linaje BioNeMo Evo 2 con una ventana de contexto de 8.000 tokens y un ajuste orientado a genomas de la clase viral Leviviricetes (bacteriofagos de ARN de cadena simple). El repositorio es de acceso publico en Hugging Face con licencia Apache 2.0.

El interes de este modelo es que aplica un modelo genomico fundacional de escala 7B a un dominio biologico muy concreto: la prediccion y el modelado de secuencias de Leviviricetes. Ese enfoque permite tareas de generacion, puntuacion de variantes y diseno in silico de secuencias virales con un contexto de 8.000 nucleotidos, aunque la informacion publicada en el repositorio es minima y no documenta el proceso de entrenamiento.

La model card no incluye descripcion del modelo, datos de entrenamiento ni resultados de evaluacion: la ficha se limita al frontmatter con la licencia. Cualquier afirmacion sobre capacidades, entrenamiento o rendimiento debe tratarse como no verificada hasta que el autor publique documentacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer del linaje Evo 2; no confirmado en la model card) |
| Parametros totales | 7B (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.000 tokens (segun el identificador; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio de secuencias biologicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se listan archivos de pesos en la informacion disponible) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura, los datos de entrenamiento ni el procedimiento de ajuste: el README solo contiene el campo de licencia. La denominacion `bionemo-evo2-7b-8k` sugiere que el modelo parte de BioNeMo Evo 2, un modelo fundacional para secuencias genomicas, con 7.000 millones de parametros y una ventana de 8.000 tokens, mientras que el sufijo `leviviricetes` indica un ajuste sobre secuencias de la clase viral Leviviricetes.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. Este punto debe considerarse un vacio documental importante para evaluar el modelo en produccion.

## Capacidades

- Generacion de secuencias biologicas: el modelo se presenta, por su identificador, como un modelo de secuencias orientado a genomas de Leviviricetes.
- Contexto extendido: la ventana de 8.000 tokens indicada permitiria procesar fragmentos genomicos largos en una sola pasada.
- Puntuacion de secuencias: uso plausible como modelo de likelihood autorregresivo sobre nucleotidos, aunque el autor no lo documenta.
- Generacion de texto conversacional: no disponible.
- Razonamiento, codigo y matematicas: no disponible como capacidades documentadas.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Puntuacion de variantes en fagos Leviviricetes: usar el modelo para calcular la probabilidad de secuencias de referencia y mutantes, de modo que la diferencia de likelihood sirva como criterio de cribado de variantes en estudios de evolucion viral.
- Deteccion de patrones genomicos raros: el contexto de 8.000 tokens permitiria evaluar regiones completas de genomas de ARN, buscando fragmentos con baja probabilidad bajo el modelo como candidatos a inserciones o recombinaciones anomalas.
- Diseno in silico de secuencias: generacion condicionada de fragmentos compatibles con la distribucion estadistica de Leviviricetes aprendida, como fuente de candidatos a validar en laboratorio.
- Aumento de datos para entrenar clasificadores: generacion de secuencias sinteticas realistas para equilibrar conjuntos de datos de clasificacion viral donde las clases minoritarias estan infrarrepresentadas.
- Analisis comparativo entre clados: evaluar la diferencia de likelihood entre genomas de distintos generos de Leviviricetes para cuantificar su distancia estadistica respecto al modelo base.
- Filtrado previo en pipelines bioinformaticos: usar el modelo como primera etapa de cribado sobre candidatos generados por busquedas de homologia, reduciendo el numero de secuencias que pasan a analisis mas costosos.
- Investigacion academica sobre modelos genomicos: servir como punto de partida para ajustes supervisados (fine-tuning) en tareas especificas de biologia de fagos ARN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de perplexidad, exactitud en tareas de anotacion genomica, ni comparaciones frente a otros modelos genomicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion del autor. Como estimacion basada en el tamano de 7B y en practicas habituales del sector, se situaria en torno a 14-16 GB en FP16/BF16 y en 4-6 GB con cuantizacion de 4 bits, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dependeria del formato de pesos que publique el autor, que no se especifica.
- Opciones de despliegue: no disponible (no se documenta si hay pesos en safetensors, GGUF o si existe integracion con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion disponible |
|---|---|---|---|---|
| CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes | 7B (segun identificador) | 8.000 tokens (segun identificador) | Apache 2.0 | Minima (solo licencia) |
| Modelos de la familia BioNeMo Evo 2 | no disponible | no disponible | no disponible | no verificada en esta busqueda |
| Otros modelos genomicos de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para realizar una comparativa tecnica cuantitativa con alternativas de la misma categoria. Las filas de BioNeMo Evo 2 y de otros modelos genomicos no estan verificadas en la informacion proporcionada y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no incluye descripcion, modo de uso, formato de pesos ni ejemplos, lo que impide reproducir el modelo o validar sus resultados.
- Sin evaluaciones publicadas: no hay benchmarks que permitan estimar la calidad de las secuencias generadas ni su fidelidad a la distribucion real de Leviviricetes.
- Riesgo de alucinacion biologica: en modelos generativos de secuencias, el modelo puede producir secuencias plausibles estadisticamente pero inviables biologicamente; toda salida debe validarse con herramientas de anotacion y, cuando aplique, en laboratorio.
- Ambiguedad en la nomenclatura: no se confirma si la derivacion es un ajuste (fine-tuning) del modelo base Evo 2 ni que parametros se congelaron; la arquitectura y el contexto de 8.000 tokens son inferencias no verificadas.
- Alcance restringido al dominio: el modelo esta orientado a la clase Leviviricetes; su uso fuera de ese dominio viral no esta respaldado por documentacion.
- Estabilidad del repositorio: con 0 descargas y 0 likes en el momento de la consulta, el modelo no cuenta con validacion de comunidad.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero el autor no detalla si se aplican restricciones adicionales derivadas del modelo base original.
- Fenomenos de olvido catastrofico: si se trata de un ajuste sobre un modelo base, sus capacitades fuera del dominio de Leviviricetes pueden haberse degradado; no hay datos para comprobarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
