# flintglass/PrismC-9B

## Resumen

PrismC-9B es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base Qwen/Qwen3.5-9B en programacion de sistemas en ISO C17. El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismC-Hard-Corpus y se distribuye bajo licencia Apache-2.0, con un peso de repositorio de 0,2 GB al tratarse unicamente del adaptador y no del modelo completo.

La propuesta diferencial es la verificacion por compilador: cada solucion del corpus se compila y ejecuta con GCC usando `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`, tanto frente a tests visibles como a tests ocultos adversariales. Segun la model card, el adaptador eleva el Pass@1 en C17 con `-Werror` y UBSan del 7,99% del modelo base al 28,12%, y reduce la longitud media de salida de 1191,4 a 881,0 tokens.

Es relevante para equipos que necesitan generacion de codigo C compilable sin avisos en entornos donde el codigo generado se valida automaticamente en CI. No obstante, conviene tener presente que el autor declara que la evaluacion se limita a C17 puro con cabeceras de la biblioteca estandar y algoritmos autocontenidos: los sistemas de build multifichero, los sockets POSIX y las bibliotecas de terceros quedan fuera de la distribucion evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen/Qwen3.5-9B, con adaptador LoRA (PEFT) acoplado |
| Parametros totales | 9B en el modelo base; el adaptador LoRA se distribuye en un repositorio de 0,2 GB (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio contiene el adaptador en safetensors; el autor publica una version GGUF Q4_K_M independiente en flintglass/PrismC-9B-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF Q4_K_M en el repositorio separado |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura densa de Qwen/Qwen3.5-9B y anade un adaptador LoRA entrenado sobre flintglass/PrismC-Hard-Corpus. El corpus es sintetico, generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con GCC en modo C17 estricto con `-Werror` y UBSan. La seleccion de checkpoint se realizo exclusivamente sobre el conjunto de validacion, con `best_epoch=2`.

El punto tecnico distintivo no esta en la arquitectura sino en el bucle de verificacion del dataset: cada muestra se compila y ejecuta contra tests visibles y tests ocultos adversariales, de modo que el adaptador se optimiza implicitamente hacia codigo que compila sin avisos y no dispara comportamientos indefinidos bajo UBSan. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de codigo en ISO C17 con enfasis en compilacion limpia bajo `-Wall -Wextra -Werror -Wshadow`.
- Reduccion de comportamientos indefinidos: el entrenamiento incorpora UBSan con `-fno-sanitize-recover=all`.
- Programacion de sistemas: algoritmos y estructuras de datos autocontenidos con cabeceras de la biblioteca estandar de C.
- Salidas mas concisas que el modelo base: 881,0 tokens medios frente a 1191,4 del base en la evaluacion reportada.
- Herencia de las capacidades generales del modelo base Qwen/Qwen3.5-9B (generacion de texto, razonamiento, multilingue), si bien el adaptador esta especializado en C17.
- Soporte de tool calling y comportamiento agentico: no documentado en la informacion disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no documentadas en la informacion disponible.

## Casos de uso

- Generacion de utilidades C17 en CI: el modelo produce codigo que se compila con `-std=c17 -Werror` y UBSan, por lo que puede integrarse en un pipeline que rechace cualquier aviso de compilacion antes de fusionar.
- Reparacion de codigo que no compila sin avisos: dado su entrenamiento en la tasa de compilacion sin warnings (76,7% frente a 42,8% del base), es util para eliminar warnings de sombreado de variables (`-Wshadow`) y conversiones implicitas.
- Implementacion de estructuras de datos y algoritmos en C: el corpus evaluado cubre algoritmos autocontenidos con la biblioteca estandar, escenario donde el adaptador muestra su mayor ganancia (28,12% de Pass@1 frente a 7,99%).
- Asistente de bajo consumo de tokens en revision de parches: la reduccion del 26,1% en tokens de salida abarata la generacion en flujos donde se compilan muchas candidatas por iteracion.
- Generacion de tests unitarios y casos limite para funciones C: el modelo se ha entrenado contra tests ocultos adversariales, lo que favorece la produccion de casos limite que ejercitan UB.
- Despliegue local en estaciones de trabajo: al ser un adaptador LoRA sobre un modelo de 9B, cabe en GPU de consumo con cuantizacion Q4_K_M (GGUF de 5,29 GB publicado por el autor) para tareas de asistencia C offline.
- Evaluacion comparativa de modelos de codigo C: los resultados de `hard_test` (n=313) permiten usarlo como referencia interna frente a modelos mayores en tareas de C17 estricto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test`, n=313, con compilacion GCC `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all`:

| Modelo | All-C17 Pass@1 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 43,13% | 78,0% | 73,8% | 43,1% | 1310,6 |
| DeepSeek-V3.2 | 37,06% | 73,2% | 60,4% | 37,1% | 1117,7 |
| flintglass/PrismC-9B (9B denso) | 28,12% | 76,7% | 54,9% | 28,1% | 881,0 |
| Qwen3.8-27B | 24,28% | 50,2% | 43,5% | 24,3% | 1600,4 |
| GPT-OSS-120B | 17,57% | 26,2% | 26,8% | 17,6% | 1952,5 |
| Qwen3.6-35B-A3B | 14,06% | 34,8% | 26,5% | 14,1% | 1586,9 |
| Base identico (Qwen/Qwen3.5-9B) | 7,99% | 42,8% | 17,6% | 8,0% | 1191,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que los resultados son de distribucion sintetica y no cubren sistemas de build multifichero, sockets POSIX ni bibliotecas C de terceros.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,2 GB): la inferencia exige cargar el modelo base Qwen/Qwen3.5-9B aparte.
- VRAM estimada para el modelo base de 9B: en FP16, aproximadamente 18 GB; en 8 bits, aproximadamente 9-10 GB; en Q4_K_M, en torno a 6 GB con overhead de contexto.
- GGUF Q4_K_M publicado por el autor: 5,29 GB de fichero, apto para GPU de consumo con 8 GB de VRAM o mas, y para inferencia en CPU.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) sin cuantizar; RTX 4080/4070 Ti y RTX 3060 12 GB en cuantizacion Q4_K_M.
- Opciones de despliegue: el adaptador se carga con PEFT sobre Transformers; para inferencia local, llama.cpp u Ollama usando flintglass/PrismC-9B-GGUF; para servidor GPU, vLLM o TGI con el adaptador fusionado en el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 | Compilacion sin avisos | Licencia |
|---|---|---|---|---|---|
| flintglass/PrismC-9B | 9B denso | No disponible | 28,12% | 76,7% | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9B denso | No disponible | 7,99% | 42,8% | No disponible en la informacion |
| Qwen3.5-27B | 27B | No disponible | 24,28% | 50,2% | No disponible en la informacion |
| Gemma-4-31B-IT | 31B | No disponible | 43,13% | 78,0% | No disponible en la informacion |

Frente al base identico, el adaptador casi cuadruplica el Pass@1 en C17 con `-Werror` y UBSan. Frente a Qwen3.5-27B, consigue 3,84 puntos mas de Pass@1 con un tercio de parametros y una tasa de compilacion sin avisos 26,5 puntos superior. Queda por debajo de Gemma-4-31B-IT y DeepSeek-V3.2 en Pass@1, pero con menor consumo de tokens por solucion que ambos.

## Limitaciones y advertencias

- Arquitectura: el adaptador requiere cargar el modelo base Qwen/Qwen3.5-9B; no es un modelo autocontenido salvo que se use el GGUF fusionado del repositorio secundario.
- Cobertura evaluada: solo C17 puro con cabeceras de la biblioteca estandar y algoritmos autocontenidos; sistemas de build multifichero, sockets POSIX y bibliotecas de terceros no estan cubiertos.
- Naturaleza sintetica: el corpus de entrenamiento se genero con google/gemma-4-26b-a4b-it, por lo que el modelo puede heredar sesgos y patrones del generador.
- Especializacion estrecha: fuera de tareas de C, su comportamiento puede degradarse respecto al modelo base Qwen/Qwen3.5-9B; la model card no documenta preservacion de capacidades generales.
- Riesgo de alucinacion de APIs: como cualquier modelo de codigo, puede inventar funciones de la biblioteca estandar o firmas incorrectas; la verificacion con compilador y tests sigue siendo obligatoria.
- Resultados con n=313: las cifras de benchmark tienen un tamano muestral limitado y fueron producidas por el propio autor, sin verificacion independiente.
- Licencia: Apache-2.0 permite uso comercial, pero debe comprobarse la licencia del modelo base Qwen/Qwen3.5-9B, que no figura en la informacion disponible.
- Idiomas: no disponibles; no se documenta comportamiento multilingue del adaptador.
- Contexto: la longitud de contexto efectiva no esta documentada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/PrismC-9B
- GGUF Q4_K_M fusionado: https://huggingface.co/flintglass/PrismC-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
