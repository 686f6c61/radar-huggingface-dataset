# gerlanss/Ornith-1.5-122B-Ablated-ExpertsFirst-IQ1-Mixed-GGUF

## Resumen

Ornith-1.5-122B-Ablated-ExpertsFirst-IQ1-Mixed-GGUF es una cuantizacion experimental en formato GGUF del modelo multimodal Ornith-1.5-122B, desarrollado originalmente por el equipo Ornith bajo licencia MIT. Esta version concreta ha sido publicada por el usuario gerlanss e introduce dos modificaciones sobre el modelo base: una ablacion de rango uno aplicada sobre los pesos BF16 antes de la cuantizacion, y una reordenacion fisica de los tensores que coloca primero las proyecciones de los expertos enrutados de cada capa. El resultado es un archivo mixto de precision que ocupa 31,87 GB en cinco fragmentos y que, segun el autor, promedia 2,04 bits por peso.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 124.635.206.144 parametros totales (unos 124,6 mil millones) y capacidad de procesamiento image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La relevancia de esta publicacion es practica: demuestra que un MoE de esa escala puede ejecutarse en una GPU de consumo de 12 GB de VRAM combinando descarga parcial a CPU, con una ventana de contexto de 122.880 tokens y velocidades de decodificacion de entre 14,7 y 19,7 tokens por segundo en hardware modesto.

