# brunibrun/atlas-gemma-scope-2b-pt-res-16k-l20

## Resumen

Atlas-Alignment `gemma-scope-2b-pt-res-16k-l20` es un artefacto de interpretabilidad, no un modelo de lenguaje generativo. Lo publica el desarrollador brunibrun como parte del trabajo "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413). El repositorio contiene un conjunto de matrices de alineamiento que proyectan las activaciones internas de 36 capas de distintos modelos "sujeto" (Qwen2.5, Llama-3.1, DeepSeek-R1-Distill, Gemma-2, GPT-2, Ministral, entre otros) sobre el espacio de caracteristicas de un autoencoder disperso (SAE) de referencia.

El atlas de destino es el SAE `google/gemma-scope-2b-pt-res` en la capa `layer_20`, anchura 16k y L0 medio de 71, aplicado sobre `google/gemma-2-2b` en `model.layers[20]`. Ese espacio tiene 16.384 caracteristicas, cada una de las cuales cuenta con una descripcion semantica en lenguaje natural. La matriz de alineamiento de cada capa sujeto permite buscar, describir y dirigir (steer) el modelo sujeto a traves del atlas comun, sin necesidad de entrenar un SAE especifico para cada modelo.

La relevancia de este artefacto es que aborda el problema de la transferibilidad de la interpretabilidad: entrenar SAE por modelo es costoso y los diccionarios resultantes no son comparables entre si. Al alinear las activaciones de multiples modelos sobre un unico atlas, se pueden reutilizar las descripciones de caracteristicas y las tecnicas de steering de forma uniforme. El repositorio pesa 23,6 GB y se distribuye bajo licencia Apache 2.0. La libreria asociada es `atlas-alignment`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de alineamiento lineal entre espacios de activacion y un SAE de referencia (no es un modelo de lenguaje) |
| Parametros totales | no disponible (el repo contiene 36 matrices; el mayor shape es 14.336 x 16.384 por capa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo sujeto sobre el que se aplique) |
| Tipos de cuantizacion | no disponible (matrices en coma flotante; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (heredados del modelo sujeto en cada caso) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria `atlas-alignment`; el SAE de referencia usa `params.npz`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un modelo generativo. Es una coleccion de matrices de alineamiento que mapean el espacio de activaciones de una capa concreta de un modelo sujeto al espacio de 16.384 caracteristicas del SAE `gemma-scope-2b-pt-res` (capa 20 de `gemma-2-2b`). Cada fila `i` de una matriz representa la direccion en el espacio del atlas correspondiente a la caracteristica `i` del sujeto, de modo que se puede proyectar una activacion del sujeto al atlas, buscar caracteristicas interpretables y aplicar steering en sentido inverso.

El repositorio documenta varios metodos de alineamiento: Procrustes ortogonal (el mas frecuente), covarianza, correlacion cruzada, regresion lineal y Semantic Lens. Las matrices cubren capas de tipo `mlp.act_fn` y de residual (`res`), con dimensiones que van desde 768 x 16.384 (GPT-2 capa 8 residual) hasta 14.336 x 16.384 (capas MLP de Llama-3.1-8B y DeepSeek-R1-Distill-Llama-8B). El modelo base declarado en los metadatos incluye Qwen2.5-0.5B, 1.5B y 3B, Qwen3.5-2B y 4B, DeepSeek-R1-Distill-Llama-8B, Gemma-2-2B, GPT-2, Llama-3.1-8B, Llama-3.1-8B-Instruct y Ministral-8B-Instruct; la tabla del README detalla las 36 alineaciones concretas por capa y metodo.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de calibracion ni si hubo ajuste fino adicional mas alla del calculo de las matrices.

## Capacidades

- Proyeccion de activaciones de un modelo sujeto al espacio de 16.384 caracteristicas del atlas comun.
- Busqueda y descripcion de caracteristicas interpretables en terminos del atlas de Gemma Scope.
- Steering de la generacion del modelo sujeto mediante direcciones del atlas (activacion o supresion de conceptos).
- Comparacion cruzada de caracteristicas entre modelos distintos (Qwen, Llama, DeepSeek, Gemma, GPT-2, Ministral) sobre un mismo vocabulario de conceptos.
- Reutilizacion de descripciones semanticas ya existentes en el SAE de referencia, sin reentrenar diccionarios por modelo.
- Soporte de multiples metodos de alineamiento (Procrustes ortogonal, covarianza, correlacion cruzada, regresion lineal, Semantic Lens) para contrastar resultados.
- No realiza generacion de texto, razonamiento, codigo ni vision por si mismo: esas capacidades dependen del modelo sujeto sobre el que se aplique.
- No soporta tool calling ni comportamiento agentico de forma nativa.

## Casos de uso

- Auditoria de caracteristicas en produccion: aplicar la alineacion sobre Llama-3.1-8B-Instruct en la capa 19 para inspeccionar que caracteristicas del atlas se activan ante un prompt y detectar conceptos problematicos antes de desplegar.
- Steering controlado de un modelo sujeto: usar la matriz inversa para desplazar activaciones hacia o desde direcciones del atlas y modular el tono, el registro o la presencia de topicos concretos sin reentrenar.
- Investigacion comparativa entre modelos: alinear Qwen2.5-0.5B, Gemma-2-2B y GPT-2 sobre el mismo atlas y comparar que caracteristicas emergen en cada familia y capa.
- Deteccion de sesgos y conceptos latentes: buscar en el atlas caracteristicas asociadas a estereotipos y verificar su presencia en las capas de un modelo sujeto concreto.
- Monitorizacion de modelos de razonamiento: aplicar la alineacion sobre DeepSeek-R1-Distill-Llama-8B en capas 12, 19, 25 y 30 para observar como evolucionan las caracteristicas a lo largo de la cadena de razonamiento.
- Docencia e investigacion en interpretabilidad mecanicista: disponer de un atlas comun y matrices precalculadas reduce el coste de entrada para experimentos de feature analysis sin entrenar SAE propios.
- Red teaming asistido: identificar direcciones del atlas correlacionadas con contenido no deseado y medir su activacion en un modelo sujeto antes de exponerlo a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README no incluye metricas cuantitativas de fidelidad de alineamiento, reconstruccion ni tasas de exito de steering.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 23,6 GB; conviene disponer de al menos 30 GB libres para descarga y descompresion.
- Memoria: cargar una sola matriz de 14.336 x 16.384 en float32 requiere aproximadamente 0,9 GB de RAM; el conjunto completo de 36 matrices puede superar los 20 GB si se cargan simultaneamente.
- GPU: no requiere GPU para cargar las matrices; para el steering en linea hace falta ejecutar el modelo sujeto, con los requisitos propios de este (por ejemplo, Llama-3.1-8B en bf16 necesita unos 16 GB de VRAM).
- Consumer GPU: las matrices caben en cualquier GPU moderna; el modelo sujeto condiciona el requisito real (una RTX 4090 de 24 GB puede alojar Llama-3.1-8B en bf16 o en cuantizacion 8 bits).
- Despliegue: la libreria `atlas-alignment` (pip) para cargar `Atlas` y `Alignment`; para el modelo sujeto se usan los runners habituales (vLLM, llama.cpp, TGI, transformers), con hooks de activacion para extraer y proyectar estados internos.
- Latencia y throughput: no disponibles; dependen enteramente del modelo sujeto y del coste de las operaciones matriciales de proyeccion (despreciable frente a la inferencia del modelo).

## Comparativa con modelos similares

| Artefacto | Tipo | Modelos cubiertos | Espacio destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Alignment (este repo) | Matrices de alineamiento | 11 modelos, 36 capas | SAE Gemma Scope 2B res 16k L0 71 capa 20 | Apache 2.0 | Hugging Face |
| google/gemma-scope-2b-pt-res | SAE de referencia | Solo Gemma-2-2B | 16.384 caracteristicas | Gemma Terms | Hugging Face |
| SAE especificos por modelo (p. ej. Llama Scope) | SAE entrenado por modelo | Un unico modelo | Espacio propio del modelo | Variable | Hugging Face |

La ventaja del artefacto frente a SAE especificos es la comparabilidad entre modelos; la desventaja es que la fidelidad de la alineacion depende del metodo y de la capa, y no se publican metricas al respecto en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts por si mismo; requiere un modelo sujeto y codigo de extraccion de activaciones.
- La calidad de la alineacion varia por capa y metodo; sin metricas publicadas no se puede garantizar fidelidad en todos los casos.
- El atlas de destino esta fijado a la capa 20 de Gemma-2-2B; caracteristicas que no existan en ese SAE no seran representables.
- El steering puede degradar la coherencia del modelo sujeto si se aplica con magnitudes altas; conviene calibrar la escala por capa.
- Riesgo de interpretacion erronea: una direccion alineada no implica causalidad; los resultados deben validarse con intervenciones contrafactuales.
- Licencia Apache 2.0 para las matrices, pero los modelos sujeto (Llama, Gemma, Ministral) tienen sus propias licencias que pueden restringir el uso comercial del pipeline completo.
- Sin descargas ni likes en el momento de la consulta; ecosistema joven y sin validacion independiente conocida.
- No se documentan sesgos especificos del artefacto; los sesgos heredados dependen del modelo sujeto.

## Enlaces

- Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2b-pt-res-16k-l20
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE de referencia: https://huggingface.co/google/gemma-scope-2b-pt-res
- Modelo base del atlas: https://huggingface.co/google/gemma-2-2b
