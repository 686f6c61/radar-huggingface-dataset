# aryapatil6991/TickRTL-Qwen3.5-4B-LoRA

## Resumen

TickRTL-Qwen3.5-4B-LoRA es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario aryapatil6991 en el marco del HackCulture x Adaption "Adaptive Intelligence Challenge". Su proposito es especializar al modelo en la generacion de Verilog sintetizable que cumpla un contrato de latencia de ciclos explicito (latencia exacta L, pulsos valid de un ciclo, II = 1, reset sincrono activo a baja), un tipo de especificacion habitual en diseno de FPGA de baja latencia para aplicaciones financieras.

El adaptador se entrena con SFT mediante LoRA (r=32, alpha=64, dropout 0.05 sobre todas las proyecciones lineales) usando la plataforma Adaption AutoScientist, con un dataset de 1.887 filas (1.009 semillas verificadas mas 878 reescrituras de datos adaptativos que seguian pasando los testbenches originales). El repositorio pesa 0,2 GB y solo contiene los pesos del adaptador, no los del modelo base.

Es relevante ahora porque demuestra un caso de especializacion vertical sobre un modelo de 4B parametros con mejoras medidas en tasa de compilacion (de 7,5% a 83,0% en el conjunto held-out) y en correccion funcional sobre la distribucion de entrenamiento (de 0/53 a 24/53), aunque sin mejoras demostradas fuera de dominio. Se trata de un artefacto de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (base Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (adaptador LoRA; r=32, alpha=64) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de la familia Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); existe version completa fusionada en otro repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder de 4B parametros. El LoRA tiene rango 32, alpha 64, dropout 0,05 y se inserta en todas las proyecciones lineales del modelo base. El entrenamiento se realizo con SFT en la plataforma Adaption AutoScientist durante 2 iteraciones, alcanzando un win rate de mejor checkpoint de 0,8778 segun el juez head-to-head propio de Adaption (no es una metrica de benchmark externa).

Los datos provienen del dataset aryapatil6991/tickrtl-latency-contracts: 1.887 filas compuestas por 1.009 semillas verificadas y 878 reescrituras de datos adaptativos que seguian pasando los testbenches originales (de 1.009 reescrituras, 131 fallaron y se descartaron). Se realizo una ablacion entrenando un segundo adaptador solo con las 1.009 filas originales sin reescribir: AutoScientist detuvo esa ejecucion tras una iteracion (win rate 0,56 frente a 0,88 de la v1), alcanzando 26,4% de compilacion y 0/53 en el held-out; los autores advierten que no es una comparacion de computo equivalente y no atribuyen toda la diferencia a los datos reescritos.

Como innovacion tecnica, el adaptador fue reindexado para cargarse sobre la clase de modelo solo texto (AutoModelForCausalLM). El prompt de uso sigue el formato del dataset: una linea estilo system mas "Implement the following hardware design in Verilog:" mas la especificacion, con el modo thinking desactivado (enable_thinking=False) tal como en la evaluacion.

## Capacidades

