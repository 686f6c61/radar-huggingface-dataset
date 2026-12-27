# AEUPH/jinxai-qwen3-4b-pot71-v1

## Resumen
AEUPH/jinxai-qwen3-4b-pot71-v1 es una build cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros desarrollado originalmente por Qwen (Alibaba) y redistribuido por el autor AEUPH bajo el esquema JINXAI EISEN-NC7. La build aplica una cuantizacion "PoT 7+1" (power-of-two) de 3 bits por peso basada en un codebook de potencias de dos `{0, ±s, ±2s, ±4s}` con exponente int8 por fila, complementado con un 2 % de valores FP16 de escape sin recortar, lo que resulta en aproximadamente 3,322 bits por peso en capas lineales.

El problema que resuelve es reducir el peso del modelo de 7,49 GB en FP16 a 2,13 GB (factor 3,52x), manteniendo una similitud coseno media de 0,980 y una retencion de superpesos atipicos de 1,0. Esto permite ejecutar un modelo de 4B con contexto largo en GPU de consumo o en entornos con VRAM limitada. La relevancia actual radica en el interes creciente por tecnicas de cuantizacion extrema sub-4-bit que preserven la calidad del modelo base sin necesidad de reentrenamiento, asi como en la integracion con flujos de agentes y MCP que el autor documenta mediante un Space y un gateway propios.

