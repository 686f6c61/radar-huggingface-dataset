# azampatti/Inkling-2-Small-DERISKED-Cyber-2.55bpw-AZ

## Resumen

Inkling-2-Small-DERISKED-Cyber-2.55bpw-AZ es una cuantizacion EXL3 (ExLlamaV3) del modelo multimodal Inkling-2-Small-DERISKED-Cyber, publicado por el usuario azampatti en Hugging Face. Se trata de una variante "derisked" (destilada de riesgos de seguridad, presumiblemente mediante un proceso de alineamiento adicional) del modelo base de Mia-AiLab, con un sesgo tematico hacia ciberseguridad ("Cyber"). El modelo original emplea una arquitectura de mezcla de expertos (MoE) y acepta entradas de imagen y texto, lo que lo situa en la categoria de modelos vision-language con capacidad conversacional.

El dato mas relevante es su escala: 100.877.561.856 parametros totales segun los safetensors del repositorio, lo que lo convierte en un modelo de gran tamano pese a la etiqueta "Small" de su nombre comercial. La cuantizacion a 2,55 bits por peso (bpw) con EXL3 reduce drasticamente el espacio en disco y la VRAM necesaria, apuntando a un despliegue en hardware de gama alta para consumo o estaciones de trabajo con GPUs de gran memoria. El repositorio ocupa 205,3 GB, coherente con un modelo MoE de ~100B parametros cuantizado a baja precision.

La ficha resulta relevante para desarrolladores que quieran ejecutar un MoE multimodal de gran escala en entornos con VRAM limitada, usando el ecosistema ExLlamaV3. No obstante, el acceso esta restringido (gated) y la licencia es propietaria ("inkling-2", license:other), lo que condiciona su uso comercial. La informacion publica disponible es muy escasa: no hay model card detallada, benchmarks ni documentacion de entrenamiento en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 100.877.561.856 (~100,9 B) |
| Parametros activos | no disponible (top-k-4 segun tags, valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,55 bpw (cuantizacion de este repositorio); el modelo base tambien a 2,55 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | inkling-2 (license:other); acceso restringido (gated) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con enrutamiento top-k-4, segun los tags del repositorio. Es multimodal: el pipeline declarado es image-text-to-text, por lo que integra un codificador visual y un decoder de lenguaje para generar texto condicionado por imagenes. El prefijo "Cyber" sugiere un ajuste fino orientado a dominios de ciberseguridad, y "DERISKED" indica un proceso de alineamiento o destilacion destinado a reducir comportamientos inseguros respecto al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion EXL3 a 2,55 bpw es la innovacion practica de este repositorio: comprime los pesos del modelo base para permitir su ejecucion en GPUs con memoria limitada mediante ExLlamaV3, manteniendo el formato safetensors.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comprension de imagenes combinada con texto (image-text-to-text): descripcion, respuesta a preguntas visuales y dialogos guiados por imagen.
- Razonamiento y generacion de codigo (capacidad esperable en un modelo de ~100B parametros, aunque no documentada explicitamente).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Enfoque tematico en ciberseguridad por el ajuste "Cyber" del modelo base.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en entornos de seguridad: el modelo puede recibir capturas de pantalla, diagramas de red o registros visuales y generar explicaciones en texto, aprovechando su pipeline image-text-to-text para tareas de triaje visual.
- Asistencia en ciberseguridad defensiva: dado el ajuste "Cyber", puede emplearse para redactar resumenes de incidentes, explicar conceptos de vulnerabilidades o apoyar en la revision de configuraciones descritas textualmente.
- Despliegue en estaciones de trabajo con GPUs de gran memoria: la cuantizacion EXL3 a 2,55 bpw permite ejecutar un MoE de ~100B parametros en hardware como DGX Spark (tag explicito del repositorio), lo que habilita prototipos locales sin infraestructura de centro de datos.
- Chat conversacional especializado en ingles: su formato conversacional y su ventana multimodal lo hacen adecuado para asistentes tecnicos de dominio acotado.
- Investigacion sobre cuantizacion extrema: util como banco de pruebas para estudiar la degradacion de calidad de un MoE multimodal a 2,55 bpw frente al modelo en precision completa.
- Evaluacion de alineamiento "derisked": sirve para comparar el comportamiento del modelo frente a su version original en tareas sensibles, midiendo el efecto del proceso de derisking.
- Generacion de documentacion tecnica a partir de diagramas: puede transformar esquemas visuales en texto estructurado para manuales o informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 100,9 B parametros a 2,55 bpw, los pesos ocupan aproximadamente 32 GB; sumando overhead de contexto, cache KV y el codificador visual, se recomienda un minimo de 40-48 GB de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (mencionado en los tags), A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: solo en modelos con 48 GB o mas (RTX 6000 Ada, RTX 5090 si dispone de memoria suficiente); no cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-DERISKED-Cyber-2.55bpw-AZ | ~100,9 B (MoE) | no disponible | Imagen + texto | inkling-2 (other, gated) | Hugging Face, acceso restringido |
| Inkling-2-Small-DERISKED-Cyber-2.55bpw (base) | ~100,9 B (MoE) | no disponible | Imagen + texto | inkling-2 (other) | Hugging Face |
| Alternativas comparables de ~100B MoE multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia propietaria ("inkling-2", license:other): el uso comercial requiere revisar los terminos especificos; no es una licencia open source estandar.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion a 2,55 bpw puede degradar la calidad respecto al modelo en mayor precision, especialmente en tareas de razonamiento complejo y generacion de codigo.
- Riesgo de alucinacion inherente a los modelos generativos de gran escala; no se han publicado evaluaciones de fiabilidad.
- El ajuste "Cyber" puede implicar sesgos tematicos y respuestas sesgadas hacia dominios de seguridad.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, lo que dificulta su validacion para produccion.
- El formato EXL3 limita las opciones de despliegue al ecosistema ExLlamaV3.
- La fecha de creacion del repositorio (2026) y la ausencia de descargas o likes sugieren un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/azampatti/Inkling-2-Small-DERISKED-Cyber-2.55bpw-AZ
- Modelo base: https://huggingface.co/Mia-AiLab/Inkling-2-Small-DERISKED-Cyber-2.55bpw
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
