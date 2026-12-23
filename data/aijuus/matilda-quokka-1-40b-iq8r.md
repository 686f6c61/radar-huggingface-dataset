# Aijuus/Matilda-Quokka-1-40B-IQ8R

## Resumen

Matilda-Quokka-1-40B-IQ8R es una cuantización del modelo base Maincode/Matilda-Quokka-1-40B, publicada por el usuario Aijuus en Hugging Face. Se distribuye como un contenedor único de Radiance (`.rad`) de 38 GiB y emplea el esquema `w8a8_fwht128` con cuantización IQ8R mediante redondeo al más cercano (RTN), sin GPTQ, sin calibración y sin descenso por coordenadas. El modelo base es un transformer de 40.000 millones de parámetros orientado a generación de texto, con plantilla de chat que contempla modo de razonamiento (etiquetas think) y llamadas a herramientas en XML etiquetado.

La relevancia de esta ficha radica en que documenta una cuantización de 8 bits (pesos y activaciones) con transformada FWHT128 y escalas por grupo, pensada para reducir el espacio de almacenamiento y los requisitos de memoria respecto al checkpoint bf16 original. El modelo se sirve exclusivamente con el motor Radiance 2.10.1 y el plugin de arquitectura `quokka_fp8.so`, distribuido en un repositorio externo de plugins.

No se dispone de información sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Quokka en el modelo base; no se detalla la variante exacta) |
| Parámetros totales | 40B (según el nombre del modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ8R RTN, `w8a8_fwht128`: códigos `i8`, grupo 256 (cabeza de salida: grupo 128), escalas `u8` + `scale2` en bf16, transformada FWHT128, clamp simétrico, búsqueda de escala por grupo (`rule=search`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (archivo único `quokka-40b-iq8r-rtn.rad`, 38 GiB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Maincode/Matilda-Quokka-1-40B es un transformer de 40B parámetros. La model card de esta cuantización no describe la arquitectura interna del base ni los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es el proceso de cuantización: se aplica IQ8R con redondeo al más cercano sobre todos los pesos emparejados, con grupo de cuantización de 256 (128 para la cabeza de salida), escalas `u8` y `scale2` en bf16, transformada FWHT128 y clamp simétrico, con búsqueda de escala por grupo. Las normas, embeddings, el relay y los tensores pequeños de GDN quedan sin emparejar y conservan su codificación original del checkpoint.

La conversión se realiza con `rad-convert` usando la receta `quokka-40b-iq8r-rtn.recipe`, que es idéntica en reglas a `quokka-40b-iq8r.recipe`. No se emplean técnicas como GPTQ, calibración o descenso por coordenadas, lo que simplifica el pipeline pero puede implicar una pérdida de precisión mayor que en esquemas calibrados. La plantilla de chat (`quokka.jinja`) es de solo texto y contempla razonamiento con etiquetas think y llamadas a herramientas en XML etiquetado.

## Capacidades

- Generación de texto en modo conversacional mediante la plantilla `quokka.jinja`.
- Modo de razonamiento (thinking) indicado en la plantilla de chat, con etiquetas think.
- Llamadas a herramientas (tool calling) mediante XML etiquetado en la plantilla de chat.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.
- Razonamiento multi-paso o soporte de agentes: no documentado explícitamente, aunque la combinación de modo thinking y tool calling en la plantilla sugiere uso en flujos con herramientas.

## Casos de uso

- Asistente conversacional con razonamiento: el modelo puede gestionar diálogos multi-turno aprovechando el modo thinking de la plantilla de chat, útil en escenarios donde se requiere trazabilidad del razonamiento antes de la respuesta final.
- Agentes con llamadas a herramientas: la plantilla incluye tool calling en XML etiquetado, lo que permite integrar el modelo en pipelines donde deba invocar funciones externas (búsqueda, cálculo, APIs) de forma estructurada.
- Generación de texto en producción con requisitos de memoria contenidos: al estar cuantizado a 8 bits con un contenedor de 38 GiB, reduce el espacio de almacenamiento frente al checkpoint bf16 y facilita el despliegue en infraestructura con VRAM limitada.
- Evaluación de esquemas de cuantización: este checkpoint sirve como referencia para comparar IQ8R RTN sin calibración frente a otras cuantizaciones del mismo modelo base (por ejemplo, versiones con GPTQ o calibradas).
- Investigación sobre transformadas FWHT en cuantización: el uso de FWHT128 con escalas por grupo y búsqueda de escala es un caso de estudio para analizar el impacto de la transformada en la calidad de la cuantización de 8 bits.
- Despliegue en entornos con motor Radiance: equipos que ya operan Radiance 2.10.1 con el plugin Quokka pueden incorporar este contenedor directamente sin reconvertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 38 GiB en disco; la VRAM necesaria para cargar los pesos en memoria es del orden de 38 GiB, más el espacio para caché KV y activaciones, que no se detalla.
- GPU recomendadas: no disponible en la documentación; por tamaño de pesos, se requiere una GPU con al menos 40-48 GB de VRAM (por ejemplo, A100 40/80 GB, H100, o configuraciones multi-GPU en consumer).
- Compatibilidad con GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) en una sola tarjeta; requeriría reparto entre varias GPU o offload.
- Opciones de despliegue: exclusivamente el motor Radiance 2.10.1 con el plugin `quokka_fp8.so`; se ofrece la imagen `juupp/radiance:2.10.1-quokka`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aijuus/Matilda-Quokka-1-40B-IQ8R | 40B | No disponible | IQ8R RTN `w8a8_fwht128` (`.rad`, 38 GiB) | Apache 2.0 | Hugging Face, motor Radiance |
| Maincode/Matilda-Quokka-1-40B (base) | 40B | No disponible | bf16 (checkpoint original) | No disponible | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. `quokka-40b-iq8r.recipe`) | 40B | No disponible | IQ8R con receta equivalente | No disponible | Referenciadas en la model card |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización IQ8R RTN sin calibración ni GPTQ puede degradar la calidad respecto al checkpoint bf16; no se publican métricas que cuantifiquen esa pérdida.
- El modelo requiere obligatoriamente el motor Radiance 2.10.1 y el plugin `quokka_fp8.so`; no es compatible con runtimes estándar como vLLM, llama.cpp u Ollama, lo que limita su portabilidad.
- La plantilla de chat es de solo texto; no hay soporte documentado de visión, audio ni otras modalidades.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para tareas multilingües o de contexto largo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 en este checkpoint, pero la licencia y condiciones del modelo base no se detallan en la información proporcionada; conviene verificar la del base antes de uso comercial.
- El repositorio tiene muy poca tracción (10 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Aijuus/Matilda-Quokka-1-40B-IQ8R
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio de plugins Quokka para Radiance: https://github.com/J-Nova/radiance-quokka-plugin
- Imagen Docker de Radiance: `juupp/radiance:2.10.1-quokka`
