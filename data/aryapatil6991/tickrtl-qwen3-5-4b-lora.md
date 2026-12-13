# aryapatil6991/TickRTL-Qwen3.5-4B-LoRA

## Resumen

TickRTL-Qwen3.5-4B-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario aryapatil6991 en el marco del reto "Adaptive Intelligence Challenge" organizado por HackCulture y Adaption. Su objetivo es especializar un modelo de lenguaje de 4.000 millones de parametros en la generacion de Verilog sintetizable que cumpla un contrato de latencia de ciclo explicito: latencia exacta L, pulsos valid de un solo ciclo, initiation interval (II) igual a 1 y reset sincrono activo en bajo. Este tipo de especificacion es habitual en el diseno de FPGA de baja latencia para mercados financieros y sistemas de alta frecuencia de negociacion.

El adaptador se entrena sobre el dataset TickRTL, compuesto por 1.887 filas: 1.009 filas semilla verificadas y 878 completaciones reescritas mediante la tecnica Adaptive Data de Adaption que seguian pasando los testbenches originales. El entrenamiento se realiza con SFT y LoRA (r=32, alpha=64, dropout 0.05, todas las proyecciones lineales) durante dos iteraciones en la plataforma AutoScientist.

La relevancia del modelo radica en que aborda un nicho muy concreto: el paso de especificacion en lenguaje natural a RTL con restricciones temporales estrictas, un problema donde los modelos generalistas fallan sistematicamente. Los resultados publicados muestran mejoras claras en tasa de compilacion, aunque las ganancias en correccion funcional fuera de la distribucion de entrenamiento son limitadas y no estadisticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3.5-4B) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA con r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. La especializacion se consigue mediante LoRA con rango 32, alpha 64 y dropout 0.05 aplicado a todas las proyecciones lineales del modelo base. El adaptador del repositorio ha sido reindexado para cargarse sobre la clase de modelo solo texto (`AutoModelForCausalLM`), lo que simplifica su uso con Transformers y PEFT.

El entrenamiento se realizo en la plataforma Adaption AutoScientist con supervision fina (SFT) durante dos iteraciones. El dataset consta de 1.887 filas: 1.009 filas semilla verificadas y 878 completaciones reescritas por Adaptive Data que superaron los testbenches originales (de las 1.009 reescritas, 131 fallaron y se descartaron). El mejor checkpoint alcanzo un win rate de 0,8778 segun el juez head-to-head propio de Adaption, metrica que no equivale a los benchmarks publicados. La evaluacion se realiza con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generacion de Verilog sintetizable a partir de especificaciones en lenguaje natural con contratos de latencia de ciclo explicito.
- Implementacion de disenos con latencia exacta L, pulsos valid de un solo ciclo, II = 1 y reset sincrono activo en bajo.
- Cobertura de ocho familias de diseno presentes en la distribucion de entrenamiento, con capacidad de generalizar a combinaciones de parametros no vistas.
- Generacion de codigo RTL orientado a FPGA en contextos de baja latencia y alta frecuencia de negociacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se centra en especificaciones tecnicas en ingles.
- No dispone de modo thinking activado en la evaluacion (se desactiva explicitamente).

## Casos de uso

- Generacion de modulos RTL para bloques de procesamiento de baja latencia: el adaptador produce Verilog con contratos temporales explicitos, adecuado para prototipado rapido de componentes como contadores, FIFOs o arbitros con latencia fija.
- Asistencia en diseno de FPGA para sistemas financieros: dado un contrato de latencia y una especificacion funcional, el modelo genera un esqueleto de modulo que el ingeniero puede revisar, simular y sintetizar.
- Aceleracion de iteraciones en verificacion: al generar codigo que compila con mayor frecuencia (83,0% en el conjunto retenido frente al 7,5% del base), reduce el tiempo dedicado a corregir errores de sintaxis antes de la simulacion.
- Educacion y formacion en diseno digital: util para generar ejemplos de RTL con restricciones temporales que sirvan como material didactico, siempre con verificacion posterior.
- Generacion de testbenches y estimulos: aunque no es su objetivo principal, el modelo puede producir estructuras de verificacion a partir de especificaciones, que luego se validan manualmente.
- Prototipado de decodificadores de protocolos simplificados: las tareas inspiradas en ITCH permiten generar esqueletos de decodificadores con temporizacion controlada, utiles como punto de partida en entornos de investigacion.
- Exploracion de variantes de diseno: el modelo puede generar multiples implementaciones de un mismo contrato de latencia para comparar area y temporizacion tras sintesis.

