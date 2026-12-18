# Drop-by-Drop/Qwen2.5-32B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-32B-Instruct-DbyD-35W-3to5 es una cuantización del modelo Qwen2.5-32B-Instruct de Alibaba Qwen, publicada por el usuario Drop-by-Drop bajo la técnica Drop-by-Drop (DbyD). Se trata de una cuantización aditiva de precisión variable (any-precision) que permite ejecutar un único checkpoint a 3, 4 o 5 bits por peso, con la particularidad de que las precisiones inferiores son prefijos de las superiores: se puede cambiar de precisión en tiempo de ejecución sin recuantizar ni recargar los pesos.

El modelo base es un transformer decoder-only de 32.000 millones de parámetros (el Hub reporta 21.074.744.320 parámetros en los pesos), orientado a generación de texto conversacional e instrucciones. La relevancia de esta variante es que reduce drásticamente el requisito de memoria —frente a los 64 GB en FP16 del modelo original— manteniendo una degradación de perplejidad acotada y medible, lo que facilita su despliegue en GPUs de gama alta de consumo o en servidores con VRAM limitada.

La cuantización se calibró únicamente a nivel de capa sobre WikiText-2, sin ajuste fino extremo a extremo, y se publica bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 32.000 millones (21.074.744.320 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 4096 tokens) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (cuantizacion aditiva any-precision, codigos de 8 bits, 5 codebooks, grupos de 8 pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-32B-Instruct es un transformer decoder-only denso de 32.000 millones de parámetros. Sobre él se aplica la cuantización Drop-by-Drop, que combina cinco codebooks aditivos con códigos de 8 bits y agrupación de 8 pesos. Antes de cuantizar se aplica una rotación Block-Hadamard con bloques de 256 y signos aleatorios, técnica que reduce los valores atípicos y mejora la calidad de la cuantización. La calibración se realizó con 1024 secuencias de 4096 tokens del conjunto de entrenamiento de WikiText-2, solo a nivel de capa (layer-wise), sin ajuste fino extremo a extremo.

La innovación principal es la propiedad de prefijo: los pesos cuantizados a 3 bits son un prefijo de los de 4 bits, y estos de los de 5 bits, de modo que un único checkpoint almacena las tres precisiones y el usuario puede cambiar entre ellas en tiempo de ejecución mediante `model.set_bits(n)` sin recargar el modelo. El repositorio ocupa 22,6 GB, coherente con almacenar las tres precisiones en un solo fichero. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional e instrucciones (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, código y matemáticas heredados del modelo base Qwen2.5-32B-Instruct (capacidades del base, no verificadas en la información proporcionada).
- Ejecución a precisión variable (3, 4 o 5 bits) con cambio dinámico en tiempo de ejecución sin recuantizar.
- Compatible con `text-generation-inference` y `endpoints_compatible` según las etiquetas del Hub.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU con VRAM limitada: el checkpoint a 4 bits ocupa aproximadamente 16 GB de pesos, lo que permite servir el modelo en una RTX 4090 de 24 GB con margen para la caché KV, algo inviable con el modelo en FP16 (64 GB).
- Servicio con presupuesto de calidad variable: en producción se puede arrancar a 5 bits para tareas críticas y bajar a 3 o 4 bits bajo picos de carga o para reducir latencia, sin recargar el modelo gracias a `set_bits`.
- Evaluación comparativa de cuantización: el checkpoint permite medir el impacto de 3, 4 y 5 bits sobre el mismo modelo base con una sola descarga, útil para investigaciones sobre cuantización any-precision.
- Generación de texto conversacional en entornos con memoria acotada: el modelo base está ajustado para instrucciones, por lo que sirve para asistentes y chatbots con un coste de memoria reducido.
- Prototipado en estaciones de trabajo con una sola GPU: con 22,6 GB de repositorio y carga a 3 bits (unos 12 GB de pesos), es posible experimentar con un modelo de 32B en hardware de consumo de gama alta.
- Integración en pipelines de transformers: el módulo `dbyd_hf` y el formato safetensors permiten cargarlo directamente con `transformers` y `huggingface_hub`, sin conversión a GGUF.

## Benchmarks y rendimiento

Perplejidad del checkpoint (menor es mejor), contexto de 4096 tokens, según la model card:

| Precisión | Bits/weight medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,91 | 8,73 |
| 5 bits | 5,00 | 4,99 | 8,79 |
| 4 bits | 4,00 | 5,20 | 8,98 |
| 3 bits | 3,00 | 5,77 | 9,49 |

Los datos proceden de una única ejecución según el autor; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 12 GB a 3 bits, 16 GB a 4 bits y 20 GB a 5 bits (32.000 millones de parámetros a 3/4/5 bits por peso), más la caché KV y el overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para 3 y 4 bits; para 5 bits conviene una GPU de 24 GB o más con margen.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) a 3 y 4 bits; a 5 bits queda muy justo y depende de la longitud de contexto.
- Opciones de despliegue: `transformers` con el módulo `dbyd_hf` (carga nativa), `text-generation-inference` (etiqueta del Hub) y endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct (base) | 32B | No disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct-DbyD-35W-3to5 | 32B | No disponible | 3/4/5 bits | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-32B (GPTQ/AWQ/GGUF) | 32B | No disponible | 4/8 bits | Apache 2.0 | Hugging Face |

La ventaja diferencial de esta variante frente a cuantizaciones convencionales es la precisión variable en un solo checkpoint; no se dispone de datos de benchmarks comparativos con GPTQ, AWQ o GGUF en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad empeora de forma apreciable a 3 bits (5,77 en WikiText-2 frente a 4,91 en FP16), por lo que 3 bits debe usarse solo cuando la memoria sea crítica.
- Los resultados de perplejidad provienen de una única ejecución; el propio autor remite al paper para la varianza entre ejecuciones.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización; el rendimiento en razonamiento y código no está verificado.
- La calibración se hizo solo con WikiText-2 y a nivel de capa, sin ajuste fino extremo a extremo, lo que puede introducir sesgos en dominios alejados del corpus de calibración.
- No se dispone de información sobre idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; los pesos fueron modificados mediante cuantización.
- La carga requiere el módulo `dbyd_hf` incluido en el repositorio (se añade el path al `sys.path`), por lo que no es un checkpoint estándar de transformers sin ese código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-32B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Paper de DbyD: no disponible (la cita en la model card está sin completar)
