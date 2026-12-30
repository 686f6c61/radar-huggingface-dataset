# flintglass/Gemma-4-26B-A4B-PrismC

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismC` es un adaptador LoRA PEFT especializado en programacion de sistemas en C17 sobre el modelo base `google/gemma-4-26b-a4b-it`, un modelo MoE con 26B de parametros totales y aproximadamente 4B activos por token (de ahi el sufijo A4B). Lo desarrolla el usuario de Hugging Face `flintglass` como parte de su serie "Wave 57" y se entrena sobre el corpus sintetico `flintglass/PrismC-Hard-Corpus`.

El objetivo es obtener codigo C17 que compile sin avisos bajo GCC con `-Werror` y pase pruebas unitarias con UBSan activado, un requisito practico de pipelines de integracion continua que los modelos generalistas suelen incumplir. El adaptador ocupa 0,1 GB en disco, frente a los varios gigabytes del base, porque solo contiene las matrices LoRA.

Su relevancia es que, segun los datos publicados por el autor, mejora al modelo base identico de 26,20 % a 37,70 % de Pass@1 en el conjunto `hard_test` (n=313), acercandose a Gemma-4-31B-IT y superando a DeepSeek-V3.2 y Qwen3.8-27B en esa misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (heredada del base Gemma-4-26B-A4B) + adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); adaptador LoRA de 0,1 GB en disco |
| Parametros activos | 4B (A4B, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repositorio entrega safetensors LoRA; existe GGUF Q4_K_M (15,64 GB) en el repo `flintglass/Gemma-4-26B-A4B-PrismC-GGUF` |
| Idiomas soportados | no disponibles (heredados del base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) en PEFT; GGUF Q4_K_M en el repo separado |

## Arquitectura y entrenamiento

El adaptador sobreescribe el modelo base Gemma-4-26B-A4B-IT, una arquitectura de mezcla de expertos con 26B totales y 4B activos por token. El ajuste se realiza con LoRA PEFT, lo que reentrena un subconjunto reducido de pesos sin alterar el checkpoint original; el repositorio aloja unicamente `adapter_model.safetensors`.

El entrenamiento usa `flintglass/PrismC-Hard-Corpus`, un corpus sintetico generado con el propio Gemma-4-26B-A4B-IT y filtrado mediante compilacion y ejecucion real con GCC: `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`, con pruebas unitarias visibles y ocultas adversariales. La seleccion del checkpoint es estricta sobre validacion (`best_epoch=1`). No se indica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; dado el componente LoRA y el corpus sintetico filtrado por compilador, el proceso se corresponde con ajuste supervisado. Tampoco se detalla rango LoRA, modulo objetivo ni hiperparametros.

## Capacidades

- Generacion de codigo C17 que compila sin avisos con GCC `-Werror`.
- Codigo verificado con UBSan y `-fno-sanitize-recover=all`, pensar en errores de comportamiento indefinido.
- Reduccion del numero de tokens generados frente al base (1096,8 frente a 1523,9 de media, un 28 % menos), lo que sugiere respuestas mas concisas.
- Razonamiento de sistema: implementacion de algoritmos con cabeceras de la biblioteca estandar de C17.
- Capacidades heredadas del base lang anterior disponibles en el modelo original: generacion de texto, razonamiento general y conversacion multi-turno (etiqueta `-it`), si bien no se documentan en esta ficha.
- Soporte de tool calling y agentes: no documentado especificamente para el adaptador.
- Multilingue: no disponibles, heredados del base.
- No consta vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de componentes C17 para sistemas embebidos y bajo nivel: el valor diferencial esta en la tasa de compilacion sin avisos bajo `-Werror` (77 % frente a 50,5 % del base), lo que reduce el coste de integrar codigo generado en un sistema con flags estrictos.
- Integracion en pipelines de CI/CD como generador de parches o implementaciones de funciones: produciendo codigo que pasa `-Wall -Wextra -Werror` la primera vez, el modelo evita iteraciones manuales de correccion.
- Reduccion de coste de inferencia en refactoring masivo: con un 28 % menos de tokens de salida de media, ejecutar extracciones y reescrituras en lotes grandes de funciones es mas barato.
- Aplicaciones donde latencia por token es critica: al ser un MoE con 4B activos, cada paso de decodificacion solo consulta una fraccion de los 26B de parametros, combinado con el adaptador LoRA, el coste computacional se concentra en matrices pequenas.
- Despliegue local con `llama.cpp` u Ollama para entornos sin GPU dedicada: existe la variante GGUF Q4_K_M de 15,64 GB, lo que permite ejecucion cuantizada en CPU o en GPUs consumer de gama alta.
- Prototipado de funciones de algoritmos y estructuras de datos en C17: el corpus de entrenamiento se centra en implementaciones de biblioteca estandar y algoritmos autocontenidos, caso de uso directo de lo que se ha entrenado.
- Evaluacion comparativa de modelos en tareas de programacion de sistemas: usar el conjunto `hard_test` con compilacion real como metodo para discriminar pymes de codigo antes de adoptar un modelo.

## Benchmarks y rendimiento

El autor publica resultados sobre `hard_test` (n=313) con el mismo conjunto para base y modelo entrenado. La compilacion es real con GCC y UBSan; todas las variantes son evaluadas con el mismo harness.

| Modelo | All-C17 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| `flintglass/Gemma-4-26B-A4B-PrismC` | 37,70 % | 77,0 % | 69,0 % | 37,7 % | 1096,8 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| Base identico (`google/gemma-4-26b-a4b-it`) | 26,20 % | 50,5 % | 47,0 % | 26,2 % | 1523,9 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Inferencia con adaptador LoRA cargado sobre el base FP16/BF16: requiere aproximadamente 55-60 GB de VRAM para los 26B completos (sin cuantizar). Recomendable A100 80 GB, H100 80 GB o 2x RTX 4090/A6000 con tensor-parallel.
- Inferencia con el GGUF Q4_K_M de 15,64 GB: aproximadamente 17-19 GB de VRAM incluyendo KV cache, para contexto corto o medio; cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) o Mac Apple Silicon con 24 GB de memoria unificada.
- En GPUs consumer de 12-16 GB: encaje limitado solo con cuantizacion agresiva del base (Q3 o Q2) y contexto reducido; no verificado en la informacion disponible.
- Despliegue local: `llama.cpp` u Ollama usan el repo GGUF (`flintglass/Gemma-4-26B-A4B-PrismC-GGUF`); el adaptador en si se carga derefe con `peft.PeftModel.from_pretrained` sobre el base transformacion.
- Servidores de alto rendimiento: vLLM, TGI y SGLang con soporte MoE pueden servir el modelo si cargan el adaptador LoRA (soporte LoRA depende del fork); el repo no documenta profit ni latencia medidos.
- Latencia y throughput: no disponibles; al ser A4B, la decodificacion tiene coste computacional proximo a un modelo denso de 4B por token, aunque la memoria del mochila completa de 26B sigue siendo necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismC` | 26B totales / 4B activos | no disponible | 37,70 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos | no disponible | 26,20 % | Apache-2.0 | Hugging Face |
| `google/gemma-4-31b-it` | 31B densos | no disponible | 43,13 % | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | no disponible en esta informacion | no disponible | 37,06 % | no disponible en esta informacion | no disponible |
| Qwen3.8-27B | 27B | no disponible | 24,28 % | no disponible en esta informacion | no disponible |
| GPT-OSS-120B | 120B | no disponible | 17,57 % | no disponible en esta informacion | no disponible |

