# 1bit-MONSTER/Mamba-370M-GGUF

## Resumen

Mamba-370M-GGUF es una conversión al formato GGUF del modelo Zyphra/Mamba-370M, publicada por el usuario 1bit-MONSTER. El modelo base es un transformer de estado (SSM) puro de la familia Mamba-1, sin mecanismos de atención ni capas MoE, desarrollado originalmente por Zyphra. Con 371.516.416 parámetros, se trata de un modelo pequeño orientado a experimentación con arquitecturas SSM y a servir como caso de referencia en la validación de kernels de inferencia.

La relevancia de esta publicación no reside en el modelo en sí, sino en la documentación técnica que la acompaña: el autor corrige un fallo de corrección y rendimiento en el kernel `SSM_SCAN` de Mamba-1 sobre Vulkan, elevando la velocidad de decodificación de 25,8 a 173,5 tok/s en hardware Strix Halo. El repositorio incluye además una evaluación de calidad de las cuantizaciones mediante divergencia KL frente al f16, con la conclusión explícita de que ninguna cuantización alcanza el umbral de calidad del autor.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y el repositorio ocupa 2,0 GB. Es un artefacto de nicho: útil para quienes trabajan con SSM en llama.cpp o en el motor 1bit, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM puro, sin atención ni MoE) |
| Parametros totales | 371.516.416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q4_0, IQ4_XS y Q3_K_M pendientes de publicación) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Zyphra/Mamba-370M emplea la arquitectura Mamba-1, un modelo de espacio de estados selectivo que sustituye la atención por un mecanismo de recurrencia con parámetros dependientes de la entrada. Esto permite un coste de inferencia lineal con la longitud de secuencia, en lugar del coste cuadrático de la atención. No incorpora capas de atención ni mezcla de expertos. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card original de Zyphra, no incluida aquí.

La innovación técnica documentada en este repositorio es la corrección del kernel `SSM_SCAN` sobre Vulkan. Según el autor, el kernel presentaba una brecha de corrección y rendimiento que limitaba severamente la decodificación; tras el arreglo, el modelo pasó de 25,8 a 173,5 tok/s en Strix Halo. También se documenta un bug en el matmul repacked de CPU de llama.cpp para pesos q4_0 e iq4_nl, que leía la entrada `ssm_dt` estridada de Mamba como si estuviera empaquetada; el fallo está corregido en el fork del autor y afecta a las cuantizaciones Q4_0, IQ4_XS y Q3_K_M, que por eso no se publican todavía.

## Capacidades

- Generación de texto autoregresiva mediante arquitectura SSM.
- Modelo base sin ajuste de instrucciones: no se documenta soporte de chat, tool calling ni function calling.
- No se documentan capacidades de razonamiento multi-paso, agentes ni modo thinking.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sirve como caso de referencia para validar kernels SSM en llama.cpp y en el motor 1bit.

## Casos de uso

- Validación de kernels SSM: el repositorio existe para reproducir la corrección del kernel `SSM_SCAN` de Vulkan y medir el salto de 25,8 a 173,5 tok/s en Strix Halo; es el escenario principal y documentado.
- Pruebas de regresión en llama.cpp: al ser un Mamba-1 puro, permite detectar fallos en rutas de código específicas de SSM, como el bug de matmul repacked en CPU con pesos q4_0 e iq4_nl.
- Investigación sobre cuantización de SSM: la tabla de divergencia KL frente al f16 ofrece datos concretos sobre la sensibilidad de Mamba-1 a la cuantización, útil para estudiar estrategias de compresión en arquitecturas no transformer.
- Inferencia en entornos con memoria muy limitada: la cuantización Q4_K_M ocupa 222 MiB, lo que permite ejecutar el modelo en dispositivos con pocos recursos, aceptando la pérdida de calidad documentada.
- Benchmarking de hardware: las mediciones de pp512 (3.723 tok/s) y tg128 (135 tok/s) en AMD Ryzen AI Max+ 395 sirven como referencia comparativa para evaluar otras plataformas.
- Docencia y experimentación con SSM: un modelo de 370M parámetros es manejable para estudiar el comportamiento de modelos de espacio de estados sin los requisitos de cómputo de variantes mayores.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27:

| Metrica | Valor |
|---|---|
| pp512 (f16) | 3.723 ± 37 tok/s |
| tg128 (f16) | 135 ± 1,7 tok/s |
| tg128 (Q8_0) | 167 tok/s |
| tg128 (Q6_K) | 197 tok/s |
| tg128 (Q5_K_M) | 103 tok/s |
| tg128 (Q4_K_M) | 108 tok/s |

Calidad de cuantización frente al f16, medida con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2:

| Fichero | Tamano | KLD media vs f16 | Same top-1 |
|---|---|---|---|
| Q8_0 | 385 MiB | 0,0186 | 91,6 % |
| Q6_K | 301 MiB | 0,1346 | 77,6 % |
| Q5_K_M | 259 MiB | 0,1577 | 75,5 % |
| Q4_K_M | 222 MiB | 0,2626 | 71,0 % |

El umbral de calidad del autor es KLD media ≤ 0,03 y same top-1 ≥ 95 %; ningún fichero cuantizado lo cumple. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; el f16 ocupa aproximadamente 740 MB y Q4_K_M 222 MiB.
- GPU recomendadas: el autor mide en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante la ruta HRX; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo con más de 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m mamba-370m-f16.gguf --device hrx`). No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: pp512 de 3.723 tok/s y tg128 de 135 tok/s en f16 sobre Strix Halo; en la ruta Vulkan anterior (eliminada) se midieron 6.530 tok/s de pp512 y 163 tok/s de tg128.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mamba-370M-GGUF (este) | 371,5M | Mamba-1 SSM | no disponible | Apache 2.0 | GGUF |
| Zyphra/Mamba-370M | 371,5M | Mamba-1 SSM | no disponible | Apache 2.0 | safetensors |
| Otras variantes Mamba de Zyphra (Zamba, BlackMamba) | no disponible | hibrida / SSM | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base en safetensors, del que esta publicación es una conversión.

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: ninguna cuantización alcanza el umbral de KLD ≤ 0,03 y same top-1 ≥ 95 %; se recomienda usar f16 salvo en entornos con memoria muy restringida.
- Mamba-370M es especialmente sensible a la cuantización, con pérdidas de calidad mucho mayores que las típicas en transformers de tamaño similar.
- Las cuantizaciones Q4_0, IQ4_XS y Q3_K_M no están publicadas por un bug en el matmul repacked de CPU de llama.cpp; con builds antiguas hay que usar `--no-repack`.
- Modelo base sin ajuste de instrucciones: no es adecuado para tareas de chat, agentes o seguimiento de instrucciones sin un ajuste posterior.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo base de 370M parámetros entrenado con datos web.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; no debe asumirse una ventana larga pese a la eficiencia lineal de la arquitectura SSM.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo base limita su aplicabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Mamba-370M-GGUF
- Modelo base: https://huggingface.co/Zyphra/Mamba-370M
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Pull request del fix en llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/514
- Issue del bug de repack: https://github.com/1bit-MONSTER/engine/issues/3531
