# Multiqueue/Squidling-RSIv3

## Resumen

Squidling RSI v3 es un overlay de pesos (no un modelo completo) publicado por Multiqueue para el modelo base Inkling-2-Mini, concretamente sobre la variante abliterated de satellitedown. Se distribuye como un fichero `.safetensors` portable de 821,5 MB que contiene 145 tensores en FP32 y 205,37 millones de parametros, correspondientes a routers, gates del bucle, proyecciones `wo` y `message_queries`. El overlay se aplica en tiempo de carga sobre el modelo base sin modificar los 128 expertos MoE originales (en NVFP4/MXFP8) y sin penalizacion de velocidad de inferencia.

El modelo esta disenado especificamente para Squidling, un motor de inferencia C++/CUDA orientado a RTX 4090 (`sm_89`) y RTX 5090 (`sm_120a`) que incorpora compresion de KV en bucle de 3 bits (LoopDelta-TQ), decodificacion especulativa con arbol de Markov (`--spec-tree`) y atencion dividida multi-GPU (`--kv-sidecar`). El entrenamiento se realizo con estrategias de evolucion sin retropropagacion sobre una unica RTX 4090, mediante un pipeline de tres pilares denominado Manifold-Safe RSI v3.

Su relevancia radica en que propone una via alternativa al ajuste fino clasico: optimizacion de un subconjunto reducido de tensores estructurales mediante resolucion analitica en espacio nulo y estrategias evolutivas de bajo rango, con puertas estrictas anti-olvido. El resultado es un modelo de razonamiento profundo por bucle (hasta 4 pasadas) que mantiene la distribucion del modelo base. La licencia es Apache 2.0, pero el uso practico queda fuertemente condicionado por el motor propietario y por el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay sobre transformer MoE con bucle recurrente (looped transformer); el overlay afecta routers, gates, `wo` y `message_queries` |
| Parametros totales | 205,37 M en el overlay (145 tensores FP32); el modelo base completo no se detalla |
| Parametros activos | No disponible (el modelo base es MoE de 128 expertos, pero no se especifica el numero de activos) |
| Longitud de contexto | 131.072 tokens en la configuracion de servido documentada (`--max-ctx 131072`); entrenamiento del overlay con `max_ctx=8192` |
| Tipos de cuantizacion | NVFP4 y MXFP8 para expertos; FP8 denso; KV en bucle de 3 bits (LoopDelta-TQ); overlay en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (overlay `squidling-es-v1`); el base usa el formato del motor Squidling |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos y un mecanismo de bucle recurrente que permite reutilizar capas (`L6..17`) en multiples pasadas. El overlay RSI v3 no reentrena los expertos: actua sobre los routers de mezcla de expertos, las compuertas del bucle, las proyecciones de salida `wo` y las consultas de mensaje, es decir, sobre el control de enrutamiento y la dinamica del bucle. Esta separacion permite modificar el comportamiento de razonamiento sin alterar el conocimiento almacenado en los expertos.

El entrenamiento se estructura en tres etapas. La primera aplica una resolucion analitica en forma cerrada (`FP-Solve`) mediante Cholesky en espacio nulo sobre 168 matrices recurrentes de las capas L6 a L17, estabilizando el bucle para permitir 4 pasadas sin colapso por repeticion. La segunda destila los descubrimientos verificados de 4 pasadas hacia pesos de 3 pasadas y aplica 12 generaciones de estrategias evolutivas EGGROLL de rango bajo (`r=4`) sobre matematicas, codigo y prosa. La tercera impone puertas anti-olvido por generacion: divergencia KL contra el base inferior a 0,075 sobre un ancla de vocabulario de 200K, deriva maxima de pesos del 15 %, deriva de estrategias evolutivas del 4,5 % y comprobaciones fuera de distribucion monotonas en 3 y 4 pasadas, con retroceso automatico ante cualquier regresion. Todo el proceso se ejecuto sin retropropagacion en una sola RTX 4090.

## Capacidades

- Generacion de texto con modo de razonamiento profundo configurable mediante numero de pasadas de bucle (3 o 4).
- Razonamiento matematico, segun la model card orientado a descubrimientos verificados en matematicas.
- Generacion de codigo, con enfasis declarado en codigo verificado.
- Prosa sin relleno ("Zero-Slop Prose") como objetivo explicito de entrenamiento.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), heredado del modelo base.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) con streaming.
- Decodificacion especulativa con arbol de Markov (`--spec-tree`) para acelerar la generacion.
- Soporte multi-GPU mediante atencion dividida (`--kv-sidecar`).
- Capacidad abliterated heredada del modelo base, que elimina ciertas restricciones de rechazo.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modo de 4 pasadas (`--loop-passes 4`) esta disenado para problemas que requieren refinamiento iterativo, aprovechando la estabilizacion del bucle sobre las capas recurrentes para evitar colapsos de repeticion en cadenas largas de derivacion.
- Generacion de codigo con verificacion: el entrenamiento incluye destilacion de descubrimientos de codigo verificados, por lo que encaja en pipelines donde el codigo generado se valida automaticamente antes de aceptarse.
- Procesamiento de documentos largos: con 131.072 tokens de contexto en servido, permite analizar repositorios completos, expedientes o informes extensos en una sola pasada sin troceado.
- Analisis de imagenes con descripcion textual: al heredar el pipeline image-text-to-text, sirve para tareas de captioning, extraccion de informacion de capturas o documentos escaneados combinados con razonamiento posterior.
- Despliegue local en estacion de trabajo con RTX 4090 o RTX 5090: los binarios precompilados para `sm_89` y `sm_120a` permiten montar un servidor compatible con OpenAI en hardware de consumo de gama alta, util para prototipado sin coste de nube.
- Investigacion en optimizacion sin retropropagacion: el repositorio y el script `tools/es/rsi_v3.py` sirven como referencia reproducible para experimentar con estrategias evolutivas y resolucion en espacio nulo sobre modelos MoE.
- Evaluacion comparativa de modos de bucle: la posibilidad de alternar entre 3 y 4 pasadas con los mismos pesos permite medir el coste/beneficio del razonamiento iterativo en una tarea concreta antes de fijar la configuracion de produccion.

