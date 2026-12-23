# aquaduck/Llama-3.2-3B-Instruct-GGUF

## Resumen

`aquaduck/Llama-3.2-3B-Instruct-GGUF` es un repositorio de redistribución y empaquetado del modelo Llama-3.2-3B-Instruct de Meta en formato GGUF F16, junto con particiones por capas (*layer shards*) destinadas a carga escalonada o distribuida en varios nodos. No es un modelo nuevo ni un reentrenamiento: el autor, Aquaduck, aloja el GGUF cuantizado por Unsloth y añade un formato de empaquetado propio denominado `aqd layer-package-v1` que divide el modelo en dos mitades contiguas en la capa 14.

El modelo base es un transformer causal de 3.200 millones de parámetros con 28 capas, atención con GQA (24 cabezas de consulta y 8 de clave/valor) y dimensión oculta de 3072. La relevancia de este repositorio es logística más que algorítmica: permite a la aplicación de escritorio de Aquaduck descargar solo la mitad asignada del modelo y mantenerla lista para servir, lo que reduce el tamaño de descarga y facilita despliegues por etapas en dispositivos con recursos limitados.

Al tratarse de una copia empaquetada, sus capacidades, sesgos y limitaciones son idénticos a los del modelo base de Meta. La licencia es "other" y hereda las restricciones de `meta-llama/llama-3.2-3b-instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama-3.2-3B-Instruct), GQA 24 Q / 8 KV heads, 28 capas, hidden dim 3072 |
| Parametros totales | 3,2B (metadatos del Hub: 1.803.374.656 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card indica "unknown tokens") |
| Tipos de cuantizacion | F16 (etiqueta del archivo: Q4_K_M, aunque la model card lo describe como F16 GGUF) |
| Idiomas soportados | multilingue (mismo conjunto que el modelo base; no se detallan idiomas) |
| Licencia | other (hereda de meta-llama/llama-3.2-3b-instruct) |
| Formato de pesos | GGUF (archivo completo + shards por capas `*-layers-{start}-{endExclusive}.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde exactamente a Llama-3.2-3B-Instruct: transformer causal con atención agrupada por consultas (GQA), 28 capas y dimensión oculta de 3072. El repositorio no introduce cambios en los pesos; únicamente los reempaqueta. El archivo principal es un GGUF completo compatible con llama.cpp, y los archivos `*-layers-0-14.gguf` y `*-layers-14-28.gguf` son paquetes contiguos de mitades cortados del GGUF F16 completo, con índices de fin exclusivos.

No hubo entrenamiento ni ajuste por parte de Aquaduck. La cadena de linaje es `meta-llama/llama-3.2-3b-instruct` → cuantización F16 de `unsloth/Llama-3.2-3B-Instruct-GGUF` → este repositorio. La model card no documenta detalles de dataset, tokens de entrenamiento, RLHF ni DPO, ya que esos datos pertenecen al modelo base de Meta y no se reproducen aquí. La innovación técnica destacable es el formato de empaquetado `aqd layer-package-v1`, que permite dividir el modelo en dos etapas (máximo 2 stages) con frontera válida en la capa 14.

## Capacidades

- Generación de texto conversacional en modo instruct, siguiendo la plantilla de chat del modelo base.
- Razonamiento y respuesta a instrucciones heredadas de Llama-3.2-3B-Instruct.
- Generación de código y resolución de tareas de matemáticas básicas, según las capacidades del modelo base.
- Soporte multilingüe (mismo conjunto de idiomas que el modelo base, no detallado en la información disponible).
- Carga escalonada mediante shards por capas para despliegues en varios nodos o etapas.
- Compatibilidad con llama.cpp en el archivo GGUF completo.
- No se documenta soporte explícito de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo: usar `Llama-3.2-3B-Instruct-Q4_K_M.gguf` con llama.cpp para inferencia conversacional offline en un equipo con GPU de gama media, aprovechando que el archivo completo ronda los 2 GB.
- Servicio de chat en dispositivos con memoria limitada: el tamaño reducido del modelo permite ejecutarlo en portátiles o equipos sin GPU dedicada mediante cuantización y llama.cpp.
- Carga escalonada en la aplicación de escritorio de Aquaduck: la app descarga solo la mitad asignada (`layers-0-14` o `layers-14-28`) y la mantiene lista para servir, reduciendo el tiempo de descarga y el espacio en disco.
- Despliegue multi-nodo experimental: los shards permiten distribuir las dos mitades del modelo entre dos nodos, siempre que el runtime soporte el formato `aqd layer-package-v1`.
- Generación de texto en pipelines de CI/CD: el GGUF completo puede integrarse en scripts de llama.cpp para tareas de resumen, clasificación o generación de documentación técnica.
- Prototipado de asistentes conversacionales: usar el modelo base con su plantilla de chat para pruebas de concepto de atención al cliente o asistentes internos antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia F16 para comparar la degradación de calidad frente a cuantizaciones más agresivas del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para el GGUF alojado ni para los shards, y remite al modelo base `meta-llama/llama-3.2-3b-instruct` para consultar sus resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB para el archivo completo en F16 según el tamaño listado (~2,02 GB), más overhead de contexto y runtime.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, dado el tamaño del archivo (~2 GB) y los 3,2B parámetros.
- Opciones de despliegue: llama.cpp para el GGUF completo; la aplicación de escritorio de Aquaduck para la carga escalonada con shards. No se documenta compatibilidad con vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.
- Los shards `*-layers-*.gguf` no son modelos completos utilizables directamente en llama.cpp estándar; requieren el runtime de Aquaduck.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aquaduck/Llama-3.2-3B-Instruct-GGUF | 3,2B | no disponible | other | GGUF + shards | Redistribución con empaquetado por capas |
| meta-llama/llama-3.2-3b-instruct | 3,2B | no disponible | other | safetensors | Modelo base original de Meta |
| unsloth/Llama-3.2-3B-Instruct-GGUF | 3,2B | no disponible | other | GGUF | Fuente de la cuantización F16 ingerida |

Los tres repositorios comparten pesos y licencia; la diferencia principal es el formato de distribución. El repositorio de Aquaduck añade los shards por capas, que no existen en el modelo base ni en el de Unsloth.

## Limitaciones y advertencias

- Los shards `*-layers-*.gguf` no funcionan como modelos completos en llama.cpp estándar; solo son utilizables con el runtime de Aquaduck.
- La cuantización F16 puede degradar la calidad frente a las versiones de mayor precisión del modelo base.
- Los sesgos, riesgos y limitaciones son los mismos que los de `meta-llama/llama-3.2-3b-instruct`; no se documentan específicamente en este repositorio.
- La licencia "other" hereda las restricciones de la licencia de Llama 3.2 de Meta, que condiciona el uso comercial; es necesario revisar los términos del modelo base antes de desplegar en producción.
- La model card no detalla la longitud de contexto nativa ni los idiomas soportados.
- Existe una inconsistencia en la documentación: el archivo se llama `Q4_K_M.gguf` pero la model card lo describe como F16 GGUF; conviene verificar la cuantización real antes de usarlo.
- No hay evaluaciones propias del repositorio; el rendimiento debe inferirse del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/llama-3.2-3b-instruct
- Fuente de la cuantización GGUF: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/aquaduck