En el eje de la tarea concreta, el adaptador supera al base identico en 11,5 puntos y se coloca segundo solo por detras de Gemma-4-31B-IT, un modelo denso mas grande. Es notable que supere a DeepSeek-V3.2 y a Qwen3.8-27B; la comparativa no cubre capacidades generalistas fuera del conjunto `hard_test`.

## Limitaciones y advertencias

- El adaptador requiere cargar el modelo base `google/gemma-4-26b-a4b-it`; no es un modelo autonomo en formato safetensors LoRA. Por tanto, el coste de memoria real es el del base completo.
- La evaluacion publicada es sobre un corpus sintetico y autocontenido: biblioteca estandar, cabeceras puras y algoritmos. Sistemas de construccion multiarchivo, sockets POSIX y bibliotecas de terceros quedan fuera de la distribucion evaluada, segun la propia model card.
- Con un Pass@1 de 37,70 % en el conjunto `hard_test`, aproximadamente seis de cada diez tareas no pasan. El modelo es un asistente para C17, no un oraculo.
- El 23 % de las compilaciones no supera el nivel de cero avisos (`-Werror`), asi que incluso las compilaciones no garantizan aprobar pruebas funcionales.
- Los benchmarks publicados por el autor usan el mismo harness y corpus sobre el que se ha filtrado el entrenamiento; existe riesgo de sobreajuste al estilo de prueba de ese corpus.
- No hay datos de sesgo, alucinacion ni comportamiento en idiomas distintos del ingles en esta ficha; no disponible.
- La licencia Apache-2.0 del adaptador es compatible con uso comercial, pero el modelo base tambien declara Apache-2.0 segun el autor; conviene verificar los terminos vigentes de `google/gemma-4-26b-a4b-it` antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado de forma independiente los resultados declarados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismC
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismC-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
