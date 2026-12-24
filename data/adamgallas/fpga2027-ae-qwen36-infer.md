# adamgallas/fpga2027-ae-qwen36-infer

## Resumen
fpga2027-ae-qwen36-infer es un proyecto unico en su tipo: una implementacion de inferencia del modelo Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts (MoE) de 35.000 millones de parametros, ejecutandose integramente sobre una tarjeta FPGA AMD/Xilinx Alveo U250, sin ninguna GPU. El desarrollo corre a cargo del usuario adamgallas y se publica en Hugging Face como un paquete completo de bitstream, checkpoint de diseno enrutado, programa host y pesos cuantizados a INT4 mediante GPTQ. El problema que resuelve es demostrar que un modelo MoE grande puede residir en la memoria DDR4 on-board de una FPGA y generar tokens con el host actuando solo como emisor de prompts y receptor de tokens.

La relevancia del proyecto es tecnica y experimental: sustituye por completo el dispositivo FPGA con un endpoint XDMA propio, dos controladores DDR4 y el nucleo acelerador, eliminando la necesidad de xclbin y de XRT. Los pesos (9,12 GiB por banco, 18,24 GiB en total) se distribuyen en dos canales de memoria de la tarjeta. El contexto practico requerido para cada turno es de 8192 tokens (prompt mas salida), y el reloj de operacion esta fijado en 300 MHz con cuatro lanes PCIe.

Se trata de un artefacto orientado a investigacion y experimentacion con FPGA, no de un modelo pensado para despliegue general en produccion: requiere una U250 fisica, cable JTAG, host Linux x86-64 con root, Vivado para cargar el bitstream y el driver XDMA de Xilinx. La publicacion es muy reciente (diciembre de 2026) y no registra descargas ni likes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen/Qwen3.6-35B-A3B) |
| Parametros activos | no disponible (el nombre indica "A3B", aproximadamente 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 8192 tokens (prompt + salida por turno) |
| Tipos de cuantizacion | INT4 con GPTQ |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-see-license-file; requiere revisar LICENSE) |
| Formato de pesos | binarios propios del acelerador (qwen36_ddr0.bin y qwen36_ddr1.bin, divididos en partes de 2 GiB); vocabulario en qwen36.tok; bitstream .bit y .dcp |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.6-35B-A3B, un transformer mixto de expertos de 35.000 millones de parametros. Sobre ese modelo, el proyecto aplica cuantizacion INT4 mediante GPTQ y empaqueta los pesos en dos ficheros binarios que se reparten entre los dos bancos DDR4 de la Alveo U250 (bytes pares al banco DDR0, impares al DDR1). El acelerador reemplaza la totalidad del dispositivo FPGA: incluye un endpoint XDMA propio, dos controladores DDR4 y el nucleo de computo, de modo que la tarjeta no aparece bajo XRT y no hay xclbin. El bitstream se carga por JTAG con Vivado. El reloj de operacion es de 300 MHz y el enlace PCIe usa cuatro lanes.

No se proporcionan detalles en la informacion disponible sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla el esquema exacto de decodificacion especulativa ni innovaciones de atencion en el nucleo acelerador. El proyecto incluye un informe de recursos (resource_report.tcl) generado desde el checkpoint enrutado (u250.dcp), pero sus cifras no aparecen en la informacion proporcionada.

## Capacidades
- Generacion de texto autoregresiva sobre FPGA, con el host enviando prompts y leyendo tokens.
- Modo interactivo por lineas de prompt y modo no interactivo con --prompt y --max-new.
- Modo thinking opcional (flag --thinking) que conserva el bloque de etiquetas think del modelo base.
- Razonamiento y respuesta a preguntas generales (los ejemplos de la model card incluyen preguntas factuales, explicaciones conceptuales y resumen de pasajes).
- Generacion de codigo (la model card propone como prompt la escritura de una funcion Python que comprueba palindromos).
- Procesamiento de pasajes largos con pregunta posterior, sujeto al limite de 8192 tokens por turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion en aceleracion de IA sobre FPGA: el proyecto permite medir latencia y throughput de un MoE de 35B en la U250 y comparar contra GPU o ASIC, usando el self-test integrado (cinco prompts fijos con tabla de referencia) como verificacion de correccion.
- Validacion de cuantizacion INT4 GPTQ en hardware reconfigurable: los binarios separados por paridad de bytes permiten estudiar el efecto de la cuantizacion en la fidelidad de las respuestas comparandolas con el modelo base en GPU.
- Pruebas de concepto de despliegue sin GPU: entornos con una Alveo U250 disponible y sin aceleradores graficos pueden servir prompts y obtener tokens para tareas de generacion de texto y resumen.
- Generacion de codigo asistida en un host de desarrollo con FPGA: mediante modo interactivo se pueden lanzar peticiones de funciones Python y revisar el resultado, siempre que se respete el limite de 8192 tokens y el formato de pesos cargado en DDR.
- Experimentacion docente o de laboratorio en arquitecturas MoE: la model card incluye como prompt valido la explicacion de por que un modelo MoE activa solo algunos expertos en inferencia, util en practicas de arquitectura.
- Evaluacion de robustez de bitstreams personalizados: el self-test estricto ("The quick brown fox" -> " jumps") y los cuatro checks tolerantes ("close") sirven como banco de pruebas para detectar errores de carga (por ejemplo, intercambio de bancos DDR) que no generan errores de hardware pero si respuestas incorrectas.
- Prototipado de sistemas con host-only orchestration: el programa host estatico x86-64 (qwen_pcie) y el protocolo XDMA sirven como base para integrar el acelerador en pipelines de procesamiento por lotes en entornos de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye afirmaciones de velocidad medidas en tarjeta (300 MHz, cuatro lanes), pero las cifras detalladas no aparecen en la informacion proporcionada. El proyecto incluye un self-test integrado con cinco prompts fijos y una tabla de referencia compilada en el binario, que puede usarse como verificacion funcional, no como benchmark comparativo.

