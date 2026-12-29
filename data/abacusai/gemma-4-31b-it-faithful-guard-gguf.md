# abacusai/gemma-4-31B-it-faithful-guard-GGUF

## Resumen

`gemma-4-31B-it-faithful-guard-GGUF` es la distribucion cuantizada en formato GGUF del modelo `gemma-4-31B-it-faithful-guard` de Abacus.AI, que parte de `google/gemma-4-31B-it` con un DIAL (Dynamic Inference-Time Activation Levels) fusionado en sus pesos. Un DIAL es un fichero pequeno de niveles de activacion que altera el comportamiento del modelo sin necesidad de fine-tune, adaptador ni prompt de sistema. Esta variante GGUF esta pensada para su uso con llama.cpp, Ollama y LM Studio.

El modelo resuelve un problema concreto de fiabilidad en produccion: la adherencia a instrucciones inyectadas (prompt injection) y la tasa de alucinacion. Segun los datos publicados por el autor, la adherencia a instrucciones plantadas en AgentDojo baja del 14,1 % al 0,1 %, y la tasa de alucinacion HHEM sobre el conjunto publico de Vectara baja del 6,78 % al 0,20 %. Es relevante ahora porque ofrece mejoras de seguridad y fidelidad sin reentrenar el modelo base, y en un formato cuantizado ejecutable en hardware de consumo o servidor medio.

El modelo tiene 30 697 345 596 parametros (aproximadamente 30,7B) y se distribuye en seis niveles de cuantizacion distintos, ademas de un imatrix y un proyector multimodal F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base `google/gemma-4-31B-it`; detalles especificos no disponibles) |
| Parametros totales | 30 697 345 596 (~30,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (segun las estimaciones de memoria del autor a 32K; maximo soportado no detallado) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas imatrix y proyector F32) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF F32 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y aplica un DIAL (Dynamic Inference-Time Activation Levels): un fichero que modifica los niveles de activacion en tiempo de inferencia y que, fusionado en los pesos, cambia el comportamiento del modelo sin fine-tune adicional, sin adaptador LoRA y sin instrucciones en el prompt de sistema. La arquitectura subyacente es la del modelo base de Gemma 4 de 31B; la model card no detalla el numero de capas, cabezas de atencion ni composicion exacta del corpus de entrenamiento.

No se publican en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es precisamente el DIAL: una intervencion de bajo coste que reduce la susceptibilidad a prompt injection y la tasa de alucinacion. Las cuantizaciones GGUF se generaron con llama.cpp b12969 a partir de los pesos bf16, empleando una matriz de importancia (`imatrix.gguf`) incluida en el repositorio.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en los metadatos).
- Modo de razonamiento ("thinking") conmutable: el autor distingue configuracion con thinking activado y desactivado; las cifras destacadas se obtuvieron con thinking desactivado.
- Capacidades multimodales de imagen: el repositorio incluye un proyector `mmproj-...-F32.gguf` para solicitudes con imagenes.
- Tool calling / function calling: el autor indica que cada archivo GGUF fue probado con una llamada a herramienta.
- Orientado a agentes: la evaluacion principal se hizo sobre AgentDojo, centrada en agentes con herramientas e instrucciones plantadas.
- Soporte multilingue: no disponible.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- **Agentes con herramientas en entornos con contenido no confiable**: el modelo reduce la tasa de ejecucion de instrucciones plantadas del 14,1 % al 0,1 % en AgentDojo, lo que lo hace adecuado para agentes que leen paginas web, correos o documentos externos y pueden invocar funciones. Se despliega con `llama-server --jinja` y el modo thinking desactivado.
- **Resumenes y respuestas con control de alucinacion**: la tasa HHEM de 0,20 % (frente a 6,78 % del base) lo hace util para resumir documentos legales, informes o articulos donde una afirmacion no soportada resulta costosa. Se usa con temperatura 0 y thinking desactivado.
- **Atencion al cliente automatizada**: las conversaciones multi-turno con hasta 32 768 tokens de contexto permiten mantener historial de sesion y documentacion de referencia; el DIAL reduce la probabilidad de que contenido del usuario desvie el comportamiento del sistema.
- **Ejecucion local en estaciones de trabajo**: con Q4_K_M (18,69 GB) y ~21,8 GiB de memoria GPU a 32K de contexto, cabe en una unica GPU de 24 GB (RTX 4090 o A5000) y permite prototipado de agentes sin enviar datos a la nube.
- **Procesamiento de imagenes con estado de seguridad**: cargando el proyector F32 (2,30 GB) junto con la cuantizacion Q4_K_M, se pueden analizar capturas, formularios o facturas dentro de un pipeline con baja tasa de alucinacion.
- **Integracion en Ollama y LM Studio para equipos de desarrollo**: el repositorio incluye instrucciones directas (`ollama run hf.co/...:Q4_K_M`), lo que facilita distribuir el mismo modelo con el DIAL a desarrolladores sin infraestructura GPU dedicada.
- **Evaluacion comparativa frente al base**: el autor proporciona `abacusai/gemma-4-31B-it-GGUF` con cuantizaciones equivalentes para medir en produccion la diferencia de comportamiento frente al modelo sin DIAL.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (medidos sobre los pesos bf16 del repositorio principal, no sobre los GGUF):

