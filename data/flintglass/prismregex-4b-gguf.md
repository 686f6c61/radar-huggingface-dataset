# flintglass/PrismRegex-4B-GGUF

## Resumen

PrismRegex-4B-GGUF es la distribucion en formato GGUF del modelo PrismRegex-4B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje especializado en la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service), es decir, capaz de generar patrones regex que evitan el retroceso catastrofico. El modelo parte de una base Qwen3.5-4B afinada mediante LoRA sobre el corpus PrismRegex-Hard-Corpus.

La relevancia del modelo reside en su enfoque vertical: en lugar de competir como modelo generalista, optimiza una tarea concreta y medible (generacion de regex validas y seguras) donde los modelos base sin ajuste rinden notablemente peor. Segun los datos del autor, supera a la base sin ajuste en 18,2 puntos en la metrica All-12 Safe Pass@1 y eleva la tasa de regex validas al 95,8 %.

Esta version GGUF esta pensada para ejecucion local en llama.cpp, Ollama y agentes de IDE, con cuantizaciones que van de 2,55 GB (Q4_K_M) a 4,17 GB (Q8_0), lo que la hace desplegable en hardware de consumo. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en BF16/safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros, afinado mediante LoRA segun indica la model card (la evaluacion se realizo sobre el modelo LoRA fusionado en BF16). El ajuste se llevo a cabo sobre el dataset flintglass/PrismRegex-Hard-Corpus, orientado a tareas de sintesis de expresiones regulares con restricciones de seguridad ReDoS.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del corpus, ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica declarada es la especializacion en regex seguras frente a retroceso catastrofico, con metricas de evaluacion que miden tanto la validez sintactica del patron como su seguridad ante entradas adversarias (All-12 Safe Pass@1 sobre 6.000 cadenas de prueba).

## Capacidades

- Generacion de expresiones regulares en ingles a partir de descripciones en lenguaje natural.
- Sintesis de regex seguras frente a ReDoS (patrones sin retroceso catastrofico).
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Integracion con llama.cpp y Ollama para inferencia local.
- Uso en agentes de IDE para asistencia en la construccion de patrones.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Validacion de formularios en produccion: el modelo genera patrones regex para campos de entrada (emails, telefonos, identificadores) garantizando que no introduzcan retroceso catastrofico, lo que reduce el riesgo de denegacion de servicio por entradas maliciosas.
- Revision de codigo en pipelines CI/CD: integrado como paso de analisis, puede proponer reescrituras seguras de expresiones regulares detectadas como vulnerables en el codigo fuente.
- Asistencia en IDE: un agente local puede sugerir regex a partir de una descripcion en lenguaje natural mientras el desarrollador escribe, con la ventaja de ejecutarse en local gracias al formato GGUF y su tamano reducido.
- Generacion de reglas de filtrado y parsing de logs: el modelo produce patrones para extraer campos de lineas de log, priorizando la seguridad del motor de regex del sistema.
- Sanitizacion de entradas en APIs: generacion de patrones de validacion para endpoints publicos donde el coste de una regex vulnerable es alto.
- Educacion y formacion: explicacion y construccion guiada de expresiones regulares seguras en entornos de ensenanza, ejecutandose en portatiles con GPU de consumo.
- Herramientas de linting personalizadas: creacion de reglas regex para linters y analizadores estaticos con garantias de seguridad.

## Benchmarks y rendimiento

Datos publicados por el autor sobre PrismRegex-Hard (n = 500 tareas, 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| PrismRegex-4B (BF16) | 51,00 % (+18,20 pts) | 64,40 % | 95,80 % | 48,3 (-10,4 %) |
| Qwen3.5-4B (base sin ajuste) | 32,80 % | 38,60 % | 83,80 % | 53,9 |

Nota: las metricas se midieron sobre el modelo LoRA fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), no con evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB (Q4_K_M), 2,88 GB (Q5_K_M) y 4,17 GB (Q8_0), mas overhead de contexto y KV cache.
- Cabe en GPU de consumo: tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) son suficientes para las cuantizaciones Q4 y Q5; Q8_0 requiere 6 GB o mas.
- GPU recomendadas para mayor throughput: RTX 4090, A100, H100 si se sirven multiples peticiones concurrentes.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y por extension cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo es de 4,2 B de parametros, por lo que en GPU de consumo se espera una latencia baja por token, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-4B-GGUF | 4,2 B | no disponible | 51,00 % (BF16) | Apache-2.0 | GGUF en HF |
| Qwen3.5-4B (base) | 4,2 B aprox. | no disponible | 32,80 % | segun Qwen | HF |
| Modelos generalistas de 4 B para regex | no disponible | no disponible | no disponible | variable | variable |

La comparativa directa disponible se limita al modelo base Qwen3.5-4B sin ajuste, sobre el que PrismRegex-4B mejora en 18,2 puntos en la metrica principal. No se dispone de datos de otros modelos especializados en regex para una comparacion adicional.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion estrecha: esta optimizado para sintesis de regex; su rendimiento en tareas generales de texto no se ha evaluado y probablemente sea inferior al de la base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir patrones sintacticamente validos pero semanticamente incorrectos; la tasa de validez del 95,8 % implica que aproximadamente 1 de cada 24 salidas puede ser invalida.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que limita la planificacion de tareas con entradas largas.
- Evaluacion de las cuantizaciones GGUF limitada a smoke tests; el rendimiento real de Q4_K_M y Q5_K_M puede diferir del BF16 reportado.
- Sin datos publicados sobre sesgos; al estar entrenado en ingles y sobre un corpus tecnico, puede reflejar sesgos del corpus y de la base Qwen3.5-4B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3.5-4B antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismRegex-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRegex-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base subyacente (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
