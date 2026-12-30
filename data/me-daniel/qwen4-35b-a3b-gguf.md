# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Me-Daniel/Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, desarrollado por Qwen y redistribuido en formato cuantizado por el usuario Me-Daniel. El paquete lo prepara para ejecutarse en llama.cpp sobre GPUs de consumo y Macs con Apple Silicon, cubriendo desde equipos con 10 GB de VRAM hasta configuraciones de 32 GB de memoria unificada.

La particularidad de esta cuantizacion es la estrategia DMix ("mixed by measured drift"), que combina tensores ya ajustados por Unsloth con una reasignacion de bits hacia las capas donde el error medido es mayor. Segun la model card, cada una de las cinco variantes iguala el consumo de memoria de su equivalente de Unsloth y queda entre un 2,7 % y un 3,6 % mas cerca del modelo original en texto retenido.

El modelo base incorpora ademas una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee directamente desde el SSD, de modo que no consume VRAM, y soporte multimodal de imagen-texto mediante un proyector `mmproj` de 0,6 GB. El modelo pesa 56.376.690.560 parametros segun los metadatos del Hub, el repositorio ocupa 157,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: una capa de atencion dispersa cada cuatro, el resto atencion lineal |
| Parametros totales | 35.000 millones (56.376.690.560 segun metadatos del Hub, incluyendo la tabla de n-gramas de 20.000 millones) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | Hasta 32K en la mayoria de configuraciones; 64K con cuantizaciones y ajustes especificos (documentado para 12,9 GB en GPU de 16 GB) |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_XXS (11,9 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); llaves KV q8_0; proyector mmproj Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35.000 millones de parametros con 3.000 millones activos por token. La arquitectura combina capas de atencion lineal con una capa de atencion dispersa cada cuatro (40 capas en total segun la model card), diseno que reduce el coste de contexto largo frente a un transformer denso. Ademas incluye una tabla de n-gramas de 20.000 millones de parametros (11,5 GB) que llama.cpp carga desde el SSD y consulta sin ocupar memoria de GPU; el token embedding (0,5 GB) permanece en memoria de CPU.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion disponible. La cuantizacion, en cambio, esta documentada: se parte de los tensores ajustados por Unsloth y se redistribuyen los bits con la tecnica DMix, guiada por la deriva medida frente al modelo original. El repositorio separa los pesos en dos archivos por tamano (pesos de GPU y tabla de n-gramas identica en todas las variantes), mas un tercer archivo `mmproj-Qwen4-35B-A3B-Q8_0.gguf` de 0,6 GB para imagenes.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking) activado por defecto, con muestreo recomendado de temperatura 1.0, top-p 0.95 y top-k 20.
- Comprension de imagenes: fotos, capturas de pantalla y graficos mediante el proyector multimodal; el servidor llama.cpp lo carga automaticamente con `-hf`.
- Razonamiento multi-paso y uso en agentes, con soporte de plantillas Jinja (`--jinja`).
- Decodificacion especulativa mediante MTP drafting (`--spec-type draft-mtp`).
- Ejecucion hibrida CPU/GPU y offload parcial de capas de expertos a RAM del sistema.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil con Apple Silicon: las variantes de 9,7 y 15 GB caben en Macs de 16 y 24 GB respectivamente, permitiendo un asistente conversacional offline con modo de razonamiento y 32K de contexto.
- Analisis de documentos e imagenes en local: el proyector mmproj permite enviar capturas de pantalla, graficos o fotos a `llama-server` y preguntar sobre ellas sin salir del equipo, con un sobrecoste de unos 0,9 GiB de memoria.
- Atencion al cliente con contexto largo: la ventana de 32K y el coste reducido de la atencion lineal (tres de cada cuatro capas) hacen viable mantener conversaciones multi-turno largas en una GPU de 16 GB.
- Generacion de codigo en equipos de desarrollo: la decodificacion especulativa MTP acelera la generacion sobre una base MoE de solo 3.000 millones de parametros activos, adecuada para asistentes de programacion en local.
- Prototipado e investigacion de MoE: el formato GGUF y la separacion entre tabla de n-gramas y pesos permiten estudiar el efecto de la cuantizacion en modelos MoE grandes con hardware modesto.
- Servidor de inferencia interno: `llama-server` expone una API compatible con endpoints y permite compartir un unico modelo entre varias herramientas de un equipo, con ajuste fino del contexto (16K o 32K) segun la VRAM disponible.
- Despliegue en Mac de 24 GB con contexto extendido: la variante de 12,9 GB deja unos 12,4 GiB de 16 GiB ocupados, con margen para contexto adicional.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos comparativos son de fidelidad de cuantizacion frente a Unsloth, medidos como proximidad al modelo original en texto retenido:

