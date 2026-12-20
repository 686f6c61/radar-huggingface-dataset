# fdd27-gr3/ana-distilbert-base-uncased-r496fc2cc-5d21-4556-807c-20a2824057df

## Resumen

`ana-distilbert-base-uncased-r496fc2cc-5d21-4556-807c-20a2824057df` es un clasificador binario de discurso de odio (hate speech) obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`. Lo ha desarrollado el grupo 3 de la asignatura FDD (UDC, curso 2026/2027) dentro de un ejercicio academico identificado por la peticion `496fc2cc-5d21-4556-807c-20a2824057df`, y se publica en Hugging Face bajo el usuario `fdd27-gr3`.

El modelo hereda la arquitectura DistilBERT (transformer encoder destilado de BERT-base, 6 capas, ~67 millones de parametros) y devuelve una etiqueta binaria: `0` para texto no ofensivo y `1` para discurso de odio. La entrada se trunca a 256 tokens, lo que limita su uso a fragmentos cortos como comentarios, tuits o mensajes de foro. Su relevancia es acotada: se trata de una pieza experimental y de bajo coste computacional, util como linea base para tareas de moderacion de contenido en ingles.

Al ser un modelo derivado de DistilBERT con licencia Apache 2.0, es facil de desplegar en CPU o en GPU de gama baja, y compatible con las herramientas estandar de Hugging Face (`transformers`, `text-embeddings-inference`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base, 6 capas) |
| Parametros totales | 66.955.010 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en la entrada de entrenamiento/inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0.3 GB) |

## Arquitectura y entrenamiento

La base es `distilbert-base-uncased`, un encoder tipo transformer de 6 capas obtenido por destilacion de BERT-base, con vocabulario en minusculas y sin distincion de mayusculas. Sobre esa base se ha realizado un ajuste fino supervisado para clasificacion binaria de discurso de odio, con salida de dos clases (`0` no hate speech, `1` hate speech).

El entrenamiento empleo LoRA con posterior fusion de pesos al modelo base, 3 epocas, tasa de aprendizaje 2e-05 y un 80 % de las filas del dataset para entrenar. El dataset citado tiene identificador `74d44fc9-c2a8-4022-abca-846ce73c2bf0`, version `v2`, con 2391 filas de entrenamiento. La evaluacion se realizo sobre un split de test de 299 filas no utilizado ni en entrenamiento ni en la seleccion de la mejor epoca. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve `0` (no discurso de odio) o `1` (discurso de odio).
- Procesamiento de entradas cortas: truncado a 256 tokens, adecuado para comentarios, tuits y mensajes breves.
- Inferencia rapida en CPU y GPU de gama baja por su tamano reducido (~67 M de parametros).
- Compatible con el pipeline `text-classification` de `transformers` y con `text-embeddings-inference`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento.
- Soporte multilingue: solo ingles.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales en ingles: el modelo clasifica cada mensaje como hate speech o no hate speech y permite filtrar automaticamente contenido ofensivo en tiempo real con coste computacional minimo.
- Pre-filtrado en pipelines de moderacion a gran escala: por su rapidez y tamano, puede actuar como primera etapa que descarta contenido claramente no ofensivo antes de pasar a modelos mas grandes o revision humana.
- Linea base academica para experimentos de clasificacion de toxicidad: sirve como referencia para comparar tecnicas de ajuste fino (LoRA, fusion de pesos, hiperparametros) en un entorno docente o de investigacion.
- Deteccion de discurso de odio en tuits o mensajes cortos: el limite de 256 tokens encaja con publicaciones de redes sociales, donde el contexto es breve.
- Etiquetado asistido de datasets: puede preanotar grandes volumenes de texto en ingles para que anotadores humanos revisen y corrijan, acelerando la construccion de corpus.
- Integracion en APIs de moderacion en tiempo real: el modelo cabe en CPU y puede servirse mediante el pipeline de `transformers` o `text-embeddings-inference` con latencias bajas para peticiones individuales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split de test de 299 filas no usado en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0.8127 |
| F1 (macro) | 0.8040 |
| F1 clase 1 | 0.7627 |
| Precision clase 1 | 0.8108 |
| Recall clase 1 | 0.7200 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.27 GB para los pesos (~67 M de parametros), mas overhead de activaciones; en la practica cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer y en CPU sin problema; el cuello de botella sera el throughput de peticiones, no la memoria.
- Opciones de despliegue: pipeline de `transformers`, `text-embeddings-inference` (segun tags del Hub), y exportacion a ONNX o cuantizacion a int8 mediante herramientas estandar si se necesita mayor velocidad.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (ana-distilbert) | ~67 M | 256 tokens | Apache 2.0 | Clasificador binario de hate speech en ingles, ajustado con LoRA |
| `distilbert-base-uncased` | ~66 M | 512 tokens | Apache 2.0 | Modelo base generico; no clasifica hate speech sin ajuste |
| `bert-base-uncased` | ~110 M | 512 tokens | Apache 2.0 | Encoder mayor; requeriria ajuste propio para la tarea |
| `roberta-base` | ~125 M | 512 tokens | MIT | Alternativa comun para clasificacion de toxicidad; requiere ajuste |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no es valido para textos en castellano u otros idiomas.
- La entrada se trunca a 256 tokens, por lo que pierde contexto en documentos largos.
- El conjunto de entrenamiento es pequeno (2391 filas), lo que aumenta el riesgo de sobreajuste y de sesgos derivados de la composicion del dataset.
- El recall de la clase 1 es de 0.72, lo que implica que aproximadamente un 28 % de los casos de hate speech no se detectan; en produccion conviene combinarlo con revision humana.
- Riesgo de alucinacion no aplica (no genera texto), pero si de falsos positivos y falsos negativos en la clasificacion.
- Es un modelo academico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion externa.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias de calidad ni soporte.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a variaciones ortograficas o adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/ana-distilbert-base-uncased-r496fc2cc-5d21-4556-807c-20a2824057df
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