## Requisitos de hardware
- FPGA: AMD/Xilinx Alveo U250 (parte xcu250-figd2104-2L-e) con cable JTAG y, alternativamente, un diseno enrutado para ZU3EG incluido como comparacion.
- Memoria: los dos bancos DDR4 de la tarjeta albergan los pesos (9,12 GiB por banco, 18,24 GiB en total); se recomienda reservar 20 GB de disco para los ficheros de pesos.
- Host: x86-64 con Linux y privilegios root; programa host estatico qwen_pcie.
- Herramientas: Vivado (solo para cargar el bitstream por JTAG) y driver XDMA de Xilinx dma_ip_drivers (probado contra el commit a918c519); PF0 es 10EE:903F.
- GPU: no se requiere ninguna GPU; no aplica VRAM.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no usa safetensors ni GGUF y depende de un bitstream y de un programa host especificos con XDMA.
- Latencia y throughput: no disponibles en la informacion proporcionada; la carga inicial de los 20 GB en DDR es el paso lento y puede omitirse con --no-load mientras la tarjeta no se reprograme ni se apague.

## Comparativa con modelos similares
| Aspecto | fpga2027-ae-qwen36-infer | Qwen3.6-35B-A3B (modelo base) | Alternativa generica en GPU (MoE 35B INT4) |
|---|---|---|---|
| Parametros totales | 35B | 35B | 35B |
| Contexto | 8192 tokens | no disponible | no disponible |
| Cuantizacion | INT4 GPTQ en binarios propios | pesos originales | INT4 GPTQ/AWQ en safetensors |
| Hardware de ejecucion | Alveo U250, sin GPU | GPU o CPU | GPU NVIDIA/A |
| Licencia | other (mixed-see-license-file) | la del modelo base | variable |
| Disponibilidad | repositorio experimental, 0 descargas | ampliamente disponible | ampliamente disponible |
| Despliegue estandar | no (bitstream + host propio) | si (vLLM, TGI, etc.) | si |

## Limitaciones y advertencias
- No es un proyecto de produccion: requiere una U250 fisica, cable JTAG, host Linux con root, Vivado y el driver XDMA; no funciona con XRT ni con xclbin.
- La licencia es "other" con nombre "mixed-see-license-file"; hay que revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion de pesos o bitstream.
- Intercambiar los dos ficheros .bin no produce ningun error de hardware, solo respuestas incorrectas; es imprescindible verificar con sha256sum -c SHA256SUMS (o SHA256SUMS.parts antes de unir).
- Una imagen incorrecta del bitstream tampoco genera errores visibles, solo respuestas erroneas; el self-test integrado es la unica verificacion funcional.
- El limite de 8192 tokens por turno (prompt mas salida) restringe tareas de contexto largo.
- No se proporcionan datos sobre sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base.
- El diseno nunca toca la flash QSPI de la tarjeta; un ciclo de apagado borra el bitstream y obliga a recargarlo.
- El proyecto no publica benchmarks ni cifras de latencia y throughput, por lo que no es posible comparar su rendimiento real con despliegues en GPU.
- El repositorio es muy reciente (16 de diciembre de 2026) y no cuenta con descargas ni likes; la madurez y el soporte de la comunidad son minimos.

## Enlaces
- Hugging Face: https://huggingface.co/adamgallas/fpga2027-ae-qwen36-infer
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- DOI: 10.57967/hf/12496
- Driver XDMA de Xilinx (dma_ip_drivers, commit a918c519): repositorio oficial de Xilinx/AMD en GitHub
- Informe de recursos y scripts incluidos en el repositorio: program.tcl, resource_report.tcl, src/, LICENSE, SHA256SUMS, SHA256SUMS.parts
