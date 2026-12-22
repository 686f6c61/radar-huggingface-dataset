# GaTech-EIC/Qwen3-8B-TriAD

## Resumen

Qwen3-8B-TriAD es un modelo borrador (draft model) para decodificacion especulativa sin perdida sobre Qwen/Qwen3-8B, desarrollado por GaTech-EIC (Georgia Tech, grupo EIC). No es un modelo generativo autonomo: su funcion es proponer 15 tokens en una sola pasada paralela que el modelo objetivo sin modificar verifica, de modo que la distribucion de salida final es exactamente la de Qwen3-8B. Esta asociado al articulo "TriAD: A Tri-Mode Autoregressive-Diffusion Language Model" (arXiv 2612.29567).

Tecnicamente reutiliza las ultimas 16 capas del decodificador del modelo objetivo reorganizadas como 8 pares secuenciales de capas, y lee la propia cache KV del modelo objetivo. El repositorio contiene unicamente los pesos entrenables: un adaptador LoRA de 580 MB (r=256, alpha=128) mas copias entrenadas de las normas, los embeddings y la LM head; los pesos congelados provienen de Qwen/Qwen3-8B.

Su relevancia actual es de infraestructura: permite acelerar la inferencia de un modelo de 8B con una mejora reportada de hasta 6,89x en throughput de decodificacion en un H200 con batch 1, sin degradar la calidad de la salida. El repositorio tiene 11 descargas y 0 likes en el momento de la consulta, por lo que es un artefacto de investigacion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa sobre transformer Qwen3-8B: 8 pares secuenciales de capas derivados de las ultimas 16 capas del objetivo, con LoRA y parametros entrenados de normas, embeddings y LM head |
| Parametros totales | No disponible (adaptador LoRA de 580 MB; pesos congelados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; hereda la del modelo objetivo Qwen3-8B |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El borrador se construye sobre las ultimas 16 capas del decodificador de Qwen3-8B, reutilizadas como 8 pares de capas secuenciales (`draft_pair_mode: seq`, 8 tail pairs, ancho de bloque 16, token de mascara 151669). Lee la cache KV del propio modelo objetivo y propone 15 tokens en una pasada paralela; el modelo objetivo verifica esas propuestas sin modificaciones, lo que garantiza una decodificacion sin perdida (la distribucion de salida coincide exactamente con la del objetivo). El adaptador es un LoRA con r=256 y alpha=128 aplicado a q/k/v/o de las capas 20-35 y a la FFN fusionada, junto con embeddings, LM head y normas entrenadas.

El entrenamiento consta de dos etapas sobre 4 GPU, con batch global de 256 x 2.048 tokens y aproximadamente 15,7B tokens de entrenamiento en total. La etapa 1 (CE) dura 20.000 pasos con learning rate 5e-4 y usa cross-entropy anclada con pesos por posicion (gamma=7). La etapa 2 (NLD) dura 10.000 pasos con learning rate 1e-4 y aplica matching de distribucion frente al objetivo congelado (KL + TV sobre el soporte top-200, T=3) mas CE sobre el argmax del objetivo, muestreando borradores a T=1 durante el entrenamiento. Los datasets asociados son `GaTech-EIC/Qwen3-8B-TriAD-Dataset` y `GaTech-EIC/Qwen3-8B-TriAD-Dataset-Packed-2048`.

## Capacidades

- Generacion de texto en modo borrador para decodificacion especulativa sobre Qwen3-8B; no es un modelo independiente de generacion.
- Propuesta de 15 tokens por pasada paralela, verificados por el objetivo sin perdida de exactitud.
- Reutilizacion de la cache KV del modelo objetivo para reducir el coste del borrador.
- Soporte de dos regimenes de muestreo evaluados: T=0 (greedy) y T=1.
- Capacidades de codigo, matematicas y razonamiento heredadas del objetivo Qwen3-8B, evaluadas en GSM8K, MATH-500, AIME25, HumanEval, MBPP, LiveCodeBench y MT-Bench.
- Compatibilidad con el tokenizador Qwen3 mas el token de mascara `|<MASK>|` (id 151669, dentro del tamano de vocabulario original).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (depende del modelo objetivo).

## Casos de uso

- Aceleracion de servidores de inferencia con Qwen3-8B: desplegar el borrador junto al objetivo para multiplicar el throughput de decodificacion (hasta 6,89x en H200, batch 1) manteniendo la distribucion de salida identica, util en APIs de chat de alto volumen.
- Evaluacion de tareas de razonamiento matematico: usar el pipeline `triad-eval` con `--method triad --task gsm8k --temperature 0` para obtener respuestas de Qwen3-8B con menor latencia en benchmarks como GSM8K, MATH-500 o AIME25.
- Generacion de codigo en produccion: acelerar completados de codigo en tareas HumanEval, MBPP y LiveCodeBench donde la latencia por token es critica, sin cambiar la calidad respecto al objetivo.
- Servicios de chat multi-turno con MT-Bench: mantener conversaciones con la calidad de Qwen3-8B y una velocidad de decodificacion varias veces superior, especialmente con muestreo greedy (T=0).
- Investigacion en decodificacion especulativa: servir como referencia reproducible para comparar borradores TriAD frente a otros esquemas, dado que el codigo y los datasets estan publicados.
- Despliegue en entornos con GPU de gama alta: aprovechar el borrador cuando el cuello de botella es la latencia de decodificacion y se dispone de H200 o GPUs equivalentes con memoria suficiente para el objetivo y el adaptador.
- Integracion en pipelines de evaluacion automatizada: emplear el paquete `eval` del repositorio para medir speedup y exactitud en tareas concretas antes de adoptar el borrador en produccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (un H200, batch 1, Qwen3-8B, razonamiento desactivado). La metrica es el speedup de throughput de decodificacion extremo a extremo relativo a Qwen3-8B autorregresivo en la misma GPU (mejor de 3 ejecuciones; la media de 3 ejecuciones es 5,34x a T=0 y 4,32x a T=1).

| T | GSM8K | MATH-500 | AIME25 | HumanEval | MBPP | LiveCodeBench | MT-Bench | Mean |
|---|---|---|---|---|---|---|---|---|
| 0 speedup | 6,89x | 6,64x | 5,38x | 5,66x | 5,18x | 5,73x | 2,82x | 5,47x |
| 1 speedup | 5,79x | 4,95x | 3,34x | 4,24x | 4,47x | 5,35x | 2,51x | 4,38x |

No se han publicado resultados de exactitud (accuracy) de benchmarks en la informacion disponible; la decodificacion es sin perdida por construccion, por lo que la calidad coincide con la de Qwen3-8B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 580 MB y el repositorio 0,6 GB, pero la inferencia requiere cargar ademas los pesos congelados de Qwen3-8B.
- GPU recomendadas: los resultados se reportan en una H200 con batch 1; no se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: paquete de evaluacion del repositorio TriAD (`pip install -e eval`, comando `triad-eval`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: speedup medio de 5,47x (T=0) y 4,38x (T=1) en el mejor de 3 ejecuciones sobre H200, batch 1; no se reportan valores absolutos de latencia o tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros borradores de decodificacion especulativa ni comparativas con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3-8B como modelo objetivo y su cache KV; no puede usarse solo para generar texto.
- Los resultados de speedup se miden en un H200 con batch 1 y razonamiento desactivado; el rendimiento en otras GPU, batches mayores o con modo de razonamiento activado no esta documentado.
- El speedup en MT-Bench es notablemente inferior al de las tareas de codigo y matematicas (2,82x a T=0 y 2,51x a T=1 frente a valores superiores a 5x en varias tareas).
- El token de mascara `|<MASK>|` (id 151669) se anade al tokenizador; cualquier integracion debe usar los ficheros de tokenizador del repositorio para evitar discrepancias.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada; dependen del modelo objetivo Qwen3-8B.
- Licencia apache-2.0 en el repositorio del adaptador; deben respetarse tambien los terminos del modelo base Qwen/Qwen3-8B.
- Repositorio con muy poca adopcion (11 descargas, 0 likes) y creado en diciembre de 2026; conviene validar el soporte del paquete `eval` antes de usarlo en produccion.
- No se documentan tipos de cuantizacion ni compatibilidad con motores de inferencia habituales, lo que limita su despliegue directo fuera del pipeline de evaluacion publicado.

## Enlaces

- Hugging Face: https://huggingface.co/GaTech-EIC/Qwen3-8B-TriAD
- Paper: https://arxiv.org/abs/2612.29567
- Codigo: https://github.com/GATECH-EIC/TriAD
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/GaTech-EIC/Qwen3-8B-TriAD-Dataset
- Dataset empaquetado: https://huggingface.co/datasets/GaTech-EIC/Qwen3-8B-TriAD-Dataset-Packed-2048
