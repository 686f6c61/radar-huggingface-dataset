# Drop-by-Drop/Qwen3-4B-DbyD-35W-3to5

## Resumen

Qwen3-4B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el proyecto Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion aditiva de precision variable ("any-precision"): un unico fichero de pesos puede ejecutarse a 3, 4 o 5 bits por peso, y las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El checkpoint ocupa 3,1 GB en el Hub con 2.664.619.520 parametros almacenados y deriva del Qwen3-4B original, un transformer denso de la familia Qwen3 con ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen3). La relevancia actual reside en que propone una alternativa practica al trade-off habitual entre calidad y memoria: en lugar de mantener varias copias cuantizadas del mismo modelo, un solo artefacto cubre distintos presupuestos de VRAM, algo util en despliegues con GPUs heterogeneas o con cargas variables.

El metodo esta respaldado por el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y la licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con cuantizacion aditiva de precision variable (DbyD) |
| Parametros totales | 2.664.619.520 (pesos almacenados en el checkpoint cuantizado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en Qwen3-4B (extensible a 131.072 en la familia Qwen3); evaluado a 4.096 en la model card |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso en un mismo checkpoint (codigos de 8 bits, codebooks aditivos, grupos de 8 pesos) |
| Idiomas soportados | No disponible en la model card (heredados de Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; requiere codigo de carga `load_dbyd` del repositorio GitHub del proyecto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer denso con atencion por query/key/value agrupada, RoPE y las mejoras habituales de la familia Qwen3 (incluido modo de razonamiento con etiquetas think en el modelo base). Sobre esos pesos, DbyD aplica cuantizacion aditiva: cinco codebooks aditivos con codigos de 8 bits, agrupados en bloques de 8 pesos, mas una rotacion Block-Hadamard (bloque de 256 con signos aleatorios) para reducir valores atipicos antes de cuantizar. El resultado son 5 bits por peso en el nivel maximo, con prefijos que permiten operar a 4 y 3 bits.

El proceso de calibracion emplea unicamente WikiText-2 de entrenamiento (1024 secuencias de 4096 tokens) y es capa por capa, sin fine-tuning end-to-end. Los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO) no se detallan en la informacion disponible; corresponden al Qwen3-4B original. La innovacion destacable es la propiedad de prefijo: los niveles de menor precision no requieren un checkpoint distinto ni recalibracion, lo que simplifica la gestion de artefactos en produccion.

## Capacidades

- Generacion de texto conversacional en modo chat, heredada de Qwen3-4B.
- Razonamiento en modo pensamiento (etiquetas think) y modo sin pensamiento, segun el modelo base.
- Generacion de codigo y resolucion de problemas matematicos, capacidades presentes en Qwen3-4B.
- Soporte de tool calling / function calling y uso en agentes, heredado del modelo base.
- Capacidades multilingues del modelo base (la model card no enumera idiomas concretos).
- Ajuste dinamico de precision en inferencia: cambio entre 3, 4 y 5 bits sin recargar pesos (`model.set_bits`).
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en GPUs de gama media con VRAM limitada: cargar el checkpoint a 3 bits (3,01 bits/peso medidos) reduce la huella de memoria frente a FP16 y permite servir Qwen3-4B en tarjetas consumer de 8-12 GB, aceptando una perplexidad mayor en WikiText-2 (20,59 frente a 12,43 en FP16).
- Servicio con presupuesto de memoria variable: en un mismo proceso se puede arrancar a 5 bits para peticiones de calidad y bajar a 4 o 3 bits bajo presion de memoria mediante `set_bits`, sin recargar el modelo, lo que simplifica la gestion de picos de carga.
- Evaluacion comparativa de metodos de cuantizacion: investigadores que reproduzcan el articulo ICLR 2027 pueden usar este checkpoint como referencia de DbyD frente a GPTQ, AWQ o cuantizacion uniforme a igualdad de bits por peso.
- Prototipado de asistentes conversacionales en estaciones de trabajo: con contexto evaluado a 4096 tokens y soporte de chat, sirve para pruebas de dialogos multi-turno antes de pasar a un modelo mayor.
- Pipelines de generacion de codigo en entornos con recursos acotados: al conservar el soporte de tool calling del modelo base, puede integrarse en flujos de autocompletado o revision de codigo donde no cabe la version FP16.
- Investigacion sobre cuantizacion aditiva y rotaciones Hadamard: el checkpoint y el codigo de carga permiten inspeccionar codebooks, medir bits efectivos por capa y experimentar con niveles intermedios de precision.
- Educacion y demostraciones: un unico fichero de 3,1 GB permite mostrar en directo el efecto de la precision (3/4/5 bits) sobre la perplejidad sin gestionar varios modelos.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base Qwen3-4B) | 16 | 12,43 | 15,46 |
| 5 bits | 5,02 | 12,80 | 15,94 |
| 4 bits | 4,01 | 14,96 | 17,66 |
| 3 bits | 3,01 | 20,59 | 22,49 |

