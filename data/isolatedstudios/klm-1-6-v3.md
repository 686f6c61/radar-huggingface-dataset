# isolatedstudios/KLM-1.6-V3

## Resumen

KLM-1.6-V3 es un modelo de lenguaje de 98,98 millones de parametros desarrollado por isolatedstudios, orientado a inferencia en el borde (edge) y en equipos con recursos muy limitados. Se distribuye como cuantizaciones GGUF a partir de MinimaLabs/KLM-1.6-Chat y esta pensado para ejecutarse en CPU o en GPU NVIDIA modestas mediante un motor propio en C11 con soporte de CUDA, sin necesidad de Python ni del CUDA Toolkit.

Su propuesta tecnica se apoya en una arquitectura hibrida de 18 capas Gated DeltaNet-2 y 6 capas de atencion GQA, complementada con 5,41 millones de parametros de memoria N-gram, y una ventana de contexto nativa de 32.768 tokens segun el autor. Incorpora un sandbox de JavaScript (QuickJS) con funciones de calculo exacto y ejecucion acotada a 4 MB de RAM y 500 ms, ademas de conciencia de fecha y hora en tiempo real y soporte de tool calling.

Es relevante ahora porque demuestra que un modelo de menos de 100 millones de parametros puede ofrecer tool use, instrucciones estrictas y matematica asistida por herramientas en un espacio de 72,4 MB en cuantizacion Q4, dentro de una tendencia de modelos de razonamiento para dispositivos de 75 MB de RAM. Conviene senalar que el autor ya ha publicado una version posterior (isolatedstudios/KLM-1.6-V5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas Gated DeltaNet-2 + 6 capas GQA + 5,41 M parametros de memoria N-gram |
| Parametros totales | 98.975.308 (98,98 M) |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | 32.768 tokens (YaRN) segun la model card; por defecto 4.096 en ejecucion para mantenerse por debajo de 100 MB de RAM |
| Tipos de cuantizacion | Q4, Q8_0 y BF16 (formato GGUF) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4 de 72,4 MB, Q8_0 de 110,8 MB, BF16 de 198,8 MB); repo de 0,4 GB |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de secuencia: 18 capas de Gated DeltaNet-2, una variante de arquitectura de estado recurrente con compuertas, y 6 capas de atencion con Grouped Query Attention, a las que se suman 5,41 millones de parametros de memoria N-gram. El contexto nativo declarado es de 32.768 tokens mediante extension YaRN. El motor de inferencia es propio, escrito en C11 puro con ruta CUDA opcional, y el autor indica que el soporte en llama.cpp esta pendiente.

El entrenamiento se realizo segun la model card en una unica GPU Quadro P3200 de 6 GB junto a un i7-8850H, con SFT en BF16 y cuantizacion consciente del entrenamiento (QAT). Las fuentes de datos declaradas son hkust-nlp/CodeIO-PyEdu-Reasoning, openai/gsm8k, HuggingFaceTB/smoltalk2 y smoltalk, AnishJoshi/nl2bash-custom, HuggingFaceH4/ultrachat_200k, argilla/ifeval-like-data, meta-math/MetaMathQA, interstellarninja/hermes_reasoning_tool_use y NousResearch/hermes-function-calling-v1. No se detalla el numero total de tokens de entrenamiento ni el uso de tecnicas especificas de alineamiento como RLHF o DPO.

La innovacion mas destacable es el sandbox integrado de QuickJS con las herramientas big_calculator (BigInt exacto, factoriales, modpow) y run_javascript (ES2023 limitado a 4 MB de RAM y 500 ms, sin acceso al sistema operativo), junto con run_command, read_file y http_get. Tambien inyecta la fecha y hora local actual en el prompt de chat, con opciones para fijar o desactivar dicha inyeccion.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de instrucciones en decodificacion codiciosa (52,7 % estricto y 55,3 % laxa en IFEval).
- Razonamiento basico y matematica asistida por herramientas: el uso del sandbox QuickJS eleva el resultado en GSM8K del 14 % al 17 %.
- Calculo exacto mediante big_calculator, con enteros de precision arbitraria, factoriles y exponenciacion modular.
- Ejecucion de codigo JavaScript en sandbox con limites de memoria y tiempo.
- Tool calling y function calling, con soporte de herramientas integradas de fichero y red (run_command, read_file, http_get).
- Generacion y asistencia de codigo, principalmente sobre el dominio cubierto por CodeIO-PyEdu-Reasoning.
- Conciencia de fecha y hora en tiempo real dentro del prompt, configurable.
- Capacidad multilingue: no disponible; solo ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido explicito.

## Casos de uso

- Copiloto de calculo en hojas de calculo y formularios: el modelo puede invocar big_calculator para obtener resultados exactos en operaciones con enteros grandes, factoriales o exponenciacion modular, evitando los errores de aritmetica tipicos en modelos de este tamano.
- Asistente local en portatiles y equipos sin GPU: con 75 MB de RAM en Q4 y 121 tokens/s en CPU de 6 hilos, es adecuado para asistentes de escritorio que deban funcionar sin conexion ni acelerador.
- Automatizacion de tareas de shell y ficheros: las herramientas run_command, read_file y http_get permiten construir agentes ligeros que consulten documentacion, lean ficheros locales o ejecuten comandos, integrándose en scripts de administracion.
- Validacion de expresiones y snippets en pipelines de CI/CD: el sandbox de QuickJS con limite de 500 ms y 4 MB hace viable evaluar JavaScript de terceros de forma controlada antes de aplicar transformaciones.
- Prototipado de agentes multi-paso en entornos embebidos: su contexto de 32.768 tokens y sus herramientas integradas permiten encadenar varias llamadas remotas de red y calculos en un unico bucle de razonamiento.
- Bots de formacion y educacion en programacion en ingles: el entrenamiento sobre CodeIO-PyEdu-Reasoning y NL2Bash lo hace apto para explicar y generar fragmentos de codigo sencillos con ejemplos corregidos en directo mediante el sandbox.
- Enrutamiento y filtrado de instrucciones en edge: el relativamente alto IFEval codicioso permite clasificar o reformatear peticiones con restricciones de formato en dispositivos limitados antes de reenviarlas a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card; ninguno de ellos esta marcado como verificado.

