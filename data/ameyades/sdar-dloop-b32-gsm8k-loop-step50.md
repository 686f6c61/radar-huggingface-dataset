# ameyades/sdar-dloop-b32-gsm8k-loop-step50

## Resumen

Parcae-SDAR (checkpoint step 50) es un ajuste fino mediante LoRA de rango 32 sobre el backbone congelado JetLM/SDAR-1.7B-Chat-b32, un modelo de generacion de texto con arquitectura de difusion por bloques (block-diffusion). Lo desarrolla el usuario ameyades y su interes no reside en el backbone, sino en el mecanismo de bucle adaptativo: la LoRA solo se aplica en una pasada latente extra cuando un paso de denoising tiene una confianza inferior a 0,90, con un maximo de dos pasadas adicionales. El entrenamiento se realizo con GRPO sobre GSM8K, partiendo del paso 25 y continuando 25 pasos mas a un learning rate de 1,5e-5 y un peso KL de 0,04.

El resultado principal es una mejora de 76,12% avg@3 en GSM8K frente al 71,90% del modelo congelado, con una longitud media de respuesta algo menor (212,8 frente a 247,8 tokens) y una latencia superior (0,54 s frente a 0,31 s) debido a las pasadas extra. La ganancia no se traslada a MATH-500 (49,73% frente a 49,93%), lo que sugiere que el ajuste esta muy especializado en el dominio de GSM8K. El modelo tiene 2.043.409.408 parametros en el repositorio y un tamano de 4,1 GB.

Es relevante ahora por su enfoque metodologico: demuestra que un mecanismo de computo adaptativo condicionado por la incertidumbre puede superar a un LoRA equivalente aplicado en la pasada ordinaria (70,66%) y a una variante entrenada con hiperparametros distintos (73,19%). No obstante, el autor advierte que ni el disparador de incertidumbre ni el limite de dos pasadas fueron ablacionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (SDAR) con LoRA de rango 32 en capas 14-19 |
| Parametros totales | 2.043.409.408 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | JetLM/SDAR-1.7B-Chat-b32 |
| Tamano del repositorio | 4,1 GB |
| Block length | 32 |
| Denoising steps | 32 |
| Estrategia de remasking | low_confidence_dynamic |
| Umbral de confianza | 0,90 |
| Maximo de pasadas extra | 2 |

## Arquitectura y entrenamiento

El modelo hereda el backbone SDAR de JetLM, una arquitectura de difusion por bloques que genera texto mediante pasos de denoising sobre bloques de 32 tokens, en lugar de la decodificacion autoregresiva clasica. Sobre ese backbone congelado se anade una LoRA de rango 32 en las capas 14 a 19. La innovacion es el bucle adaptativo: la LoRA no se aplica en la pasada ordinaria, sino unicamente en una pasada latente extra que se dispara cuando un paso de denoising cae por debajo del umbral de confianza 0,90, con un tope de dos pasadas adicionales. Segun el autor, el bucle se activo en el 46% de los pasos de denoising, unas 0,88 pasadas extra por paso de media.

El entrenamiento se realizo con GRPO sobre GSM8K. El checkpoint reportado es el paso 50 global, que corresponde al paso 25 de la segunda etapa (el archivo `checkpoint-step-25` es precisamente ese paso global 50). La segunda etapa continuo 25 pasos desde el paso 25 con learning rate 1,5e-5 y peso KL 0,04. El autor reporta hashes SHA256 del backbone completo (`5c0de8985f8251103586c1a1`) y de un probe64 (`fac1a29ca61415d3dcd9675d`). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla de GSM8K.

## Capacidades

- Generacion de texto en modo difusion por bloques con decodificacion adaptativa.
- Razonamiento matematico de tipo escolar (GSM8K), con mejora demostrada sobre el backbone congelado.
- Computo adaptativo condicionado por confianza: pasadas extra solo cuando el modelo lo necesita.
- Soporte de muestreo multiple (temperatura 1,0 con top-p 1,0 y top-k 0) y decodificacion greedy (temperatura 0).
- Conversacional, segun los tags del repositorio (heredado del modelo base Chat).
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- El modelo no usa la llamada `generate()` estandar de Hugging Face: requiere el paquete `sdar_dloop` para decodificar.

## Casos de uso