La model card advierte de que son resultados de una unica ejecucion y remite al articulo para varianza entre ejecuciones, mas metricas y comparaciones con metodos del estado del arte. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,1 GB de pesos a 3 bits, 1,3-1,4 GB a 4 bits y 1,7 GB a 5 bits, mas overhead de activaciones y cache KV (contexto de 4096 tokens con 4B parametros anade del orden de 0,5-1 GB segun lote y precision de cache).
- GPU recomendadas: A100, H100 o L40S para servicio de alta concurrencia; RTX 4090 o RTX A6000 para desarrollo con margen amplio.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) a 3-5 bits con contexto moderado.
- Opciones de despliegue: la carga oficial es mediante `hf.dbyd_hf.load_dbyd` del repositorio GitHub del proyecto sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y el formato GGUF no esta soportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-35W-3to5 | 2,66 B almacenados (base 4B) | 32.768 (base) | 3/4/5 bits en un checkpoint | Apache 2.0 | Perplejidad WikiText-2: 20,59 / 14,96 / 12,80 |
| Qwen3-4B (FP16) | 4 B | 32.768 | 16 bits | Apache 2.0 | Referencia: WikiText-2 12,43; requiere ~8 GB en FP16 |
| Cuantizaciones estaticas de Qwen3-4B (GPTQ/AWQ 4 bits) | 4 B | 32.768 | 4 bits fijos | Apache 2.0 | Un fichero por precision; no permiten cambio dinamico de bitwidth (datos de perplejidad no disponibles aqui) |

La ventaja diferencial de DbyD es la precision conmutable en un solo artefacto; su coste es que a 3 bits la perplejidad se degrada de forma notable (20,59 frente a 12,43 en FP16), por lo que el nivel de 4-5 bits es el recomendado para uso general.

## Limitaciones y advertencias

- Degradacion de calidad a 3 bits: la perplejidad en WikiText-2 sube un 65 % respecto a FP16; no usar 3 bits en tareas sensibles a precision.
- Resultados de una sola ejecucion: la propia model card indica que las cifras pueden variar entre runs; no hay benchmarks de tareas (MMLU, HumanEval, etc.) publicados.
- Calibracion limitada: solo WikiText-2 de entrenamiento y calibracion capa por capa, sin fine-tuning end-to-end; el comportamiento fuera de dominio puede diferir.
- Herramientas no estandar: requiere el codigo `load_dbyd` del repositorio GitHub; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en produccion.
- Idiomas no documentados en la model card: las capacidades multilingues dependen del Qwen3-4B base y no se verifican en este checkpoint.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se aportan evaluaciones de seguridad ni de sesgo especificas de la version cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero los pesos han sido modificados por cuantizacion; conservar avisos de licencia y citar el articulo si se usa el metodo.
- Contexto evaluado solo a 4096 tokens: aunque el modelo base soporta ventanas mayores, no hay medicion de calidad de la version cuantizada a contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo de carga y metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (ICLR 2027): https://arxiv.org/abs/2606.12876
