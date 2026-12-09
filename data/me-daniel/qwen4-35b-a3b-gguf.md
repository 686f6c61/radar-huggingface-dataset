# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y 3 mil millones activos por token. Esta ficha describe la cuantizacion GGUF publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Qwen4-35B-A3B-GGUF`, pensada especificamente para ejecutar el modelo en GPUs de consumo y en Macs con memoria unificada. La innovacion principal de esta publicacion es una tabla de n-gramas de 20 mil millones de parametros (11,5 GB) que llama.cpp lee desde el SSD, de modo que no consume VRAM, junto con una mezcla de cuantizacion propia denominada DMix que reasigna bits a los tensores donde mas impacto tienen.

El repositorio ofrece tres tamanos de archivo (9,7 GB, 15 GB y 20 GB) disenados para encajar en GPUs de 10 GB, 16 GB y 24 GB respectivamente, o en Macs de 16 GB, 24 GB y 32 GB. Segun el autor, cada tamano queda entre un 2,7 % y un 3,6 % mas cerca del modelo original en BF16 que el archivo equivalente de Unsloth medido con divergencia KL sobre texto no visto. La publicacion es relevante porque demuestra que un MoE de 35B puede servirse en hardware de gama alta de consumo con una perdida de calidad medible pero acotada.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato GGUF para llama.cpp. El modelo base incorpora atencion lineal en la mayoria de sus capas y un modo de razonamiento (thinking) activado por defecto, con un contexto de trabajo recomendado de 32K tokens en las configuraciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (30 capas de atencion lineal, 10 de atencion dispersa cada cuarta capa) |
| Parametros totales | 56.376.690.560 (incluye la tabla de n-gramas de 20B) |
| Parametros activos | 3B (modelo base MoE de 35B) |
| Longitud de contexto | 32K recomendado en las configuraciones publicadas; 16K en GPUs de 10 GB |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); tabla de n-gramas en archivo separado de 11,5 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla de n-gramas en archivo independiente |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos. La arquitectura combina 40 capas, de las cuales 30 usan atencion lineal y 10 usan atencion dispersa, distribuidas de forma que cada cuarta capa es dispersa. Esta publicacion anade una tabla de n-gramas de 20B parametros que llama.cpp consulta desde el SSD mediante memory mapping, de modo que ocupa 11,5 GB de disco pero no de VRAM. El embedding de tokens (0,5 GB) permanece en memoria de CPU.

La cuantizacion DMix parte de los tensores ya ajustados por Unsloth y reasigna los bits segun mediciones de impacto sobre la divergencia KL. El autor reporta que, a igualdad de memoria de GPU, cada tamano queda mas cerca del BF16 original que el archivo de Unsloth correspondiente: 3,2 % menos divergencia en el archivo de 9,7 GB frente a UD-IQ1_S, 3,6 % en el de 15 GB frente a UD-IQ2_M y 2,7 % en el de 20 GB frente a UD-IQ4_XS. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto.
- Razonamiento multi-paso, segun el modo thinking que el autor recomienda muestrear con temperatura 1.0, top-p 0.95 y top-k 20.
- Generacion de codigo: el autor reporta un 96 % de pass@1 en HumanEval con el archivo de 15 GB y un 90 % con el de 9,7 GB.
- Soporte de tool calling y function calling, con llamada a herramientas mediante plantilla Jinja (`--jinja` en llama.cpp).
- Capacidades de agente y razonamiento multi-paso, implícitas en el soporte de tool calling y el modo thinking.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Contexto largo de hasta 32K tokens en las configuraciones recomendadas.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con el archivo de 15 GB en una GPU de 16 GB, el modelo genera codigo y resuelve tareas de programacion con un 96 % de pass@1 en HumanEval, sin depender de APIs externas.
- Agente de automatizacion con tool calling: la plantilla Jinja y el soporte de function calling permiten integrar el modelo en flujos que consultan APIs, bases de datos o sistemas de archivos desde llama-server.
- Chat de documentacion tecnica con contexto largo: los 32K tokens de ventana permiten cargar manuales o repositorios completos y mantener conversaciones multi-turno sobre ellos.
- Inferencia en Mac con memoria unificada: el archivo de 9,7 GB cabe en un Mac de 16 GB y el de 20 GB en uno de 32 GB, lo que permite desplegar el modelo en portatiles Apple Silicon sin GPU dedicada.
- Prototipado de agentes de razonamiento: el modo thinking por defecto y el muestreo recomendado permiten evaluar cadenas de razonamiento multi-paso en local antes de pasar a produccion.
- Servicio de generacion de texto autoalojado: llama-server expone una API compatible con endpoints, de modo que el modelo puede sustituir a un servicio en la nube en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: los tres tamanos DMix permiten medir el compromiso entre memoria, latencia y calidad (divergencia KL) en el mismo hardware antes de fijar una configuracion.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de HumanEval y la divergencia KL frente al modelo BF16.