| Conjunto | Metrica | Valor |
|---|---|---|
| CodeIO-PyEdu-Reasoning (held-out, N=50) | Accuracy (greedy) | 10 % |
| GSM8K (N=200) | Accuracy con herramientas QuickJS (greedy) | 17 % |
| GSM8K (N=200) | Accuracy sin herramientas (greedy) | 14 % |
| IFEval (N=150) | Prompt strict (greedy) | 52,7 % |
| IFEval (N=150) | Prompt loose (greedy) | 55,3 % |
| MMLU (0-shot, N=200) | Accuracy | 25 % |

Rendimiento de inferencia declarado: 121 tokens/s en CPU de 6 hilos (Q4), 103 tokens/s con Q8_0 y 74 tokens/s con BF16. En GPU, con -cuda sobre una Quadro P3200 de 6 GB, se reporta una paridad de Top-1 del 100 % y una similitud coseno de 1,000000 respecto a la ejecucion en CPU.

## Requisitos de hardware

- Inferencia en CPU: 75 MB de RAM y 75 MB de disco con Q4 y contexto de 4.096 tokens; cualquier CPU x86 de 64 bits o ARM, con recomendacion de 4 a 6 nucleos con AVX2 o NEON. Referencia medida: 121 tokens/s en un Intel i7-8850H de 6 hilos.
- Inferencia en GPU NVIDIA: 86,9 MB de VRAM en Q4 sobre Quadro P3200 (6 GB); minimo cualquier GTX de la serie 10 o Quadro P (sm_61 o superior) con 256 MB de VRAM, sin necesidad de instalar el CUDA Toolkit.
- Consumo con Q8_0 y BF16: 111,4 MB y 191,2 MB de RAM respectivamente; 123,5 MB y 207,4 MB de VRAM en la ruta CUDA.
- Cabe ampliamente en cualquier GPU de consumo, incluidas tarjetas integradas por debajo de 1 GB de VRAM, y en dispositivos ARM.
- Opciones de despliegue: motor propio klm_v3 en C11 con o sin -cuda; el soporte en llama.cpp esta pendiente segun el autor (discusion #33524 en ggml-org/llama.cpp). No se declara soporte de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: entre 74 y 121 tokens/s segun cuantizacion en la referencia de CPU; no se publican cifras de latencia por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLM-1.6-V3 | 98,98 M | 32.768 tokens (4.096 por defecto) | IFEval 52,7 % strict; GSM8K 17 % con herramientas | Apache-2.0 | GGUF en Hugging Face, motor propio en GitHub |
| MinimaLabs/KLM-1.6-Chat | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base en Hugging Face |
| isolatedstudios/KLM-1.6-V5 | No disponible | No disponible | No disponible en la informacion | Apache-2.0 (misma familia) | Version posterior en Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en conocimiento general (MMLU 25 %) y en matematica sin herramientas (GSM8K 14 % en una muestra de 200), lo que limita su uso fuera de tareas acotadas.
- Rendimiento de 10 % en CodeIO-PyEdu-Reasoning held-out: la generacion de codigo debe tratarse con cautela y validarse siempre.
- Idiomas: solo ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion alto por el tamano del modelo; las cifras deben verificarse con las herramientas integradas.
- Sesgos: no se documenta auditoria de sesgos en la informacion disponible.
- Riesgo de seguridad en las herramientas run_command, read_file y http_get: no se declara aislamiento de red ni de sistema de ficheros para ellas, a diferencia del sandbox QuickJS, por lo que deben restringirse o desactivarse en produccion.
- Restriccion de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no se han identificado restricciones adicionales en la informacion disponible.
- El motor de inferencia es propio y el soporte en llama.cpp no esta disponible, lo que complica la portabilidad a infraestructura estandar.
- Todos los benchmarks del model-index estan marcados con verified: false, lo que reduce su fiabilidad como referencia.
- Existe una version posterior (KLM-1.6-V5) que el autor recomienda implicita o explicitamente al marcarla como new_version; conviene evaluar V5 para nuevos desarrollos.
- El contexto por defecto en ejecucion (4.096) es mucho menor que los 32.768 tokens declarados; el contexto largo exige aumentar memoria por encima de los 100 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V3
- Coleccion de la familia KLM-1.6: https://huggingface.co/collections/isolatedstudios/klm-16
- Codigo fuente del motor (rama V3): https://github.com/xisolatedev/KLM-1.6/tree/V3
- Documentacion de herramientas y tests: https://github.com/xisolatedev/KLM-1.6/blob/V3/tests/README.md
- Discusion de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/33524
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Version posterior: https://huggingface.co/isolatedstudios/KLM-1.6-V5
- Dataset CodeIO-PyEdu-Reasoning: https://huggingface.co/datasets/hkust-nlp/CodeIO-PyEdu-Reasoning
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
