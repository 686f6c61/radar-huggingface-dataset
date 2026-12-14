# namuguru/graft-400m

## Resumen

Graft-400m es un crosscoder (un tipo de sparse autoencoder entrenado sobre las activaciones de dos o mas modelos simultaneamente) publicado por el usuario namuguru en Hugging Face. Su proposito no es la generacion de texto, sino la interpretabilidad mecanistica: descomponer las representaciones internas de redes neuronales en caracteristicas dispersas y comparables entre modelos, lo que permite estudiar que rasgos comparten y cuales son especificos de cada uno. El nombre "graft" sugiere un enfoque de injerto o transferencia de caracteristicas entre modelos.

El repositorio tiene un tamano de 1,2 GB, lo que es coherente con un crosscoder de aproximadamente 400 millones de parametros (de ahi el sufijo del nombre) almacenado en precision de 16 o 32 bits. Esta etiquetado con los tags crosscoder, sparse-autoencoder, interpretability y training-dynamics, y fue entrenado sobre el dataset namuguru/canopy-crosscoder. La ficha no documenta que modelos concretos se usaron como fuente de activaciones ni la dimension del espacio latente.

Es relevante ahora porque los crosscoders se han consolidado como herramienta de referencia para comparar modelos de lenguaje a nivel de caracteristicas, detectar divergencias tras fine-tuning y auditar cambios introducidos por RLHF. El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder entrenado sobre activaciones de multiples modelos) |
| Parametros totales | aproximadamente 400 M (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a la tarea de interpretabilidad) |
| Licencia | other (terminos personalizados; acceso gated) |
| Formato de pesos | no disponible (repo de 1,2 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La arquitectura es la de un crosscoder: una extension del sparse autoencoder estandar en la que el encoder recibe activaciones de varios modelos (o de varias capas) y aprende un diccionario latente compartido, con componentes por modelo que capturan las diferencias. El objetivo de entrenamiento combina una penalizacion de dispersidad (tipicamente L1 o similar) con la reconstruccion de las activaciones de cada modelo fuente. El tag training-dynamics indica que el trabajo presta atencion a la evolucion de las caracteristicas durante el entrenamiento, no solo al resultado final.

Los datos de entrenamiento proceden del dataset namuguru/canopy-crosscoder, que presumiblemente contiene activaciones extraidas de los modelos de origen sobre un corpus de texto. No se especifica en la informacion disponible el numero de tokens, la composicion del corpus, los modelos fuente ni si se aplicaron tecnicas de regularizacion adicionales (por ejemplo, resampleo de caracteristicas muertas o decodificacion con restricciones de no negatividad). Tampoco se documenta si hubo ajuste fino con preferencias; no aplica en un modelo de este tipo.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de modelos de lenguaje.
- Comparacion de representaciones entre modelos: identificacion de caracteristicas compartidas y especificas de cada modelo fuente.
- Analisis de dinamica de entrenamiento: seguimiento de como aparecen, se estabilizan o desaparecen caracteristicas a lo largo del entrenamiento.
- Interpretabilidad mecanistica: soporte para estudios de circuitos, deteccion de caracteristicas asociadas a conceptos concretos y auditoria de comportamientos.
- No genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.
- No se documentan capacidades multilingues; el idioma de las activaciones depende del corpus de entrenamiento, no disponible.

## Casos de uso

- Auditoria de cambios tras fine-tuning: entrenar o consultar el crosscoder sobre las activaciones de un modelo base y su version ajustada para localizar que caracteristicas se han modificado, lo que ayuda a detectar derivas de comportamiento antes de desplegar.
- Estudio de transferencia entre modelos: comparar las representaciones de dos modelos de distinta familia o tamano para identificar que conceptos son universales y cuales dependen de la arquitectura o de los datos.
- Analisis de seguridad y alineamiento: localizar caracteristicas asociadas a comportamientos indeseados (toxicidad, sycophancy, refusal) y verificar si persisten entre versiones del modelo.
- Investigacion academica en interpretabilidad: usar el diccionario latente como base para experimentos de monosemanticidad, intervencion causal o steering de activaciones.
- Deteccion de caracteristicas muertas o redundantes: el analisis de dinamica de entrenamiento permite diagnosticar problemas en el proceso de entrenamiento de SAEs y crosscoders propios.
- Educacion y divulgacion: servir como ejemplo reproducible de crosscoder para cursos o talleres sobre interpretabilidad mecanistica, dado su tamano manejable (1,2 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se documentan metricas de reconstruccion (varianza explicada, L0, perdida de reconstruccion), que son las habituales para evaluar crosscoders.

## Requisitos de hardware

- Almacenamiento: 1,2 GB de pesos; se recomienda al menos 5 GB libres para el dataset de activaciones asociado.
- VRAM estimada para inferencia: en torno a 1-2 GB si los pesos estan en fp16 y se procesan lotes pequenos; el cuello de botella suele ser la memoria para las activaciones de entrada, no el propio crosscoder.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para cargar el modelo; para procesar grandes volumenes de activaciones conviene una A100 o H100.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: carga directa con PyTorch y safetensors; para analisis a gran escala, frameworks de SAE como SAELens o nnsight. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-400m | Crosscoder | aproximadamente 400 M | no aplica | other (gated) | Hugging Face, acceso restringido |
| SAEs de Gemma Scope | Sparse autoencoders por capa | variable (desde millones hasta cientos de millones) | no aplica | Gemma Terms of Use | Hugging Face, acceso abierto |
| Crosscoders de Anthropic (investigacion) | Crosscoder | no disponible | no aplica | no disponible | No publicados como pesos |
| SAELens (coleccion de SAEs) | Sparse autoencoders | variable | no aplica | MIT en el codigo, pesos segun modelo | GitHub y Hugging Face |

La comparacion es limitada porque los crosscoders publicados con pesos abiertos son escasos; Gemma Scope ofrece SAEs por modelo pero no crosscoders comparables directamente.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face; la licencia "other" puede imponer restricciones al uso comercial o a la redistribucion, no detalladas en la informacion disponible.
- No es un modelo generativo: no puede usarse para texto, codigo, vision ni agentes; cualquier expectativa en ese sentido es un error de uso.
- Sesgos heredados: las caracteristicas extraidas reflejan los sesgos y la distribucion del corpus y de los modelos fuente, que no se documentan.
- Riesgo de interpretacion erronea: las caracteristicas de un SAE o crosscoder no son necesariamente monosemanticas ni causalmente relevantes; las conclusiones requieren validacion con intervenciones.
- Falta de documentacion: no se especifican los modelos fuente, la capa o capas analizadas, el tamano del diccionario latente ni las metricas de calidad, lo que dificulta la reproducibilidad.
- Caracteristicas muertas: sin datos sobre resampleo o regularizacion, parte del diccionario podria no estar activa.
- Sin garantias de soporte: autor unico, cero descargas y cero likes en el momento de la consulta; no hay comunidad ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuguru/graft-400m
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
