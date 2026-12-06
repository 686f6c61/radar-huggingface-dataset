# IFM/K2-Horizon-MoVA-36B-A4B-Uno-Plus

## Resumen

K2-Horizon-MoVA-36B-A4B-Uno-Plus es un adaptador de decodificación especulativa (speculative decoding) publicado por IFM sobre el modelo base IFM/K2-Horizon-MoVA-36B-A4B. No es un modelo generativo autónomo: se trata de un conjunto de pesos LoRA y una cabeza causal ligera que aceleran la inferencia del modelo base sin alterar su salida. El modelo base es un transformer de mezcla de expertos (MoE) de 36 000 millones de parámetros totales con 4 000 millones activos, según indica el propio identificador.

La innovación principal es el uso de un borrador por difusión de bloques (block-diffusion) sobre los expertos compartidos, combinado con una cabeza causal de rango 256 que condiciona cada posición del borrador al token propuesto anterior. El modelo base congelado verifica cada token borradorado, lo que garantiza paridad exacta de salida en decodificación greedy y paridad exacta de distribución en muestreo estocástico.

Es relevante porque demuestra que se puede obtener una aceleración de hasta 1,68x sobre la línea base autorregresiva en una GPU H200 sin sacrificar calidad de salida, integrando el borrador dentro de la propia arquitectura MoE del modelo base en lugar de emplear un modelo draft separado. El checkpoint se distribuye como adaptador (1,3 GB) y requiere el modelo base y el motor SGLang parcheado del repositorio uno-plus para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificación especulativa con block-diffusion LoRA sobre modelo base MoE (transformer con 64 expertos de valor y 100 expertos FFN enrutados) |
| Parametros totales | 36B en el modelo base; el adaptador es un conjunto LoRA (rango 128, alpha 2048) mas una cabeza causal de rango 256 |
| Parametros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible (el modelo base no especifica contexto en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, mova/lora.safetensors, rectifier_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador combina dos componentes. Por un lado, un LoRA de difusión de bloques compartido entre los 64 expertos de valor y los 100 expertos FFN enrutados del modelo base, con rango 128 y alpha 2048, que se aplica sobre la proyección de salida (o_proj) y permite borradorar un bloque completo de tokens en un solo paso forward. Por otro, una cabeza causal ligera (rectifier_model.safetensors, rango 256) que condiciona cada posición del borrador al token propuesto inmediatamente anterior, corrigiendo la falta de causalidad inherente al borrador por difusión.

El entrenamiento se realizó con el framework uno-plus sobre 16 nodos H200, usando shards Arrow multi-span de OpenThoughts-3, tamaño de bloque 8 y una pérdida de destilación ponderada por posición con peso exp(-j/(B-1)) en la posición j del bloque. Se ejecutaron 9375 pasos con lr=5e-5, LoRA de experto compartido atado (tied) y la cabeza causal de rango 256. La verificación la realiza siempre el modelo base congelado, de modo que el adaptador solo propone y el base valida.

## Capacidades

- Aceleración de inferencia por decodificación especulativa: borrador de bloques de tokens verificados por el modelo base, con paridad exacta de salida en greedy y de distribución en muestreo.
- Generación de texto heredada del modelo base K2-Horizon-MoVA-36B-A4B (razonamiento, código, matemáticas y conversación, según los benchmarks citados: GSM8K, MATH500, HumanEval, MBPP, MT-Bench).
- Soporte de formas de borrador configurables: bloques lineales (b4, b8, b16) y árboles de borrador T(F,K,Q).
- Integración con SGLang mediante el motor unificado del repositorio uno-plus, con kernels rápidos de LoRA por experto (flag --uno-mova-lora).
- No aporta capacidades nuevas de tool calling, agentes, visión o audio por sí mismo; estas dependerían del modelo base, sobre el que no se detallan en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia de alto rendimiento: desplegar el modelo base con este adaptador en SGLang para reducir la latencia por token en producción, aprovechando la aceleración de 1,46x-1,68x según concurrencia medida en H200.
- Atención al cliente automatizada: usar el modelo base acelerado para conversaciones multi-turno donde el coste por token importa, manteniendo la paridad exacta de salida que exige un sistema en producción.
- Generación de código en pipelines: acelerar la generación en tareas tipo HumanEval/MBPP con el adaptador b8, que rinde mejor a partir de concurrencia 8 y empata en concurrencia 1.
- Razonamiento matemático por lotes: procesar cargas de GSM8K y MATH500 con mayor throughput manteniendo la precisión downstream verificada frente a la línea base AR.
- Evaluación comparativa de técnicas de decodificación especulativa: emplear los scripts eval.sh del repositorio para medir paridad de precisión y longitud de aceptación (TPF) frente a la línea base.
- Despliegue con caché KV ajustada: en contextos de 8K y 16K, planificar la concurrencia efectiva (limitada a 24,6 y 13,6 respectivamente por la capacidad de KV-cache en una sola GPU) para no saturar el servicio.
- Investigación en decodificación por difusión de bloques: reutilizar la receta de entrenamiento (block size 8, pérdida ponderada por posición) como base para experimentos con otros modelos MoE.

## Benchmarks y rendimiento

Aceleración sobre la línea base autorregresiva del mismo modelo base, media geométrica de tok/s en GSM8K, MATH500, HumanEval, MBPP y MT-Bench, en una NVIDIA H200 a TP1 (T=1.0, top-p=0.95, top-k=20, máx. 4096 tokens nuevos):

| Concurrencia | 1 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Speedup | 1,68x | 1,68x | 1,54x | 1,49x | 1,46x |
| Mejor forma | T(16,32,32) | b8 | b8 | b8 | b8 |

Longitud de aceptación media por ciclo borrador-verificación (2x tokens por forward):

| Forma | b4 | b8 | b16 | T(8,16,16) | T(16,32,32) | T(16,64,64) |
|---|---|---|---|---|---|---|
| Longitud de aceptación | 3,82 | 4,71 | 4,98 | 4,99 | 5,53 | 5,77 |

SPEED-Bench con b8, 4096 tokens de salida, H200 a TP1:

| Longitud de entrada | C=1 | C=8 | C=16 | C=32 | C=64 |
|---|---|---|---|---|---|
| 1K | 1,29x | 1,40x | 1,27x | 1,28x | 1,24x |
| 2K | 1,33x | 1,44x | 1,30x | 1,32x | 1,30x |
| 8K | 1,34x | 1,52x | 1,38x | 1,40x* | 1,42x* |
| 16K | 1,41x | 1,54x | 1,44x* | 1,44x* | 1,45x* |

*La capacidad de KV-cache en una sola GPU limita la concurrencia efectiva a 24,6 (8K) y 13,6 (16K).

No se han publicado resultados de benchmarks de precisión absoluta (MMLU, HumanEval, etc.) del modelo base en la información disponible; solo se declara paridad de precisión downstream frente a la línea base AR.

## Requisitos de hardware

- El adaptador pesa 1,3 GB, pero requiere cargar el modelo base MoE de 36B (4B activos); la VRAM total depende del modelo base y de su cuantización, dato no disponible.
- GPU de referencia en las mediciones: NVIDIA H200 única a TP1.
- Entrenamiento realizado en 16 nodos H200.
- No se especifica si cabe en GPU de consumo (RTX 4090, etc.) para el modelo base; el adaptador por sí solo no es suficiente.
- Despliegue mediante SGLang con el motor unificado del repositorio uno-plus (flag --uno-mova-lora y kernels rápidos de LoRA por experto); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: speedup de 1,46x-1,68x sobre la línea base AR; latencia absoluta en tok/s no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-Uno-Plus | 36B (4B activos) + adaptador | no disponible | Decodificación especulativa con block-diffusion LoRA | no disponible | Hugging Face (adaptador) |
| K2-Horizon-MoVA-36B-A4B (base) | 36B (4B activos) | no disponible | MoE autorregresivo | no disponible | Hugging Face |
| EAGLE / EAGLE-2 (referencia genérica) | Adaptador ligero sobre modelo base | Depende del base | Decodificación especulativa con cabeza de borrador | Varía | Repositorios públicos |
| Medusa (referencia genérica) | Cabezas adicionales sobre modelo base | Depende del base | Decodificación especulativa con múltiples cabezas | Varía | Repositorios públicos |

No se dispone de datos de rendimiento de los comparadores en la información proporcionada; la comparación se limita a la categoría y el enfoque.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base IFM/K2-Horizon-MoVA-36B-A4B y el motor SGLang parcheado de uno-plus; no funciona con servidores estándar sin ese fork.
- La aceleración depende de la concurrencia y la longitud de entrada; en C=1 con entradas de 1K el speedup baja a 1,29x.
- La concurrencia efectiva está limitada por la capacidad de KV-cache en una sola GPU (24,6 en 8K y 13,6 en 16K), lo que puede degradar el throughput en despliegues de contexto largo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del modelo base.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; heredados del modelo base y de los datos OpenThoughts-3 usados en el entrenamiento del adaptador.
- La paridad de salida solo está garantizada en decodificación greedy (exacta) y en muestreo estocástico (de distribución); no se documentan garantías bajo otras estrategias de muestreo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-Uno-Plus
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Repositorio uno-plus: https://github.com/MBZUAI-IFM/uno-plus
- Script de servicio: https://github.com/MBZUAI-IFM/uno-plus/tree/main/scripts/mova-36b
- Script de entrenamiento: https://github.com/MBZUAI-IFM/uno-plus/tree/main/scripts/mova-36b
- Cita (Uno-Plus: Improved Training Recipes for Diffusion-augmented LLMs, Chen et al., 2026): https://github.com/MBZUAI-IFM/uno-plus
