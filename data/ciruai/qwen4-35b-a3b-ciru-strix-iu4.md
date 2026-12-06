# ciruai/Qwen4-35B-A3B-CIRU-STRIX-IU4

## Resumen

Qwen4-35B-A3B-CIRU-STRIX-IU4 es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen Team, adaptada por ciruai para ejecutarse localmente en un unico sistema AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con memoria unificada de 128 GB. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.084.792.960 parametros totales y 3.000 millones de parametros activos por token, distribuido bajo licencia Apache 2.0.

El paquete combina un GGUF de pesos objetivo de 19,0 GiB con una tabla de embeddings Q8 paginada desde NVMe, un borrador MTP Q8 para decodificacion especulativa y un proyector de imagen BF16, sumando aproximadamente 43 GiB de descarga. La adaptacion incluye un runtime propio, CIRU llama.cpp v7.0.3 Qwen4, compilado para ROCm y el objetivo gfx1151, que gestiona los expertos enrutados compactos y los embeddings externos.

Su relevancia practica esta en demostrar inferencia de un MoE de 35B con vision y tool calling en hardware consumer de gama alta (una APU con GPU integrada Radeon 8060S), con cifras medidas de prefill de 2.689 tok/s a 4K y generacion de 51,86 tok/s sin especulacion. El contexto compartido del servidor alcanza 384K tokens, con hasta 256K por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision; runtime llama.cpp adaptado |
| Parametros totales | 35.084.792.960 |
| Parametros activos | 3.000 millones (A3B, segun denominacion del modelo base) |
| Longitud de contexto | 384K compartidos en el servidor; hasta 256K por peticion |
| Tipos de cuantizacion | IU4 en expertos enrutados; Q5_K, Q5_1 y Q8_0 en el resto de pesos; tabla de embeddings Q8; borrador MTP Q8_0; proyector de imagen BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla de embeddings externa en `ple/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B manteniendo la capacidad de un modelo mucho mayor. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en esta ficha.

La innovacion de esta distribucion es el empaquetado para Strix Halo: los expertos enrutados se cuantizan a IU4 (un formato de 4 bits propio del runtime CIRU) mientras el resto de pesos usa Q5_K, Q5_1 y Q8_0. La tabla de embeddings Q8 se mantiene fuera del GGUF principal y se pagina desde NVMe, lo que reduce la huella en memoria unificada. Se incluye decodificacion especulativa mediante un borrador MTP Q8_0 emparejado y prompt lookup de cuatro tokens, activada por defecto. El runtime CIRU llama.cpp v7.0.3 Qwen4 esta adaptado especificamente para gfx1151 y ROCm.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K tokens por peticion).
- Razonamiento con modo thinking activado por defecto en esfuerzo alto; se puede desactivar con `THINKING=off`.
- Generacion de codigo, con un resultado medido de 152/164 en HumanEval pass@1 (92,68%) en modo greedy y sin especulacion.
- Tool calling y function calling, con servidor compatible con la API de OpenAI en `http://127.0.0.1:18753/v1` y model ID `main`.
- Entrada de imagen (pipeline image-text-to-text) mediante proyector BF16 incluido.
- Decodificacion especulativa con borrador MTP y prompt lookup de cuatro tokens.
- Cuatro slots de peticion concurrentes con contexto compartido de 384K tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: el modelo sirve cuatro slots concurrentes con 256K tokens por peticion, suficiente para cargar un repositorio mediano como contexto y mantener conversaciones de refactorizacion sin salir del equipo.
- Automatizacion de tool calling en pipelines internos: al exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes existentes y orquestar llamadas a funciones sin adaptadores adicionales.
- Procesamiento de documentacion con imagenes: el proyector BF16 permite enviar capturas de pantalla, diagramas o paginas escaneadas junto al texto para extraer informacion estructurada.
- Generacion de codigo en produccion controlada: el rendimiento medido de 48,28 tok/s de finalizacion en HumanEval y el soporte de tool calling lo hacen viable para tareas de autocompletado y generacion de tests en un servidor de desarrollo dedicado.
- Razonamiento de varios pasos con thinking mode: para tareas de analisis que requieren cadenas de razonamiento largas, el modo thinking en esfuerzo alto mejora la calidad a costa de latencia, y puede desactivarse para respuestas rapidas.
- Despliegue en laboratorio con memoria unificada: un unico nodo Strix Halo con 128 GB puede servir el modelo completo con vision y contexto largo, evitando la compra de GPUs discretas para prototipado e investigacion.
- Evaluacion comparativa de cuantizaciones: el paquete incluye pesos, borrador y proyector coherentes, lo que facilita reproducir los benchmarks publicados y comparar configuraciones de cuantizacion en el mismo hardware.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Ryzen AI Max+ 395 con graficos Radeon 8060S, ROCm 10.2.0 y Linux:

| Medicion | Resultado |
|---|---:|
| Prefill de 4.096 tokens | 2.689 tok/s |
| Prefill de 8.192 tokens | 2.542 tok/s |
| Generacion de 128 tokens, sin especulacion | 51,86 tok/s |
| Comprobacion corta del servidor MTP, 102 tokens generados | 67,15 tok/s |
| HumanEval pass@1, sin thinking ni especulacion | 152/164 (92,68%) |
| HumanEval, tokens de finalizacion por segundo de reloj, una peticion a la vez | 48,28 tok/s |

Dos ejecuciones adicionales de `llama-bench` sobre los mismos pesos dieron 2.681 a 3.099 tok/s a 4K, 2.544 a 2.828 tok/s a 8K y 51,93 a 52,32 tok/s en generacion. La cifra de MTP proviene de una unica peticion corta. La ejecucion de HumanEval uso decodificacion greedy para una puntuacion repetible. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada en el sistema probado; el GGUF objetivo ocupa 19,0 GiB y la descarga completa ronda los 43 GiB.
- GPU: AMD Ryzen AI Max+ 395 con graficos Radeon 8060S (gfx1151). No se documenta soporte para GPUs NVIDIA ni para otras arquitecturas AMD.
- Almacenamiento: SSD NVMe local obligatorio, ya que la tabla de embeddings Q8 se pagina desde disco.
- Sistema operativo: Linux x86-64; la guia de instalacion parte de una instalacion limpia de Ubuntu.
- Software: SDK de ROCm 10.2.0, runtime portable CIRU llama.cpp v7.0.3 Qwen4 y compilacion desde fuente para gfx1151.
- Despliegue: servidor propio incluido (`serve.sh`) con API compatible con OpenAI; no se mencionan vLLM, TGI ni Ollama para esta distribucion.
- Latencia y throughput: prefill de 2.689 tok/s a 4K y generacion de 51,86 tok/s sin especulacion, 67,15 tok/s con MTP en una peticion corta.
- No cabe en GPUs consumer discretas convencionales: el diseno depende de la memoria unificada de 128 GB de la APU Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CIRU-STRIX-IU4 | 35B totales, 3B activos | 384K compartidos, 256K por peticion | Apache 2.0 | GGUF para Strix Halo con runtime propio |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas de mismo tamano y tarea | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base, del que esta distribucion es una cuantizacion. No se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia de hardware muy especifica: el runtime esta compilado para gfx1151 y ROCm; no funcionara en GPUs NVIDIA ni en otras APU sin recompilacion y posiblemente sin adaptacion del codigo.
- Requiere SSD NVMe local: la paginacion de la tabla de embeddings desde disco introduce dependencia de la latencia de almacenamiento.
- Los benchmarks publicados son del autor y con muestras pequenas: la cifra de MTP proviene de una unica peticion corta y no debe tomarse como throughput sostenido.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la model card; aplica el riesgo habitual de los modelos generativos, especialmente con thinking desactivado.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE.md por los creditos del runtime y las dependencias.
- El modo thinking esta activado por defecto en esfuerzo alto, lo que incrementa la latencia; para respuestas rapidas hay que desactivarlo explicitamente.
- La configuracion de muestreo por defecto (temperatura 1.0, top-p 0.95, top-k 20) puede no ser adecuada para todas las tareas y deberia ajustarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CIRU-STRIX-IU4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Salida interactiva de QwenBotTest: https://llm.ciru.ai/qwenbottest/qwen4-35b-ciru-iu4/
- Guia de instalacion y ajustes de servidor: INSTALL.md (incluido en el repositorio)
- Metodos y datos de benchmarks: benchmarks/README.md (incluido en el repositorio)
- Licencia y creditos del runtime: NOTICE.md (incluido en el repositorio)