- Evaluacion de investigacion en decodificacion adaptativa: sirve como referencia reproducible para estudiar como el computo extra condicionado por incertidumbre afecta a la precision en tareas de razonamiento, con harness y semilla documentados (seed 42, block length 32, 32 pasos de denoising).
- Razonamiento matematico de nivel escolar en entornos controlados: el modelo alcanza 76,12% avg@3 en GSM8K, adecuado para prototipos de tutoria o resolucion de problemas aritmeticos de primaria y secundaria donde se acepta una latencia de ~0,54 s por respuesta.
- Linea base para comparativas de metodos de ajuste: el autor publica resultados de LoRA en pasada ordinaria (70,66%) y con otros hiperparametros (73,19%), lo que permite usar este checkpoint como punto de comparacion en experimentos de RL sobre modelos de difusion.
- Investigacion sobre asignacion dinamica de computo: el registro de cuando se dispara el bucle (46% de los pasos) permite analizar el coste computacional frente a la ganancia de precision en pipelines de inferencia con presupuesto variable.
- Generacion de cadenas de razonamiento con muestreo multiple: con temperatura 1,0 y tres muestras se obtiene 88,25% any@3, util para sistemas que pueden verificar y seleccionar entre varias soluciones candidatas.
- Reproduccion de experimentos de GRPO: el checkpoint y los hiperparametros (learning rate, peso KL, continuacion desde el paso 25) permiten replicar el entrenamiento en entornos de investigacion con GPU unica.

## Benchmarks y rendimiento

| Benchmark | Metrica | Parcae-SDAR step 50 | Modelo congelado |
|---|---|---|---|
| GSM8K | avg@3 | 76,12% | 71,90% |
| GSM8K | any@3 | 88,25% | No disponible |
| GSM8K | Longitud media | 212,8 tokens | 247,8 tokens |
| GSM8K | Latencia | 0,54 s | 0,31 s |
| MATH-500 | avg@3 | 49,73% | 49,93% |

Comparativas internas reportadas por el autor en GSM8K:

| Variante | avg@3 |
|---|---|
| Parcae-SDAR step 50 (bucle adaptativo) | 76,12% |
| LoRA en pasada ordinaria (mismo LR y KL) | 70,66% |
| LoRA con LR 2e-4 y KL 0,005 | 73,19% |

Pruebas de McNemar entre step 50 y la variante de 73,19%: empate en resolver un problema al menos una vez (77 frente a 60 desacuerdos, p exacta = 0,17); ventaja de Parcae-SDAR en dos de tres muestras (118 frente a 85, p = 0,024) y en las tres muestras (203 frente a 137, p = 0,00041). El harness completo usa block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, correccion estricta de `\boxed{}` y seed 42 sobre los 1.319 problemas del test.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB en safetensors (2,04B parametros en fp16/bf16). En fp16 se estiman unos 4-5 GB de VRAM mas KV cache; en cuantizacion de 8 bits unos 2,5-3 GB y en 4 bits unos 1,5-2 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el autor ejecuta con `--device cuda`; por tamano, cabe en RTX 3090, RTX 4090, A100, H100 y GPUs consumer con 8 GB o mas en cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB con cuantizacion; en fp16 se recomienda 8 GB o mas.
- Opciones de despliegue: el modelo no funciona con `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` (`python -m sdar_dloop.generate`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia reportada de 0,54 s por respuesta en GSM8K frente a 0,31 s del modelo congelado; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 50 | 2,04B | No disponible | 76,12% avg@3 | No disponible | Hugging Face (ameyades) |
| JetLM/SDAR-1.7B-Chat-b32 (base congelado) | ~1,7B | No disponible | 71,90% avg@3 | No disponible | Hugging Face (JetLM) |
| LoRA en pasada ordinaria (misma receta) | 2,04B | No disponible | 70,66% avg@3 | No disponible | No disponible |
| LoRA LR 2e-4 / KL 0,005 | 2,04B | No disponible | 73,19% avg@3 | No disponible | No disponible |

No se dispone de comparativas con modelos de difusion de texto de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia en GSM8K no se traslada a MATH-500 (49,73% frente a 49,93% del congelado): el ajuste esta especializado en el dominio de GSM8K y no mejora el razonamiento matematico general.
- El disparador de incertidumbre (umbral 0,90) y el limite de dos pasadas no fueron ablacionados; el autor los describe como parte de la receta, no como un resultado validado.
- El modelo no usa `generate()` estandar de Hugging Face: requiere el paquete `sdar_dloop`, lo que limita su integracion en pipelines existentes y en servidores de inferencia habituales.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles; el backbone es de tipo Chat pero no hay documentacion multilingue.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Latencia un 74% superior al modelo congelado (0,54 s frente a 0,31 s) por las pasadas extra, relevante en produccion con requisitos de tiempo real.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo es un ajuste de investigacion con 90 descargas y sin likes, sin validacion externa.
- Sesgos conocidos no documentados; al estar entrenado con GRPO sobre GSM8K, puede presentar sobreajuste a ese formato de problema y a la correccion estricta de `\boxed{}`.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
