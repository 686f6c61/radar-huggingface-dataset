# Drop-by-Drop/Qwen3-0.6B-DbyD-24W-2to4-FT

## Resumen

Qwen3-0.6B-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Qwen3-0.6B (Qwen, 0,6B parametros) desarrollado por Drop-by-Drop mediante su metodo de cuantizacion aditiva por codebooks, publicado en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso: las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar los pesos.

El modelo esta pensado para escenarios con restricciones de memoria muy estrictas (GPU consumer, edge, dispositivos con poca VRAM) donde interesa ajustar dinamicamente el compromiso entre calidad y huella de memoria. La cuantizacion a 4 bits mantiene una perplejidad muy cercana al modelo base en FP16 (19,60 frente a 19,17 en WikiText-2), mientras que 2 y 3 bits degradan de forma mas acusada.

El checkpoint ocupa 0,6 GB en el Hub, tiene 378.085.376 pesos en metadatos y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. Requiere codigo de carga especifico del repositorio GitHub de Drop-by-Drop, ya que no es un checkpoint estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) con cuantizacion aditiva por codebooks |
| Parametros totales | 378.085.376 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en las evaluaciones del autor; contexto nativo de Qwen3-0.6B no disponible en la informacion |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, conmutables sin recargar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con codigo de carga `load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 0,6B parametros, y le aplica el esquema Drop-by-Drop: 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y se completo con un fine-tuning Matryoshka KL a 2 y 4 bits tras la calibracion capa por capa.

La innovacion clave es la propiedad de prefijo entre precisiones: al cargar el checkpoint a 4 bits se pueden descartar los codebooks superiores para operar a 3 o 2 bits sin recuantizar, lo que permite cambiar el bitwidth en caliente mediante `model.set_bits(n)`. El articulo asociado fue aceptado en ICLR 2027.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-0.6B, aunque degradados segun el bitwidth elegido.
- Conmutacion dinamica de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recarga de pesos.
- Compatible con Text Generation Inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada para este checkpoint.

## Casos de uso

- Despliegue en GPU consumer con VRAM limitada: cargando a 4 bits (4,07 bits/peso medidos) el modelo cabe holgadamente en cualquier GPU de 4-8 GB, permitiendo ejecutar un LLM conversacional en portatiles o equipos de gama media.
- Ajuste dinamico de calidad frente a memoria en produccion: en un servidor con carga variable se puede bajar a 3 o 2 bits mediante `set_bits` para aumentar el numero de instancias concurrentes sin reiniciar el proceso ni recargar pesos.
- Investigacion en cuantizacion any-precision: el checkpoint sirve como referencia reproducible para comparar metodos de cuantizacion multi-bitwidth sobre un modelo pequeno y bien conocido.
- Prototipado rapido de asistentes conversacionales: con 0,6 GB de repo y carga sencilla via el codigo de Drop-by-Drop, es adecuado para pruebas de concepto de chatbots en entornos de desarrollo.
- Evaluacion de compromisos calidad/memoria: los datos de perplejidad a 2, 3 y 4 bits permiten a un equipo decidir el bitwidth optimo para su caso de uso antes de desplegar.
- Educacion y demos locales: su tamano reducido y la posibilidad de operar a 2 bits lo hacen viable en entornos sin GPU dedicada para demostraciones de tecnicas de cuantizacion.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion; menor es mejor):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 19,17 | 23,83 |
| 4 | 4,07 | 19,60 | 25,29 |
| 3 | 3,06 | 32,47 | 39,83 |
| 2 | 2,04 | 59,89 | 82,94 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB de pesos a 4 bits (repo de 0,6 GB), mas overhead de activaciones y KV cache; a 3 y 2 bits la huella de pesos se reduce proporcionalmente.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para 4 bits; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con al menos 4 GB.
- Opciones de despliegue: carga mediante el codigo de Drop-by-Drop (`hf.dbyd_hf.load_dbyd`) sobre transformers; tags de TGI y endpoints compatibles en el Hub. No hay soporte documentado para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-DbyD-24W-2to4-FT | 378M | 4096 (evaluado) | 2/3/4 bits conmutables | Apache 2.0 | Cuantizacion any-precision, requiere codigo DbyD |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | FP16/BF16 | Apache 2.0 | Modelo original sin cuantizar; perplejidad WikiText-2 19,17 |
| Otros metodos de cuantizacion de Qwen3-0.6B (GPTQ, AWQ) | 0,6B | No disponible | 4 bits fijos | Apache 2.0 | No disponibles en la informacion proporcionada |

La ventaja diferencial del checkpoint DbyD es la conmutabilidad de precision sin recarga; su desventaja frente al base es la degradacion notable a 3 y 2 bits y la dependencia de codigo de carga no estandar.

## Limitaciones y advertencias

- Degradacion de calidad acusada por debajo de 4 bits: la perplejidad en WikiText-2 pasa de 19,60 (4 bits) a 32,47 (3 bits) y 59,89 (2 bits), por lo que 2 y 3 bits solo son recomendables en escenarios muy tolerantes a errores.
- Los resultados de perplejidad provienen de una unica ejecucion y de un contexto fijo de 4096 tokens; no hay evaluacion de tareas downstream en la informacion disponible.
- Requiere codigo de carga especifico del repositorio GitHub de Drop-by-Drop; no es un checkpoint estandar de transformers y puede no funcionar con herramientas de despliegue genericas.
- Idiomas soportados no documentados; el modelo base Qwen3 es multilingue, pero no hay confirmacion para este checkpoint cuantizado.
- Riesgo de alucinacion inherente a un modelo de 0,6B, potencialmente agravado por la cuantizacion a baja precision.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint cuantizado modifica los pesos del base; se recomienda revisar los terminos del modelo original.
- El articulo asociado esta aceptado en ICLR 2027 y el checkpoint fue creado en diciembre de 2026; el ecosistema de herramientas compatible puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-0.6B-DbyD-24W-2to4-FT
- Repositorio GitHub (codigo de carga): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
