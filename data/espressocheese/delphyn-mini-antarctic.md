# espressocheese/delphyn-mini-antarctic

## Resumen

Delphyn Mini Antarctic es un empaquetado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario espressocheese como parte del proyecto comunitario Flipper One Assistant. Se distribuye como una cuantización GGUF (UD-IQ3_XXS, 11,66 GB) pensada para ejecutarse en la CPU de un dispositivo Flipper One de 16 GB de RAM (SoC Rockchip RK3576 con Kali Linux), actuando como modelo de escalado al que se recurre cuando el modelo por defecto invoca la herramienta `escalate`. El modelo tiene 26.070.390.272 parámetros según los safetensors del modelo base y se distribuye bajo licencia Apache 2.0.

La versión v0.1 es el Inkling 2 Mini original sin ajuste fino: la cuantización es la de Unsloth (revisión `8078d14`), replicada sin modificaciones. El autor justifica esta elección con un estudio propio de divergencia KL frente a Q8_K_XL sobre texto del dominio (20 fragmentos de 2.048 tokens), en el que el fichero de Unsloth resultó el más pequeño y el más preciso de los cinco candidatos evaluados. El ajuste fino específico para Flipper One se anuncia para la v0.2.

El interés práctico del modelo reside en su papel dentro de una arquitectura de dos niveles: un modelo pequeño siempre cargado en el dispositivo y este modelo mayor que se intercambia en memoria solo cuando se necesita más capacidad, con un contexto de 64K y un pico de memoria medido de 13,22 GB. Es un caso de despliegue en el borde (edge) con restricciones duras de RAM y sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K, configurado en llama-server) |
| Tipos de cuantizacion | GGUF UD-IQ3_XXS (11,66 GB); referencia de comparacion Q8_K_XL practicamente sin perdida; candidatos propios IQ3_XXS/IQ4_XS/Q6_K, IQ3_S/IQ4_XS/Q5_K e IQ3_S/IQ2_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Inkling-2-Mini-UD-IQ3_XXS.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE, un modelo hibrido ni detalles de atencion. El dato objetivo es el recuento de parametros (26.070.390.272) y la existencia de una proyeccion descendente de expertos en formato NVFP4 en los pesos originales, mencionada por el autor al explicar por que la cuantizacion de Unsloth conserva mejor la precision: Unsloth mantiene los expertos de down-projection en NVFP4, mientras que las recetas propias los recuantizaban. Este detalle sugiere una arquitectura con componentes tipo mezcla de expertos, aunque no se confirma explicitamente.

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card solo indica que la v0.1 son pesos originales de Inkling 2 Mini y que el ajuste fino para Flipper One llegara en la v0.2. La innovacion tecnica documentada no esta en el modelo sino en el proceso de cuantizacion: el autor genero una importance matrix a partir de conversaciones reales de herramientas de Flipper One y comparo tres recetas propias frente a la de Unsloth y frente a la asignacion automatica de llama.cpp, midiendo divergencia KL, coincidencia del token superior y perplejidad.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el uso como asistente indican soporte de dialogo multi-turno.
- Tool calling: el modelo esta integrado en un conjunto de herramientas compartido (shell y utilidades de Kali, escaneos Wi-Fi/BLE, GPIO/UART/I2C/SPI/CAN, modulos M.2, Flipper Zero por USB, busqueda web y base de conocimiento local).
- Escalado como herramienta: el modelo se invoca mediante la herramienta generica `escalate` cuando el modelo por defecto delega.
- Ejecucion en CPU: disenado para llama.cpp sin GPU, con atencion flash (`-fa on`) y cache K/V cuantizada.
- Contexto largo: hasta 64K tokens en el perfil de 16 GB.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs compatibles.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de escalado en dispositivo: cuando el modelo por defecto (Delphyn Mini Pacific o Atlantic) invoca `escalate`, el runtime descarga ese modelo y carga este para responder directamente al usuario; encaja porque el pico medido de 13,22 GB cabe en los 16 GB del Flipper One.
- Operaciones de red y radiofrecuencia en campo: el modelo comparte el conjunto de herramientas de escaneo Wi-Fi/BLE y gestion de modulos M.2, por lo que puede razonar sobre resultados de escaneo y proponer siguientes pasos sin conexion a la nube.
- Interaccion con hardware embebido: con acceso a GPIO, UART, I2C, SPI y CAN, resulta adecuado para diagnosticar y generar secuencias de comandos sobre perifericos, con confirmacion del usuario en acciones peligrosas.
- Automatizacion de shell en Kali Linux: al disponer de herramientas de shell, puede construir y ejecutar comandos para tareas de administracion del dispositivo, apoyandose en el contexto de 64K para mantener el historial de la sesion.
- Consulta de base de conocimiento local: integra una base de conocimiento en el dispositivo, util para responder preguntas tecnicas sin salida a Internet.
- Control de un Flipper Zero por USB: el conjunto de herramientas incluye un Flipper Zero conectado por USB, de modo que el modelo puede orquestar sus funciones desde el dispositivo anfitrion.
- Busqueda web asistida: cuando hay conectividad, puede combinar busqueda web con razonamiento multi-paso para tareas de investigacion acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que si se publica es una evaluacion de calidad de cuantizacion, medida como divergencia KL frente a Q8_K_XL sobre texto del dominio (20 x 2.048 tokens):

