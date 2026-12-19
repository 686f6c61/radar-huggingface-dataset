# IFM/K2-Horizon-3.7B-Uno-Plus

## Resumen

K2-Horizon-3.7B-Uno-Plus es un adaptador de decodificacion especulativa publicado por IFM (MBZUAI-IFM) para el modelo base IFM/K2-Horizon-3.7B, un transformer de 3.700 millones de parametros orientado a generacion de texto. No es un modelo autonomo: se carga junto al base congelado, que verifica cada token propuesto y garantiza una decodificacion sin perdida, de modo que las salidas siguen exactamente la distribucion de muestreo del modelo base.

El adaptador combina un LoRA de difusion por bloques con omision de capas (rango 128, alpha 2048) aplicado a 18 de las 36 capas del transformer, que redacta un bloque completo de tokens en un unico forward pass, y una cabeza causal ligera (rango 256) que condiciona cada posicion del borrador al token propuesto anterior. El resultado es una aceleracion de hasta 2,22x en concurrencia 1 y de 1,42x en concurrencia 64, medida sobre una H200.

Su relevancia radica en que aplica decodificacion especulativa por difusion de bloques a un modelo de 3,7B con recetas de entrenamiento mejoradas (Uno-Plus), reduciendo la latencia de inferencia sin sacrificar calidad ni cambiar la distribucion de salida. El repositorio ocupa 2,1 GB e incluye los pesos del adaptador en safetensors, pensados para servirse con el motor SGLang unificado del proyecto uno-plus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 36 capas (modelo base) con adaptador de decodificacion especulativa por difusion de bloques (LoRA skip-layer + cabeza causal) |
| Parametros totales | 3.700 millones en el modelo base; adaptador: LoRA rango 128 (18/36 capas) + cabeza causal rango 256 (tamano de repo 2,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks de SPEED-Bench cubren entradas de hasta 32K tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador se aplica sobre el base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `rectifier_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base K2-Horizon-3.7B es un transformer de 36 capas con 3.700 millones de parametros. El adaptador Uno-Plus implementa decodificacion especulativa por difusion de bloques: un LoRA de rango 128 y alpha 2048, aplicado a 18 de las 36 capas con omision de capas, propone un bloque lineal de N tokens en un solo forward pass; una cabeza causal ligera de rango 256 condiciona cada posicion del borrador al token propuesto anterior, y una cabeza de confianza adicional (rango 256) participa en el proceso de entrenamiento. El modelo base congelado verifica cada token propuesto, por lo que la salida es sin perdida respecto a la distribucion del base.

El entrenamiento se realizo con el framework uno-plus sobre 8 nodos H200, usando rollouts autogenerados de OpenThoughts-3 (shards Arrow de 4K), tamano de bloque 8 y una perdida de destilacion ponderada por posicion con peso `exp(-j/(B-1))` en la posicion j del bloque. Se ejecutaron 9375 pasos con `lr=5e-5`. La evaluacion de aceptacion se realizo sobre una suite de 12 benchmarks, con una ejecucion por forma de borrador.

## Capacidades

- Generacion de texto autoregresiva con la misma distribucion de muestreo que el modelo base IFM/K2-Horizon-3.7B (decodificacion especulativa sin perdida).
- Aceleracion de inferencia mediante borradores de bloque lineal (`b4`, `b8`, `b16`) y arboles de borrador (`T(F,K,Q)`), con longitudes de aceptacion de hasta 4,53 tokens por ciclo de borrador-verificacion.
- Razonamiento y resolucion de problemas evaluados en GSM8K, MATH500, MBPP, HumanEval y MT-Bench (suite de evaluacion del proyecto).
- Generacion de codigo evaluada en HumanEval y MBPP.
- Conversacion multi-turno (MT-Bench) y modo chat en el script de generacion del proyecto.
- Servido con el motor SGLang unificado de uno-plus.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Servido de alta concurrencia en produccion: con SGLang y el adaptador Uno-Plus, el modelo ofrece entre 1,42x y 2,22x de aceleracion sobre la linea base autoregresiva segun la concurrencia (hasta 64 peticiones simultaneas), lo que reduce coste por token en despliegues con muchos usuarios.
- Generacion de codigo asistida: el modelo base se evalua en HumanEval y MBPP y el adaptador acelera la generacion de respuestas largas (hasta 4096 tokens nuevos), adecuado para autocompletado y generacion de funciones en entornos interactivos.
- Razonamiento matematico: evaluado en GSM8K y MATH500; la decodificacion especulativa mantiene la precision del base mientras reduce la latencia en cadenas de razonamiento largas.
- Chat multi-turno: evaluado en MT-Bench y soportado via `--chat` en el script de generacion; la ventana de contexto larga (entradas de hasta 32K en SPEED-Bench) permite conversaciones con historial extenso.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el repositorio incluye una suite de 12 benchmarks y scripts para comparar Uno frente a la linea base autoregresiva en las mismas prompts.
- Investigacion en difusion de bloques aplicada a LLMs: el adaptador y la receta de entrenamiento (Uno-Plus) sirven como referencia reproducible para experimentar con borradores por difusion y cabezas causales.
- Despliegue en entornos con GPU de gama alta: medido en una H200 con TP1, orientado a servidores con concurrencia moderada a alta donde la latencia por token es critica.

## Benchmarks y rendimiento

Aceleracion maxima sobre la linea base autoregresiva del mismo modelo base (media geometrica de tok/s en GSM8K, MATH500, HumanEval, MBPP y MT-Bench), en una NVIDIA H200 (T=1.0, top-p=0.95, top-k=20, max 4096 tokens nuevos):

| Concurrencia | 1 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Speedup | 2,22x | 2,12x | 1,97x | 1,70x | 1,42x |
| Mejor forma | `b16` | `b8` | `b8` | `b8` | `b4` |

Longitud media de aceptacion por ciclo de borrador-verificacion (2x tokens por forward):

| Forma | `b4` | `b8` | `b16` | `T(8,16,16)` | `T(16,32,32)` | `T(16,64,64)` |
|---|---|---|---|---|---|---|
| Longitud de aceptacion | 3,45 | 3,90 | 4,02 | 4,02 | 4,31 | 4,53 |

SPEED-Bench (speedup sobre la linea base AR, `b8`, hasta 4096 tokens nuevos, H200 TP1, incluyendo compilacion de kernels en el primer uso):

| Longitud de entrada | C=1 | C=8 | C=16 | C=32 | C=64 |
|---|---|---|---|---|---|
| 1K | 1,55x | 1,55x | 1,49x | 1,35x | 1,10x |
| 2K | 1,55x | 1,57x | 1,51x | 1,39x | 1,16x |
| 8K | 1,56x | 1,61x | 1,56x | 1,46x | 1,36x |
| 16K | 1,60x | 1,61x | 1,58x | 1,53x | 1,48x |
| 32K | 1,59x | 1,59x | 1,56x | 1,57x | 1,57x |

No se han publicado resultados de precision (accuracy) por benchmark en la informacion disponible; la model card remite a la suite de evaluacion del repositorio uno-plus para medirlos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 3.700 millones de parametros y el adaptador ocupa 2,1 GB en safetensors; la VRAM concreta depende de la cuantizacion y del motor de servido.
- GPU recomendadas: las mediciones se realizaron en una NVIDIA H200 con TP1; el entrenamiento uso 8 nodos H200.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: SGLang unificado del proyecto uno-plus (`scripts/k2h-3.7b/serve.sh`), con descarga del base y del adaptador via `huggingface-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: speedups de 1,42x a 2,22x sobre la linea base AR segun concurrencia; speedups de 1,10x a 1,61x en SPEED-Bench segun longitud de entrada y concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IFM/K2-Horizon-3.7B-Uno-Plus | 3,7B (base) + adaptador | No disponible | Decodificacion especulativa por difusion de bloques | No disponible | Hugging Face (IFM) |
| IFM/K2-Horizon-3.7B | 3,7B | No disponible | Transformer autoregresivo base | No disponible | Hugging Face (IFM) |
| Otros modelos de ~3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica referencia directa es el modelo base IFM/K2-Horizon-3.7B, frente al cual el adaptador ofrece las aceleraciones indicadas sin alterar la distribucion de salida.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base IFM/K2-Horizon-3.7B congelado; sin el base no hay inferencia.
- La aceleracion depende de la forma de borrador y de la concurrencia: el mejor resultado es 2,22x en concurrencia 1, pero baja a 1,42x en concurrencia 64; en SPEED-Bench con C=64 y entradas de 1K el speedup es solo 1,10x.
- El despliegue esta ligado al motor SGLang unificado del proyecto uno-plus; no se documentan otros motores.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no estan disponibles; no hay garantia documentada de cobertura multilingue.
- No se publican resultados de precision por benchmark; solo speedups y longitudes de aceptacion.
- La evaluacion con GPQA requiere aceptar terminos en el Hub y ejecutar `huggingface-cli login`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser decodificacion sin perdida, hereda el comportamiento del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IFM/K2-Horizon-3.7B-Uno-Plus
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Repositorio uno-plus: https://github.com/MBZUAI-IFM/uno-plus
- Scripts de entrenamiento: https://github.com/MBZUAI-IFM/uno-plus/tree/main/scripts/k2h-3.7b
- Dataset GPQA (con acceso restringido): https://huggingface.co/datasets/Idavidrein/gpqa
