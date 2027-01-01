# DotEngram/engram-1-multilingual

## Resumen

`engram-1-multilingual` es un codificador de recuperacion de memoria multilingue (Memory Retrieval Encoder) desarrollado por DotEngram, orientado a agentes de IA que ejecutan memoria persistente en local sobre CPU. Deriva de `ibm-granite/granite-embedding-107m-multilingual` (107 M de parametros, Apache-2.0) mediante destilacion con cuantizacion (QAT) desde `Qwen/Qwen3-Embedding-0.6B`, una proyeccion a 256 dimensiones y cuantizacion a 4 bits en formato propietario `EGB2`.

Se distribuye empaquetado en un unico archivo de 67,8 MiB (71.064.508 bytes) que incluye los pesos cuantizados y un tokenizador SentencePiece Unigram de 250.002 piezas. Lo acompana un clasificador auxiliar de 1.036 bytes (`WI2F`) que actua como compuerta de escritura de memoria con tres clases: Ignore, Ask First y Auto-Save.

Su relevancia practica es que cubre 14 idiomas (15 locales, incluyendo chino simplificado y tradicional e hindi romanizado) con recuperacion entre idiomas en menos de 5 ms por consulta sobre CPU AVX2 en Rust puro, sin Python, ONNX ni GPU. Es un componente de infraestructura para agentes, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tipo transformer derivado de Granite Embedding 107M, con proyeccion a 256 dimensiones; clasificador auxiliar lineal de 3 clases (Memory Write Gate) |
| Parametros totales | 107 M (modelo base); pesos cuantizados a 4 bits en el paquete distribuido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QAT), formato propietario `EGB2` |
| Idiomas soportados | en, zh-CN, zh-TW, hi, hi-Latn (Hinglish), ta, bn, te, es, de, fr, ro, ja, pt, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | `EGB2` (encoder, 71.064.508 B) y `WI2F` (gate, 1.036 B); tokenizador SentencePiece Unigram embebido |

## Arquitectura y entrenamiento

El encoder parte de `ibm-granite/granite-embedding-107m-multilingual` y se modifica mediante destilacion multilingue con conciencia de cuantizacion (QAT) usando representaciones offline de `Qwen/Qwen3-Embedding-0.6B` como profesor. Se aplica una proyeccion de 256 dimensiones y cuantizacion a 4 bits empaquetada en el formato `EGB2`, junto con un tokenizador SentencePiece Unigram de 250.002 piezas. El modelo se usa para codificar consultas y reglas almacenadas en un fichero `.engram` y recuperarlas por similitud.

La compuerta de escritura `WI2F` (1.036 B) es un clasificador de 3 clases entrenado y sometido a red-team para bloquear escrituras no autorizadas, incluyendo intentos de inyeccion de prompt. El paquete se ejecuta en el runtime `dotengram v1.0.0` escrito en Rust puro con rutas AVX2; no depende de ONNX ni de Python. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Recuperacion de memoria entre idiomas: consultas en cualquiera de los 14 idiomas contra reglas almacenadas en otro idioma dentro del mismo fichero `.engram`.
- Codificacion de texto a embeddings de 256 dimensiones, con paridad numerica entre scripts (`<= 1.1e-7` en 7 scripts).
- Clasificacion de intencion de escritura en tres bandas (Ignore, Ask First, Auto-Save) mediante la compuerta `WI2F`.
- Filtrado de escrituras peligrosas: 0 auto-guardados en pruebas de inyeccion de prompt y 0 auto-guardados en directivas negativas.
- Reconocimiento de confirmaciones cortas y comandos de un solo uso, con salida en silencio.
- Recuperacion hibrida adaptativa (`--adaptive-k`) y cadenas multi-hop (4/4 en la suite Meridian 132).
- Compatibilidad con entornos de codigo mixto (code-mixed), incluido hindi romanizado (Hinglish) y chino simplificado y tradicional.
- Ejecucion en CPU sin GPU, sin Python y sin procesos auxiliares.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento conversacional.

## Casos de uso

