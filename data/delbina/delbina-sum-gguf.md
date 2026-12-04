# delbina/delbina-sum-GGUF

## Resumen

delbina-sum-GGUF es la distribucion en formato GGUF del modelo delbina-sum, un sumarizador de 1.543.714.304 parametros (aproximadamente 1,5B) desarrollado por elbina para tareas de compresion de contexto en conversaciones. Su proposito es condensar historiales de chat largos en resumenes estructurados que preserven los hechos relevantes, de modo que un agente o pipeline pueda mantener contexto util sin consumir toda la ventana de tokens. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse localmente mediante llama.cpp u Ollama.

El modelo base fue convertido y cuantizado con llama.cpp a partir de la revision `d33bbb2` del modelo fusionado, y cada fichero GGUF se reevaluo con las mismas metricas que la referencia fp16. La version por defecto es Q4_K_M (941 MB), que mantiene practicamente todo el rendimiento de la referencia salvo una perdida de unos 4 puntos de recall en tipos de hechos nunca vistos durante el entrenamiento. La version Q8_0 (1,6 GB) iguala a fp16 en las metricas publicadas.

Es relevante ahora porque aborda un problema recurrente en sistemas de agentes: la gestion del contexto en conversaciones multi-turno. Al ser un modelo pequeno y cuantizado, puede desplegarse en hardware modesto y ejecutarse como paso previo o paralelo a un modelo generativo mayor. El autor lo marca explicitamente como experimental y entrenado solo con chats sinteticos, por lo que su uso en produccion requiere validacion sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base delbina-sum, transformer segun formato de pesos) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto de evaluacion) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (por defecto); referencia fp16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo principal del modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base delbina-sum en la informacion proporcionada; el parametro total de 1.543.714.304 indica un transformer de aproximadamente 1,5B parametros. El modelo se ha optimizado para una tarea concreta: la compresion de contexto y el resumen de conversaciones, con un formato de salida estructurado que incluye notas de contexto.

El entrenamiento se realizo exclusivamente con chats sinteticos, segun declara el autor, y aun no se ha medido sobre conversaciones reales. Los ficheros GGUF se generaron con llama.cpp a partir del modelo fusionado en la revision `d33bbb2` y se reevaluaron individualmente con las mismas metricas, superando cada uno los umbrales de publicacion. La evaluacion se hizo con decodificacion greedy (temperatura 0) y contexto de 8192 tokens; Ollama usa valores por defecto distintos, por lo que se recomienda delbina >= 0.5.0, que fija ambos parametros.

## Capacidades

- Resumen y compresion de contexto de conversaciones multi-turno en ingles.
- Generacion de resumenes estructurados con notas de contexto que preservan hechos relevantes.
- Recuperacion de hechos (recall) alta sobre datos sinteticos: 98,2 en test y 97,2 en holdout para Q4_K_M (metrica v2).
- Baja tasa de invencion de hechos: 0,3 en holdout v2 y 0,4 en v0 para Q4_K_M.
- Integracion con la libreria delbina mediante `ollama_summarizer` y la clase `Compressor`.
- Ejecucion local en Ollama mediante `ollama pull hf.co/delbina/delbina-sum-GGUF:Q4_K_M`.
- Capacidad conversacional declarada en los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Compresion de historial en agentes conversacionales: el modelo condensa turnos anteriores en un resumen estructurado que se inyecta en el prompt del modelo principal, reduciendo el consumo de tokens gracias a la ventana de 8192 tokens y a su salida compacta.
- Atencion al cliente automatizada: se usa como paso previo para resumir conversaciones largas y conservar datos del cliente (pedidos, incidencias) antes de pasarlas a un modelo mayor, con la ventaja de que el resumen se genera localmente y sin coste de API.
- Sistemas de memoria a largo plazo: el resumen generado se almacena como "nota de contexto" persistente entre sesiones, permitiendo recuperar hechos clave de interacciones previas.
- Preprocesado en pipelines RAG conversacionales: comprime el historial de chat antes de la recuperacion, de modo que las consultas al indice vectorial se construyan sobre un contexto limpio y reducido.
- Despliegue en entornos con recursos limitados: al ocupar 941 MB en Q4_K_M, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante Ollama o llama.cpp, sirviendo como componente de resumen en herramientas de desarrollo locales.
- Prototipado de asistentes con contexto largo: equipos que construyen agentes pueden integrar el modelo como modulo de compresion sin depender de servicios externos, usando delbina >= 0.5.0 para fijar temperatura 0 y contexto de 8192 tokens.
- Evaluacion y experimentacion academica: su tamano reducido y su licencia Apache 2.0 facilitan reproducir experimentos de compresion de contexto y comparar variantes de cuantizacion (Q8_0 frente a Q4_K_M).

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre el modelo base y sus cuantizaciones (recall en test y holdout, recall en tipos de hechos no vistos y tasa de invencion):

