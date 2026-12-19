# IFM/K2-Horizon-7B-Uno-Plus

## Resumen

K2-Horizon-7B-Uno-Plus es un adaptador de decodificacion especulativa (speculative decoding) para el modelo base IFM/K2-Horizon-7B, desarrollado por IFM (MBZUAI-IFM). No es un modelo generativo autonomo: es un conjunto de pesos auxiliares (LoRA de block-diffusion mas una cabeza causal ligera) que se acopla al modelo base congelado para acelerar la inferencia sin alterar su distribucion de muestreo, ya que el modelo base verifica cada token propuesto de forma sin perdidas (lossless).

El checkpoint combina un LoRA de block-diffusion con skip-layers (rango 128, alpha 2048) aplicado a 18 de las 36 capas transformer, que redacta un bloque completo de tokens en un solo forward pass, y una cabeza causal ligera (rango 256) que condiciona cada posicion del borrador al token propuesto anterior. El resultado es una aceleracion de hasta 2,37x en concurrencia 1 y 2,26x en concurrencia 8 sobre la linea base autorregresiva del mismo modelo base, medido en una GPU NVIDIA H200.

Su relevancia actual radica en que ofrece una via practica para aumentar el throughput de un modelo de 7B en produccion sin cambiar el modelo ni la calidad de las salidas, integrándose con el motor SGLang parcheado del repositorio uno-plus. El repositorio ocupa 3,1 GB, lo que corresponde a los pesos del adaptador y de la cabeza, no al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificacion especulativa: LoRA de block-diffusion con skip-layers (rango 128, alpha 2048) sobre 18 de 36 capas transformer del modelo base, mas cabeza causal ligera (rango 256) con confidence head |
| Parametros totales | No disponible (adaptador sobre un modelo base de 7B; el repositorio ocupa 3,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion SPEED-Bench cubre entradas de 1K a 32K tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `rectifier_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador implementa decodificacion especulativa con block-diffusion. En lugar de proponer tokens uno a uno, el LoRA de block-diffusion redacta un bloque lineal de N tokens (b4, b8 o b16) en un unico forward pass, y la cabeza causal (rango 256) impone coherencia secuencial condicionando cada posicion del borrador al token propuesto inmediatamente anterior. El modelo base K2-Horizon-7B permanece congelado y verifica todos los tokens propuestos con decodificacion especulativa sin perdidas, de modo que la distribucion de salida coincide con la del modelo base. Tambien se soportan arboles de borrador T(F,K,Q), con mayor longitud de aceptacion a cambio de mas computo por ciclo.

El entrenamiento se realizo con el framework uno-plus en 8 nodos H200, sobre rollouts autogenerados de OpenThoughts-3 (shards Arrow de 4K), con tamano de bloque 8, una perdida de destilacion ponderada por posicion (peso exp(-j/(B-1)) en la posicion j del bloque), 9375 pasos y tasa de aprendizaje 5e-5. La cabeza causal de rango 256 incluye una confidence head. La innovacion principal es la combinacion de borrador difusivo por bloques con verificacion lossless del modelo base, que permite acelerar la generacion manteniendo exactitud de distribucion.

## Capacidades

- Generacion de texto autoregresiva acelerada mediante verificacion lossless contra el modelo base K2-Horizon-7B.
- Redaccion de bloques de tokens (b4, b8, b16) y arboles de borrador T(F,K,Q) para decodificacion especulativa.
- Preserva la distribucion de muestreo del modelo base, por lo que hereda sus capacidades de razonamiento, codigo y matematicas (evaluadas en GSM8K, MATH500, HumanEval, MBPP y MT-Bench).
- Soporte de serving con el motor SGLang unificado del repositorio uno-plus.
- Evaluacion integrada con una suite de 12 benchmarks (incluye GPQA, con acceso restringido).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Serving de alto throughput en produccion: desplegar K2-Horizon-7B con el adaptador Uno-Plus en SGLang permite multiplicar por 2,26x el throughput con concurrencia 8 respecto a la linea base autorregresiva, manteniendo exactamente la misma distribucion de salida.
- Atencion al cliente automatizada: el modelo base soporta entradas de hasta 32K tokens segun SPEED-Bench, y el adaptador mantiene aceleraciones de 1,55x a 1,66x en concurrencia 64 con entradas de 32K, adecuado para conversaciones multi-turno largas.
- Generacion de codigo en pipelines de CI/CD: la aceleracion medida en HumanEval y MBPP (incluidos en la evaluacion de throughput) permite reducir la latencia de generacion de codigo en herramientas de revision y autocompletado sin cambiar el modelo de referencia.
- Razonamiento matematico por lotes: con b8 y concurrencia 1-8, la aceleracion de 2,26x-2,37x reduce el coste de procesar lotes de problemas de GSM8K y MATH500 en entornos de evaluacion o generacion de datos sinteticos.
- Generacion de datos sinteticos a gran escala: los rollouts de OpenThoughts-3 usados en el entrenamiento muestran que el modelo base con el adaptador puede generar volumenes altos de trazas de razonamiento con mayor throughput.
- Despliegue con restricciones de latencia en GPU unica: en una sola H200 con TP1, el adaptador ofrece speedups de 1,74x-1,87x con entradas de 1K-8K, util para servicios con SLA estrictos sin escalar hardware.
- Investigacion en decodificacion especulativa: el adaptador y el framework uno-plus permiten reproducir experimentos de block-diffusion y arboles de borrador con una suite de evaluacion de 12 benchmarks.

## Benchmarks y rendimiento

Aceleracion maxima sobre la linea base autorregresiva del mismo modelo base (media geometrica de tok/s en GSM8K, MATH500, HumanEval, MBPP y MT-Bench; H200, T=1.0, top-p=0.95, top-k=20, max 4096 tokens nuevos):

| Concurrencia | 1 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Speedup | 2,37x | 2,26x | 2,06x | 1,70x | 1,47x |
| Mejor forma | `b16` | `b8` | `b8` | `b8` | `b4` |

Longitud media de aceptacion por ciclo de borrador-verificacion (2x tokens por forward):

| Forma | `b4` | `b8` | `b16` | `T(8,16,16)` | `T(16,32,32)` | `T(16,64,64)` |
|---|---|---|---|---|---|---|
| Longitud de aceptacion | 3,66 | 4,37 | 4,61 | 4,55 | 5,00 | 5,19 |

SPEED-Bench, speedup sobre la linea base AR con `b8` (hasta 4096 tokens nuevos, una H200 a TP1, incluyendo compilacion inicial de kernels):

| Longitud de entrada | `C=1` | `C=8` | `C=16` | `C=32` | `C=64` |
|---|---|---|---|---|---|
| `1K` | 1,74x | 1,82x | 1,67x | 1,42x | 1,10x |
| `2K` | 1,79x | 1,81x | 1,67x | 1,42x | 1,15x |
| `8K` | 1,79x | 1,87x | 1,70x | 1,55x | 1,38x |
| `16K` | 1,85x | 1,82x | 1,70x | 1,58x | 1,55x |
| `32K` | 1,81x | 1,74x | 1,67x | 1,68x | 1,66x |

No se publican resultados de exactitud (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite a la suite de evaluacion del repositorio uno-plus para medir exactitud y longitud de aceptacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 3,1 GB en safetensors y se suma a la memoria del modelo base K2-Horizon-7B (7B parametros), que no se cuantifica en la informacion proporcionada.
- GPU de referencia en las mediciones: NVIDIA H200, TP1 (una sola GPU).
- Entrenamiento: 8 nodos H200.
- Cabe en GPU consumer: no disponible; no se documentan pruebas en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: SGLang mediante el motor unificado del repositorio uno-plus (`scripts/k2h-7b/serve.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tok/s, solo speedups relativos (hasta 2,37x en concurrencia 1 y 2,26x en concurrencia 8).
- Recomendacion de forma de bloque: `b8` por defecto, `b16` con concurrencia 1, `b4` con concurrencia 64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IFM/K2-Horizon-7B-Uno-Plus | Adaptador de decodificacion especulativa (LoRA block-diffusion + cabeza causal) | No disponible (base 7B) | Hasta 32K evaluados | Speedup 2,37x (C=1) a 1,47x (C=64) sobre AR | No disponible | Hugging Face (IFM) |
| IFM/K2-Horizon-7B | Modelo base autoregresivo | 7B | No disponible | Linea base (1x) | No disponible | Hugging Face (IFM) |
| Adaptadores EAGLE / Medusa | Cabezas de decodificacion especulativa | No disponibles | Depende del modelo base | No disponible | No disponibles | No disponibles |

No se dispone de datos comparativos de otros adaptadores de decodificacion especulativa en la informacion proporcionada; la comparativa se limita al modelo base y a categorias genericas.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base IFM/K2-Horizon-7B congelado y el motor SGLang parcheado de uno-plus; no funciona con motores de inferencia estandar.
- La aceleracion decrece con la concurrencia: de 2,37x en C=1 a 1,47x en C=64, y en SPEED-Bench cae hasta 1,10x con entradas de 1K y concurrencia 64.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Los idiomas soportados no estan documentados; se desconoce el comportamiento multilingue.
- No se publican resultados de exactitud en benchmarks de capacidad (MMLU, HumanEval, GSM8K); la verificacion lossless garantiza la distribucion del modelo base, pero la calidad heredada del base no se cuantifica en esta ficha.
- La evaluacion con GPQA requiere aceptar terminos en el Hub y autenticarse con `huggingface-cli login`.
- El rendimiento medido corresponde a una H200; no hay datos de latencia o throughput en otras GPU.
- Riesgo de alucinacion y sesgos: heredados del modelo base K2-Horizon-7B, no documentados en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IFM/K2-Horizon-7B-Uno-Plus
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio uno-plus: https://github.com/MBZUAI-IFM/uno-plus
- Script de entrenamiento: https://github.com/MBZUAI-IFM/uno-plus/tree/main/scripts/k2h-7b
- Dataset GPQA (acceso restringido): https://huggingface.co/datasets/Idavidrein/gpqa