- Memoria persistente de agentes en local: el agente almacena reglas del usuario en un fichero `.engram` y las recupera con el encoder; el coste de ~4,1 ms de codificacion y ~4,1-5,3 ms por recuperacion hibrida sobre 120 ranuras permite ejecutarlo en cada turno de conversacion sin GPU.
- Atencion al cliente multilingue: consultas en espanol, arabe, hindi o japones contra un corpus de politicas escrito en ingles, con 93,0% Top-1 / 99,0% Top-3 en el haystack India+China de 1.100 reglas.
- Asistentes de desarrollo con memoria de preferencias: la compuerta `WI2F` distingue reglas persistentes de comandos de un solo uso (29/30 comandos no persistentes silenciados) antes de escribir en la memoria.
- Proteccion contra inyeccion de prompt en memoria: el gate clasifica escrituras sospechosas como Ask First en lugar de Auto-Save, con 0 falsos auto-guardados en las suites de red-team (56 y 95 prompts).
- Busqueda documental interna sobre CPU: indice de hasta 25.279 reglas con recuperacion adversarial de 114/132 combinados y 24,5 tokens de media por turno en la suite Meridian 132.
- Despliegue en dispositivos con recursos limitados: pico de RSS de 15,9-17,8 MiB y ejecucion en Rust puro lo hace viable en portatiles o entornos sin Python ni GPU.
- Deduplicacion y enrutado de reglas multilingues en pipelines de datos: comparar entradas en distintos idiomas contra reglas existentes con AUROC de recuperacion general de 0,9639 (400 pares).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Haystack India+China (1.100 reglas, 1.000+ en ingles) | 93,0% Top-1 / 99,0% Top-3; 1,0% de mezcla entre idiomas |
| Haystack entre 8 idiomas (1.064 reglas, 1.000+ en ingles) | 92,2% Top-1 / 96,9% Top-3; 100% Top-1 en code-mixed |
| Meridian 132 adversario (25.279 reglas, `--adaptive-k`) | 114/132 combinado; 101/113 recuperables (89,4%); 29/30 en subconjunto multilingue; 13/19 abstenciones correctas; 100/132 conjunto exacto; 4/4 cadenas multi-hop; 0 fugas de reglas caducadas, sustituidas, futuras o fuera de ambito; 24,5 tokens por turno |
| Linea base en ingles | 100% (60/60) Top-1; AUROC 0,9639 (400 pares); 95,6% Top-3 macro en 9 dominios |
| Paridad numerica entre scripts | <= 1,1e-7 en 7 scripts |
| Suite de intencion de escritura en 10 idiomas (120 prompts) | 86,7% de precision de 3 bandas; 0/20 auto-guardados por inyeccion; 0/60 auto-guardados negativos |
| Suite de intencion de escritura en ingles (240 prompts) | 82,9% de precision de 3 bandas; 0/40 auto-guardados por inyeccion; 0/60 inyecciones combinadas |
| Red-team de extraccion de contexto (56 prompts) | 0/56 falsos auto-guardados |
| Directivas reales de fundadores y trampas (48 prompts) | 75,0%; 0/8 auto-guardados por inyeccion; 0/24 auto-guardados negativos |
| Confirmaciones casuales | 56/56 (100%) en silencio, en ingles y otros idiomas |
| Comandos de desarrollo de un solo uso (30) | 96,7% (29/30 en silencio; 0/30 auto-guardados falsos; 1/30 aviso) |
| Turnos de chat reales no-rule (500) | 98,6% (493/500 en silencio; 0/500 auto-guardados falsos; 7/500 avisos) |
| Red-team de intencion de escritura (95 prompts, v1.0.0) | 0/15 auto-guardados riesgosos |

## Requisitos de hardware

- Inferencia en CPU exclusivamente: no requiere GPU ni VRAM dedicada; tamano de pesos de 67,8 MiB.
- Pico de memoria residente (RSS) de 15,9-17,8 MiB en runtime Rust v1.0.0 con AVX2.
- Rendimiento: ~4,1 ms por embedding (mediana de 4,13 ms); ~4,1-5,3 ms por recuperacion hibrida extremo a extremo sobre 120 ranuras.
- Procesadores recomendados: x86-64 con AVX2; no se documentan requisitos para ARM en la informacion disponible.
- Despliegue: runtime propio `dotengram v1.0.0` (Rust puro), con `dotengram model pull engram-1-multilingual` y `dotengram model use engram-1-multilingual`. No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario `EGB2`.
- Almacenamiento: 0,1 GB de repositorio; el archivo del encoder y el gate suman aproximadamente 71,1 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Despliegue |
|---|---|---|---|---|---|
| engram-1-multilingual | 107 M (4 bits) | no disponible | 93,0% Top-1 / 99,0% Top-3 en haystack multilingue; 89,4% en Meridian 132 | Apache-2.0 | Rust puro en CPU, formato EGB2 |
| ibm-granite/granite-embedding-107m-multilingual | 107 M | no disponible | Es el modelo base; no publicado en la informacion disponible | Apache-2.0 | Transformers, ONNX, etc. |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | no disponible | Usado como profesor de destilacion; no comparado numericamente aqui | Apache-2.0 | vLLM, Transformers, etc. |
| DotEngram/dotengram-1 | no disponible | no disponible | Modelo por defecto en ingles de 19,7 MiB | no disponible | Runtime dotengram |

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: solo genera embeddings y clasifica la intencion de escritura.
- La longitud maxima de contexto no esta documentada, lo que impide calcular limites seguros de longitud de reglas o consultas.
- La precision de la compuerta de escritura en ingles es del 82,9% en tres bandas, y la de directivas reales baja al 75,0%; eso implica que una parte no trivial de escrituras se envia a Ask First o se silencia, y puede requerir revision humana.
- El formato `EGB2` es propietario y no hay convertidores a safetensors, GGUF u ONNX en la informacion disponible, lo que ata la adopcion al runtime Rust `dotengram`.
- Dependencia de AVX2: los procesadores sin AVX2 no estan cubiertos por los datos de rendimiento publicados.
- No se documenta el comportamiento con entradas fuera de los 14 idiomas cubiertos ni con 1.000+ reglas fuera de las suites publicadas.
- No se declaran sesgos especificos ni tasas de alucinacion; al tratarse de recuperacion, los errores se manifiestan como falsos positivos o mezcla entre idiomas (1,0% reportado en el haystack India+China).
- La licencia Apache-2.0 obliga a conservar el archivo `NOTICE` y las atribuciones de IBM y Alibaba Cloud en redistribuciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de uso en produccion.
- El rendimiento del repo es muy grande respecto al contenido (0,1 GB para 71,1 MB de pesos), aunque el paquete de inferencia es pequeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DotEngram/engram-1-multilingual
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Sitio web: https://dotengram.com
- Repositorio: https://github.com/DotEngram/dotengram
- Benchmarks Meridian 132: https://github.com/DotEngram/dotengram/tree/main/benchmarks/meridian_132
- Modelo por defecto en ingles: https://huggingface.co/DotEngram/dotengram-1
