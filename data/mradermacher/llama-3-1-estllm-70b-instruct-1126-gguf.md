# mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126-GGUF es la version cuantizada en formato GGUF del modelo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126, un ajuste fino en instrucciones de Llama 3.1 70B orientado al estonio (et), al vro (variante meridional del estonio) y al ingles. La cuantizacion ha sido realizada por mradermacher y publica un conjunto de ficheros GGUF con niveles que van de Q2_K a Q8_0, mas una variante IQ4_XS, para ejecucion local mediante llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo base cuenta con 70.553.706.496 parametros (70,55 B) en una arquitectura transformer densa derivada de Llama 3.1, con licencia llama3.1. El repositorio ocupa 481,3 GB e incluye los distintos ficheros cuantizados, lo que permite desplegar el modelo en equipos con entre aproximadamente 26,5 GB (Q2_K) y 75,1 GB (Q8_0) de memoria, segun el compromiso calidad/tamano elegido.

Es relevante ahora porque ofrece una ruta practica para llevar un modelo de 70 B optimizado para estonio a entornos de produccion e investigacion con hardware modesto en comparacion con una GPU A100/H100 en precision completa, manteniendo el ecosistema de herramientas de inferencia GGUF ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa de Llama 3.1 (base: tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126) |
| Parametros totales | 70.553.706.496 (70,55 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1; consultar model card del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | et (estonio), vro, en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado); modelo base original en safetensors/HF |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) del modelo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126. Se trata de un modelo transformer denso de 70,55 B de parametros derivado de Llama 3.1 70B, por lo que hereda la arquitectura de atencion de Llama 3.1 (self-attention con RoPE y MLP con SwiGLU, 80 capas en el 70B de Llama 3.1). El ajuste fino en instrucciones esta especializado en estonio y vro, con capacidad adicional en ingles.

El autor de la model card de esta cuantizacion no detalla el dataset de entrenamiento, el numero de tokens empleados en el ajuste fino, ni si hubo RLHF/DPO o tecnicas especificas de alineamiento en el modelo base. Tampoco se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la cuantizacion GGUF de tipo k-quant y la variante IQ (imatrix) disponible en el repositorio hermano i1-GGUF. Para obtener estos detalles hay que consultar la model card del modelo base de tartuNLP.

## Capacidades

- Generacion de texto en estonio, vro e ingles, con especializacion en estonio.
- Ajuste fino en instrucciones (Instruct), orientado a tareas conversacionales segun los tags `conversational` y `endpoints_compatible`.
- Conversacion multi-turno en formato chat compatible con Llama 3.1.
- Razonamiento general, codigo y matematicas heredadas de Llama 3.1, sin datos especificos verificados en esta ficha.
- Compatible con cuantizacion GGUF en llama.cpp, Ollama y otros motores GGUF.
- Disponibilidad de cuantizaciones para distinto presupuesto de memoria (desde Q2_K hasta Q8_0).
- No se documentan capacidades multimodales, tool calling, agentes, vision ni audio especificas en la informacion proporcionada; las capacidades pueden heredarse de Llama 3.1 70B pero no estan verificadas aqui.

## Casos de uso