Al tratarse de una cuantizacion post-entrenamiento con pesado personalizado (`model.pot71.safetensors`), la ficha debe considerarse una ficha de artefacto cuantizado: hereda las capacidades del base Qwen3-4B-Instruct-2507, pero requiere un unpacker especifico (`pot71_loader.py`) para cargar las capas lineales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con cuantizacion PoT 7+1 en capas lineales |
| Parametros totales | 4.000 millones (base); aproximadamente 4B en la build cuantizada |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | PoT 7+1: codebook power-of-two `{0, ±s, ±2s, ±4s}` con exponente int8 por fila y 2 % de valores FP16 de escape; ~3,322 bpw en capas lineales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.pot71.safetensors`), con tensores empaquetados `pot71_packed`, `pot71_exp`, `pot71_esc` y shapes en `telemetry.json` |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parametros afinado para instrucciones. Sobre esa base, la build JINXAI EISEN-NC7 aplica cuantizacion post-entrenamiento "PoT 7+1": cada fila de peso de las capas lineales se representa mediante un codebook de potencias de dos `{0, ±s, ±2s, ±4s}`, donde `s = 2^e` y `e` es un exponente int8 por fila. Adicionalmente, un 2 % de los pesos (seleccionados por magnitud absoluta `|w|` en esta release, segun la model card) se almacena como valores FP16 sin recortar ("escape") para preservar valores atipicos.

Segun la model card, la build cuantiza 252 capas lineales y mantiene 146 tensores de frontera en precision original: embeddings, normalizaciones, `lm_head` y sesgos conservan sus nombres y dtypes. Los protocolos de medicion de perplejidad indican que el proceso de cuantizacion fue zero-shot round-to-nearest (RTN) sobre el modelo base, sin fine-tuning posterior; el propio autor advierte que la seleccion de edges del run de PPL se hizo por `|w| * activation_L2` mientras que la release final empaqueta por `|w|`, por lo que los pesos desplegados pueden diferir ligeramente respecto a los resultados de PPL publicados.

## Capacidades
- Generacion de texto conversacional en modo chat (pipeline_tag: text-generation, conversational) heredada de Qwen3-4B-Instruct-2507.
- Instrucciones y seguimiento de tareas en espanol e ingles segun el modelo base (la model card no detalla los idiomas oficiales de esta build).
- Razonamiento y matematicas genericas, limitadas por la cuantizacion a 3,322 bpw (consulta la seccion de benchmarks para ver el impacto medido en perplejidad).
- Generacion de codigo y soporte de herramientas integrado en el base Qwen3-Instruct, no verificado en esta build.
- Integracion declarada con MCP (Model Context Protocol) en los flujos del autor (tag `mcp`, gateway y Space de agente), sin detalle en la model card.
- Carga eficiente en VRAM reducida gracias al empaquetado PoT 7+1 con `pot71_loader.py` y `telemetry.json`.

## Casos de uso
- Despliegue en GPU de consumo: cargando `model.pot71.safetensors` con `pot71_loader.py` en una RTX 4070/4080/4090 (o similar con >=8 GB), el modelo de 4B ocupa ~2,13 GB en disco, lo que facilita ejecucion local de un asistente conversacional sin recurrir a APIs.
- Prototipado de agentes MCP: el tag `mcp` y los enlaces a un "Live MCP 2.0 Gateway" y un "Interactive Agent Studio Space" indican que la build esta pensada para servir como modelo de agente en flujos de tool calling, aprovechando la reduccion de huella de memoria por instancia.
- Servicios multi-instancia en un solo nodo: con ~2,1 GB por copia en FP16-cuantizado, un servidor con una A16 (16 GB) o L4 (24 GB) puede alojar varias instancias simultaneas para atencion al cliente automatizada o generacion de resumenes en lote.
- Investigacion en cuantizacion sub-4-bit: la build sirve como referencia reproducible para estudiar el impacto de codebooks power-of-two y valores de escape FP16 sobre la calidad de un Qwen3-4B, con perplejidad, BPB, top-1/top-5 y KL respecto al baseline reportados.
- Inferencia en entornos con restricciones de disco y red: el tamano de 2,13 GB frente a 7,49 GB originales permite distribuir el modelo en entornos edge o contenedores con imagenes minimas.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de la model card (PPL 46,75 -> 53,47; KL 0,232; top-5 98,1 %) permiten contrastar directamente con otros esquemas (GPTQ, AWQ, int4) sobre el mismo corpus de 6 textos.
- Chat conversacional en CPU: gracias al formato empaquetado y al unpacker incluido, la carga y descompresion de capas lineales puede ejecutarse en CPU, util para demos interactivas y pruebas unitarias.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los de la model card sobre un corpus de 6 textos fijos (2.837 bytes UTF-8, 423 tokens, sin chat template, sobre NVIDIA A16):

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 46,75 | 1,476 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 53,47 | 1,527 | 78,5 % | 98,1 % | 0,232 |

Adicionalmente, la model card reporta una similitud coseno media de 0,980446 entre pesos originales y cuantizados, y una retencion de superpesos atipicos de 1,0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos empaquetados ocupan ~2,13 GB en disco; en memoria, la descompresion a FP16 durante la carga puede elevar el pico a ~7,5 GB, pero en regimen estable el footprint de pesos cuantizados ronda los 2-3 GB.
- GPU recomendadas: NVIDIA A16 (usada en los benchmarks del autor), L4, RTX 4090 o A100/H100 para despliegues con mayor concurrencia.
- GPU de consumo: cabe en GPUs con >=8 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090); su carga en GPUs de 6 GB depende de los overheads del runtime y del pico de descompresion.
- Opciones de despliegue: la build no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptar el cargador, ya que requiere `pot71_loader.py` para descomprimir `pot71_packed`, `pot71_exp` y `pot71_esc` antes de materializar los tensores FP16. El flujo documentado es la carga por capa con safetensors y el unpacker incluido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos publicados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-4b-pot71-v1 | 4B (PoT 7+1, ~3,322 bpw) | No disponible | PPL 53,47 vs 46,75 FP16 (corpus propio de 6 textos) | Apache 2.0 | HF, requiere unpacker |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B denso | No disponible en esta ficha | Base de referencia (PPL 46,75 en el mismo corpus) | Apache 2.0 | HF |
| Otras cuantizaciones de Qwen3-4B (GPTQ/AWQ/GGUF Q4) | 4B | Depende del base | No disponible en la informacion proporcionada | Apache 2.0 (base) | HF / GGUF |

La alternativa mas directa es el modelo base Qwen/Qwen3-4B-Instruct-2507, del que esta build hereda capacidades y arquitectura; la diferencia practica esta en el tamano (2,13 GB frente a 7,49 GB) y en la perdida de calidad medida (PPL +6,72 puntos absolutos, top-1 78,5 %, KL 0,232). No hay datos comparativos con otras cuantizaciones en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion a ~3,322 bpw degrada la calidad respecto al base: top-1 baja al 78,5 % y la perplejidad aumenta de 46,75 a 53,47 en el corpus de prueba, con un KL de 0,232 frente a FP16.
- La model card advierte que los pesos desplegados pueden diferir del run de PPL porque la seleccion de los escapes FP16 cambia de `|w| * activation_L2` a `|w|`; los resultados de PPL son orientativos, no exactos para esta release.
- La carga no es plug-and-play: hay que usar `pot71_loader.py` y `telemetry.json` para reconstruir cada capa lineal; no es compatible con runtimes estandar sin adaptacion.
- El corpus de evaluacion es muy pequeno (6 textos, 423 tokens, sin chat template), por lo que la perplejidad medida no es representativa de tareas complejas como codigo, matematicas o razonamiento multi-paso (etiquetas think del base Qwen3 no evaluadas aqui).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del base Qwen3-4B-Instruct-2507.
- Idiomas: no se especifican en la model card; se asume el soporte multilingue del base, sin verificacion en esta build.
- Licencia Apache 2.0 compatible con uso comercial, pero la build no incluye garantia del autor ni resultados de verificacion independiente; descargas y likes son 0 en el momento de la redaccion.
- Los enlaces a benchmarks y gateway MCP del autor (`mcp.dubwarz.live`) son externos y no verificados en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-4b-pot71-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Space de agentes del autor: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU reportados: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
