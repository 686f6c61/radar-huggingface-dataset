# mradermacher/toolguard-4b-GGUF

## Resumen

ToolGuard-4B es un modelo de lenguaje de 4.000 millones de parametros, publicado originalmente por el usuario zereraz en Hugging Face y redistribuido en formato GGUF por mradermacher. El repositorio que nos ocupa no es el modelo original, sino una coleccion de cuantizaciones estaticas generadas con las herramientas habituales de mradermacher (convert_type hf, quantize_version 2), pensadas para su uso con llama.cpp y derivados como Ollama o LM Studio. El nombre "toolguard" sugiere un enfoque en el uso seguro y fiable de herramientas (tool calling) por parte de agentes, si bien la model card del repositorio no aporta detalles sobre el entrenamiento ni sobre el comportamiento real del modelo.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 4B en hardware de consumo, con un abanico amplio de cuantizaciones que van desde Q2_K hasta Q8_0 y F16. No obstante, la informacion disponible es muy limitada: no hay licencia declarada, no se listan idiomas, no hay pipeline asignado y no se han publicado resultados de benchmarks. Cualquier evaluacion seria del modelo requiere consultar el repositorio original de zereraz.

El modelo base apunta a un transformer decoder-only de 4B, con contexto y tokenizador no documentados en esta ficha. Antes de usarlo en produccion conviene verificar la licencia del modelo original, ya que esta redistribucion no la especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, segun el tamano y el pipeline de conversion) |
| Parametros totales | 4B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el repositorio original (no confirmado) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original en la documentacion proporcionada. El nombre y el tamano (4B) son compatibles con un transformer decoder-only con atencion por ventana completa, pero no se confirma. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT.

Lo unico verificable en este repositorio es el proceso de cuantizacion: se han generado cuantizaciones estaticas a partir de los pesos del modelo original en formato Hugging Face, con los tipos indicados en la tabla anterior. El pipeline de conversion incluye la bandera output_tensor_quantised, lo que indica que los tensores se han cuantizado de forma estatica en lugar de usar cuantizacion dinamica en tiempo de ejecucion. No hay informacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, MoE, SSM) en la documentacion disponible.

## Capacidades

- Generacion de texto autoregresiva: capacidad basica esperable en un modelo de 4B, aunque no hay validacion publicada.
- Uso de herramientas (tool calling): el nombre del modelo sugiere entrenamiento especifico para invocar funciones o APIs de forma controlada; no confirmado por la model card.
- Razonamiento multi-paso y agentes: probable si el entrenamiento se orienta a tool use, pero sin datos publicados.
- Capacidades multilingues: no disponible.
- Modo thinking o vision: no disponible; no se mencionan en la documentacion.
- Cuantizaciones para despliegue local: soporte completo via GGUF en llama.cpp, Ollama, LM Studio y otros.

## Casos de uso

- Agentes de automatizacion con tool calling: si el modelo cumple lo que su nombre sugiere, podria usarse para decidir que funcion invocar en un flujo de automatizacion (por ejemplo, consultas a una API interna), con la ventaja de que un 4B cuantizado a Q4_K_M cabe en GPUs de consumo.
- Asistente local en el escritorio: despliegue con Ollama o LM Studio para tareas de resumen, redaccion y clasificacion sin enviar datos a la nube, usando la cuantizacion Q4_K_M o Q5_K_M como equilibrio entre calidad y VRAM.
- Clasificacion y enrutado de intenciones: en un pipeline de atencion al cliente, usar el modelo para etiquetar la intencion del usuario y derivar a un modelo mayor o a un humano; el bajo coste de inferencia lo hace viable en CPU.
- Prototipado rapido de agentes: validar disenos de prompts y esquemas de herramientas antes de pasar a un modelo mayor, gracias a la disponibilidad de cuantizaciones ligeras (Q2_K, IQ4_XS) que corren en portatiles.
- Filtrado y validacion de llamadas a herramientas: si el modelo esta entrenado para "guardar" el uso de tools, podria actuar como capa de validacion previa a la ejecucion de acciones peligrosas (borrado de datos, envio de correos), revisando la propuesta de otro modelo.
- Educacion y experimentacion: servir como modelo de referencia para estudiar el efecto de la cuantizacion en tareas de tool calling, comparando Q2_K frente a Q8_0 con el mismo prompt y esquema de funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache): F16 en torno a 8 GB; Q8_0 unos 4,3 GB; Q6_K unos 3,3 GB; Q5_K_M unos 2,9 GB; Q4_K_M unos 2,5 GB; Q3_K_M unos 2 GB; Q2_K unos 1,6 GB. Cifras aproximadas calculadas a partir de los 4B parametros; no publicadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 solo si se necesita throughput alto con F16.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para Q4_K_M; las cuantizaciones Q2_K e IQ4_XS pueden ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requeririan los pesos originales en safetensors).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo original que permitan una comparacion fiable con alternativas de 4B como Qwen3-4B, Llama 3.2 3B o Phi-3.5-mini. Se recomienda consultar el repositorio original de zereraz para obtener la model card completa antes de comparar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo original (zereraz/toolguard-4b) antes de cualquier despliegue en produccion.
- Sin datos de benchmarks ni evaluacion publicada: el rendimiento real en tool calling, razonamiento o codigo es desconocido.
- Riesgo de alucinacion: inherente a los modelos de 4B, especialmente en tareas de razonamiento multi-paso y en la generacion de argumentos para funciones.
- Idiomas no documentados: no se puede garantizar un comportamiento correcto en castellano ni en otros idiomas distintos del ingles.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas sin conocer la ventana real del modelo original.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar de forma notable la fiabilidad en tool calling, donde un solo token mal generado invalida la llamada; para agentes se recomienda Q5_K_M o superior.
- Redistribucion sin garantias: este repositorio es una conversion de terceros; los fallos de conversion o los metadatos incompletos no son responsabilidad del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/toolguard-4b-GGUF
- Modelo original: https://huggingface.co/zereraz/toolguard-4b
