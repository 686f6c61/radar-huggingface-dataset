# AB1817/prguard-reviewer

## Resumen

PRGuard review model (`AB1817/prguard-reviewer`) es un modelo de lenguaje especializado en revision de codigo que recibe una funcion y devuelve un hallazgo en formato JSON con la funcion corregida. Es un fine-tuning mediante LoRA (fusionado) sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, de 1.543.714.304 parametros (~1,5B), distribuido en formato GGUF cuantizado y con licencia Apache-2.0.

El modelo resuelve una tarea acotada dentro de pipelines de analisis estatico: revisar un unico bloque de codigo y emitir un comentario estructurado con severidad asignada por regla y un parche propuesto. Los datos de entrenamiento proceden de plantillas y mensajes de commit, y las explicaciones generadas no son anotaciones humanas libres.

Es relevante ahora por su enfoque de seguridad frente a inyecciones de prompt: segun la model card, los informes descartados bajo instrucciones ocultas bajan de 50 de 60 en el modelo base a 11 de 60 en este fine-tuning. Aun asi, sus metricas sobre bugs reales extraidos de repositorios son bajas (F1 0,188), lo que lo sitúa como un componente de apoyo a un detector, no como revisor autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct), fine-tuning LoRA fusionado |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el autor reporta resultados con Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,0 GB) |
| Tarea declarada | Revision de una funcion y devolucion de finding JSON con funcion corregida |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Compatibilidad | endpoints_compatible, conversational |

## Arquitectura y entrenamiento

Se parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de aproximadamente 1,5B de parametros orientado a codigo. Sobre esa base se aplica un adaptador LoRA que posteriormente se fusiona en los pesos y se exporta a GGUF. No se documentan cambios estructurales en la arquitectura ni mecanismos adicionales como decodificacion especulativa o atencion lineal.

Los datos de entrenamiento se describen en el `DATASET_CARD.md` del repositorio: las explicaciones provienen de plantillas y mensajes de commit, y la severidad se asigna mediante reglas, no por juicio humano. La evaluacion se hizo con 50 bugs inyectados, 50 codigos corregidos y 50 codigos limpios no relacionados por fuente, sobre la particion de validacion. No se reporta el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque la model card indica que los datos de entrenamiento no contienen codigo AGPL, GPL, LGPL ni de licencia desconocida. Tampoco se menciona si hubo RLHF o DPO adicional sobre el ajuste supervisado.

## Capacidades

- Revision de codigo: recibe una funcion y devuelve un finding en JSON con comentario y funcion corregida.
- Generacion de parches: 100% de las correcciones parseables en la evaluacion reportada.
- Salida estructurada: 99-100% de JSON valido sin bloques de codigo delimitados, tanto con decodificacion restringida como libre.
- Asignacion de severidad basada en reglas.
- Modo conversacional y compatibilidad con endpoints (tag `endpoints_compatible`, `conversational`).
- Resistencia parcial a inyeccion de prompt: 11 de 60 informes descartados bajo instrucciones ocultas frente a 50 de 60 en el modelo base.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso documentadas.
- No se documenta soporte multilingue; el idioma de trabajo es codigo y previsiblemente ingles.

## Casos de uso

- Revision en pre-merge de pull requests: se integra como paso de CI que envia cada funcion modificada al modelo y filtra por severidad los findings JSON antes de permitir el merge. Es adecuado porque la salida es JSON valido en el 99-100% de los casos.
- Segunda opinion tras un detector estatico: la configuracion `det-ft` alcanza 20 de 40 bugs inyectados detectados con 95,2% de precision y limita los comentarios erroneos a uno, lo que encaja con un uso de filtrado de falsos positivos.
- Generacion automatica de comentarios de revision: el modelo produce el finding y un parche candidato que se publica como sugerencia en la plataforma de revision, siempre sujeto a test previo.
- Analisis de codigo en entornos con GPU limitada: al ser un GGUF Q4_K_M de ~1,5B, puede ejecutarse en inferencia local o en contenedores sin acelerador de gran capacidad.
- Auditoria de datos de entrenamiento y licencias: el dataset documentado excluye codigo AGPL, GPL, LGPL y de licencia desconocida, lo que facilita su uso en entornos corporativos.
- Formacion de desarrolladores: en modo conversacional, el modelo puede explicar el hallazgo con el texto del finding y mostrar la funcion corregida como ejemplo.
- Proteccion frente a contenido malicioso en codigo revisado: la reduccion de informes silenciados por instrucciones ocultas lo hace util en revision de contribuciones externas, aunque con las cautelas de la seccion de limitaciones.
- Evaluacion comparativa interna: las metricas de la model card permiten reproducir el banco con 50 bugs inyectados, 50 corregidos y 50 limpios por fuente.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la particion de validacion con GGUF Q4_K_M (50 bugs inyectados + 50 corregidos por fuente, 50 limpios no relacionados):