- Procesamiento de textos en estonio en entornos con memoria limitada: con las cuantizaciones Q4_K_S (40,4 GB) o Q4_K_M (42,6 GB) se puede ejecutar un 70 B especializado en estonio en dos GPUs de 24 GB o una de 48 GB, permitiendo tareas de redaccion y resumen en estonio sin GPU de datacenter.
- Atencion al cliente en estonio y vro: el modelo conversacional ajustado en instrucciones puede gestionar dialogos multi-turno; conviene cargar la cuantizacion en Q5_K_M o Q6_K para minimizar degradacion de calidad en produccion.
- Traduccion y normalizacion estonio-ingles: modelo bilingue (et/en) con cobertura de vro; util en pipelines de localizacion de contenido hacia y desde estonio.
- Investigacion en PLN baltico: punto de partida cuantizado para experimentos academicos con 70 B en hardware universitario (una sola A100 80 GB o dos A6000 48 GB) mediante llama.cpp o vLLM con GGUF (si la version lo soporta).
- Generacion asistida en entornos offline: al ser GGUF, se puede empaquetar el modelo en un equipo cliente sin conexion y ejecutarlo con llama.cpp u Ollama para tareas de redaccion o resumen documental.
- Prototipado rapido con presupuestos de memoria bajos: la cuantizacion Q3_K_S (31,0 GB) o Q2_K (26,5 GB) permite pruebas de concepto en una RTX 5090 / 4090 con swap a RAM, aceptando cierta perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el conjunto de ficheros del repo permite medir el trade-off perplexity/memoria entre Q2_K y Q8_0 sobre tareas en estonio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero GGUF, sin contar KV cache ni overhead):
  - Q2_K: 26,5 GB
  - Q3_K_S: 31,0 GB
  - Q3_K_M: 34,4 GB
  - Q3_K_L: 37,2 GB
  - IQ4_XS: 38,4 GB
  - Q4_K_S: 40,4 GB
  - Q4_K_M: 42,6 GB
  - Q5_K_S: 48,8 GB
  - Q5_K_M: 50,0 GB
  - Q6_K: 58,0 GB
  - Q8_0: 75,1 GB
- GPU recomendadas: 1x A100 80 GB o H100 80 GB para Q6_K/Q8_0; 2x A6000 48 GB o 2x RTX 4090 24 GB para Q4_K_M (con reparto de capas); 1x RTX 5090 / 4090 24 GB para Q2_K con offload parcial a RAM del sistema (latencia mayor).
- Cabe en GPU consumer solo con cuantizaciones bajas y offload parcial: Q2_K (26,5 GB) en RTX 5090 32 GB; en RTX 4090 24 GB requiere offload de algunos capas a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp; motores compatibles con GGUF. Los ficheros tambien son compatibles con transformers (tag de libreria) segun el repo, pero la cuantizacion GGUF esta pensada para los motores anteriores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF (este) | 70,55 B | no disponible | llama3.1 | HF, GGUF | Cuantizacion GGUF de un 70 B especializado en estonio |
| tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126 | 70,55 B | no disponible | llama3.1 | HF | Modelo base original en safetensors |
| mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF | 70,55 B | no disponible | llama3.1 | HF, GGUF | Variante imatrix/weighted del mismo modelo base |
| Llama 3.1 70B Instruct (Meta) | 70,55 B | no disponible | llama3.1 | HF, GGUF | Modelo generalista; este modelo esta especializado en estonio |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; heredados del corpus de entrenamiento de Llama 3.1 y del ajuste fino en estonio.
- Riesgo de alucinacion: presente como en cualquier LLM de 70 B; el ajuste fino no garantiza verificacion factual.
- Limitaciones de idioma: el foco es estonio (et) y vro, con ingles secundario; el rendimiento en castellano no esta verificado y previsiblemente sera inferior al de modelos generalistas.
- Restricciones de licencia: la licencia llama3.1 de Meta impone condiciones de uso (politica de uso aceptable, obligaciones de atribucion y restricciones en algunos escenarios de reutilizacion/comercializacion) que deben revisarse antes de uso comercial.
- Caveat de cuantizacion: las cuantizaciones Q2_K, Q3_K_S y Q3_K_M degradan apreciablemente la calidad (el propio autor marca Q3_K_M como "lower quality"); en produccion se recomienda Q4_K_M o superior.
- Longitud de contexto: no se especifica en la informacion disponible; hay que verificar el max_position_embeddings del modelo base (Llama 3.1 admite contextos largos, pero la cuantizacion no cambia ese valor y la KV cache escala con la longitud).
- El repo ocupa 481,3 GB por incluir todos los niveles de cuantizacion; descargar solo el fichero deseado.
- Autor de la cuantizacion no verifica ni reporta evaluaciones de calidad tras cuantizar.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF
- Modelo base: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Variante imatrix/weighted: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Pagina de descargas y vision general: https://hf.tst.eu/model#Llama-3.1-EstLLM-70B-Instruct-1126-GGUF
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