## Benchmarks y rendimiento

La model card incluye una tabla de auditoria ciega con puntuaciones compuestas, pero el contenido proporcionado queda truncado en la columna del campeon de la generacion 9 y no permite reconstruir los valores numericos completos. Los unicos datos legibles son:

| Metrica de auditoria ciega | Base Inkling-2-Mini | Etapa 1 (FP-Solve r2) | Gen 9 (guardado) | Reevaluacion final |
|---|---:|---:|---:|---:|
| Puntuacion compuesta (3P + 4P) | 0,2123 | 0,5933 | truncado en el texto disponible | truncado en el texto disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este overlay. Los datos completos se remiten a `rsi_v3_report.json` y `train.log` en el repositorio del autor.

## Requisitos de hardware

- VRAM estimada: el modelo base ocupa aproximadamente 20,2 GB en disco; con expertos en NVFP4 y KV comprimido a 3 bits se espera que quepa en 24 GB de VRAM de una RTX 4090, aunque no se publica una cifra exacta de VRAM en inferencia.
- GPU soportadas oficialmente: RTX 4090 (Ada Lovelace, `sm_89`) y RTX 5090 (Blackwell, `sm_120a`), con binarios precompilados para ambas.
- No se documenta soporte para A100, H100 ni otras GPU de centro de datos; el motor esta compilado para arquitecturas consumer concretas.
- Cabe en GPU de consumo de gama alta (4090/5090); no se garantiza en GPU con menos de 24 GB.
- Opciones de despliegue: exclusivamente el motor Squidling (`ingine-serve`, `ingine-bench`, `ingine-validate`, `squidling-es`) y el cargador de escritorio Qt6 `bin/squidling`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Sistema operativo: solo Linux x86_64 en los binarios publicados.
- Latencia y throughput: no disponibles; la model card afirma que el overlay no anade coste de velocidad en inferencia, pero no publica cifras.

## Comparativa con modelos similares

No disponible. El overlay depende de un motor de inferencia propio y de un modelo base concreto, por lo que no existe una comparacion directa publicada con alternativas de la misma categoria en la informacion proporcionada. Como referencia estructural, se puede contrastar con el modelo base:

| Aspecto | Squidling RSI v3 (overlay) | Inkling-2-Mini abliterated (base) |
|---|---|---|
| Parametros | 205,37 M adicionales en el overlay | No disponible en la informacion |
| Contexto en servido | 131.072 tokens | No disponible |
| Entrenamiento | Estrategias evolutivas sin retropropagacion, 1x RTX 4090 | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Motor de inferencia | Squidling (C++/CUDA) | Squidling |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el modelo base (unos 20,2 GB) y el fichero de abliteration por separado; el repositorio solo contiene el overlay.
- Dependencia total del motor Squidling: no funciona con vLLM, llama.cpp, Ollama, TGI ni transformers estandar, lo que limita la portabilidad y la integracion en infraestructuras existentes.
- Compatibilidad de hardware restringida a RTX 4090 y RTX 5090 con binarios Linux x86_64; no hay soporte documentado para otras GPU ni para macOS o Windows.
- La variante abliterated elimina mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido no filtrado y exige moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el entrenamiento orientado a matematicas y codigo no elimina este riesgo en dominios abiertos.
- El modo de 4 pasadas aumenta el coste computacional por token; la model card no publica la penalizacion exacta de latencia frente a 3 pasadas.
- El contexto de entrenamiento del overlay es de 8192 tokens, muy inferior a los 131.072 tokens de servido; el rendimiento en contextos muy largos no esta validado en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue mas alla de lo que herede el modelo base.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; la madurez y el mantenimiento a largo plazo no estan contrastados.
- Las metricas de la auditoria ciega aparecen truncadas en la informacion disponible y no se han podido verificar de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Multiqueue/Squidling-RSIv3
- Modelo base: https://huggingface.co/satellitedown/Inkling-2-Mini-abliterated-ingine
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Squidling en GitHub: https://github.com/MLTQ/Squidling
- Binarios precompilados: https://github.com/MLTQ/Squidling/releases
- Script de entrenamiento RSI v3: https://github.com/MLTQ/Squidling/blob/main/tools/es/rsi_v3.py
