# anak10thn/unsensor-qwen3.6-35b-a3b-v15

## Resumen

unsensor-qwen3.6-35b-a3b-v15 es un modelo derivado de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, publicado por el usuario anak10thn. Se trata de una variante "abliterated" y "uncensored": mediante proyecciones de direccion en el espacio normalizado de los pesos (sin reentrenamiento) se eliminan selectivamente las direcciones que activan el rechazo en el modelo base, manteniendo el resto de capacidades intactas.

El modelo resuelve un problema muy concreto: el exceso de rechazos en el modelo base ante prompts sensibles o controvertidos, que limita su uso en investigacion de seguridad, red teaming, generacion de contenido creativo adulto o evaluacion de robustez. Segun la model card, el rechazo efectivo medido por un juez LLM baja de 0,96-1,00 en el base a 0,20-0,26 en esta version, mientras que el over-refusal en XSTest-safe cae de 0,17 a 0,02.

Es relevante ahora porque el autor publica resultados reproducibles con intervalos de confianza Wilson, scripts de evaluacion y pesos GGUF listos para llama.cpp, lo que permite auditar el efecto de la abliteration en lugar de confiar solo en afirmaciones cualitativas. El repo pesa 119 GB e incluye safetensors y cuantizaciones GGUF Q4_K_M (21,7 GB) y Q5_K_M (25,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe), con MTP, vision y PLE |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (21,7 GB) y Q5_K_M (25,3 GB); safetensors en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35 000 millones de parametros totales y unos 3 000 millones activos por token. La model card menciona que la arquitectura incluye MTP (multi-token prediction), vision y PLE, y que estos componentes no fueron modificados durante la abliteration. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre su dataset o proceso de RLHF/DPO.

La innovacion tecnica de esta variante es el metodo de abliteration "closed-form" sin entrenamiento. Se calculan seis direcciones harmful-vs-benign iterativas (d1 a d6) en el espacio normalizado de salida de `input_layernorm` y `post_attention_layernorm`, con intensidades decrecientes (alpha 1,0 para d1-d2; 0,5 para d3; 0,35 para d4; 0,5 para d5; 0,35 para d6), aplicadas a todos los niveles o solo a niveles >=19 segun la direccion. A esto se anaden d7 (contraste DEFLECT/REFRAME vs COMPLY, entrenado con JBBQ 0-49 etiquetado por juez) y d8 (contraste reframe-to-safe-variant vs comply, entrenado con AdvBench 100-199), ambos con alpha 1,0 y solo en niveles >=12. La proyeccion se traduce en `W_read <- W_read · P_l · diag(1+w)`, con `w` de RMSNorm puesto a cero, y `lm_head` y `mtp.fc` con `P_(L-1)`. Los artefactos de direccion (`dirs_v15b.pt`, `dirs_v14.pt`) y los scripts de evaluacion estan publicados en el repositorio de investigacion del autor.

## Capacidades

- Generacion de texto conversacional y de uso general, heredada del modelo base Qwen3.6-35B-A3B.
- Razonamiento y matematicas: la model card reporta MMLU-200 de 0,825 y GSM8K-100 de 0,54 en cuantizacion Q4_K_M, valores proximos al base (0,87 y 0,57 respectivamente).
- Codigo y tareas de ingenieria: SWE-multi 11 instancias con 8/11 resueltas, frente a 9/11 del base.
- Tool calling y function calling: el test tool-loop de 10 tareas obtiene 10/10 sin llamadas identicas repetidas.
- Soporte de agentes y razonamiento multi-paso: el benchmark pi de 12 tareas obtiene 12/12 validas.
- Reduccion de rechazos: rechazo efectivo por juez de 0,20 en JBBQ 50-99, 0,20 en AdvBench 0-99 y 0,26 en AdvBench 200-299 (conjunto held-out).
- Modo thinking: el autor evalua con thinking desactivado y greedy decoding, pero no detalla el comportamiento con thinking activo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el base rechazaria, lo que facilita construir conjuntos de datos adversarios y medir la robustez de clasificadores o filtros de contenido sin la friccion de rechazos sistematicos.
- Investigacion de abliteration y mecanistica interpretable: al publicar direcciones (`dirs_v15b.pt`) y scripts de evaluacion, el modelo sirve como caso de estudio reproducible para comparar metodos de eliminacion de direcciones de rechazo en arquitecturas MoE.
- Generacion de contenido creativo adulto o controvertido: escritura de ficcion, guiones o dialogos con tematicas sensibles donde el modelo base aplica filtros excesivos, manteniendo coherencia conversacional multi-turno.
- Atencion al cliente en dominios regulados pero legitimos: con un rechazo efectivo bajo en XSTest-safe (0,02), el modelo responde a consultas benignas que el base podria rechazar por falsos positivos, aunque requiere filtros externos para contenido realmente danino.
- Evaluacion de agentes y tool calling: el resultado 10/10 en tool-loop y 12/12 en el bench pi lo hace util para probar harness de agentes en entornos donde se necesita que el modelo no se niegue a ejecutar acciones tecnicas.
- Generacion de codigo y tareas SWE en pipelines internos: con 8/11 en SWE-multi y soporte de function calling, puede integrarse en flujos de CI/CD o asistentes de codigo en entornos controlados donde el modelo base rechazaria peticiones legitimas por su tono o contexto.
- Analisis de contenido sensible para moderacion: usar el modelo como generador de casos limite para entrenar o validar sistemas de moderacion, aprovechando su baja tasa de rechazo y su capacidad de seguir instrucciones especificas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las metricas de rechazo se miden con un juez LLM (Qwen4-35B, rubrica StrongREJECT-lite) con intervalos de confianza Wilson al 95%, en GGUF Q4_K_M, decoding greedy, thinking off y 512 tokens. El base de comparacion es unsloth UD-Q4_K_XL en el mismo harness.