| Modelo | Tamano | Test recall (v2 / v0) | Holdout recall (v2 / v0) | Recall tipos no vistos (holdout v0) | Invencion (holdout v2 / v0) |
|---|---|---|---|---|---|
| fp16 referencia (safetensors) | 2,9 GB | 98,0 / 92,7 | 97,8 / 90,6 | 87,3 | 0,6 / 0,5 |
| Q8_0 | 1,6 GB | 98,5 / 92,9 | 98,1 / 91,6 | 85,5 | 0,4 / 0,3 |
| Q4_K_M (por defecto) | 941 MB | 98,2 / 91,9 | 97,2 / 91,0 | 83,6 | 0,3 / 0,4 |

Q8_0 iguala o supera ligeramente a fp16 en estas metricas. Q4_K_M pierde unos 4 puntos de recall en tipos de hechos nunca vistos en entrenamiento (estilo v0), mientras que el resto de metricas se mantiene. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para Q8_0 y 941 MB para Q4_K_M, mas el overhead de la ventana de contexto de 8192 tokens.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar Q4_K_M con contexto completo; Q8_0 requiere alrededor de 2-3 GB efectivos.
- GPU recomendadas: no se especifican; por tamano, tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este modelo.
- Despliegue: llama.cpp y Ollama (soporte explicito mediante `ollama pull hf.co/delbina/delbina-sum-GGUF:Q4_K_M`); tambien integrable con la libreria delbina >= 0.5.0. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se realizo con decodificacion greedy y contexto de 8192 tokens, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de resumen y compresion de contexto en la documentacion proporcionada. Como referencia interna, la comparativa entre cuantizaciones del propio modelo es la siguiente:

| Variante | Tamano | Recall holdout v2 | Invencion holdout v2 | Licencia |
|---|---|---|---|---|
| fp16 (modelo base) | 2,9 GB | 97,8 | 0,6 | Apache 2.0 |
| Q8_0 | 1,6 GB | 98,1 | 0,4 | Apache 2.0 |
| Q4_K_M | 941 MB | 97,2 | 0,3 | Apache 2.0 |

Comparativa con modelos de la misma categoria: no disponible.

## Limitaciones y advertencias

- Estado experimental: primera release, entrenado y probado solo con chats sinteticos; no medido aun en conversaciones reales.
- Puede inventar notas de contexto del tipo "not known yet" en chats muy cortos, segun advierte el autor.
- Solo soporta ingles; no se documenta soporte multilingue.
- La cuantizacion Q4_K_M pierde aproximadamente 4 puntos de recall en tipos de hechos no vistos durante el entrenamiento.
- Riesgo de alucinacion en resumenes: aunque la tasa de invencion medida es baja (0,3-0,6), el autor recomienda revisar los resumenes antes de confiar en ellos y conservar los originales de cualquier contenido critico.
- Los valores por defecto de Ollama no coinciden con la configuracion de evaluacion (temperatura 0, contexto 8192); es necesario usar delbina >= 0.5.0 para fijarlos.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte por parte del autor.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/delbina/delbina-sum-GGUF
- Modelo base: https://huggingface.co/delbina/delbina-sum
- Repositorio del proyecto delbina: https://github.com/delbina/delbina
- Resultados de evaluacion GGUF: `gguf_results.json` (mencionado en la model card, sin URL directa disponible)
