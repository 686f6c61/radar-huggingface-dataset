# Levia-AI/mistral-5-nano-saes

## Resumen
Levia-AI/mistral-5-nano-saes no es una copia del modelo base: es un paquete de autoencoders dispersos (SAE) y vectores de direccionamiento (steering vectors) para el modelo Mistral 5 Nano, un Mixture of Experts de 95B parametros totales y 7B activos de Mistral. Levia-AI publica 7 SAE generales del tipo BatchTopK, entrenados sobre el residual de distintos bloques del modelo (17, 20, 22, 26, 27, 30 y 32), mas 4 SAE pequenos orientados a conceptos concretos (gatos, idiomas, piratas y robots, dragones y oceano). El objetivo es interpretabilidad: descomponer activaciones en 32.768 caracteristicas aproximadamente monocromaticas y poder direccionar la generacion eligiendo que token refuerza cada una.

La relevancia practica es inmediata para equipos que hagan analisis mecanistico o control fino de un MoE abierto. El paquete incluye un catalogo por caracteristica (`features.jsonl.gz`) con frecuencia de activacion, los 10 tokens que empuja y ejemplos en texto, un script de busqueda (`steerlab.py`) y un modulo de carga (`sae.py`), ademas de vectores de control en formato GGUF. El entrenamiento se hizo con una sola RTX 3090, lo que lo hace accesible para grupos pequenos. La mayoria de los SAE alcanzan varianza explicada entre 0,553 y 0,707 sobre 200k tokens reservados, con la maxima en el bloque 26 (0,707) y la minima en el bloque 22 (0,553).

Ten en cuenta que el repo pesa 3,8 GB, no contiene pesos del modelo base (que se descarga aparte) y que la licencia no es estandar: se hereda del modelo base con la Mistral 5 Ecosystem Open-Weight License y requiere atribucion a Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAE BatchTopK sobre el residual de un transformer MoE (modelo base Mistral 5 Nano, 95B-A7B, con tres streams residuales y sublayers sparse MQA y GDP) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; los SAE tienen 32.768 caracteristicas y 64 activas por token en los generales, y 16.384 caracteristicas con 32 activas en los pequenos; el modelo base es de 95B totales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base; el paquete no la especifica) |
| Tipos de cuantizacion | Los SAE se distribuyen en `safetensors`; los vectores de control en GGUF |
| Idiomas soportados | no disponibles (el entrenamiento cubrio web, chat, codigo, matematicas y "other languages"; un SAE extra se entreno con texto en ingles, frances, espanol, aleman e italiano mezclado) |
| Licencia | mistral-5-ecosystem-open-weight-license (con atribucion: 2026 - Mistral) |
| Formato de pesos | safetensors (`sae.safetensors` + `cfg.json`); vectores en GGUF; catalogos en `features.jsonl.gz` y `quality.json` |

## Arquitectura y entrenamiento
Cada SAE es un BatchTopK sobre el residual que se lee justo detras del bloque completo (mezcla y feed-forward), es decir, la concatenacion `x = sum_i mix[i] * stream_i` antes de la normalizacion, con los coeficientes `mix` en `cfg.json`. Los siete SAE generales usan 32.768 caracteristicas y 64 activas por token, y se entrenaron 100M pasos sobre 8,2M tokens de texto que cubre web, chat, codigo, matematicas y otros idiomas. La varianza explicada se mide en 200k tokens reservados y va de 0,553 (bloque 22) a 0,707 (bloque 26). El bloque 26 corresponde solo al sublayer 47 y no tiene feed-forward; los sublayers 48 (MQA) y 49 (MoE) pasan al bloque 27. El bloque 22 es denso en profundidad 54% con sublayer 39 (sparse MQA) y feed-forward MoE, y en los bloques 17, 20, 27, 30 y 32 el feed-forward es MoE.

Los cuatro SAE pequenos (`extra/`) usan 16.384 caracteristicas y 32 activas por token, todos colocados tras el bloque 29 (sublayer 52, GDP). Tres se entrenaron con 1M tokens y composicion controlada: 10% piratas y 10% robots; 10% dragones y 10% oceano; y el de gatos y animales sobre web y chat. El cuarto cubre cinco idiomas. La interpretación de calidad en la model card advierte de que la varianza explicada mide la reconstruccion, no la limpieza semantica de cada caracteristica, y de que conceptos raros en texto general no suelen tener una caracteristica propia. El catalogo `features.jsonl.gz` documenta por caracteristica su tasa de activacion, los 10 tokens que empuja y sus mejores apariciones. Todos los entrenamientos se hicieron en una sola RTX 3090.

