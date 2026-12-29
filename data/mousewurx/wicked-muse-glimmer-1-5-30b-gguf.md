# MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Wicked-Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato GGUF del modelo denso Muse-Glimmer-1.5-30B publicado por Meta el 18 de diciembre de 2026. La cuantizacion la realiza MouseWurX mediante su metodo propio WickTrim, orientado a reducir el peso del modelo manteniendo baja la divergencia respecto al original en la eleccion del siguiente token.

El modelo base es un transformer denso de aproximadamente 27.854.794.240 parametros (cerca de 27,9 mil millones), sin mezcla de expertos, lo que implica que todos los pesos deben residir en memoria de GPU para inferencia a velocidad completa. La ficha publica seis variantes cuantizadas entre 10,7 GB y 19,8 GB, con fidelidad declarada frente al modelo de referencia entre el 87,8 % y el 97,4 % en texto de Wikipedia y entre el 93,9 % y el 98,5 % en generacion de codigo (C y otros lenguajes).

Su relevancia practica es directa: permite ejecutar un modelo de aproximadamente 28B parametros en GPUs de consumo (12 GB y 16 GB de VRAM) mediante llama.cpp, manteniendo la licencia Apache-2.0 del modelo original y soporte conversacional. El conjunto completo de archivos suma 221,3 GB de repositorio y la ficha se actualizo por ultima vez el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin mezcla de expertos) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixed-precision con calibracion imatrix: IQ2_XXS (10,7 GB), IQ3_XXS (11,5 GB), Q3_K_M (14,1 GB), IQ4_XS (15,3 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors cuantizados, segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer denso de Meta con 27.854.794.240 parametros textuales. Al no emplear arquitectura MoE, no existen expertos que puedan descargarse a memoria RAM durante la inferencia: todos los pesos, salvo los embeddings, deben acomodarse en la GPU para ejecutar a plena velocidad, segun indica la propia model card.

El proceso de cuantizacion emplea WickTrim, un metodo de cuantizacion de precision mixta con matrices de importancia (imatrix) desarrollado por MouseWurX, con material tecnico asociado (paper, repositorio etiquetado como WickTrim y un segundo trabajo llamado Lightwell) y una rama de vision que requiere un archivo adicional. Los datos de fidelidad publicados comparan la eleccion del siguiente token de cada archivo GGUF frente al modelo completo sobre tres dominios: paginas de Wikipedia de abril de 2026, codigo C de tres proyectos y codigo Python, Rust y TypeScript de otros tres proyectos. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y modos conversacionales multi-turno (pipeline `text-generation`, diseno `conversational`).
- Generacion y continuacion de codigo en C, Python, Rust y TypeScript, segun los dominios empleados para evaluar la cuantizacion.
- Capacidad multimodal: la model card indica soporte de vision (texto e imagenes) mediante un archivo extra.
- Compatibilidad con endpoints de inferencia de Hugging Face (etiqueta `endpoints_compatible`).
- Ejecucion local en llama.cpp mediante ficheros GGUF.
- No hay informacion disponible sobre soporte de tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y completar codigo en C, Python, Rust y TypeScript manteniendo una fidelidad del 96,5 % al 98,5 % respecto al modelo completo en las variantes Q4_K_M y Q5_K_M, y ejecutarse en una GPU de 16 GB o mas con llama.cpp.
- Despliegue en estacion de trabajo con 12 GB de VRAM: la variante IQ2_XXS de 10,7 GB ocupa 10,1 GB de memoria de GPU solo con los pesos, permitiendo inferencia local de un modelo de aproximadamente 28B en tarjetas de consumo, con la salvedad de la perdida de fidelidad (87,8 % en Wikipedia).
- Prototipado de aplicaciones conversacionales sin coste de API: al ser Apache-2.0 y ejecutarse en local, sirve para validar flujos multi-turno antes de migrar a un endpoint de pago.
- Analisis asistido de imagenes en entornos sin conexion: la rama de vision permite procesar imagenes con un archivo adicional y sin enviar datos a terceros, adecuado para entornos con requisitos de privacidad.
- Servidores con GPUs de 24-48 GB que quieran maximizar calidad por VRAM: las variantes Q4_K_M (16,9 GB, 16,2 GB en GPU) y Q5_K_M (19,8 GB, 18,9 GB en GPU) ofrecen fidelidades del 95,8 % y 97,4 % en Wikipedia respectivamente.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de coincidencia de siguiente token por dominio permiten investigar el impacto de la precision mixta con imatrix frente a cuantizaciones Q_K estandar.
- Inferencia embebida en pipelines de Hugging Face Endpoints: la etiqueta `endpoints_compatible` habilita el despliegue gestionado sin requisitos propios de GPU.

## Benchmarks y rendimiento

La model card publica una metrica propia de fidelidad frente al modelo completo: el porcentaje de veces que la cuantizacion elige el mismo siguiente token que el modelo de referencia, sobre Wikipedia (abril 2026), codigo C y otros lenguajes (Python, Rust, TypeScript).

| Archivo | Descarga | Memoria GPU (pesos) | Wikipedia | Codigo C | Otro codigo |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 87,8 % | 93,9 % | 92,7 % |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 89,6 % | 94,6 % | 93,6 % |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 93,3 % | 96,6 % | 95,7 % |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 94,4 % | 96,5 % | 95,7 % |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 95,8 % | 97,5 % | 96,9 % |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 97,4 % | 98,5 % | 98,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos del modelo, sin la cache de contexto ni el chat): de 10,1 GB en IQ2_XXS a 18,9 GB en Q5_K_M. Los embeddings pueden residir en memoria ordinaria.
- Al ser un modelo denso, todos los pesos restantes deben estar en GPU para inferencia a velocidad completa; no hay descarga de expertos a RAM.
- Recomendacion de la ficha: en GPU de 12 GB empezar por el archivo de 10,7 GB; en GPU de 16 GB empezar por el de 14,1 GB (calculado a partir de tamanos, no medido en esas tarjetas segun el autor).
- GPUs de gama alta (A100, H100 o RTX 4090 de 24 GB) permiten cargar cualquier variante, incluidas Q4_K_M y Q5_K_M, con margen para el contexto.
- Se requieren al menos 16-24 GB de VRAM para las variantes Q4_K_M y Q5_K_M con comodidad.
- Opciones de despliegue: llama.cpp (formato nativo), asi como cualquier runtime compatible con GGUF. La ficha no menciona probados concretos con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano total del repositorio: 221,3 GB (seis variantes y archivos asociados).

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de modelos alternativos de tamano o categoria comparable (por ejemplo, otras cuantizaciones del mismo modelo base o cuantizaciones GGUF de modelos densos de 27-32B). La model card menciona que en 14,1 GB y 15,3 GB "ficheros de otros pueden convenir mejor" y remite a una comparativa con datos externos, pero esos valores no estan incluidos en la informacion disponible.

