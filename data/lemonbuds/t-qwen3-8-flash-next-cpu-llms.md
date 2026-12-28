# Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs

## Resumen

Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs no es un modelo de pesos, sino la ficha descriptiva de un motor de inferencia en C++ («CPU-LLMs engine») que ejecuta T-Qwen3.8-Flash-Next, una cuantizacion ternaria del modelo Qwen 3.8 Flash Next de Alibaba Cloud preparada por TernaryNet. El objetivo es ejecutar un modelo de arquitectura MoE de 126B de parametros en un ordenador corriente, sin GPU y con solo entre 5,5 y 11 GB de memoria, manteniendo en el SSD la mayor parte de los pesos y leyendo bajo demanda solo los expertos que necesita cada token.

Segun la model card, el modelo base Qwen 3.8 Flash Next es una arquitectura MoE de 126B de parametros, cuantizada a pesos ternarios (de tres y cinco valores) por TernaryNet, con soporte de contexte largo (probado hasta 131.072 tokens) y decodificación especulativa. El motor de Lemonbuds incorpora una conversion propia que redondea la capa de prediccion a 27 valores, y ofrece opciones como `--late --prefer 0.2` para acelerar la escritura a costa de una variacion minima de perdida (0,01 sobre 1,02).

La relevancia ahora es que demuestra inferencia viable de un modelo de 126B en hardware consumer y en servidores sin GPU, lo que abre el uso de modelos de gran tamano en entornos con poca VRAM y una SSD rapida, a cambio de un rendimiento lento (entre 7 y 14 tokens por segundo en las configuraciones medidas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags: `moe`); familia Qwen 3.8 Flash Next |
| Parametros totales | 126B (según el titulo y texto de la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens probados; TernaryNet reporta soluciones con respuestas de hasta 262.144 tokens |
| Tipos de cuantizacion | Ternaria: pesos de tres y cinco valores (T-Qwen3.8-Flash-Next); capa de prediccion redondeada a 27 valores por el conversor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Motor: Apache 2.0. Modelo: `qwen-community-1.0` (leer antes de uso comercial) |
| Formato de pesos | GGUF (repositorio `T-Qwen3.8-Flash-Next-GGUF` de TernaryNet); este repo no contiene pesos |

## Arquitectura y entrenamiento

El modelo base Qwen 3.8 Flash Next es una arquitectura MoE (Mixture of Experts) de 126B de parametros, propiedad de Alibaba Cloud. La cuantizacion ternaria T-Qwen3.8-Flash-Next de TernaryNet convierte los pesos a valores de tres y cinco valores, lo que reduce drasticamente el tamano en disco y la huella en memoria a costa de una ligera perdida de precision. Esta ficha no describe el regimen de entrenamiento, los datos empleados ni si hubo RLHF o DPO: no disponible.

El motor CPU-LLMs de Lemonbuds se ejecuta en Linux o macOS con procesador Apple, compilador C++ (g++ 13, clang 18 o superior) y Python 3.9 o superior, y requiere 71 GB libres en una SSD rapida. Los pesos permanecen en disco y el motor lee solo lo que necesita cada token, almacenando en memoria solo una parte de los expertos. Incluye ademas opciones de decodificacion especulativa mediante `--late --prefer 0.2`, que acelera la salida entre un 20 % y un 40 % a cambio de variabilidad en las palabras generadas.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y resolucion de problemas de programacion (LiveCodeBench v6).
- Codigo: soporte demostrado en tareas de programacion tipo LiveCodeBench.
- Contexto muy largo (hasta 131.072 tokens probados en servidor; hasta 262.144 segun TernaryNet).
- Modo de razonamiento «thinking» con esfuerzo configurable (probado a esfuerzo medio, con pensamiento de hasta 28.000 tokens).
- Decodificacion especulativa en el motor (opcional).
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Multilingüe: solo ingles.
- Vision: no (la model card indica que la parte de imagen del original no esta incluida).
- Audio: no.

## Casos de uso

- Generacion de codigo en lotes nocturnos: con 33 de 40 problemas resueltos en LiveCodeBench v6, aunque con un tiempo medio de 981 s por respuesta, es adecuado para tareas de programacion desdifadas que pueden esperar y no requieren respuesta interactiva.
- Investigacion de modelos grandes sin GPU: permite probar un MoE de 126B en un Mac M1 Max o un servidor Linux con menos de 11 GB de memoria disponible.
- Replicacion y auditoria de cuantizaciones ternarias: el repo documenta el proceso de cuantizacion y sus efectos en velocidad y precision.
- Servicios de inferencia con contexto de 131.000 tokens: la model card reporta 7,3 y 7,0 tokens por segundo tras 131.072 tokens con 10,1 GB de memoria, lo que sirve para tareas de analisis de documentos muy largos en entornos con poca memoria.
- Evaluacion comparativa de motores de inferencia en CPU: el repo publicado con tablas de resultados (`CPU-LLMs-Benchmarks`) sirve para comparar disenos de motores.
- Despliegue en entornos educativos o sin infraestructura especializada: el proceso de instalacion en tres comandos (`setup.py flash`, `chat.py flash`) permite usar el modelo sin GPU ni EVs dedicados.
- Pruebas de decodificacion especulativa: `--late --prefer 0.2` ofrece un caso the study de trade-off velocidad/pérdida.

## Benchmarks y rendimiento

Rendimiento en tokens por segundo (un usuario, una ejecucion por configuracion, memoria total):

| Memoria total | Apple M1 Max + SSD (story / code) | Xeon 4 vCore + AMX, disco 2 GB/s (story / code) |
|---|---:|---:|
| 5,5 GB | 7,7 / 9,5 | no disponible |
| 7 GB | 9,8 / 11,7 | 7,9 / 8,8 |
| 9 GB | 11,9 / 13,5 | 10,6 / 10,8 |
| 11 GB | 13,2 / 13,9 | 12,4 / 13,0 |

Otros datos de rendimiento citados en la model card:

| Metrica | Valor |
|---|---|
| LiveCodeBench v6 (40 problemas) | 33/40 (82,5 %; rango 95 % 68-91) |
| LiveCodeBench v6, referencia TernaryNet (todas las problemas, hasta 262.144 tokens) | 87,1 % |
| Tokens por respuesta (media) | 9.185 |
| Tiempo medio por respuesta | 981 s (mitad en menos de 255 s) |
| Lectura de texto | 176 y 185 tokens/s en M1 Max con 7 GB |
| Tras 131.072 tokens | 7,3 y 7,0 tokens/s con 10,1 GB |
| Efecto `--late --prefer 0.2` | 12-13 tokens/s en narracion y 16-19 en codigo, con 7-8 GB; perdida +0,01 sobre 1,02 |
| Efecto de la velocidad del disco (servidor 7,5 GB) | 2,9 tokens/s con 0,7 GB/s; 5,5 con 1,4 GB/s; 8,3 con ~2,4 GB/s |

Comparacion en las mismas 40 problemas de LiveCodeBench: Lemon Drop 33, Qwen 3.8 Flash Next 33, Inkling 2 Mini 31, Qwen 3.8 27B 28, Qwen4 35B 23.

No se han publicado resultados de benchmarks en la informacion disponible para otros conjuntos (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Memoria total: entre 5,5 y 11 GB de RAM segun configuracion (`--memory 11` permite hasta 11 GB; sin la opcion usa la memoria libre).
- Almacenamiento: 71 GB libres en una SSD rapida. La model card advierte de que un disco duro mecanico es demasiado lento.
- Disco: la velocidad del almacenamiento determina el throughput (de 2,9 a 8,3 tokens/s en un rango de 0,7 a 2,4 GB/s).
- CPU: Apple M1 Max (referencia medida) o 4 vCores de Xeon con AMX. Compilador g++ 13 o clang 18 o superior; Python 3.9 o superior.
- GPU: no se requiere GPU; no se han publicado requisitos de VRAM.
- Opciones de despliegue: motor propio `CPU-LLMs` de Lemonbuds (`python3 setup.py ~/flash --engine flash` y `python3 chat.py flash ~/flash`). Llama.cpp no fue probado junto a este motor («llama.cpp was not run beside it»). Otras opciones como vLLM, Ollama o TGI no se mencionan: no disponible.
- Latencia y throughput: ver tabla de benchmarks; el modelo no es adecuado para tareas interactivas por la latencia (981 s de media por respuesta en LiveCodeBench).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LiveCodeBench v6, 40 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs | 126B MoE (base) | 131.072 tokens probados | 33/40 (82,5 %); referencia TernaryNet 87,1 % | Motor Apache 2.0; modelo `qwen-community-1.0` | Repo de motor sin pesos; pesos en TernaryNet (GGUF) |
| Lemon Drop 30B 3bit (Lemonbuds) | 30B | no disponible | 33/40 | no disponible en esta ficha | Resuelto con todo en 13 GB de memoria |
| Qwen 3.8 Flash Next (original, Qwen) | 126B MoE | no disponible en esta ficha | 33/40 (mismo resultado en la comparacion) | Qwen Community 1.0 | Hugging Face (Qwen) |
| Inkling 2 Mini | no disponible | no disponible | 31/40 | no disponible | no disponible |
| Qwen 3.8 27B | 27B | no disponible | 28/40 | no disponible | no disponible |
| Qwen4 35B | 35B | no disponible | 23/40 | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo describe el motor; los pesos estan en `TernaryNet/T-Qwen3.8-Flash-Next-GGUF`.
- Ni TernaryNet ni Qwen han fabricado ni aprobado el motor de Lemonbuds.
- Solo se midieron un Mac (M1 Max) y un servidor, con pocas ejecuciones, y el Mac ejecuto otros programas a la vez; las cifras son orientativas.
- Solo texto: la parte de imagen del modelo original no esta incluida.
- Solo ingles.
- El rendimiento depende criticamente del disco; una HDD es inviable.
- La decodificacion especulativa (`--late --prefer 0.2`) altera las palabras generadas y aun no se ha probado si empeora las respuestas.
- La licencia `qwen-community-1.0` debe leerse antes de cualquier uso comercial; puede imponer restricciones adicionales.
- La cuantizacion ternaria introduce perdida de precision frente al modelo original; el redondeo de la capa de prediccion a 27 valores cambia velocidad, no palabras, segun la model card.
- No se han publicado datos sobre sesgos, alucinaciones ni tool calling.
- Latencia muy alta en tareas de razonamiento complejo (981 s de media en LiveCodeBench).

## Enlaces

- Hugging Face: https://huggingface.co/Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs
- Repositorio de pesos (TernaryNet): https://huggingface.co/TernaryNet/T-Qwen3.8-Flash-Next-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentacion del motor (qwen4): https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary/qwen4#flash-next
- Tabla de resultados con disco lento: https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/flash-next-slow-disk.csv
- Log de M1 Max: https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/flash-next-m1max.log
- Benchmarks comparativos: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Drop 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
