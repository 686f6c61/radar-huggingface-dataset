# MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF

## Resumen

Wicked NemoChonk 95B-A7B Mistral 5 Nano GGUF es una coleccion de cuantizaciones GGUF del modelo Mistral NemoChonk Nano 95B-A7B (en su version Preview), publicada por el usuario MouseWurX el 23 de diciembre de 2026 bajo su metodologia propia denominada WickTrim. El modelo original lo desarrolla Mistral AI y es un transformer de tipo Mixture of Experts con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos, disenado para inferencia de alto rendimiento con coste de computo reducido.

La relevancia de esta publicacion es practica: el peso completo del modelo ocupa espacio equivalente a un modelo de 95.000 millones de parametros, demasiado para un equipo domestico, y WickTrim ofrece ficheros cuantizados de 27,3 GB a 45,9 GB que reducen el hueco en memoria hasta hacerlo viable en GPUs de consumo y en configuraciones con descarga parcial de expertos a CPU (`--cpu-moe` en llama.cpp). El autor reporta metricas de fidelidad de la distribucion de siguiente token frente al modelo completo (entre el 84,7 % y el 95,7 % segun fichero y dominio), lo que convierte estos ficheros en una opcion cuantificada con datos de degradacion medidos, no solo estimados.

La ficha cubre el modelo tal y como se describe en la informacion proporcionada; el modelo base es de 17 de diciembre de 2026 y el repo GGUF acumula 89.503 descargas y 5 likes, con 276,9 GB de tamano total de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mixture of Experts (MoE), segun las etiquetas del repo; detalles de capas y atencion no disponibles |
| Parametros totales | 95.192.439.439 (95,19 B) |
| Parametros activos | Aproximadamente 7 B (segun el sufijo A7B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en precision mixta: IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB), con imatrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | GGUF (ejecutable con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, es una arquitectura Mixture of Experts de 95,19 B parametros totales con, segun el nombre, unos 7 B activos por token. La model card no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset, procesos de preferencia (RLHF/DPO) ni innovaciones de atencion. Tampoco se especifica la longitud de contexto ni el codigo de la arquitectura. La informacion proporcionada no permite detallar el diseno interno mas alla de la naturaleza MoE y el caracter multimodal insinuado por la etiqueta "Capable of Vision" y por la propia model card, que indica que con un fichero adicional el modelo procesa imagenes.

Sobre el modelo base, MouseWurX aplica WickTrim, una metodologia de cuantizacion en precision mixta que, segun la model card, trabaja el error con imatrix (matrices de importancia) y selecciona precision por capas o por tensores para minimizar la divergencia de la distribucion de siguiente token frente al original. La card publica un grafico de memoria y la tabla de fidelidad de decodificacion en tres dominios (Wikipedia, codigo C y otro codigo), lo que permite elegir el fichero segun la VRAM disponible. Se cita un informe tecnico independiente, "WickTrim paper", y el codigo asociado en GitHub, aunque el contenido no se describe en detalle en los datos disponibles. El modelo soporta capacidad de vision mediante un fichero adicional, sin que se detallen los pesos del codificador visual.

## Capacidades

- Generacion de texto conversacional multi-turno (`conversational`, `text-generation`).
- Razonamiento y generacion de codigo, con metricas de fidelidad medidas en codigo en C y en otros lenguajes.
- Capacidad de vision: la model card indica que el modelo puede ver imagenes con un fichero adicional ("Capable of Vision").
- Inferencia con mezcla de expertos parcialmente en CPU (`--cpu-moe` en llama.cpp), lo que permite desplegar el modelo con VRAM reducida.
- Etiquetas del repo compatibles con endpoints (`endpoints_compatible`).
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo pensamiento (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el fichero de 34,0 GB (IQ2_M) o el de 40,0 GB (IQ3_XXS) cabe en GPUs de 48 GB o en configuraciones de 24 GB con expertos en CPU, y los datos del autor indican una fidelidad de 91,6 % y 94,1 % en codigo C respectivamente, adecuado para autocompletado y generacion de scripts sin subir codigo a la nube.
- Atencion al cliente automatizada: el modelo tiene naturaleza conversacional y la arquitectura MoE reduce el coste por token; con contexto no documentado, su uso en conversaciones largas requeriria calibrar los limites reales de ventana.
- Analisis de imagenes en local con el fichero multimodal adicional: clasificacion y descripcion de capturas, facturas o diagramas en un entorno sin conexion, dado que el modelo puede "ver imagenes" segun su model card.
- Inferencia en equipo domestico con 24 GB de VRAM: el fichero de 27,3 GB (IQ2_XXS) deja 2,7 GB en tarjeta con los expertos en la GPU y permite mover el resto a RAM mediante `--cpu-moe`, util para asistentes personales y pruebas de investigacion.
- Despliegue en servidores con 50 GB de memoria unificada (Apple Silicon o estaciones de trabajo): el fichero de 45,9 GB (IQ3_M) ofrece el 95,7 % de coincidencia de siguiente token en codigo y es la variante maxima ofrecida por el autor bajo esa barrera de espacio.
- Investigacion en cuantizacion y compresion de MoE: el repositorio publica fidelidad por dominio y un informe tecnico, lo que permite usar los ficheros como referencia para validar tecnicas de imatrix y precision mixta.
- Integracion en herramientas basadas en llama.cpp/Ollama con Gwenden o similar: los GGUF son directamente cargables en este ecosistema; no obstante, no se especifican requisitos de tool calling ni formatos de chat, que habria que verificar con el modelo base.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion del autor, que miden la coincidencia de la distribucion de siguiente token con el modelo completo, no calidad de tarea (MMLU, HumanEval o GSM8K):

| Fichero | Descarga | Memoria grafica ocupada | Wikipedia | Codigo C | Otro codigo |
|---|---|---|---|---|---|
| 27,3GB-IQ2_XXS | 27,3 GB | 27,0 GB (2,7 GB con expertos en CPU) | 84,7 % | 89,2 % | 89,6 % |
| 29,8GB-IQ2_XXS | 29,8 GB | 29,0 GB (4,6 GB con expertos en CPU) | 85,9 % | 89,8 % | 90,3 % |
| 34,0GB-IQ2_M | 34,0 GB | 33,1 GB (4,6 GB con expertos en CPU) | 88,7 % | 91,6 % | 92,1 % |
| 40,0GB-IQ3_XXS | 40,0 GB | 39,1 GB (4,6 GB con expertos en CPU) | 92,4 % | 94,1 % | 94,3 % |
| 45,9GB-IQ3_M | 45,9 GB | 45,1 GB (4,6 GB con expertos en CPU) | 94,1 % | 95,2 % | 95,7 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor indica que el fichero de 40 GB tiene aproximadamente la mitad del error del de 34 GB y que la version oficial de Mistral ocupa 53 GB, lo que sirve como referencia comparativa de tamano. Se enlaza una prueba externa de Sentinel AI Partners sobre WickedNano IQ3, pero no se reproduce su contenido.

## Requisitos de hardware

- VRAM para inferencia con todos los expertos en GPU: 27,0 GB (IQ2_XXS de 27,3 GB), 29,0 GB (IQ2_XXS de 29,8 GB), 33,1 GB (IQ2_M), 39,1 GB (IQ3_XXS) y 45,1 GB (IQ3_M), segun los datos del autor.
- Con `--cpu-moe`, la memoria en tarjeta baja a 2,7 GB (fichero de 27,3 GB) o 4,6 GB (resto), a cambio de tener los expertos en RAM; el autor indica que no ha medido tiempos con todos los expertos fuera de la GPU.
- GPUs recomendadas: no se especifican modelos concretos en la informacion disponible. Por memoria, calzan A100/H100 (80 GB), H200, RTX A6000 o RTX 6000 Ada (48 GB); en GPUs de consumo, los ficheros no caben en 24 GB sin mover expertos a CPU (por ejemplo RTX 4090 con `--cpu-moe` y RAM suficiente).
- Cabe en consumer GPU: si, con descarga parcial de expertos a CPU para rangos de 24 GB o menos; no se detallan opciones para 16 GB o inferiores.
- Opciones de despliegue: llama.cpp (via `--cpu-moe` y carga directa de GGUF), Ollama y otras herramientas basadas en llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con el sistema de endpoints alojados de Hugging Face, aunque no se documenta en detalle. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible. El repositorio ocupa 276,9 GB totales, de modo que la descarga de todos los ficheros es pesada; conviene bajar solo el elegido con `--include "*IQ3_M*"` o `snapshot_download` parcial en lugar de `git clone` completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wicked NemoChonk 95B-A7B Mistral 5 Nano GGUF (este) | 95,19 B totales / ~7 B activos | No disponible | mistral-5-ecosystem-open-weight-license | Publico en Hugging Face (89.503 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,19 B totales / ~7 B activos | No disponible | mistral-5-ecosystem-open-weight-license | Publico en Hugging Face |
| Ficheros GGUF de otros autores para el mismo modelo base | 95,19 B totales / ~7 B activos | No disponible | Segun cada autor | Mencionados por la model card ("other makers' files are closer", ~50 GB) |

El modelo base oficial ocupa 53 GB, frente a los 27,3-45,9 GB de WickTrim, por lo que la oferta de este repo es la version comprimida. No se dispone de datos de benchmarks para justificar diferencias de calidad con los ficheros alternativos de otros autores; el autor reconoce que sus ficheros son peores que los de otros "si tienes espacio para 50 GB". No se han comparado modelos de la misma categoria (MoE de 95 B con ~7 B activos) con datos numericos disponibles.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: incluso el IQ3_M solo reproduce la distribucion del modelo completo en un 94-95,7 % de los casos segun dominio, y el IQ2_XXS cae al 84,7 % en Wikipedia.
- El autor advierte que los ficheros de 27 y 34 GB "pueden quedarse atascados repitiendo", lo que apunta a bucles de repeticion en generacion con esos niveles de compresion.
- Este es un cuantizado no oficial de MouseWurX; Mistral no lo respalda y no debe tratarse como un lanzamiento oficial.
- Alucinacion: no hay datos publicados; la tasa de coincidencia de siguiente token no mide veracidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados y comportamiento multilingue: no disponibles.
- Contexto maximo: no disponible; no se puede garantizar el rendimiento en contextos largos.
- Licencia: `mistral-5-ecosystem-open-weight-license` con la etiqueta `other`; no se ha verificado en los datos si permite uso comercial friccionado; leer el `LICENSE.md` antes de produccion.
- Tamano del repositorio: 276,9 GB; descargar el fichero completo puede consumir cuota de disco y ancho de banda, y la implementacion por defecto de Hugging Face descarga el repo entero si no se filtra.
- Rendimiento con expertos en CPU: el autor no ha medido latencias en todas las combinaciones; el throughput con `--cpu-moe` puede caer de forma notable y no se ha cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Informe tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo WickTrim: https://github.com/MouseWurX/WickTrim
- Organizacion MouseWurX: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Prueba externa de Sentinel AI Partners: https://sentinelaipartners.com/model-testing/wickednanoiq3
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Grafico de memoria: https://mousewurx-wicktrim-paper.static.hf.space/graphs/memory-nemochonk.svg
- Articulos citados en las etiquetas (arxiv): arxiv:2611.26157, arxiv:2605.00649, arxiv:2505.22988, arxiv:2210.17323, arxiv:2604.18556, arxiv:1609.07843, arxiv:2407.09141, arxiv:2606.19558, arxiv:2609.07664, arxiv:1804.06334, arxiv:2011.09161, arxiv:2411.00640 (sin URL completa en la informacion proporcionada)
- Anuncio de Mistral del modelo base: https://x.com/MistralAI/status/2133583970558263676