| Criterio | Wicked-Muse-Glimmer-1.5-30B-GGUF | Alternativa comparable |
|---|---|---|
| Parametros totales | 27,85B (modelo base) | No disponible |
| Longitud de contexto | No disponible | No disponible |
| Cuantizaciones disponibles | 6 variantes, 10,7-19,8 GB | No disponible |
| Licencia | Apache-2.0 | No disponible |
| Fidelidad frente al original | 87,8-98,5 % (coincidencia de siguiente token) | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo completo: incluso la mayor variante (Q5_K_M) muestra un 97,4 % de coincidencia en Wikipedia, no el 100 %. Un siguiente token distinto no implica necesariamente un error, pero si indica cambios en la distribucion.
- La ficha no es un lanzamiento oficial de Meta; la model card indica explicitamente que Meta no respalda esta version.
- La recomendacion de archivos para GPU de 12 GB y 16 GB se calculo a partir del tamano de los ficheros y no se probo en esas tarjetas, segun el autor; en 14,1 GB y 15,3 GB otros ficheros pueden ser preferibles.
- El modelo es denso: no hay parametros que descargar a memoria RAM, por lo que una GPU con VRAM insuficiente penaliza fuerte el rendimiento.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos, riesgo de alucinacion ni controles de seguridad; estos provienen del modelo base, no de la cuantizacion, y no estan documentados en la informacion disponible.
- La fecha de evaluacion de los dominios (Wikipedia abril 2026) no excluye un corte de conocimiento posterior del modelo base; no se especifica la fecha de corte.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan las condiciones de la licencia (aviso de copyright y atribucion).
- No hay datos de contexto maximo, por lo que la planificacion de despliegue debe verificar ese limite en la ficha del modelo base.
- Los datos de "coincidencia de siguiente token" no equivalen a evaluaciones de calidad con benchmarks estandar; no permiten comparar directamente con otros modelos de la misma categoria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Historial de subidas del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commits/main
- Historial de subidas de esta ficha: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF/commits/main
- Anuncio de Meta: https://x.com/AIatMeta/status/2134035004175028414
- Repositorio WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Paper tecnico (WickTrim): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
