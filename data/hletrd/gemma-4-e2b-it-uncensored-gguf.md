# hletrd/gemma-4-E2B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-GGUF` es una cuantizacion GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario hletrd el 18 de diciembre de 2026. La variante "Uncensored" se ha generado mediante tecnicas de abliteracion sobre el modelo base, es decir, la eliminacion o atenuacion de las direcciones de rechazo aprendidas durante el ajuste de instrucciones. El resultado es un modelo conversacional con menos restricciones a la hora de responder a peticiones que el modelo original rechazaria, distribuido en formato GGUF listo para su uso con llama.cpp.

Segun los metadatos del Hub, el modelo pesa 4.647.450.147 parametros totales (aproximadamente 4,65 mil millones), con un repositorio de 28,1 GB que aloja multiples niveles de cuantizacion generados con la tecnica imatrix. La ficha clasifica el pipeline como "any-to-any", sugiere capacidades multimodales heredadas del modelo base, y declara soporte de los idiomas ingles y coreano. La licencia es Apache 2.0 y el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

El interes actual de esta publicacion radica en combinar tres factores: el ecosistema Gemma 4 de Google, la popularidad de las cuantizaciones GGUF para despliegue local en CPU y GPU de consumo, y la demanda de variantes sin censura para investigacion sobre alineacion, red-teaming y aplicaciones que requieren menor rechazo por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 de Google; detalles especificos del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; los niveles concretos (Q4_K_M, Q5_K_M, Q8_0, etc.) no se detallan en la informacion proporcionada |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una derivacion del checkpoint oficial `google/gemma-4-E2B-it`, del que hereda la arquitectura y el entrenamiento base. Sobre esa base, el publicador ha aplicado un proceso de abliteracion y ha generado cuantizaciones en formato GGUF empleando la tecnica imatrix (calibracion con matriz de importancia para preservar la calidad en cuantizaciones de baja precision). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, los metodos de ajuste por preferencias (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base.

La etiqueta `arxiv:2607.02770` presente en los metadatos apunta a un articulo asociado al proyecto Gemma 4, pero no se proporciona su contenido en la informacion disponible. Tampoco constan experimentos propios del publicador sobre degradacion de rendimiento tras la abliteracion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base ajustado para instrucciones.
- Pipeline declarado "any-to-any", lo que sugiere soporte multimodal (entrada y salida de texto y otras modalidades) segun la clasificacion del Hub, aunque no se detalla la naturaleza exacta de las modalidades en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Razonamiento de multiples pasos y uso como agente: no confirmado explicitamente.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Comportamiento "uncensored": menor rechazo ante peticiones sensibles respecto al modelo base, resultado de la abliteracion.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) para despliegue como servicio.

## Casos de uso

- Investigacion en alineacion y red-teaming: el modelo permite estudiar como responde un modelo de 4,6B sin las direcciones de rechazo, lo que resulta util para analizar sesgos, brechas de seguridad y efectividad de tecnicas de abliteracion frente al checkpoint original.
- Despliegue local en estaciones de trabajo: el formato GGUF y el tamano de 4,6B permiten ejecutar inferencia en portatiles y equipos con GPU de consumo usando llama.cpp, sin necesidad de conexion a la nube.
- Prototipado rapido de asistentes conversacionales en ingles o coreano: el modelo puede integrarse en scripts de llama-cpp-python o en servidores compatibles con la API de OpenAI para pruebas de producto.
- Generacion de contenido creativo sin filtros restrictivos: escritura de ficcion, dialogos o guiones en los que el modelo base rechazaria sistematicamente ciertos temas; el usuario asume la responsabilidad de revisar el material.
- Evaluacion comparativa de cuantizaciones: al estar disponible en varios niveles de cuantizacion generados con imatrix, sirve para medir el trade-off calidad/tamano en una familia de modelos de ~4,6B antes de decidir el formato de produccion.
- Educacion y demos de modelos open source: el repo permite enseñar a estudiantes como funciona una cuantizacion GGUF y como se compara un modelo abliterado con su version original, siempre dentro de un marco controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 4,6B, una cuantizacion de 4 bits rondaria los 2,5-3 GB de pesos, una de 5-6 bits entre 3,5-4,5 GB, y una de 8 bits en torno a 4,5-5 GB; los valores exactos dependen de los niveles publicados en el repo (28,1 GB totales), que no se detallan.
- GPU recomendadas: tarjetas de 8 GB o mas para cuantizaciones de 4-5 bits con contexto moderado; 12-16 GB para cuantizaciones mayores o contextos largos. Para alto throughput en servidor se usarian GPU como L40S, A100 o H100, aunque no se han publicado mediciones.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y portatiles con 8 GB+ en cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con la API de OpenAI; vLLM y TGI solo si se obtuvan los pesos en otro formato, no disponible en este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-GGUF | 4,65B | No disponible | Apache 2.0 | Gated en HF, GGUF | Variante abliterada, idiomas en y ko |
| google/gemma-4-E2B-it (modelo base) | ~4,6B | No disponible | Apache 2.0 | Gated en HF | Con restricciones de seguridad del ajuste por instrucciones |
| Otros GGUF de la familia Gemma 4 | ~4,6B | No disponible | Apache 2.0 | Variable | Dependen del publicador; no se han verificado en la informacion disponible |

## Limitaciones y advertencias

- La abliteracion puede degradar el rendimiento en tareas que dependen de seguridad o coherencia, y elimina parte de las salvaguardas del modelo base; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo elevado de respuestas inapropiadas o dañinas ante peticiones maliciosas, dado el caracter "uncensored".
- La licencia Apache 2.0 del repo deriva del modelo base, pero el acceso esta restringido (gated) y su uso comercial deberia verificar las condiciones de Google Gemma ademas del repo.
- Idiomas declarados: solo ingles y coreano; el castellano no esta entre los idiomas soportados segun los metadatos.
- No hay informacion publicada sobre contexto, benchmarks ni calidad de las cuantizaciones; el usuario debe evaluar por su cuenta la degradacion frente al modelo base.
- El repo pesa 28,1 GB porque agrupa varias cuantizaciones; conviene descargar solo el archivo del nivel deseado.
- Alucinacion: como modelo de ~4,6B, la tendencia a inventar hechos es mayor que en modelos de mayor tamanio; se recomienda validacion humana en usos factuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Articulo arXiv referenciado en los metadatos: https://arxiv.org/abs/2607.02770
- Documentacion de llama.cpp: https://github.com/ggerganov/llama.cpp
- Pagina oficial de Gemma: https://ai.google.dev/gemma