## Capacidades
- Interpretabilidad mecanica: descomposicion de activaciones residuales en caracteristicas interpretables mediante SAE BatchTopK, con catalogos para inspeccionar que activa cada una.
- Direccionamiento de la generacion: los vectores de control (GGUF) permiten modular la salida hacia conceptos concretos como frances, gatos, piratas, robots, dragones y oceano.
- Busqueda de caracteristicas por palabras clave sobre los catalogos (`steerlab.py search block30_32k/features.jsonl.gz 'dragons?'`).
- Analisis por bloques y capas: siete SAE generales en distintos puntos de profundidad (bloques 17, 20, 22, 26, 27, 30, 32) para comparar donde se forma un concepto.
- Cobertura de dominios en el catalogo: textos web, chat, codigo, matematicas y otros idiomas en el entrenamiento general.
- Soporte multiidioma en un SAE especifico (ingles, frances, espanol, aleman e italiano).
- Integracion en Python: `sae.py` expone `SAE('block26_32k')`, `encode` y `decode` con Torch y safetensors.
- No incluye generacion de texto propia, tool calling, vision ni agentes: el modelo base es el que genera; este paquete solo actua sobre sus activaciones.

## Casos de uso
- Auditoria de un modelo en produccion: cargar `block30_32k` o `block32_32k` y usar `features.jsonl.gz` para identificar que caracteristicas se disparan con entradas de usuario y detectar comportamientos no deseados antes de desplegar Mistral 5 Nano.
- Control de estilo y dominio: aplicar los vectores GGUF de `vectors/` para modular la generacion hacia tonos o temas concretos (frances, piratas, oceano) en prototipos de redaccion o entretenimiento.
- Investigacion de interpretabilidad de Mixture of Experts: comparar la varianza explicada y las caracteristicas entre bloques con MoE (17, 20, 27, 30, 32) y densos (22) para estudiar donde se concentra la informacion.
- Diagnostico de sesgos y conceptos sensibles: buscar conceptos en el catalogo por los tokens que empujan para auditar que representaciones existen y su frecuencia de activacion.
- Desarrollos de interpretabilidad personalizados: entrenar SAE pequenos de 16.384 caracteristicas con textos que contengan un concepto raro (como en `extra/`), replicando el flujo de 1M tokens y 32 activas.
- Control de idioma en entornos multilingues: usar el SAE de idiomas o los vectores para favorecer respuestas en espanol o frances en sistemas de atencion al cliente.
- Investigacion academica reproducible: la combinacion de `sae.py`, `quality.json` y los catalogos permite repetir analisis de varianza explicada y activacion por dominio con un presupuesto de una GPU consumer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si aporta un indicador objetivo de reconstruccion: varianza explicada sobre 200k tokens reservados y, en las columnas por tipo de texto y "never active", sobre 3M tokens del registro de entrenamiento; la diferencia entre ambas medidas es inferior a 0,005.

| SAE | Bloque | Sublayer | Feed-forward | Profundidad | Var. explicada | web | chat | code | maths | otros idiomas | Never active |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `block17_32k` | 17 | 30 (sparse MQA) | MoE | 42% | 0,559 | 0,56 | 0,60 | 0,53 | 0,51 | 0,56 | 0 |
| `block20_32k` | 20 | 36 (GDP) | MoE | 50% | 0,601 | 0,59 | 0,66 | 0,58 | 0,56 | 0,59 | 0 |
| `block22_32k` | 22 | 39 (sparse MQA) | MoE | 54% | 0,553 | 0,54 | 0,61 | 0,52 | 0,51 | 0,55 | 0 |
| `block26_32k` | 26 | 47 (GDP) | ninguno | 65% | 0,707 | 0,71 | 0,75 | 0,67 | 0,67 | 0,70 | 1 |
| `block27_32k` | 27 | 48 (sparse MQA) | MoE | 67% | 0,660 | 0,67 | 0,70 | 0,63 | 0,61 | 0,66 | 0 |
| `block30_32k` | 30 | 54 (GDP) | MoE | 75% | 0,662 | 0,67 | 0,70 | 0,63 | 0,62 | 0,66 | 0 |
| `block32_32k` | 32 | 57 (sparse MQA) | MoE | 79% | 0,655 | 0,66 | 0,69 | 0,62 | 0,61 | 0,66 | 0 |

El SAE del bloque 26 obtiene la mayor varianza explicada (0,707) y es el unico con una caracteristica que nunca se activa; el bloque 22 es el peor (0,553). En todos los SAE, la mejor reconstruccion por dominio se da en chat.

