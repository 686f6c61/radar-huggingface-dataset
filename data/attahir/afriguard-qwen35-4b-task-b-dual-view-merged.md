# Attahir/afriguard-qwen35-4b-task-b-dual-view-merged

## Resumen

AfriGuard-Qwen3.5-4B-Task-B-Dual-View es un clasificador de seguridad de contenido multilingue para lenguas africanas, desarrollado dentro del proyecto AfriGuard por el autor Attahir sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1. Resuelve un problema especifico: evaluar la seguridad de una interaccion completa entre usuario y asistente (prompt mas respuesta) en diez lenguas africanas, algo que los clasificadores convencionales de una sola entrada no cubren.

Su rasgo diferencial es la arquitectura de doble vista: codifica por separado el prompt del usuario y la respuesta del asistente, hace que ambas representaciones interactuen mediante atencion cruzada bidireccional y combina el resultado en una cabeza de clasificacion que predice una de diez categorias de seguridad. El modelo tiene 4.205.751.296 parametros, se distribuye en formato safetensors bajo licencia Apache 2.0 y esta orientado a moderacion de contenido en produccion.

Es relevante ahora porque amplia la cobertura de sistemas de moderacion a lenguas africanas infrarrepresentadas (hausa, yoruba, igbo, suajili, amharico, oromo, shona, twi, wolof y zulu), un ambito donde los guardrails comerciales suelen tener un rendimiento muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5) con doble codificador de vista, atencion cruzada bidireccional y cabeza de clasificacion de 10 clases |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 256 tokens) |
| Tipos de cuantizacion | no disponible (el entrenamiento no uso cuantizacion) |
| Idiomas soportados | 10: amharico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo), zulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 y anade cinco componentes: dos codificadores Transformer independientes (uno para el prompt y otro para la respuesta), cada uno con la dimension oculta del modelo base, 8 cabezas de atencion cuando la dimension lo permite, feed-forward del doble de la dimension oculta, dropout de 0,1 y normalizacion previa a cada capa. Sobre ellos se aplican dos operaciones de atencion cruzada bidireccional (prompt hacia respuesta y respuesta hacia prompt), seguido de pooling con mascara de atencion para excluir tokens de relleno, concatenacion de ambas representaciones y una cabeza de clasificacion con LayerNorm, dropout, proyeccion lineal, GELU, dropout y capa final de 10 clases. La perdida es entropia cruzada.

El ajuste se realizo con LoRA (rango 16, alpha 32, dropout 0,05) aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del backbone, mientras que los codificadores de vista, la atencion cruzada y la cabeza se entrenaron como componentes especificos de la tarea. Configuracion: tasa de aprendizaje 2e-4, 0,5 epocas, longitud maxima de secuencia 256, batch 4 con acumulacion de gradientes de 8, optimizador AdamW, planificador coseno, weight decay 0,01 y semilla 42. Los datos provienen del dataset israel/AfriGuard (train.csv y dev.csv); se usaron todas las filas de entrenamiento y el split de desarrollo completo para evaluar. No se detalla el volumen de tokens ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion de seguridad de contenido en una interaccion completa usuario-asistente, no solo del prompt aislado.
- Clasificacion monoetiqueta en diez categorias de seguridad determinadas por las etiquetas oficiales de la tarea Task B (mapeo alfabetico determinista fijado en entrenamiento).
- Atencion conjunta a prompt y respuesta mediante atencion cruzada bidireccional, lo que permite detectar casos en los que la respuesta agrava o cambia el riesgo del prompt.
- Cobertura multilingue de diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Entrada estructurada con identificador de idioma, prompt y respuesta.
- No dispone de generacion de texto libre: es un modelo de clasificacion (pipeline text-classification), no un modelo conversacional.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Moderacion previa a la publicacion en plataformas de chat: el modelo evalua la pareja prompt-respuesta antes de mostrarla, de modo que el sistema puede bloquear o reescribir respuestas solo cuando el par completo resulta inseguro, reduciendo falsos positivos frente a filtrar unicamente el prompt.
- Guardrail de salida en asistentes desplegados en Africa subsahariana: integrar el clasificador como filtro posterior al modelo generativo para detectar contenido danino en hausa, yoruba, suajili, zulu y el resto de lenguas cubiertas, donde los clasificadores comerciales rinden mal.
- Auditoria de registros historicos de conversaciones: procesar de forma por lotes interacciones anonimizadas para etiquetar riesgos por categoria y priorizar revision humana en funcion de las diez etiquetas de seguridad.
- Investigacion en seguridad de IA multilingue: utilizar el modelo como linea base de Task B en el benchmark AfriGuard para comparar arquitecturas de doble vista frente a clasificadores de una sola entrada.
- Evaluacion de sistemas de generacion en pipelines de aseguramiento de calidad: clasificar miles de pares prompt-respuesta generados sinteticamente para medir la tasa de categorias de riesgo de un modelo candidato antes de su despliegue.
- Filtrado de conjuntos de datos de entrenamiento: descartar pares usuario-asistente que el clasificador etiquete en categorias sensibles antes de incorporarlos a futuros ajustes, especialmente en corpus multilingues africanos.
- Cumplimiento normativo en mercados locales: generar informes agregados por categoria de riesgo y por idioma para evidenciar controles de moderacion ante reguladores o socios.

