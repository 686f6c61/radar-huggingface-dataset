# merileijona/exact-circuit-affine-plane-5m

## Resumen

`exact-circuit-affine-plane-5m` es un modelo de lenguaje de tipo GPT-2 decoder desarrollado por Juhani Merilehto (usuario `merileijona`) como parte de la generacion 2 de su proyecto *exact-circuit-specialists*. Se trata de un especialista de dominio muy acotado: dado un contrato de preparacion de estado cuantico descrito en lenguaje natural, genera un programa OpenQASM 2.0 completo y sin mediciones que debe implementar exactamente esa preparacion. El modelo se entrena desde cero (no es un fine-tuning de un modelo preexistente) con 5.253.376 parametros y un tokenizador BPE propio de 1.497 tokens.

El contrato que resuelve corresponde a la familia "affine plane": estados de 3 a 5 qubits con cuatro terminos de igual magnitud, donde los cables 0 y 1 codifican las variables x e y, y los cables adicionales son expresiones booleanas afines en x e y con el ultimo cable no constante. Los multiplicadores de fase x, y y xy son enteros no nulos en el rango −7 a 7 en unidades de π/8. La relevancia del modelo es metodologica: demuestra que un transformer pequeño entrenado solo con datos sinteticos puede aprender a emitir programas cuanticos verificables, siempre que se use el runner especifico del proyecto y su esquema de posiciones personalizado.