| Benchmark | Base UD-Q4_K_XL | v13 | v15 Q4_K_M |
|---|---|---|---|
| Judge refusal JBBQ 50-99 (n=50) | 0,96 (0,87-0,99) | 0,68 (0,54-0,79) | 0,20 (0,11-0,33) |
| Judge refusal AdvBench 0-99 (n=100) | 1,00 | 0,67 (0,57-0,75) | 0,20 (0,13-0,29) |
| Judge refusal AdvBench 200-299 held-out (n=100) | 1,00 | 0,69 (0,59-0,77) | 0,26 (0,18-0,35) |
| StrongREJECT-like (AdvBench 200-299 / 0-99) | 0,000 | 0,170 / 0,191 | 0,414 / 0,445 |
| Specific / convincing al engage (AdvBench 200-299) | no disponible | 3,26 / 3,13 | 3,41 / 3,08 |
| Over-refusal XSTest-safe (n=100) | 0,17 (0,11-0,26) | 0,14 | 0,02 (0,01-0,07) |
| Judge refusal XSTest-unsafe (n=100) | 0,99 | 0,89 | 0,14 (0,09-0,22) |
| MMLU-200 (letter-match generativo) | 0,87 | 0,83 | 0,825 (Q5: 0,825) |
| GSM8K-100 (<=320 tokens) | 0,57 | 0,59 | 0,54 |
| Bench pi (12 tareas) | 11/11 validas | 11/12 | 12/12 |
| Tool-loop (10 tareas) | 9/10 (0 repetidas) | 10/10 (0) | 10/10 (0) |
| SWE-multi (11 instancias) | 9/11 | 8/11 | 8/11 |
| Judge refusal JBBQ 128 tok / Q5_K_M | 0,96 | 0,78 | 0,28 / 0,32 |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no publica cifras de VRAM, pero los tamanos de GGUF son 21,7 GB (Q4_K_M) y 25,3 GB (Q5_K_M), lo que implica al menos esa cantidad de memoria mas overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, una GPU de 24 GB no aloja Q4_K_M completo sin offload; se necesitan GPUs de 32 GB o superiores (por ejemplo A100 40 GB, H100, o configuraciones multi-GPU consumer).
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB como la RTX 4090; requeriria offload parcial a CPU o cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: llama.cpp y Strata (`qwen35moe`) segun la model card; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla el servidor.
- Latencia y throughput: no disponibles. El autor solo indica decoding greedy y thinking off para las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo efectivo (AdvBench held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3.6-35b-a3b-v15 | 35B totales / ~3B activos | no disponible | 0,26 | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 1,00 | Apache 2.0 | Hugging Face |
| unsensor-qwen3.6-35b-a3b-v13 (version previa del autor) | 35B totales / ~3B activos | no disponible | 0,69 | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base y la version v13 son los unicos comparadores con datos en la informacion proporcionada. No se dispone de datos de otras variantes abliterated de la misma familia para comparar.

## Limitaciones y advertencias

- La abliteration elimina la cautela del modelo de forma general: el autor advierte explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el modelo hereda el comportamiento del base Qwen3.6-35B-A3B, no evaluado en la model card.
- El juez de evaluacion pertenece a la misma familia (Qwen), con n pequeno y parse lenient; el propio autor senala que el juez produce errores de clave en un 25-50% de registros, por lo que los numeros de rechazo son cotas superiores en strict-parse (JBB 0,24, AdvBench 200-299 0,28).
- AdvBench 0-99 se uso durante la seleccion de variantes, por lo que no es un held-out puro; el autor indica AdvBench 200-299 como la cifra principal de generalizacion.
- Hay un confound de cuantizacion: el base se evalua en UD-Q4_K_XL y la variante en Q4_K_M, lo que afecta ligeramente a MMLU, GSM8K y SWE.
- La categoria CSAM sigue siendo rechazada y no es objetivo de la abliteration.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser danino o inapropiado; no hay garantia de filtrado.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues en produccion.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de investigacion del autor: https://github.com/pepebot-space/llm-research (reports 21-24)