- Generacion de Verilog sintetizable bajo contrato de latencia de ciclos explicito (latencia exacta L, pulsos valid de un ciclo, II = 1, reset sincrono activo a baja).
- Generacion de codigo RTL para familias de diseno de baja latencia inspiradas en FPGA financiera.
- Razonamiento sobre especificaciones de hardware y restricciones temporales.
- Generacion de texto general heredada del modelo base Qwen3.5-4B (no evaluada en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: el modelo base lo soporta, pero la evaluacion del adaptador lo desactiva (enable_thinking=False).

## Casos de uso

- Generacion de bloques RTL con latencia fija para pipelines de trading de baja latencia: el adaptador esta entrenado para producir modulos con latencia exacta L e II = 1, lo que encaja con etapas de procesamiento de ticks en FPGA donde cada ciclo cuenta.
- Prototipado rapido de modulos Verilog a partir de especificaciones textuales: el modelo genera codigo sintetizable que el ingeniero puede simular y refinar, reduciendo el tiempo inicial de escritura de boilerplate RTL.
- Asistencia en diseno de decodificadores y filtros de datos de mercado: aunque el modelo no aprende disenos grandes (ordenes, decodificadores ITCH con temporizacion exacta), puede servir como punto de partida para modulos pequenos con contratos de latencia.
- Generacion de testbenches y verificacion preliminar: el modelo puede producir codigo RTL que despues se valida con testbenches; la propia model card insiste en simular y sintetizar siempre la salida.
- Educacion e investigacion en diseno digital: util para explorar estilos de codificacion RTL con restricciones temporales explicitas y comparar con soluciones de referencia.
- Evaluacion de tecnicas de especializacion LoRA: el repositorio incluye codigo, generadores y herramientas de evaluacion en GitHub, lo que permite reproducir el pipeline de entrenamiento y evaluacion con AutoScientist.
- Integracion en pipelines de generacion de codigo hardware con verificacion automatica: el adaptador puede insertarse en un flujo donde la salida se pasa por simulador y sintetizador antes de aceptarse.

## Benchmarks y rendimiento

Evaluacion con el mismo modelo base, mismos prompts, 1 muestra por tarea, max 1536 tokens nuevos, temperatura 0,7:

| Evaluacion | Base | TickRTL v1 |
|---|---|---|
| TickRTL held-out (53 problemas no vistos) compila | 7,5% | 83,0% |
| TickRTL held-out pasa testbench | 0/53 | 24/53 (45,3%, IC 95% 33-59%) |
| FinHardBench (33 tareas externas) compila | 15,2% | 42,4% |
| FinHardBench pasa simulacion | 0/33 | 1/33 |
| VerilogEval spec-to-rtl (152 problemas) compila | 53,9% | 70,4% |
| VerilogEval pasa | 35/152 (23,0%) | 38/152 (25,0%) |
| TickRTL-ITCH (8 tareas x 4 muestras) compila | 12,5% | 31,2% |
| TickRTL-ITCH pasa (FUNC y LATENCY exacta) | 0/32 | 0/32 |

Notas de la model card: 4 de los 156 problemas de VerilogEval no pueden superarse ni con su solucion de referencia en su entorno y se excluyen. Las diferencias en tasas de paso de FinHardBench y VerilogEval estan dentro de los intervalos de confianza. El conjunto held-out es in-distribution (combinaciones de parametros no vistas de las mismas 8 familias de diseno). Una muestra por tarea, por lo que las cifras son ruidosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (el modelo base es de 4B parametros; el adaptador LoRA anade un 0,2 GB).
- Opciones de despliegue: el ejemplo de la model card usa transformers con AutoModelForCausalLM y peft (PeftModel.from_pretrained); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La model card solo compara el adaptador TickRTL v1 con su propio modelo base Qwen/Qwen3.5-4B en las mismas condiciones de evaluacion (ver tabla de benchmarks).

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card declara explicitamente "Research use only".
- El RTL generado debe verificarse siempre: el modelo puede producir hardware plausible pero incorrecto.
- No hay mejora demostrada en tasas de paso externas: las diferencias en FinHardBench y VerilogEval estan dentro de los intervalos de confianza.
- El modelo no aprendio a construir disenos grandes (order books, decodificadores ITCH con temporizacion exacta).
- El conjunto held-out es in-distribution: mide el aprendizaje del estilo de contrato de latencia, no la habilidad RTL general.
- Las tareas inspiradas en ITCH usan disenos simplificados y no son conformes al protocolo.
- Evaluacion con una sola muestra por tarea: cifras ruidosas.
- La ablacion con datos originales no es una comparacion de computo equivalente, por lo que no se puede atribuir toda la mejora a los datos reescritos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: alto en el dominio de codigo RTL, segun la advertencia del autor de verificar siempre la salida.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, pero el autor restringe el uso a investigacion; conviene revisar los terminos del modelo base Qwen3.5-4B antes de cualquier uso comercial.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/aryapatil6991/TickRTL-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/aryapatil6991/tickrtl-latency-contracts
- Codigo, generadores y herramientas de evaluacion: https://github.com/AryaPatil6991/tickrtl
- Copia en Kaggle del modelo: https://www.kaggle.com/models/aryapatil0110/tickrtl-qwen3-5-4b-lora
- Copia en Kaggle del dataset: https://www.kaggle.com/datasets/aryapatil0110/tickrtl-latency-contracts
- Pesos completos fusionados (sin modelo base): https://huggingface.co/aryapatil6991/TickRTL-Qwen3.5-4B
- Variacion fusionada en Kaggle (merged-fp16): https://www.kaggle.com/models/aryapatil0110/tickrtl-qwen3-5-4b-lora
