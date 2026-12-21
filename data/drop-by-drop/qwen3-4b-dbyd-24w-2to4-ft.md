# Drop-by-Drop/Qwen3-4B-DbyD-24W-2to4-FT

## Resumen

Qwen3-4B-DbyD-24W-2to4-FT es una version cuantizada de Qwen3-4B, el modelo de 4.000 millones de parametros de Qwen (Alibaba), desarrollada por el grupo Drop-by-Drop. Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las representaciones de menor precision son prefijos de las de mayor precision, lo que permite cambiar el bitwidth en tiempo de ejecucion con una llamada a `set_bits()`.

El modelo resuelve un problema practico de despliegue: en lugar de mantener varios checkpoints cuantizados (uno a 4 bits, otro a 3, otro a 2), se carga una sola copia de los pesos y se ajusta la precision segun la memoria disponible o el presupuesto de latencia. La tecnica se basa en codebooks aditivos con rotacion Block-Hadamard y calibracion por capas, y se describe en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027).

Con 2.209.938.944 parametros en los pesos y un tamano de repositorio de 2,6 GB, el modelo hereda la arquitectura transformer de Qwen3-4B y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B) |
| Parametros totales | 2.209.938.944 (pesos en el Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto evaluado en la model card) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, codebooks aditivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; carga mediante `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de la familia Qwen3. Sobre el se aplica la cuantizacion Drop-by-Drop: 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion se realiza sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), seguida de un ajuste fino con destilacion KL tipo Matryoshka sobre 2 y 4 bits tras la calibracion capa por capa.

La innovacion clave es la estructura de prefijos: el checkpoint a 2 bits es un subconjunto del de 3 bits, y este del de 4 bits, de modo que el modelo puede alternar entre precisiones sin recargar pesos ni recalibrar. Los datos de entrenamiento originales de Qwen3-4B (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B.
- Razonamiento y matematicas basicas segun el modelo base (no se detallan evaluaciones especificas).
- Generacion de codigo y soporte de tool calling: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades multilingues: no disponible.
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recargar el modelo.
- Modo de pensamiento (etiquetas think) y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue con memoria variable: en un servidor con GPU de VRAM limitada se carga el checkpoint a 4 bits y, si la carga concurrente aumenta, se conmuta a 3 o 2 bits con `set_bits()` sin recargar pesos, manteniendo el servicio activo.
- Inferencia en GPU de consumo: con 2,6 GB de repositorio, el checkpoint a 2-3 bits cabe en tarjetas de 8-12 GB, lo que permite ejecutar Qwen3-4B en equipos de escritorio para prototipado.
- Evaluacion comparativa de precisiones: investigadores que estudian el compromiso entre bitwidth y perplejidad pueden usar un unico artefacto para medir 2, 3 y 4 bits en las mismas condiciones, evitando variaciones entre checkpoints.
- Servicio de chat de bajo coste: para aplicaciones conversacionales con presupuesto de latencia ajustado, el modo 2 bits reduce el ancho de banda de memoria y acelera la decodificacion a costa de perplejidad (18,63 en WikiText-2 frente a 11,99 a 4 bits).
- Pipeline de CI/CD para cuantizacion: el metodo sirve como referencia reproducible (calibracion WikiText-2, rotacion Hadamard, ajuste KL) para validar nuevas tecnicas de cuantizacion multi-bitwidth.
- Investigacion academica: el checkpoint acompana al articulo de ICLR 2027 y permite reproducir sus resultados de perplejidad en WikiText-2 y C4 con el codigo publico en GitHub.

## Benchmarks y rendimiento

Perplejidad medida en contexto 4096 (menor es mejor), segun la model card:

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 12,43 | 15,46 |
| 4 bits | 4,01 | 11,99 | 16,06 |
| 3 bits | 3,01 | 13,59 | 19,07 |
| 2 bits | 2,01 | 18,63 | 28,72 |

Los datos provienen de una unica ejecucion segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB a 2 bits, 1,7 GB a 3 bits y 2,2 GB a 4 bits solo para pesos, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4 bits con contexto 4096; A100, H100 o RTX 4090 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) usando 2 o 3 bits.
- Opciones de despliegue: transformers con el paquete `hf.dbyd_hf` del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-24W-2to4-FT | 2,21 B (pesos) | 4096 (evaluado) | 2/3/4 bits conmutables | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4 B | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones estandar de Qwen3-4B (GPTQ, AWQ) | 4 B | no disponible | 4 bits fijos | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a cuantizaciones estandar es la conmutacion de precision sin recargar; la desventaja es que requiere el codigo de carga especifico de Drop-by-Drop en lugar de integraciones estandar.

## Limitaciones y advertencias

- La perplejidad a 2 bits empeora de forma notable (18,63 en WikiText-2 frente a 12,43 en FP16), por lo que el modo 2 bits debe usarse solo cuando la memoria sea critica.
- Los resultados de perplejidad provienen de una unica ejecucion y no incluyen benchmarks de tareas (razonamiento, codigo, matematicas).
- La carga requiere el repositorio GitHub `liza-babaoglu/Drop-by-Drop` y su modulo `hf.dbyd_hf`; no es compatible con flujos estandar de transformers sin ese codigo.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; se hereda el comportamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero los pesos fueron modificados por cuantizacion y conviene verificar la licencia del modelo base Qwen3-4B.
- El articulo asociado esta aceptado en ICLR 2027; el metodo es reciente y con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-24W-2to4-FT
- Repositorio GitHub: https://github.com/liza-babaoglu/Drop-by-Drop
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