| Variante | Tamano | Mejora frente a Unsloth (UD-) | Referencia |
|---|---|---|---|
| DMix-IQ1_S | 9,7 GB | 3,2 % | UD-IQ1_S |
| DMix-IQ2_XXS | 11,9 GB | 3,2 % | UD-IQ2_XXS |
| DMix-IQ2_XS | 12,9 GB | 3,2 % | UD-IQ2_XS |
| DMix-IQ2_M | 15 GB | 3,6 % | UD-IQ2_M |
| DMix-IQ4_XS | 20 GB | 2,7 % | UD-IQ4_XS |

Dato de rendimiento medido segun la model card: con la variante de 11,9 GB en el archivo de 12 GB y las ultimas cuatro capas de expertos en CPU, la generacion cae de 135 a 18 tokens/s a 32K de contexto (medido en una L40S).

## Requisitos de hardware

- VRAM estimada (texto, 32K de contexto, pesos + KV cache + buffers): 9,9 GiB con 9,7 GB (justo para 10 GB con pantalla; 9,2 GiB a 16K con KV q8_0), 11,3 GiB con 11,9 GB en 12 GB a 16K, 13,1 GiB con 12,9 GB en 16 GB (13,9 GiB a 64K), 15,1 GiB con 15 GB en 16 GB, 20,0 GiB con 20 GB en 24 GB.
- Sumar unos 0,9 GiB si se usa el lector de imagenes; el proyector puede mantenerse en CPU con `--no-mmproj-offload` o desactivarse con `--no-mmproj`.
- GPUs recomendadas por variante: RTX 3080 (10 GB) con IQ1_S; RTX 3060 12 GB y RTX 4070 con IQ2_XXS; GPU de 16 GB con IQ2_XS o IQ2_M; GPU de 24 GB con IQ4_XS.
- Macs: 16 GB unificados con IQ1_S, 24 GB con IQ2_M o IQ2_XS (mas contexto), 32 GB con IQ4_XS. En Mac la GPU recibe solo parte de la memoria por defecto.
- Despliegue: llama.cpp con soporte Qwen4 (build b12973 o posterior) mediante `llama-server -hf`; se apoya en `-ngl 99`, `-fa on`, KV cache `-ctk q8_0 -ctv q8_0`, `--jinja` y MTP drafting con `--spec-type draft-mtp`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 135 tokens/s con las capas completas en GPU frente a 18 tokens/s con cuatro capas de expertos en CPU (L40S, 32K). No disponible para otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Me-Daniel/Qwen4-35B-A3B-GGUF | 35B MoE (3B activos) | 32K-64K | 2,7-3,6 % mas cerca del original que Unsloth en texto retenido | Apache 2.0 | GGUF en Hugging Face, 38.369 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (3B activos) | 32K-64K | Referencia base de la comparativa | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | 32K-64K | Modelo original | Apache 2.0 | Pesos completos en Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria fuera del ecosistema Qwen4.

## Limitaciones y advertencias

- Las cuantizaciones IQ1_S e IQ2_XXS son agresivas y pueden degradar el razonamiento y la coherencia en comparacion con el modelo original; la propia model card recomienda IQ4_XS cuando la memoria lo permite.
- El uso de imagenes requiere unos 0,9 GiB adicionales; en configuraciones "justas" (9,7 GB en 10 GB o 15 GB en 16 GB) es necesario desactivarlas con `--no-mmproj`.
- El offload de capas de expertos a CPU reduce drasticamente la velocidad (de 135 a 18 tokens/s en la medicion citada); debe huirse de el en produccion interactiva.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; el modelo base es de Qwen y la cuantizacion de Me-Daniel.
- La tabla de n-gramas (archivo de 11,5 GB) se lee desde SSD: un disco lento puede afectar el tiempo de primera carga y el rendimiento en frio.
- Requiere llama.cpp con soporte Qwen4 (b12973 o posterior); versiones anteriores no cargaran el formato.
- El modelo base es reciente (creado el 4 de diciembre de 2026) y la documentacion de entrenamiento es escasa, lo que limita la evaluacion independiente de riesgos.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
