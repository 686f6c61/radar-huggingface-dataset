# goodmai/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw

## Resumen

Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw es una cuantización de 4 bits del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario goodmai como espejo no modificado del checkpoint original de hermitdave. El modelo emplea el método MACaQ (arXiv:2611.10649) con rotación Walsh-Hadamard en bloques de 32, almacenando los pesos en formato MXFP4 nativo de MLX con un presupuesto de 4,25 bits por peso (w4a16). Está pensado exclusivamente para ejecutarse en Apple Silicon mediante la librería mlx-lm.

El problema que resuelve es reducir el peso de un modelo de aproximadamente 927 millones de parámetros en los metadatos del Hub (pese al "4B" del nombre) hasta un repositorio de 2,7 GB, manteniendo una perplejidad cercana al modelo en BF16 (25,73 frente a 23,14 en WikiText-2) y una degradación estadísticamente no significativa en tareas zero-shot evaluadas con corrección de Bonferroni. La relevancia actual reside en que permite ejecutar un modelo de conversación en portátiles Mac con memoria unificada modesta, con un pico de 3,71 GB durante la generación.

La ficha describe una cuantización, no un modelo entrenado desde cero: no hay información sobre datos de entrenamiento, arquitectura interna del modelo base ni capacidades específicas más allá de las etiquetas del Hub (text-generation, conversational, inglés).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la arquitectura interna del modelo base; el checkpoint es una cuantización MACaQ con rotación Hadamard) |
| Parametros totales | 926.670.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la validación usa contexto 2048, pero no se declara como contexto máximo) |
| Tipos de cuantizacion | MXFP4 con rotación Hadamard en bloques de 32, 4,25 bpw, esquema w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, MXFP4 E8M0) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base XHToken/Spark-X2.6-4B realizada con el algoritmo MACaQ. Para cada capa lineal cuantizada se aplica una escala por canal, se rota la matriz en una base Walsh-Hadamard de bloques de 32, se seleccionan exponentes bajo la Hessiana diagonal y se ejecuta Flip-Refinement sobre la Hessiana rotada completa. Los pesos se almacenan como códigos MXFP4 E8M0 nativos de MLX y las activaciones se rotan en línea mediante el script `macaq_model.py` incluido en el repositorio. La calibración utilizó 65.536 tokens de WikiText, secuencias de 512 tokens, ridge 1.0, alpha 1.0 y 256 barridos de flip, con el kernel fusionado de `macaq_refine.py`.

No se dispone de información sobre la arquitectura interna del modelo base, los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. El checkpoint requiere `trust_remote_code=True` para cargarse, ya que incluye un shim `model_file`. El método MACaQ procede de Huawei CSL (Apache-2.0) y el kernel fusionado está adaptado de rgarcia-fx/macaq-mlx (Apache-2.0).

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas del Hub: text-generation, conversational).
- Capacidad de razonamiento y conocimiento general evaluada en tareas zero-shot (ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande, MMLU), con resultados moderados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución optimizada en Apple Silicon mediante MLX y el runtime Basalt, con servidor local compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en inglés con un pico de memoria de 3,71 GB, adecuado para portátiles Apple Silicon de 16 GB o más.
- Prototipado de aplicaciones LLM en Apple Silicon: sirve como modelo de pruebas para desarrollar pipelines con la API local de Basalt (compatible con OpenAI y Anthropic) antes de migrar a modelos mayores.
- Servidor local de inferencia para herramientas de desarrollo: mediante `basalt serve --model ... --rest` se expone un endpoint HTTP local que habla OpenAI, Anthropic y MCP, útil para integrar en editores o agentes locales.
- Evaluación comparativa de métodos de cuantización: el checkpoint incluye tablas de perplejidad y zero-shot frente a BF16, MACaQ weight-only, RCO 4.5 y MXFP4 RTN, lo que lo convierte en una referencia reproducible para investigar cuantización de 4 bits.
- Despliegue en entornos con memoria unificada limitada: con 3,71 GB de pico en generación, cabe en Mac de 8-16 GB junto con el sistema operativo y otras aplicaciones.
- Investigación sobre rotaciones Hadamard en cuantización: el código `macaq_model.py` y `macaq_refine.py` permiten reproducir el pipeline y adaptarlo a otros modelos.
- Generación de texto en inglés para tareas de baja exigencia (resúmenes cortos, clasificación simple, completado de texto), dado el rendimiento moderado en benchmarks.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (199.902 tokens, contexto 2048):

| Modelo | PPL ↓ |
|---|---:|
| BF16 | 23,14 |
| MACaQ Hadamard 4.25 | 25,73 |
| MACaQ weight-only 4.25 | 25,78 |
| RCO 4.5 nominal | 27,71 |
| MXFP4 RTN 4.25 | 129,63 |

Throughput en M3 Max (64 GB), prompt WikiText-2 de ~988 tokens, 256 tokens generados, `mlx_lm.generate`:

| Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---:|---:|---:|
| BF16 | 1292,7 | 41,3 | 8,98 GB |
| MACaQ Hadamard 4.25 | 1171,3 | 96,0 | 3,71 GB |
| MACaQ weight-only 4.25 | 1274,0 | 122,2 | 3,24 GB |
| RCO 4.5 nominal | 1272,0 | 104,6 | 3,85 GB |