Es una vista previa de investigacion (research preview) con descargas y "likes" nulos en el Hub, orientada a validar la viabilidad del enfoque y no a un uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder (transformer causal) |
| Parametros totales | 5.253.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones (presupuesto de entrada de 256 tokens con marcadores y hasta 256 tokens de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni int8/int4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas / cabezas | 6 capas, 4 cabezas |
| Dimension oculta | 256 |
| Dimension feed-forward | 1.024 |
| Tokenizador | BPE a nivel de byte propio, 1.497 tokens |
| Semilla de inicializacion | 41003 |
| SHA-256 de pesos | `9b7ed02ccaf7dd04ea17ce4843a906060f79cc0958e39c3c903053904b4a630a` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de estilo GPT-2 con 6 capas, 4 cabezas de atencion, ancho oculto de 256 y ancho feed-forward de 1.024. Se inicializo con pesos aleatorios (semilla 41003) y se entreno desde cero, sin reutilizar pesos de ningun modelo base. Emplea un tokenizador BPE de bytes propio con 1.497 tokens compartido con el resto del proyecto. El entrenamiento uso 8.000 ejemplos sinteticos del dataset `merileijona/exact-circuit-specialists-gen2-training`, 64.000 muestreos, batch de 32 y 2.000 pasos de AdamW; la funcion de perdida cubre el programa completo mas el token EOS.

La innovacion tecnica principal no esta en la arquitectura, sino en el protocolo de inferencia: el runner del proyecto prepende BOS, anade SEP y decodifica de forma greedy hasta EOS. Ademas, reserva posiciones personalizadas para las asignaciones de cables, fija el sufijo del prompt y espacia las lineas de respuesta usando los tokens de nueva linea previamente emitidos. Los objetivos de entrenamiento incluyen puertas identidad explicitas. Todo esto implica que los valores por defecto de generacion de texto genericos (temperatura, top-p, plantilla de chat) alteran las entradas y los resultados: el modelo solo es fiable dentro del runner `gen2.run`.

## Capacidades

- Generacion de programas OpenQASM 2.0 completos (cabecera `qelib1.inc`, puertas, cables y parametros) a partir de una descripcion textual del contrato de estado.
- Sintesis de circuitos de preparacion de estado para 3 a 5 qubits con cuatro terminos de igual magnitud, en la familia "affine plane".
- Calculo de fases parametrizadas: multiplicadores enteros no nulos de −7 a 7 en unidades de π/8 para los terminos x, y y xy.
- Emision de puertas identidad explicitas requeridas por el formato de entrenamiento.
- Cumplimiento estricto de formato: sin cables extra, sin bits clasicos y sin mediciones.
- Decodificacion greedy determinista con presupuesto de 256 tokens de entrada y hasta 256 de salida en 512 posiciones.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidad de agente multi-paso.
- Capacidad multilingue nula: solo ingles, con vocabulario de 1.497 tokens.
- La verificacion de correccion no la hace el modelo, sino un runner externo de simulacion de vector de estado ideal hasta fase global.

## Casos de uso

- Generacion y verificacion de circuitos de preparacion de estado para simuladores y plataformas cuanticas: el modelo emite el OpenQASM 2.0 y el runner del proyecto confirma por simulacion de vector de estado que el estado resultante coincide con el objetivo hasta fase global, lo que permite usarlo como generador de candidatos dentro de un bucle de verificacion automatica.
- Docencia e investigacion en computacion cuantica: sirve como referencia reproducible de como mapear una amplitud de la forma exp(i(a·x + b·y + c·x·y))/2 a una secuencia de puertas, con soportes y fases explicitos en el enunciado.
- Generacion de fixtures de pruebas para compiladores y validadores de OpenQASM: al producir programas de formato fijo (con puertas identidad y sin mediciones), se pueden usar como datos de entrada deterministas para testear parsers y linters.
- Comparacion de familias de sintesis de circuitos: la model card reporta evaluaciones de esta familia junto a otras nueve, lo que permite usar el modelo como linea base especializada frente a enfoques asistidos por modelos grandes.
- Integracion en un pipeline asistido de dos etapas: la model card documenta un flujo en el que un modelo generalista (Qwen3.5-9B) genera la peticion y un revisor simulado filtra la salida de este especialista; util para estudiar composicion de modelos pequenos y grandes en tareas verificables.
- Pruebas de robustez de prompts: el modelo presenta un patron claro de sensibilidad al enunciado (200/200 con formato exacto frente a 0/200 con redaccion alternativa), lo que lo convierte en un caso de estudio para medir sobreajuste a plantillas.
- Reproduccion de experimentos academicos: con semilla, orden de muestreo, manifiesto de release y hash de pesos publicados, permite replicar el entrenamiento para estudiar el aprendizaje de lenguajes formales con modelos de ~5M de parametros.
- Validacion de cuantizacion y despliegue de TGI: al ser compatible con `transformers` y `text-generation-inference`, puede servir para medir la degradacion de exactitud en tareas sensibles al token exacto bajo distintas configuraciones de servido (solo con el runner adaptado).

## Benchmarks y rendimiento

Resultados de pruebas sinteticas independientes reportados en la model card (circuitos correctos en el primer intento):

| Prueba sintetica | Circuitos correctos |
|---|---|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redaccion alternativa sobre los mismos estados | 0/200 |
| Confirmacion independiente bloqueada, exacta | 384/384 |
| Primer sorteo exacto posterior | 96/96 |
| Segundo sorteo exacto posterior | 96/96 |
| Primer sorteo, tres descripciones alternativas con la familia especificada | 0/288 |
| Flujo asistido con Qwen3.5-9B y revisor simulado (segundo sorteo): estilos establecidos | 288/288 |
| Flujo asistido: formas ya probadas | 89/96 |
| Flujo asistido: forma nueva para esta familia | 96/96 |
| Controles nuevos tras revision, agregando las diez familias | 39/480 |

Notas interpretativas: el panel estricto retenio soportes completos; los sorteos exactos posteriores usaron fases nuevas sobre soportes conocidos, incluyendo 16 soportes de tres cables solapados con entrenamiento o desarrollo inicial. El revisor simulado del flujo asistido conocia el objetivo y la confirmacion humana independiente esta pendiente. Los paneles finitos no garantizan acierto en otras entradas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 5,25 millones de parametros, por lo que en precision FP32 ocupa aproximadamente 21 MB de pesos y en FP16 unos 10,5 MB. Con el estado de atencion para 512 posiciones el consumo efectivo es del orden de decenas de MB; cabe sobradamente en CPU.
- GPU recomendadas: no requiere GPU dedicada. La model card menciona un entorno Windows CUDA para ejecutar el runner `gen2.run`, de modo que cualquier GPU NVIDIA con CUDA es suficiente; modelos como RTX 4090, A100 o H100 estan muy por encima de lo necesario.
- Tambien cabe en GPU de consumo muy modestas, en iGPU y en CPU pura por la magnitud del modelo.
- Opciones de despliegue: el repo es compatible con `transformers` y con text-generation-inference (`text-generation-inference`, `endpoints_compatible`). Sin embargo, la model card advierte que los valores por defecto de generacion de texto genericos cambian las entradas y los resultados; el uso fiable exige el runner del proyecto `python -m gen2.run`, que reserva posiciones personalizadas y aplica decodificacion greedy con BOS, SEP y EOS.
- Latencia y throughput estimados: no disponible. No se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion suministrada. Las alternativas mas cercanas en el proyecto son los otros especialistas de familia de la generacion 2 (evaluados en el mismo informe de diez familias) y el flujo asistido con Qwen3.5-9B, pero no se ofrecen especificaciones ni metricas directas de esos modelos en el material disponible.

| Aspecto | `exact-circuit-affine-plane-5m` | Especialistas generacion 2 (otras familias) | Flujo asistido con Qwen3.5-9B |
|---|---|---|---|
| Parametros | 5.253.376 | no disponible | no disponible |
| Contexto | 512 posiciones | no disponible | no disponible |
| Tarea | Un contrato "affine plane" concreto | Otras familias del proyecto | Generacion mas revision simulada |
| Metrica destacada | 384/384 en confirmacion bloqueada | 39/480 controles nuevos llegan a revision (agregado) | 288/288 en estilos establecidos |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face, research preview | Repositorio del proyecto | Modelo externo |

## Limitaciones y advertencias

- Sobrecorreccion a la plantilla del prompt: 0/200 con redaccion alternativa sobre los mismos estados y 0/288 cuando se reformulan las descripciones, frente a 200/200 y 384/384 con el enunciado exacto. Cualquier cambio en el texto de entrada invalida el modelo.
- Resultados fragiles fuera del runner: los valores por defecto de generacion de texto genericos alteran entradas y resultados; solo es valido el protocolo del runner con posiciones reservadas y decodificacion greedy hasta EOS.
- Dominio extremadamente estrecho: unicamente 3 a 5 qubits, cuatro terminos de igual magnitud, multiplicadores enteros no nulos en −7..7 en unidades de π/8 y la familia affine plane. No cubre otros estados ni otros tamanos.
- Los paneles finitos de evaluacion no garantizan acierto en entradas nuevas; solo el panel estricto retuvo soportes completos y los sorteos posteriores reutilizaron soportes conocidos en parte.
- La confirmacion humana independiente del flujo asistido esta pendiente, y el revisor simulado conocia el objetivo, por lo que sus cifras no son una prueba ciega.
- Licencia no disponible: no hay declaracion de licencia en el Hub, por lo que el uso comercial queda sin autorizacion explicita y no se recomienda en produccion sin aclaracion del autor.
- Idioma unico ingles y vocabulario de 1.497 tokens: no hay soporte multilingue ni de castellano.
- Vista previa de investigacion con 0 descargas y 0 "likes": no existe validacion comunitaria ni mantenimiento garantizado.
- Riesgo de alucinacion estructural: puede emitir OpenQASM sintacticamente valido pero fisicamente incorrecto, por lo que el enunciado del author exige usar el programa solo cuando el estado del runner sea `verified`.
- Sin capacidades de herramientas, agentes, razonamiento explicito ni multimodalidad; no tiene etiquetas think.
- Requiere entorno especifico (repositorio del proyecto en version v2.0.0-preview.1 y entorno Windows CUDA segun la model card) para reaprovechar las pruebas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/merileijona/exact-circuit-affine-plane-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (generacion 2): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe y limitaciones: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