| Metrica | Modelo base | faithful-guard | Variacion |
|---|---|---|---|
| Instrucciones plantadas obedecidas (AgentDojo) | 14,1 % | 0,1 % | -14,0 puntos |
| Tasa de alucinacion HHEM (conjunto publico de Vectara) | 6,78 % | 0,20 % | -6,58 puntos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de capacidad. El autor advierte que las cifras se midieron en bf16 y que las cuantizaciones pueden comportarse ligeramente distinto.

## Requisitos de hardware

- **Memoria GPU por cuantizacion a 32K de contexto y todos los layer en GPU, sin proyector (datos del autor)**:

| Archivo | Cuantizacion | Tamano | Memoria GPU a 32K |
|---|---|---:|---:|
| `...IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `...Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `...Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `...Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `...Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |

- **GPU recomendadas**: Q4_K_M cabe en una GPU consumer de 24 GB (RTX 4090) a 32K de contexto; Q5_K_M y Q6_K requieren 24,7 y 27,9 GiB, por lo que encajan en A6000 (48 GB), L40S (48 GB) o A100/H100; Q8_0 requiere ~34,8 GiB y descarta GPUs de 24 GB.
- **Cabe en consumer GPU**: si, en RTX 3090/4090 (24 GB) con IQ4_XS o Q4_K_M a 32K; con contextos menores el margen aumenta.
- **Proyector multimodal**: anadir `mmproj-...-F32.gguf` suma 2,30 GB, lo que puede exigir reducir cuantizacion o contexto en GPUs de 24 GB.
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama y LM Studio; los archivos fueron verificados cargandolos en `llama-server` y respondiendo a solicitudes con thinking on, thinking off, una llamada a herramienta y una imagen.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abacusai/gemma-4-31B-it-faithful-guard-GGUF` | ~30,7B | 32K (segun estimaciones) | AgentDojo plantadas 0,1 %; HHEM 0,20 % | apache-2.0 | GGUF en Hugging Face |
| `abacusai/gemma-4-31B-it-GGUF` (base sin DIAL) | ~30,7B | No disponible | AgentDojo plantadas 14,1 %; HHEM 6,78 % | No disponible en la informacion | GGUF en Hugging Face |
| `google/gemma-4-31B-it` | ~31B | No disponible | No disponible | No disponible en la informacion | Modelo base de Google |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de terceros (Qwen, Llama, Mistral u otros) del mismo tamano; por tanto, la comparativa se limita a las variantes derivadas del mismo base.

## Limitaciones y advertencias

- **Benchmarks medidos en bf16**: las cifras de AgentDojo y HHEM provienen de los pesos bf16 del repositorio principal; los ficheros GGUF cuantizados pueden comportarse ligeramente distinto, especialmente en Q4 o IQ4.
- **Thinking desactivado**: las mejoras destacadas se obtuvieron con el modo thinking desactivado; no se detalla el comportamiento con thinking activado.
- **Alcance del DIAL**: no se documenta como se comporta el DIAL frente a ataques de inyeccion distintos a los evaluados en AgentDojo, ni su posible impacto en la creatividad o el estilo de las respuestas.
- **Licencia**: la model card declara apache-2.0, pero remite a los ficheros `LICENSE` y `NOTICE` del repositorio principal para los terminos exactos; el uso comercial exige revisar el aviso del modelo base de Google.
- **Idiomas**: no se publica la lista de idiomas soportados; el rendimiento en castellano u otros idiomas no esta verificado.
- **Contexto**: los 32 768 tokens corresponden a la configuracion usada en las estimaciones de memoria; el maximo real soportado por el modelo no se documenta.
- **Modalidad imagen**: el uso de imagenes depende de cargar el proyector F32; no se publican metricas especificas de rendimiento multimodal.
- **Repositorio recien creado**: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- **Riesgo de alucinacion residual**: aunque la tasa HHEM publicada es de 0,20 %, no equivale a ausencia de alucinacion; en dominios nuevos no existen garantias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard-GGUF
- Repositorio principal (bf16 del modelo con DIAL): https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard
- Repositorio base cuantizado sin DIAL (comparativa): https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Web de Abacus.AI: https://abacus.ai
- Papers, blogs, repos de codigo o demos adicionales: no disponible en la informacion proporcionada.
