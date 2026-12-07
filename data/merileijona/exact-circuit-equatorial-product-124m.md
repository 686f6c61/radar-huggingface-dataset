# merileijona/exact-circuit-equatorial-product-124m

## Resumen

El modelo `merileijona/exact-circuit-equatorial-product-124m` es un decodificador GPT-2 de 124.428.416 parámetros entrenado desde cero por el autor independiente merileijona. Su función es muy concreta: recibe una petición en inglés que especifica un estado cuántico de producto ecuatorial sobre dos o tres qubits y devuelve un programa OpenQASM 2.0 completo y no medido que prepara exactamente ese estado. No es un modelo de propósito general: es un especialista de dominio con un formato de entrada y salida estrictamente definido.

El modelo pertenece a una línea de trabajo sobre "especialistas de circuitos exactos" que combina entrenamiento desde inicialización aleatoria con un arnés de verificación que compara el circuito generado con el estado ideal solicitado, salvo fase global. Si la verificación falla, el circuito se retiene y no se entrega. Esta arquitectura de "generación más verificación" es lo más relevante del proyecto: no se apoya en que el modelo sea fiable por sí solo, sino en un comprobador externo que garantiza corrección.

La relevancia práctica es acotada pero interesante para quienes trabajan en generación de código de dominio específico o en integración de LLM con herramientas formales. El modelo solo maneja inglés, no tiene licencia declarada y su repo ocupa 0,5 GB. Las cifras de acierto publicadas (1.200/1.200 en paneles de redacción fija y 400/400 en un panel sintético emparejado) corresponden a paneles sintéticos del propio autor y no a peticiones libres en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parametros totales | 124.428.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repo | 0,5 GB |
| Entrenamiento | desde cero (trained-from-scratch) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de estilo GPT-2 con 124,4 millones de parámetros, entrenado desde inicialización aleatoria según la línea "random-initialization lineage" del proyecto. El modelo no se presenta como un fine-tuning de un GPT-2 preentrenado, sino como un entrenamiento propio sobre el dataset `merileijona/exact-circuit-specialists-training`, en su subconjunto `equatorial-product`. El transporte de tokens es un byte-BPE nativo, y la decodificación de referencia se hace de forma greedy sobre CUDA mediante el arnés publicado.

El dato de entrenamiento más relevante no es el volumen sino el formato: pares de petición en inglés y programa OpenQASM 2.0 final completo, con ejemplos de continuación final y orden de muestreo publicados en el repositorio de datos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el acoplamiento con un verificador: el arnés compara el primer circuito generado con el estado ideal solicitado salvo fase global y solo devuelve el circuito si la comprobación pasa.

## Capacidades

- Generación de programas OpenQASM 2.0 completos y no medidos a partir de una petición en inglés.
- Preparación de estados de producto ecuatoriales sobre dos o tres qubits, con factores de igual magnitud independientes y fase explícita en cada cable.
- Manejo de ángulos en radianes y emisión de circuitos con la inclusión `qelib1.inc`.
- Asunción de que todos los qubits parten del estado cero.
- Integración con el arnés de referencia para decodificación greedy y verificación de corrección.
- Compatibilidad nominal con pipelines de generación de texto de Transformers y con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas generales ni razonamiento multi-paso fuera del dominio del circuito.

## Casos de uso