| Candidato | Tamano | KLD media ↓ | KLD percentil 99 ↓ | Mismo token superior ↑ | PPL |
|---|---|---|---|---|---|
| Unsloth UD-IQ3_XXS (distribuido) | 11,66 GB | 0,0362 | 0,477 | 94,9% | 2,287 |
| Propia D3: IQ3_XXS gate/up, IQ4_XS down, Q6_K attention | 12,09 GB | 0,0415 | 0,551 | 94,7% | 2,306 |
| Propia D1b: bloques de bucle IQ3_S, IQ4_XS down, Q5_K attention | 12,26 GB | 0,0407 | 0,528 | 94,6% | 2,315 |
| Propia D2: bloques de bucle IQ3_S, bloques externos IQ2_S | 11,96 GB | 0,0420 | 0,548 | 94,5% | 2,312 |
| Asignacion automatica de llama.cpp a 12,3 GB | 12,29 GB | 0,0471 | 0,616 | 94,2% | 2,333 |

## Requisitos de hardware

- VRAM/RAM estimada: 13,22 GB de pico medido con contexto de 64K, cache K en q8_0 y cache V en q4_0. El fichero pesa 11,66 GB.
- Hardware objetivo: Flipper One de 16 GB (Rockchip RK3576, Kali Linux), ejecucion en CPU.
- GPU: no requerida; no se documentan requisitos de GPU dedicada. No hay datos de rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: no aplica segun la documentacion; el diseno es CPU-only.
- Despliegue: llama.cpp mediante `llama-server`. Comando documentado: `llama-server -m Inkling-2-Mini-UD-IQ3_XXS.gguf --jinja -c 65536 --cache-type-k q8_0 --cache-type-v q4_0 -fa on`.
- Gestion de memoria: solo se carga un modelo grande a la vez; el runtime descarga el modelo por defecto antes de cargar este.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparacion natural es con el otro modelo de escalado para la misma categoria de 16 GB, Delphyn Mini Arctic (Gemma 4 26B A4B), y con el modelo base sin cuantizar.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Delphyn Mini Antarctic (este) | 26,07 B | 64K | GGUF UD-IQ3_XXS, 11,66 GB | Apache 2.0 | Inkling 2 Mini, CPU, perfil de 13,22 GB de pico |
| Delphyn Mini Arctic | no disponible | no disponible | no disponible | no disponible | Gemma 4 26B A4B, alternativa de escalado en la misma categoria de 16 GB |
| thinkingmachines/Inkling-2-Mini | 26,07 B | no disponible | safetensors (original) | no disponible | Modelo base sin cuantizar del que deriva este empaquetado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version en desarrollo: la model card marca explicitamente el proyecto como work in progress, con publicaciones parciales y actualizaciones frecuentes; la v0.1 no incluye el ajuste fino para Flipper One.
- Comportamiento de herramientas simulado: el dispositivo no se ha comercializado, por lo que el comportamiento de hardware, modulos y Flipper Zero se ha entrenado con salidas simuladas; solo shell, base de conocimiento y web usan salidas reales.
- Dependencia de la cuantizacion: se distribuye una cuantizacion de 3 bits (IQ3_XXS) con KLD media de 0,0362 frente a Q8_K_XL; hay degradacion medible respecto al modelo sin perdida, con un 94,9% de coincidencia en el token superior.
- Un solo modelo grande en memoria: no puede convivir con el modelo por defecto, lo que impone latencia de intercambio en cada escalado.
- Idiomas soportados no documentados: no hay garantia explicita de cobertura multilingue.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni evaluaciones de alucinacion; al ser un modelo de 26B cuantizado a 3 bits en dominio de herramientas, el riesgo de comandos incorrectos es relevante y requiere confirmacion del usuario en acciones peligrosas.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto se declara independiente y sin afiliacion ni respaldo de Flipper Devices; el uso de las marcas se limita a describir el hardware objetivo.
- Sin datos de benchmarks de tareas: no es posible comparar su calidad general con alternativas a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espressocheese/delphyn-mini-antarctic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo de escalado alternativo (Delphyn Mini Arctic): https://huggingface.co/espressocheese/delphyn-mini-arctic
- Modelo por defecto (Delphyn Mini Pacific): https://huggingface.co/espressocheese/delphyn-mini-pacific
- Modelo por defecto (Delphyn Mini Atlantic): https://huggingface.co/espressocheese/delphyn-mini-atlantic
- Modelos para 4 GB (Delphyn Nano Pacific): https://huggingface.co/espressocheese/delphyn-nano-pacific
- Modelos para 4 GB (Delphyn Nano Atlantic): https://huggingface.co/espressocheese/delphyn-nano-atlantic
- Modelos para 4 GB (Delphyn Nano Arctic): https://huggingface.co/espressocheese/delphyn-nano-arctic
- Modelos para 4 GB (Delphyn Nano Antarctic): https://huggingface.co/espressocheese/delphyn-nano-antarctic
- Modelos para 8 GB (Delphyn Micro Pacific): https://huggingface.co/espressocheese/delphyn-micro-pacific
- Modelos para 8 GB (Delphyn Micro Atlantic): https://huggingface.co/espressocheese/delphyn-micro-atlantic
- Modelos para 8 GB (Delphyn Micro Arctic): https://huggingface.co/espressocheese/delphyn-micro-arctic
- Modelos para 8 GB (Delphyn Micro Antarctic): https://huggingface.co/espressocheese/delphyn-micro-antarctic
- Hardware objetivo (Flipper One): https://flipper.net/pages/flipper-one