## Requisitos de hardware
- El repo completo pesa 3,8 GB, que incluye siete SAE generales, cuatro SAE extra, catalogos y vectores; la carga de un SAE individual (32.768 caracteristicas) es del orden de cientos de MB, aunque el dato exacto por fichero no esta disponible en la informacion.
- Entrenamiento: una sola RTX 3090 segun la model card; no se indica cantidad de memoria exacta, pero 100M pasos sobre 8,2M tokens son viables en 24 GB.
- Inferencia: los SAE se ejecutan en CPU o GPU con Torch; la inferencia del modelo base Mistral 5 Nano (95B-A7B) requiere hardware de clase centro de datos (gama A100/H100 o similar) segun su tamano, aunque no se han publicado requisitos concretos para este paquete.
- No cabe en consumer GPU como modelo completo de generacion; si los SAE y los catalogos, que caben en tarjetas de 8-24 GB y tambien en CPU.
- Despliegue de los SAE: Python con Torch y safetensors (`sae.py`), busqueda con `steerlab.py`; los vectores de control estan en GGUF y se aplican con herramientas de GGUF de llama.cpp. No procede vLLM/TGI para los SAE en si.
- Latencia y throughput del modelo base no disponibles; para el SAE se limita a forward y decode de las caracteristicas, sin cifras publicadas.

## Comparativa con modelos similares

| Aspecto | Levia-AI/mistral-5-nano-saes | SAE genericos para modelos abiertos (p. ej. paquetes de interpretabilidad de Llama o Mistral) | Vectores de steering sin SAE | Modelo base Mistral 5 Nano (95B-A7B) |
|---|---|---|---|---|
| Objetivo | SAE + steering para un MoE de 95B | SAE comparables | Control de estilo sin catalogo | Generacion de texto |
| Caracteristicas | 32.768 (7 generales) y 16.384 (4 extra), 64/32 activas | no disponible | no disponible | n/a |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Var. explicada | 0,553 a 0,707 | no disponible | n/a | n/a |
| Licencia | mistral-5-ecosystem-open-weight-license | variable | variable | mistral-5-ecosystem-open-weight-license |
| Disponibilidad | Hugging Face (repo de 3,8 GB) | no disponible | no disponible | Hugging Face (base de este paquete) |

No se dispone de datos publicados en la informacion para comparar directamente con paquetes SAE de Mistral o de otros modelos; la comparativa anterior solo situa la categoria.

## Limitaciones y advertencias
- La licencia es "other" con nombre propio Mistral 5 Ecosystem Open-Weight License: hay que revisar terminios de uso comercial y condiciones de atribucion (obligatoria: 2026 - Mistral) antes de integrarlo en produccion.
- No contiene pesos del modelo base; para usarlo hay que descargar `mistralai/NemoChonk-Nano-95B-A7B-Preview` por separado.
- Alcance del recuento de parametros sin verificar: no se deben inferir tamanos ni VRAM a partir del recuento del repo.
- Conceptos raros no tienen caracteristica propia en los SAE generales; el ejemplo explicito de la model card es que no existe un "gato" limpio en el bloque 26.
- La varianza explicada mide reconstruccion, no la limpieza semantica de la caracteristica, por lo que una caracteristica puede mezclar conceptos.
- Un SAE solo es valido en el punto exacto donde se lee (detras del bloque, antes de la norm de la concatenacion de streams); aplicarlo en otra posicion invalida resultados.
- Para direccionar, hay que elegir la caracteristica por lo que empuja y no por donde se activa, segun advierte el autor.
- El bloque 26 no tiene feed-forward, por lo que sus caracteristicas no cubren esa parte del computo.
- La model card declara que el catalogo se compara con un conjunto de 3M tokens cuya varianza difiere menos de 0,005 del conjunto reservado; no hay mas informacion sobre posibles sesgos en los textos de entrenamiento.
- Datos de idioma del modelo base etiquetados como no disponibles: no se puede garantizar cobertura de espanol fuera del SAE multilingue especifico.
- Riesgo de alucinacion del modelo base no evaluado en este paquete; el uso del SAE no corrige alucinaciones por si mismo.

## Enlaces
- Hugging Face: https://huggingface.co/Levia-AI/mistral-5-nano-saes
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Codigo y resultados de steering: GitHub `leviaai/nano-steerlab`
- Ficheros internos: `sae.py`, `steerlab.py`, `block*/cfg.json`, `block*/quality.json`, `block*/features.jsonl.gz`, `extra/`, `vectors/`