- Generación automática de circuitos de preparación de estado en flujos de trabajo de computación cuántica: el modelo traduce una especificación textual de fases y magnitudes a un programa OpenQASM 2.0 listo para cargar en un simulador o en un compilador, siempre que la petición siga el formato aceptado por el arnés.
- Docencia y material didáctico de computación cuántica: permite obtener de forma reproducible circuitos de estado de producto ecuatorial para dos y tres qubits, útiles para ilustrar la relación entre fase relativa y estado preparado.
- Pruebas de pipelines de verificación formal: al estar acoplado a un verificador que retiene la salida si no coincide con el estado ideal, sirve como banco de pruebas para integrar generación de código con comprobación automática de corrección.
- Generación de casos de test para compiladores y simuladores OpenQASM: el modelo produce programas sintácticamente válidos con estructura controlada, aprovechables como entradas de pruebas de regresión de herramientas cuánticas.
- Investigación en especialización de modelos pequeños: con 124M de parámetros y entrenamiento desde cero, es un caso de estudio de hasta qué punto un modelo diminuto puede dominar un subdominio formal cuando el formato de entrada y salida está muy restringido.
- Reproducibilidad de resultados: el benchmark público de peticiones sintéticas de formato exacto y los ejemplos de entrenamiento publicados permiten replicar las cifras del autor y auditar el alcance real del especialista.
- Integración como componente de un sistema mayor: dentro de un orquestador que construya la petición en el formato aceptado y valide la salida con el verificador, puede formar parte de una cadena de generación de circuitos para estados de producto ecuatoriales.

## Benchmarks y rendimiento

| Panel de evaluación | Resultado | Naturaleza |
|---|---|---|
| Paneles de redacción fija (tres paneles) | 1.200/1.200 | Sintético, desarrollo y confirmación |
| Panel sintético emparejado nuevo | 400/400 | Sintético, confirmación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son resultados del autor sobre paneles sintéticos propios y no deben interpretarse como rendimiento en peticiones libres en lenguaje natural ni en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124,4M de parámetros en precisión completa (fp32) se requieren aproximadamente 0,5 GB de pesos; en fp16 o bf16, alrededor de 0,25 GB; en cuantizaciones de 8 bits o 4 bits, por debajo de 0,2 GB. Estas estimaciones no están publicadas por el autor y se derivan del número de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por memoria; el arnés de referencia usa decodificación greedy sobre CUDA, por lo que se necesita una GPU NVIDIA compatible con CUDA para reproducir el flujo oficial.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs de datacenter A100 o H100 sin aprovechar su capacidad.
- Opciones de despliegue: Transformers con el arnés del proyecto; pipelines de text-generation de Transformers (con la advertencia de que un pipeline genérico puede usar otro formato de entrada y producir otra respuesta); text-generation-inference y endpoints compatibles según los tags del repo. No se documentan soportes de llama.cpp, Ollama, vLLM ni TGI más allá de la compatibilidad nominal indicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (especialistas en generación de OpenQASM entrenados desde cero con verificación acoplada) en la documentación proporcionada. La comparación con GPT-2 base de 124M no es pertinente porque el dominio y el formato de salida son distintos. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo estados de producto ecuatoriales sobre dos o tres qubits, con factores de igual magnitud y fase explícita por cable; cualquier otra petición queda fuera del alcance declarado.
- El formato de entrada debe coincidir con la redacción aceptada por el arnés; un pipeline genérico de Transformers puede producir respuestas distintas o incorrectas.
- Los resultados publicados (1.200/1.200 y 400/400) son sobre paneles sintéticos del autor; no hay evaluación con peticiones libres en lenguaje natural ni con hardware cuántico real.
- Solo soporta inglés.
- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro y deben consultarse con el autor.
- Riesgo de alucinación en el sentido de generar un circuito sintácticamente válido pero incorrecto: el diseño del proyecto lo mitiga reteniendo la salida si el verificador no confirma la equivalencia con el estado ideal salvo fase global, pero esa garantía depende de usar el arnés oficial.
- Sin datos publicados sobre sesgos, longitud de contexto, composición del dataset de entrenamiento ni proceso de alineación.
- Modelo con cero descargas y cero likes en el momento de la ficha; madurez y soporte comunitario inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/exact-circuit-equatorial-product-124m
- Repositorio del arnés y código: https://github.com/juhanimerilehto/exact-circuit-specialists
- Informe técnico del proyecto: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/main/REPORT.md
- Dataset de entrenamiento (subconjunto equatorial-product): https://huggingface.co/datasets/merileijona/exact-circuit-specialists-training/tree/de570d29e3ceb2c8b729151ed14e082ce9762aa3/equatorial-product
- Benchmark público de reproducibilidad: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-benchmark
