# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep es un ajuste supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 dentro del proyecto HexaShell, orientado a robótica y planificación espacial. El modelo recibe entradas de imagen y texto y genera plantillas de código Python para acciones robóticas, en las que los valores escalares espaciales se sustituyen por marcadores `<NUM>` que otro modelo complementario (Point-E-3ep) rellena posteriormente. La idea central es desacoplar la planificación semántica y estructural de la estimación numérica: Code-E decide la acción, el objetivo, la estrategia y las restricciones geométricas.

El ajuste parte de la revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a de Qwen3.5-4B con el codificador de visión y el fusionador congelados, y emplea un corpus de 1.717 pares de tarea y semilla procedentes de la colección LIBERO. Se entrenó durante 3 épocas con 13.183 ejemplos por época, 1.236 actualizaciones de optimizador y un tamaño de lote global de 32 (con lote final parcial). El repositorio contiene los pesos finales en BF16 junto con el procesador, y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero concreta: es un ejemplo de especialización de un VLM de 4B parámetros en un dominio estrecho (manipulación robótica con etiquetas estructuradas) mediante SFT de bajo coste, con un protocolo de generación explícito y verificable en simulación. No es un modelo de propósito general ni cuenta con métricas de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-4B, con codificador de visión y fusionador congelados durante el SFT |
| Parametros totales | 4.539.265.536 (4,54 mil millones, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en BF16; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas; las instrucciones y salidas son en ingles tecnico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con procesador incluido; tamano del repositorio 9,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un transformer de lenguaje de aproximadamente 4,5 mil millones de parámetros acoplado a un codificador de visión, con el pipeline declarado `image-text-to-text`. Durante el ajuste supervisado se mantuvieron congelados el codificador de visión y el fusionador, de modo que el entrenamiento se concentró en adaptar el decodificador de lenguaje al protocolo de salida de HexaShell. No se documenta el uso de RLHF, DPO ni otras etapas de alineamiento posteriores al SFT.

El corpus de entrenamiento procede de LIBERO y consta de 1.717 pares de tarea y semilla exitosos; para este rol (Code-E) se generaron 13.183 ejemplos por época, con 1.236 actualizaciones de optimizador en 3 épocas y lote global de 32 (lote final parcial). El protocolo de salida exige colocar etiquetas `<PLAN>acción|objetivo|estrategia</PLAN>` antes de cada bloque de acción espacial, etiquetas `<SEM>rol|referencia|restricción</SEM>` antes del primer hueco de cada grupo de escalares, sustituir cada escalar espacial por `<NUM>`, conservar índices, operadores y controles, separar XY de Z y separar pitch, yaw y roll, y usar `?` para detalles no soportados. El autor advierte de que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que debe tenerse en cuenta al interpretar comparaciones.

## Capacidades

- Generacion de plantillas de codigo Python para acciones espaciales de robot, con marcadores `<NUM>` en lugar de valores numericos.
- Planificacion de acciones mediante etiquetas `<PLAN>accion|objetivo|estrategia</PLAN>` (por ejemplo, pinzar el borde, levantar y transportar, transporte directo, posicionar y soltar).
- Anotacion semantica de grupos de escalares con etiquetas `<SEM>rol|referencia|restriccion</SEM>`, nombrando el objeto o parte de referencia y la condicion geometrica.
- Entrada multimodal: procesa imagenes junto con texto (pipeline image-text-to-text).
- Distincion explicita entre observacion, comprobaciones de viabilidad, movimiento real y recuperacion.
- Campos no especificados marcados con `?` en lugar de inventar valores.
- Capacidad de tool calling mediante llamadas a herramienta en Python, segun el protocolo descrito en la model card.
- No se documentan capacidades de razonamiento general, matematicas, audio ni modo de pensamiento; la model card no las menciona.

## Casos de uso

- Planificacion de manipulacion en simulacion: el modelo genera el plan y la plantilla de accion a partir de una imagen y una instruccion, y el modelo emparejado Point-E-3ep rellena los `<NUM>`; el codigo resultante se valida en el simulador antes de ejecutarse.
- Generacion de codigo de politicas para entornos LIBERO: sirve para producir plantillas de acciones sobre tareas de la coleccion LIBERO, aprovechando que el entrenamiento proviene de 1.717 pares tarea-semilla de ese benchmark.
- Pipelines de robotica con desacoplamiento planificacion/ejecucion: la salida estructurada con etiquetas `<PLAN>` y `<SEM>` permite filtrar y validar semanticamente la accion antes de la estimacion numerica, reduciendo el paso de acciones mal formadas al controlador.
- Evaluacion de investigacion en SFT multimodal de bajo coste: al congelar visión y fusionador y entrenar 3 épocas sobre un dominio estrecho, sirve como referencia reproducible para estudiar el efecto del SFT sobre un VLM de 4B.
- Generacion de datos sinteticos de acciones etiquetadas: las etiquetas `<SEM>` permiten extraer pares (rol, referencia, restriccion) para construir datasets de anotacion geometrica a partir de trayectorias existentes.
- Prototipado de asistentes de programacion robótica: el modelo puede usarse como generador de esqueletos de llamadas a API de manipulacion, dejando los valores numericos como huecos que un humano o un segundo modelo completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos (4,54 mil millones de parámetros a 2 bytes), mas activaciones y cache KV; con cuantizacion de 8 bits bajaría a unos 5 GB y en 4 bits a unos 3 GB, aunque el repositorio no publica checkpoints cuantizados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU de 24 GB o mas para BF16 sin cuantizar; RTX 4090 (24 GB) permite inferencia en BF16 con margen holgado.
- GPU de consumo: cabe en tarjetas de 16 GB o mas en BF16 con precaucion en la longitud de contexto; en GPUs de 8-12 GB seria necesario cuantizar, algo no publicado por el autor.
- Opciones de despliegue: transformers con el procesador incluido en el repositorio (el autor indica usar la misma revision para pesos y procesador); compatibilidad declarada con endpoints (`endpoints_compatible`). Para vLLM, llama.cpp, Ollama o TGI no hay soporte documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada multimodal | Dominio | Licencia |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep | 4,54 mil millones | No disponible | Si (imagen y texto) | Plantillas de accion robotica LIBERO | Apache 2.0 |
| Qwen/Qwen3.5-4B (modelo base) | No disponible | No disponible | Si (pipeline image-text-to-text) | Proposito general | No disponible |
| HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep (modelo emparejado) | No disponible | No disponible | Si | Relleno de valores numericos `<NUM>` | No disponible |

El modelo base Qwen3.5-4B es la alternativa natural para tareas generales de vision-lenguaje, pero no sigue el protocolo de etiquetas `<PLAN>`/`<SEM>`/`<NUM>`; el modelo Point-E-3ep es complementario, no sustituto, y debe usarse en el mismo pipeline. No se dispone de datos comparativos de rendimiento entre ninguno de ellos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el protocolo permite marcar campos desconocidos con `?`, pero el modelo puede generar nombres de objetos, restricciones o estrategias no respaldados por la evidencia visual.
- Uso restringido a simulacion: el autor indica explicitamente que las acciones generadas deben validarse en simulacion antes de cualquier uso en hardware real.
- Dominio muy estrecho: entrenado solo con datos LIBERO (1.717 pares tarea-semilla), por lo que es probable un rendimiento pobre fuera de esas tareas y entornos.
- Sesgo del corpus: 66 episodios tienen indices de estado inicial 25 o 26, lo que puede sesgar las comparaciones segun las tareas y entornos evaluados.
- Dependencia de un segundo modelo: el resultado no es directamente ejecutable; requiere Point-E-3ep o equivalente para sustituir los `<NUM>` y hay que descartar las etiquetas semanticas antes de ejecutar el Python.
- Idiomas: no se declara soporte multilingue; las instrucciones de rol y las etiquetas estan en ingles tecnico.
- Contexto: la longitud de ventana no esta documentada, por lo que no puede asumirse soporte para trays de imagenes largas ni conversaciones extensas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantia alguna sobre el funcionamiento del modelo ni sobre la seguridad de las acciones generadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep
- Modelo emparejado (Point-E-3ep): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep
- Modelo base Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