| Metrica | DMix 9,7 GB | DMix 15 GB | DMix 20 GB |
|---|---|---|---|
| HumanEval (pass@1) | 90 % | 96 % | no disponible |
| Divergencia KL frente a BF16 (todas las areas) | 3,2 % menor que UD-IQ1_S | 3,6 % menor que UD-IQ2_M | 2,7 % menor que UD-IQ4_XS |
| Contexto largo (16K) | 2 % menor | 2 % menor | 1 % menor (dentro del ruido) |
| Chat y tool calls | chat dentro del ruido, tool calls 3 % menor | dentro del ruido | dentro del ruido |
| Memoria de GPU medida | 8,96 GB (vs 8,97 GB de UD-IQ1_S) | 14,30 GB (vs 14,31 GB de UD-IQ2_M) | 19,56 GB (vs 19,56 GB de UD-IQ4_XS) |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: 9,9 GiB con el archivo de 9,7 GB, 15,1 GiB con el de 15 GB y 20,0 GiB con el de 20 GB.
- GPU recomendadas: RTX 3080 (10 GB) con el archivo de 9,7 GB y contexto de 16K moviendo las cuatro ultimas capas de expertos a CPU; GPU de 16 GB con el archivo de 15 GB; GPU de 24 GB con el archivo de 20 GB.
- Macs: 16 GB con el archivo de 9,7 GB (unos 9,4 de 10,7 GiB), 24 GB con el de 15 GB (14,4 de 16 GiB) y 32 GB con el de 20 GB (unos 19,3 de 21,3 GiB).
- Cabe en GPU de consumo: si, en RTX 3080, GPUs de 16 GB y de 24 GB, y en Apple Silicon de 16, 24 y 32 GB.
- Despliegue: llama.cpp con soporte de Qwen4 (build b12973 o posterior) mediante `llama-server`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Ajustes de memoria: mover los expertos de las cuatro ultimas capas a CPU con `-ot` ahorra 0,8 GiB (archivo de 9,7 GB) o 1,2 GiB (archivo de 15 GB); bajar a 16K ahorra 0,4 GiB; una cache KV `q8_0` con `-fa on -ctk q8_0 -ctv q8_0` ahorra unos 340 MiB a 32K.
- Latencia y throughput: no disponibles. El autor advierte de que las primeras peticiones son mas lentas mientras el sistema cachea filas de la tabla desde el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B DMix (esta publicacion) | 35B MoE, 3B activos + tabla 20B | 32K | Referencia: 2,7-3,6 % menos divergencia KL que Unsloth a igual memoria | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B UD (Unsloth) | 35B MoE, 3B activos + tabla 20B | 32K | Punto de comparacion del autor; misma memoria de GPU | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini (Me-Daniel, 8,9 GB) | no disponible | no disponible | Alternativa recomendada por el autor para Macs de 16 GB | no disponible | GGUF en Hugging Face |
| MiniCPM5-15B-A2.5B (Me-Daniel, 8,1 GB) | 15B MoE, 2,5B activos | 32K | Alternativa recomendada para GPUs de 10 GB | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- El archivo de 9,7 GB degrada la calidad de forma notable: se aleja unas 2,6 veces mas del original que el de 15 GB y baja HumanEval del 96 % al 90 %.
- La tabla de n-gramas ocupa 11,5 GB en disco y se lee desde el SSD; las primeras peticiones son mas lentas hasta que el sistema la cachea, y `--no-mmap` la cargaria entera en RAM.
- En GPUs de 10 GB el modelo no cabe a 32K con pantalla activa; requiere contexto de 16K y mover expertos a CPU, lo que ralentiza la inferencia en una medida no cuantificada por el autor.
- En Macs, macOS limita por defecto la memoria asignada a la GPU; ampliarla con `sysctl iogpu.wired_limit_mb` es temporal hasta el siguiente reinicio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- Requiere una build de llama.cpp con soporte de Qwen4 (b12973 o posterior); versiones anteriores no cargaran el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Inkling 2 Mini Metal GGUF: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- MiniCPM5-15B-A2.5B 8GB GGUF: https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