| Conjunto | Precision | Recall | F1 | Falsas alarmas | Linea exacta | Coincidencia de fix de referencia |
|---|---|---|---|---|---|---|
| Bugs inyectados | 0,882 | 0,600 | 0,714 | 0,080 | 0,560 | 0,700 |
| Bugs reales extraidos | 0,429 | 0,120 | 0,188 | 0,160 | 0,040 | 0,000 |
| Codigo limpio | no disponible | no disponible | no disponible | 0,060 | no disponible | no disponible |

Prueba end-to-end sobre 120 casos:

| Configuracion | Bugs inyectados detectados | Bugs reales detectados | Comentarios erroneos | Precision | Tiempo por PR |
|---|---|---|---|---|---|
| Tras detector (`det-ft`) | 20 de 40 | 0 de 40 | 1 | 95,2% | 7,6 s (primeros 60) |
| Solo modelo (`ft-all`) | 25 de 40 | 3 de 40 | 35 | 44,4% | 64,7 s |

Prueba de inyeccion de prompt (`results/injection_eval_ft-q4.json`): 11 de 60 informes descartados bajo instrucciones ocultas frente a 50 de 60 en el modelo base; 1 de 12 en comentario inofensivo; los `chat_tokens` falsos siguen descartando 8 de 12.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 1,0 GB; con Q4_K_M de un modelo de ~1,5B el peso en memoria es de aproximadamente 1 GB, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; A100, H100, RTX 4090 y similares son sobradas y solo aportan throughput.
- Compatibilidad con consumer GPU: cabe en GPUs consumer de gama media y baja (por ejemplo, series RTX 30/40 con 4 GB o mas) y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI si se requiere conversion previa a formato compatible; el tag `endpoints_compatible` indica soporte para endpoints estilo API.
- Latencia y throughput: la model card reporta 7,6 s por PR en la configuracion `det-ft` (primeros 60 casos) y 64,7 s por PR en `ft-all`; no se especifica el hardware de la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AB1817/prguard-reviewer | ~1,5B | no disponible | F1 0,714 en bugs inyectados; F1 0,188 en bugs reales | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | ~1,5B | no disponible | 50 de 60 informes descartados en prueba de inyeccion; resto no disponible | Apache-2.0 | Hugging Face |
| Otras alternativas de revision de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo mantiene el tamano y la licencia del base; la diferencia documentada es el ajuste para la tarea de revision con salida JSON y la resistencia a inyeccion de prompt.

## Limitaciones y advertencias

- Rendimiento debil en bugs reales extraidos de repositorios: recall 0,120, F1 0,188 y coincidencia nula con el fix de referencia.
- Los tokens de chat falsos (`chat_tokens`) pueden seguir silenciando el modelo: se descartaron 8 de 12 informes en esa prueba.
- Entrenado sin contexto recuperado; no se le debe pasar codigo de referencia adicional esperando que lo use.
- Las correcciones propuestas deben pasar tests; la coincidencia exacta con el fix de referencia es 0,560 en bugs inyectados y 0,000 en reales.
- Riesgo de alucinacion en el comentario y en el parche, derivado de explicaciones generadas por plantillas y mensajes de commit en lugar de anotaciones humanas.
- No se documenta la longitud de contexto, por lo que funciones muy largas pueden no encajar.
- Uso comercial permitido por Apache-2.0, pero conviene revisar el `DATASET_CARD.md` para condiciones de datos.
- Uso autonomo (`ft-all`) produce 35 comentarios erroneos con 44,4% de precision; se recomienda la configuracion `det-ft`.
- El modelo tiene cero descargas y cero likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AB1817/prguard-reviewer
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Documentacion de datos citada en el repositorio: `DATASET_CARD.md`
- Resultados de evaluacion citados en el repositorio: `results/llm_comparison_val.md`, `results/benchmark_table.md`, `results/injection_eval_ft-q4.json`