## Benchmarks y rendimiento

La model card indica que la evaluacion calcula metricas (el tag del repositorio incluye F1) de forma separada para cada categoria sobre el split de desarrollo completo, pero no publica las cifras concretas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,5 GB solo para pesos (4,2 mil millones de parametros a 2 bytes), mas memoria de activaciones; en la practica, entorno a 10-12 GB con secuencias de 256 tokens.
- En cuantizacion de 8 bits: alrededor de 4,5-5,5 GB. En 4 bits: aproximadamente 2,5-3,5 GB. No se ofrecen pesos GGUF en el repositorio (tamano del repo: 17,3 GB, probablemente con checkpoints intermedios o duplicados), por lo que habria que generarlos con las herramientas de transformers o llama.cpp si el formato lo permite.
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala y procesamiento por lotes; RTX 4090 o RTX 3090 (24 GB) para inferencia comoda en FP16 y ajuste ligero con LoRA.
- Cabe en GPU de consumo: si en BF16 con 24 GB (RTX 3090/4090); en GPUs de 12-16 GB es probable que requiera cuantizacion o batch reducido; en GPUs de 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers de forma nativa (es el formato publicado y la libreria declarada). No hay evidencia de soporte verificado en vLLM, TGI u Ollama, dado que la arquitectura incluye modulos personalizados (codificadores de vista, atencion cruzada y cabeza de clasificacion) que requieren codigo propio para cargarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-Qwen3.5-4B-Task-B-Dual-View | 4,2 mil millones | no disponible (entrenamiento a 256 tokens) | Clasificacion de seguridad prompt+respuesta, 10 lenguas africanas | Apache 2.0 | Hugging Face |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | 4,2 mil millones (aproximado, no confirmado) | no disponible | Modelo instructivo generativo multilingue africano | no disponible | Hugging Face |
| Clasificadores de moderacion comerciales multilingues | no disponible | no disponible | Clasificacion de una sola entrada, cobertura limitada de lenguas africanas | propietaria | APIs comerciales |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican metricas numericas de evaluacion en la informacion disponible, por lo que no es posible verificar el rendimiento real por categoria ni por idioma.
- La longitud maxima de secuencia en entrenamiento es de 256 tokens; entradas mas largas pueden truncarse y perder informacion relevante para la clasificacion.
- El mapeo de etiquetas es alfabetico y deterministico sobre las diez categorias oficiales de Task B; el uso correcto exige reproducir exactamente ese orden, o las etiquetas saldran mal interpretadas.
- Es un modelo monoetiqueta: no expresa coexistencia de multiples riesgos en una misma interaccion, y parte de los casos reales de moderacion pueden ser multietiqueta.
- Riesgo de alucinacion inaplicable en sentido generativo, pero existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) al ser un modelo afinado con solo 0,5 epocas sobre un split de entrenamiento no documentado en volumen.
- Sesgos desconocidos: no hay analisis de sesgo por idioma, dialecto o variedad escrita (por ejemplo, ortografias alternativas del hausa o el twi).
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion; no incluye clausula de uso responsable, por lo que el filtrado de contenido danino queda bajo responsabilidad del integrador.
- El repositorio tiene 17,3 GB para un modelo de 4,2 mil millones de parametros, lo que sugiere artefactos adicionales de entrenamiento; conviene revisar los ficheros antes de descargar en produccion.
- Al no existir pesos GGUF ni integracion conocida en servidores de inferencia estandar, el despliegue requiere el codigo de arquitectura personalizado del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-dual-view-merged
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset referenciado en la model card: israel/AfriGuard (disponible en Hugging Face; el enlace exacto no aparece en la informacion proporcionada)
- Paper, blog y demo: no disponibles en la informacion proporcionada.
