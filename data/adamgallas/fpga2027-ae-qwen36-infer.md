# adamgallas/fpga2027-ae-qwen36-infer

## Resumen

`adamgallas/fpga2027-ae-qwen36-infer` es un paquete de despliegue que permite ejecutar el modelo MoE Qwen3.6-35B-A3B cuantizado a INT4 (GPTQ) sobre una FPGA AMD/Xilinx Alveo U250, sin GPU. El autor es `adamgallas` y el modelo base es `Qwen/Qwen3.6-35B-A3B`, de Qwen (Alibaba). El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino dos ficheros binarios de 9,12 GiB cada uno que reparten los pesos entre los dos bancos DDR4 de la tarjeta, además de un bitstream, un checkpoint enrutado y un programa host estático para x86-64.

La relevancia del proyecto es de tipo experimental e investigación: demuestra la inferencia de un modelo de 35B parámetros totales (MoE) en una única FPGA de gama alta, con un rendimiento medido de aproximadamente 19 tokens/s en decodificación y 80 tokens/s en prefill a 300 MHz y cuatro lanes PCIe. Es un artefacto muy especializado, orientado a validar una arquitectura de aceleración, no a un uso general en producción.

El diseño reemplaza por completo el dispositivo: no es una aplicación XRT, no hay xclbin y `xbutil` no detecta la tarjeta. El bitstream se carga por JTAG y el host se comunica mediante un endpoint XDMA propio con dos controladores DDR4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen3.6-35B-A3B; acelerador propio sobre FPGA Alveo U250 (xcu250-figd2104-2L-e) |
| Parametros totales | 35B (heredados del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | A3B segun el nombre del modelo base; cifra exacta no disponible |
| Longitud de contexto | 8192 tokens (prompt + salida deben caber en ese limite) |
| Tipos de cuantizacion | INT4 con GPTQ |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-see-license-file` (ver fichero LICENSE del repositorio) |
| Formato de pesos | Binarios propietarios `qwen36_ddr0.bin` y `qwen36_ddr1.bin` (9,12 GiB cada uno tras unir las partes), mas vocabulario `qwen36.tok` (11 MB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y un subconjunto activo por token (la nomenclatura A3B sugiere del orden de 3B parámetros activos, aunque la cifra exacta no está disponible en la información proporcionada). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la model card del modelo base, no incluida aquí.

La innovación técnica de este repositorio está en el lado del despliegue, no en el entrenamiento. El autor sustituye toda la lógica del dispositivo por un endpoint XDMA propio, dos controladores DDR4 y el núcleo acelerador, de modo que la FPGA deja de exponer la plataforma estándar de Xilinx. Los pesos se reparten por paridad de bytes entre los dos bancos de memoria de la tarjeta (bytes pares a DDR0, impares a DDR1), lo que obliga a mantener ambos ficheros correctamente emparejados. El bitstream opera a 300 MHz con cuatro lanes PCIe fijos. El paquete incluye además un checkpoint enrutado para la U250 (`u250.dcp`) y una versión del mismo diseño enrutada para una ZU3EG (`zu3eg.dcp`) a efectos comparativos.

## Capacidades

- Generación de texto autoregresiva en modo prompt único o interactivo (una línea por prompt, `quit` para salir).
- Razonamiento y respuesta a preguntas generales de conocimiento (el self-test incluido verifica "What is the capital of France?").
- Generación de código: el autor propone como prompt de ejemplo una función Python que compruebe si una cadena es palíndromo.
- Explicaciones técnicas y resúmenes de pasajes largos (hay un ejemplo de resumen de un texto sobre FPGAs).
- Modo de razonamiento opcional mediante la bandera `--thinking`, que conserva el bloque de etiquetas think de la salida.
- Control del número de tokens generados por turno con `--max-new`.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües verificadas.

## Casos de uso

- Investigación en aceleración hardware: validar el rendimiento de un MoE de 35B sobre una FPGA Alveo U250 con un presupuesto de potencia y sin GPU, midiendo tokens/s reales frente a la simulación a nivel de ciclo del autor (15.526.827 ciclos por token decodificado, 51,76 ms, 19,3 tokens/s).
- Demostración académica de partición de pesos entre bancos DDR: el esquema de separación por paridad de bytes entre DDR0 y DDR1 sirve como caso de estudio de gestión de memoria en aceleradores de inferencia.
- Evaluación de cuantización INT4/GPTQ en hardware no convencional: comparar la calidad de las respuestas del modelo cuantizado en FPGA frente a implementaciones en GPU, usando el self-test de cinco prompts fijos como control de regresión.
- Prototipado de asistentes de texto en entornos con restricciones de GPU: el modelo puede responder preguntas de conocimiento general, explicar conceptos técnicos y resumir pasajes de hasta 8192 tokens en un host x86-64 con una única tarjeta FPGA.
- Generación de código en un flujo de desarrollo interno: con `--max-new` ajustable y modo interactivo, se pueden generar funciones cortas (por ejemplo, utilidades Python) sin depender de una GPU dedicada.
- Banco de pruebas para comparar rutados: el repositorio incluye el diseño enrutado para ZU3EG además del de U250, lo que permite estudiar el compromiso entre recursos, frecuencia y rendimiento en dos plataformas.
- Formación y docencia: el procedimiento completo (carga por JTAG, rescan del bus PCI, driver XDMA, self-test) es un ejemplo práctico de puesta en marcha de un acelerador PCIe personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de inferencia en hardware:

| Metrica | Valor |
|---|---|
| Frecuencia de operacion | 300 MHz |
| Lanes PCIe | 4 (fijos en el bitstream) |
| Decodificacion | ~19 tokens/s |
| Prefill | ~80 tokens/s |
| Simulacion a nivel de ciclo | 15.526.827 ciclos/token decodificado = 51,76 ms = 19,3 tokens/s |
| Carga inicial de pesos | 20 GB a DDR en el primer arranque |

## Requisitos de hardware

- Tarjeta FPGA AMD/Xilinx Alveo U250 (dispositivo `xcu250-figd2104-2L-e`) con cable JTAG.
- Host x86-64 con Linux y privilegios de root.
- Vivado en la máquina que tenga el cable JTAG, solo para cargar el bitstream (`program.tcl` requiere `bit_file.tcl` en el mismo directorio).
- Driver XDMA de Xilinx (`dma_ip_drivers`), probado contra el commit `a918c519`; nodos esperados `/dev/xdma0_user`, `/dev/xdma0_h2c_0` y `/dev/xdma0_c2h_0`; ID PCI `10EE:903F`.
- Unos 20 GB de disco para los pesos unidos; el repositorio ocupa 20,1 GB en total.
- No cabe en GPU de consumo: el diseño prescinde por completo de GPU.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el único runtime es el binario estático `qwen_pcie` (1,1 MB) más el bitstream `system_wrapper.bit` (108 MB).
- Latencia y throughput estimados: ~19 tokens/s en decodificación y ~80 tokens/s en prefill; el primer arranque es lento por la carga de 20 GB en DDR, que se puede omitir en ejecuciones posteriores con `--no-load` siempre que la tarjeta no se haya reprogramado ni apagado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen3.6-35B-A3B ni de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo:

| Aspecto | fpga2027-ae-qwen36-infer | Modelo base Qwen3.6-35B-A3B en GPU | Alternativas MoE de ~35B |
|---|---|---|---|
| Parametros totales | 35B | 35B | No disponible |
| Contexto | 8192 tokens | No disponible | No disponible |
| Cuantizacion | INT4 GPTQ | Variable (FP16/BF16/INT4) | Variable |
| Hardware | Alveo U250 (FPGA) | GPU | GPU |
| Rendimiento | ~19 tok/s decodificacion | No disponible | No disponible |
| Licencia | `other` / `mixed-see-license-file` | No disponible | No disponible |
| Formato de pesos | Binarios propietarios | safetensors/GGUF probablemente | Variable |

## Limitaciones y advertencias

- Licencia `other` con nombre `mixed-see-license-file`: hay que revisar el fichero LICENSE del repositorio antes de cualquier uso, y en particular antes de un uso comercial.
- El repositorio no contiene pesos en formatos estándar; no es directamente utilizable con herramientas habituales de inferencia y requiere el flujo específico de JTAG, XDMA y el binario `qwen_pcie`.
- Los dos ficheros `.bin` deben corresponder al mismo modelo y a sus bancos de memoria correctos: intercambiarlos no produce ningún error, solo respuestas incorrectas. Lo mismo ocurre con una imagen mal cargada. Es obligatorio verificar con `sha256sum -c SHA256SUMS` (o `SHA256SUMS.parts` antes de unir las partes).
- El self-test compara cinco prompts fijos contra una tabla compilada en el binario; cuatro de ellos imprimen `close` en lugar de fallar cuando la diferencia está dentro del margen de error conocido. Solo `FAULT` indica un fallo real.
- El contexto efectivo está limitado a 8192 tokens sumando prompt y salida.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura de idiomas del modelo base en la documentación disponible; se recomienda consultar la model card de Qwen3.6-35B-A3B.
- El diseño no usa QSPI flash y no debe hacerse un power cycle tras cargar el bitstream: se pierde la configuración y hay que repetir el proceso.
- El procedimiento requiere root, rescan del bus PCI (`echo 1 | sudo tee /sys/bus/pci/rescan`) y, si el ID PCI no aparece en la tabla del driver, recompilar `xdma_mod.c`.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de mantenimiento continuado ni de soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adamgallas/fpga2027-ae-qwen36-infer
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Driver XDMA de Xilinx: repositorio `dma_ip_drivers` (commit de referencia `a918c519`), enlace no disponible en la información proporcionada.
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