## Benchmarks y rendimiento

| Evaluacion (mismo modelo base, mismos prompts, 1 muestra por tarea, max 1536 tokens nuevos, temperatura 0.7) | Base | TickRTL v1 |
|---|---|---|
| TickRTL held-out (53 problemas no vistos) compila | 7,5% | 83,0% |
| TickRTL held-out pasa testbench | 0 / 53 | 24 / 53 (45,3%, IC 95% 33-59%) |
| FinHardBench (33 tareas externas) compila | 15,2% | 42,4% |
| FinHardBench pasa simulacion | 0 / 33 | 1 / 33 |
| VerilogEval spec-to-rtl (152 problemas) compila | 53,9% | 70,4% |
| VerilogEval pasa | 35 / 152 (23,0%) | 38 / 152 (25,0%) |
| TickRTL-ITCH (8 tareas x 4 muestras) compila | 12,5% | 31,2% |
| TickRTL-ITCH pasa (FUNC y LATENCIA exacta) | 0 / 32 | 0 / 32 |

Nota: 4 de los 156 problemas de VerilogEval no pueden superarse ni con su solucion de referencia en el entorno del autor y se excluyen. El conjunto held-out es in-distribution (combinaciones no vistas de las mismas ocho familias de diseno). Las diferencias en tasas de paso de FinHardBench y VerilogEval quedan dentro de los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros en FP16 requiere aproximadamente 8 GB de VRAM; con cuantizacion de 8 bits, unos 4-5 GB; con 4 bits, unos 2,5-3 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en FP16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizacion de 8 bits; GPUs consumer con 8 GB o mas para cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion, y en tarjetas de 16 GB o mas en FP16.
- Opciones de despliegue: Transformers con PEFT (metodo documentado por el autor), vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickRTL-Qwen3.5-4B-LoRA | 4.000 M (base) + LoRA | no disponible | Verilog con contrato de latencia | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4.000 M | no disponible | Proposito general | no disponible | Hugging Face |
| Alternativas especializadas en Verilog | no disponible | no disponible | Generacion RTL general | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de otros adaptadores especializados en Verilog con contrato de latencia que permitan una comparacion directa en la informacion proporcionada.

## Limitaciones y advertencias

- Solo para uso en investigacion; el RTL generado debe verificarse siempre mediante simulacion y sintesis.
- El modelo puede producir hardware plausible pero funcionalmente incorrecto.
- Las ganancias en tasas de paso fuera de la distribucion de entrenamiento (FinHardBench, VerilogEval) no son estadisticamente significativas.
- El modelo no ha aprendido a construir disenos grandes como libros de ordenes o decodificadores ITCH con temporizacion exacta (0 / 32 en TickRTL-ITCH).
- Las tareas inspiradas en ITCH usan disenos simplificados y no son conformes al protocolo.
- El conjunto held-out es in-distribution, por lo que mide el aprendizaje del estilo de contrato de latencia, no la capacidad general de RTL.
- La evaluacion usa una sola muestra por tarea, lo que introduce ruido en las metricas.
- La ablacion con datos originales no es una comparacion de computo equivalente: AutoScientist detuvo esa ejecucion tras una iteracion.
- Sesgos conocidos: no documentados.
- Restricciones de licencia para uso comercial: no disponibles; la licencia del modelo no esta especificada.
- Riesgo de alucinacion: alto en dominios fuera de la distribucion de entrenamiento, dado que el modelo base es de proposito general y la especializacion es acotada.
- Limitaciones de contexto e idioma: no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryapatil6991/TickRTL-Qwen3.5-4B-LoRA
- Dataset TickRTL: https://huggingface.co/datasets/aryapatil6991/tickrtl-latency-contracts
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption AutoScientist: no disponible
- Paper o blog del metodo Adaptive Data: no disponible