Se trata de una version v0.1 marcada como experimental, con cero descargas y cero likes en el momento de redactar esta ficha, y con metadatos de idioma no declarados. No debe confundirse con el modelo oficial: es una derivacion de terceros que preserva la licencia MIT del upstream pero introduce cambios en los pesos que no han sido validados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, con proyector de vision |
| Parametros totales | 124.635.206.144 (124,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (preset CUDA de RustingStrata) |
| Tipos de cuantizacion | Mixta: IQ1_M (gate y up de expertos enrutados), IQ2_XXS (down de expertos enrutados), Q5_K (proyecciones compartidas, atencion y salida recurrente); media de 2,04 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 fragmentos, 31,87 GB / 29,68 GiB) mas proyector de vision BF16 separado (912 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos, tal como indican las etiquetas `mixture-of-experts` y la presencia de proyecciones de expertos enrutados y compartidos en el perfil de cuantizacion. La model card menciona tambien proyecciones de salida "recurrentes", lo que sugiere la presencia de componentes recurrentes o de estado en la arquitectura, aunque no se detalla su naturaleza. El pipeline declarado es image-text-to-text, con un proyector de vision BF16 de 912 MB distribuido como archivo independiente.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Lo que si documenta esta publicacion es el proceso de cuantizacion: se partio del GGUF BF16 oficial con SHA-256 `160244966db882d25f87f12d021c581785a18079e46ee5d477d3f28672164a82`, se reconstruyo una ablacion de rango uno a partir de tensores de referencia emparejados y se aplico a los pesos BF16 antes de cuantizar. Despues se reempaquetaron los 899 tensores y se verifico cada payload. La calibracion para la cuantizacion tipo imatrix proviene de los GGUF de bartowski. El resultado es una cuantizacion de precision mixta optimizada para inferencia local con descarga parcial a CPU.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado como conversacional.
- Procesamiento de imagenes combinadas con texto (image-text-to-text) mediante el proyector de vision BF16 separado.
- Razonamiento de varios pasos: el autor reporta que una tarea de catalogo JSONL con OpenCode supero los 10 casos de aceptacion independientes con una ventana de 32.768 tokens.
- Contexto largo: ventana configurada de 122.880 tokens en el preset CUDA de RustingStrata.
- Uso como endpoint compatible con la API de OpenAI (`/v1`) a traves de RustingStrata.
- Soporte de cache de prompt con reutilizacion de tokens de entrada (29.984 de 29.991 reutilizados en la medicion con prompt repetido).
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 3060 de 12 GB VRAM gracias a la cuantizacion a 2,04 bits por peso y a la descarga parcial a CPU (`host_share = 2`), lo que permite ejecutar un MoE de 124,6 mil millones de parametros en hardware de gama media.
- Procesamiento de documentos largos con imagenes: la ventana de 122.880 tokens y el proyector de vision permiten analizar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Asistentes de codigo en local: el autor valido tareas de catalogo JSONL con OpenCode, lo que respalda su uso en flujos de generacion y estructura de codigo sin depender de la nube.
- Servicio de API compatible con OpenAI en local: RustingStrata expone el modelo en `http://127.0.0.1:18786/v1`, lo que permite sustituir llamadas a APIs comerciales en prototipos y pruebas de integracion.
- Experimentacion con cuantizacion extrema: sirve como banco de pruebas para evaluar el impacto de IQ1_M e IQ2_XXS en un MoE grande, comparando con el BF16 oficial y otras cuantizaciones de la comunidad.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en local, los datos de entrada no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Cache de prompt para cargas repetitivas: la reutilizacion de 29.984 de 29.991 tokens reduce el tiempo al primer token de 55,6 s a 1,10 s en prompts repetidos, util en pipelines con contexto fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta mediciones de inferencia local con RustingStrata 1.8.1 en Windows, RTX 3060 (12 GB VRAM), i7-9700F y 32 GB de RAM, con ventana de 122.880 tokens, 256 tokens generados por pasada, `--mmproj none` y MTP desactivado:

| Cache de prompt | Tokens de entrada | Tokens reutilizados | Tiempo al primer token | Decodificacion |
|---|---:|---:|---:|---:|
| Vacio | 29.991 | 0 | 55,6 s | 14,7 tokens/s |
| Prompt repetido | 29.991 | 29.984 | 1,10 s | 19,7 tokens/s |

El autor indica ademas que la unidad del modelo registro 190 MB y 80 MB de lecturas fisicas tras el primer token en streaming, respectivamente.

## Requisitos de hardware

- VRAM estimada: con 2,04 bits por peso y 31,87 GB de pesos, el modelo no cabe integramente en 12 GB; el preset de referencia usa descarga parcial a CPU con `host_share = 2`. Para carga completa en GPU se necesitarian al menos unos 32 GB de VRAM, sin contar cache KV.
- GPU recomendadas: el autor valida una RTX 3060 de 12 GB combinada con CPU y 32 GB de RAM. Para ejecucion integra en GPU, serian necesarias A100 40 GB, H100 o RTX 6000 Ada; no hay datos publicados de rendimiento en estas.
- GPU de consumo: cabe en RTX 3060 12 GB solo con descarga parcial a CPU; en GPUs de 24 GB (RTX 3090, 4090) seguiria requiriendo particionado por tamano de pesos.
- Opciones de despliegue: RustingStrata 1.8.1 (preset CUDA documentado, endpoint compatible con OpenAI, cache KV en Q8, cuatro hilos de CPU, prefill dinamico, MTP desactivado). Otros motores GGUF no estan documentados en la informacion disponible.
- Latencia y throughput: 55,6 s al primer token con cache vacio y 14,7 tokens/s de decodificacion; 1,10 s al primer token con cache reutilizada y 19,7 tokens/s, medidos con un limite del 60 % de CPU via Windows Job Object.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-Ablated-ExpertsFirst-IQ1-Mixed (esta ficha) | 124,6 mil millones | 122.880 tokens | Mixta IQ1_M / IQ2_XXS / Q5_K | MIT | GGUF, 5 fragmentos |
| ornith-ai/Ornith-1.5-122B (oficial) | 124,6 mil millones | no disponible | BF16 | MIT | Pesos oficiales |
| ornith-ai/Ornith-1.5-122B-GGUF (oficial) | 124,6 mil millones | no disponible | GGUF estandar | MIT | GGUF |
| bartowski/Ornith-1.5-122B-GGUF | 124,6 mil millones | no disponible | GGUF (fuente de calibracion) | MIT | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental v0.1: el autor la etiqueta explicitamente como tal, con cero descargas y sin validacion independiente conocida.
- Ablacion de pesos no estandar: se aplico una ablacion de rango uno sobre los pesos BF16 antes de cuantizar, lo que puede degradar capacidades respecto al modelo oficial de formas no documentadas.
- Cuantizacion extrema: 2,04 bits por peso con IQ1_M e IQ2_XXS en los expertos enrutados implica perdida de precision notable; los resultados de calidad pueden diferir sustancialmente del BF16.
- Proyector de vision separado: las mediciones del autor se hicieron con `--mmproj none`, por lo que el rendimiento multimodal no esta cuantificado.
- Idiomas soportados no declarados: no hay informacion sobre cobertura linguistica ni calidad en castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en cuantizaciones de muy baja precision suele aumentar.
- Dependencia de un motor concreto: el preset documentado es para RustingStrata 1.8.1; el comportamiento en otros motores GGUF no esta verificado.
- Licencia MIT: permite uso comercial, pero se debe preservar el aviso de copyright y licencia del upstream segun indica el autor.
- Metadatos incompletos: sin datos de sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gerlanss/Ornith-1.5-122B-Ablated-ExpertsFirst-IQ1-Mixed-GGUF
- Modelo base oficial: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- GGUF BF16 oficial: https://huggingface.co/ornith-ai/Ornith-1.5-122B-GGUF/tree/8d5893d767c449a4f18dd08f4bb6d0d6d4426175
- Referencia original (AtomicChat): https://huggingface.co/AtomicChat/Ornith-1.5-122B-GGUF/tree/98907d89aad91aa477464a1944ab8c844886dfa1
- Referencia editada (rax4901): https://huggingface.co/rax4901/Ornith-1.5-122B-Uncensored-GGUF/tree/eb835207eeae069fe96dc31546b22528d22fd709
- Fuente de calibracion (bartowski): https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF/tree/a8bc08fa33fc3a3e79380bf661a84688c7ea0a50
- RustingStrata 1.8.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.8.1
- Licencia upstream: https://github.com/ornith-ai/Ornith-1/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/otimitare