Evaluación zero-shot (400 ítems por tarea, intervalos de confianza Wilson al 95%):

| Tarea | BF16 | MACaQ Hadamard | Δ | p (McNemar) | MACaQ weight-only | RCO 4.5 |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,3475 | 0,3550 | +0,0075 | 0,7359 | 0,3025 | 0,3000 |
| ARC-Easy | 0,5775 | 0,5775 | 0,0000 | 1,0000 | 0,5175 | 0,5225 |
| HellaSwag | 0,4000 | 0,3800 | −0,0200 | 0,0386 | 0,4000 | 0,3800 |
| WinoGrande | 0,5350 | 0,5575 | +0,0225 | 0,3425 | 0,5200 | 0,5175 |
| MMLU | 0,3225 | 0,3050 | −0,0175 | 0,3240 | 0,2825 | 0,2700 |

Veredicto del autor: pérdida estadísticamente no significativa con corrección de Bonferroni (α = 0,01) en las cinco tareas; HellaSwag tiene p = 0,0386 nominal, que no sobrevive a la corrección. Hadamard supera a weight-only en ARC-Challenge (p = 0,0046) y ARC-Easy (p = 0,0079), y a RCO en ARC-Challenge (p = 0,0038) y ARC-Easy (p = 0,0103, borderline tras corrección).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,71 GB de pico durante la generación en M3 Max (64 GB) con prompt de ~988 tokens y 256 tokens generados; el repositorio ocupa 2,7 GB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) mediante MLX; no está soportado en GPU NVIDIA/AMD en el formato actual.
- Cabe en consumer GPU: sí, en Apple Silicon con memoria unificada de 8 GB o superior (pico de 3,71 GB más overhead del sistema).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), Basalt (`basalt run`, `basalt serve --rest`, `basalt serve --mcp`), oMLX. Requiere `trust_remote_code=True` por el shim `model_file`.
- Latencia y throughput estimados: en M3 Max, 1171,3 TPS de prompt y 96,0 TPS de decodificación con MACaQ Hadamard; la variante weight-only alcanza 122,2 TPS de decodificación con 3,24 GB de pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw (este) | 926.670.336 | no disponible | Apache-2.0 | Hugging Face (espejo de hermitdave) | Cuantización 4,25 bpw, PPL 25,73, 96 TPS decode en M3 Max |
| Spark-X2.6-4B BF16 (XHToken) | ~927 M (según metadatos del Hub) | no disponible | Apache-2.0 | Hugging Face | Referencia sin cuantizar, PPL 23,14, 41,3 TPS decode, 8,98 GB pico |
| Spark-X2.6-4B-MLX-MACaQ weight-only 4.25 (hermitdave) | ~927 M | no disponible | Apache-2.0 | Hugging Face | PPL 25,78, 122,2 TPS decode, 3,24 GB pico; más rápido pero peor en ARC |
| Spark-X2.6-4B RCO 4.5 nominal | ~927 M | no disponible | Apache-2.0 | Hugging Face | PPL 27,71, 104,6 TPS decode, 3,85 GB pico; peor calidad que Hadamard |
| MXFP4 RTN 4.25 | ~927 M | no disponible | Apache-2.0 | Hugging Face | PPL 129,63; degradación severa, no recomendado |

No se dispone de modelos comparables de otros autores con datos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el modelo base no documenta sesgos.
- Riesgo de alucinación: no evaluado en la información proporcionada; los resultados en MMLU (0,3050) y ARC-Challenge (0,3550) indican un conocimiento factual moderado-bajo.
- Limitación de idioma: solo inglés (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Limitación de contexto: no se declara contexto máximo; la validación usa 2048 tokens, por lo que contextos mayores no están verificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el método MACaQ y el kernel fusionado son también Apache-2.0. Cada repositorio de modelo lleva su propia licencia de pesos según la nota de Basalt.
- Requiere `trust_remote_code=True` para cargar el shim `model_file`, lo que implica ejecutar código del repositorio; revisar `macaq_model.py` antes de usar en producción.
- Exclusivo para Apple Silicon (MLX); no hay pesos GGUF ni safetensors estándar para vLLM, llama.cpp u Ollama.
- El nombre "4B" no coincide con los 926.670.336 parámetros de los metadatos del Hub; verificar el tamaño real antes de planificar recursos.
- HellaSwag muestra una degradación nominal (p = 0,0386) frente a BF16 que no sobrevive a corrección de Bonferroni; con un criterio α = 0,05 sin corregir, el veredicto sería de pérdida significativa.
- La variante weight-only es más rápida (122,2 frente a 96,0 TPS) y usa menos memoria (3,24 frente a 3,71 GB), pero rinde peor en ARC-Challenge y ARC-Easy; elegir según prioridad calidad/velocidad.
- Repositorio con 62 descargas y 0 likes en el momento de la consulta; es un espejo no oficial, no el checkpoint original.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/goodmai/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw
- Checkpoint original (hermitdave): https://huggingface.co/hermitdave/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Port MLX de MACaQ: https://github.com/rgarcia-fx/macaq-mlx
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index de Basalt: https://bas-alt.vercel.app/llms.txt
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de Basalt: https://goodmai-run-with-basalt.static.hf.space/
- Hermes Agent: https://hermes-agent.nousresearch.com/
