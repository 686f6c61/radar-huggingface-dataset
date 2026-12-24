# Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA

## Resumen

Qwen3.8-27B-drinkme-W8-QLoRA es una version cuantizada a 8 bits (formato propietario `drinkme-affine-text-v1`) del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Avifenesh dentro del ecosistema de herramientas Myron. No es un modelo generativo listo para usar: se trata de un backbone de texto congelado pensado como punto de partida para entrenar clasificadores de texto mediante LoRA (rango 16) y una cabeza de clasificacion nueva (18 clases en los ejemplos del autor).

El paquete pesa 35,79 GiB y ocupa 33,41 GiB en GPU, lo que obliga a usar una A100 40 GB o superior para el entrenamiento en la configuracion documentada. El autor reporta que la cuantizacion conserva fidelidad alta frente al modelo original en BF16: KL de 0,00024133 nats, 99,18% de acuerdo top-1 y coseno medio de 0,999992 sobre 36 extractos de Gutenberg.

Su relevancia es acotada pero util: demuestra un flujo de cuantizacion W8 con escalas y offsets por bloque de 16 pesos, integrado en la libreria Myron, con metricas reproducibles de fidelidad y de memoria de entrenamiento en A100 y L4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B); detalle interno no disponible |
| Parametros totales | 27B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor entrena con secuencias de 512 a 2048 tokens) |
| Tipos de cuantizacion | W8 afin (codigos sin signo de 8 bits con escala y offset FP16 por cada 16 pesos MLP); proyecciones del mixer en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `drinkme-affine-text-v1`, con manifiesto `drinkme.json`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.8-27B revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, modificado a un formato de texto unicamente y cuantizado a W8. La cuantizacion almacena codigos W8 sin signo con una escala y un offset FP16 compartidos por cada bloque de 16 pesos de las capas MLP; las proyecciones del mixer permanecen en BF16. El autor indica que los gradientes atraviesan los productos congelados hasta los adaptadores.

El paquete no incluye cabeza de lenguaje, torre de vision ni pesos MTP, y no contiene ningun clasificador entrenado. El flujo de entrenamiento documentado aplica PEFT LoRA de rango 16 mas una cabeza nueva de 18 clases, con computo BF16, adaptadores y cabeza en FP32 y checkpointing de activaciones. Las mediciones en una A100-SXM4-40GB reportan 34,55 GiB de pico con lote 1 y 512 tokens (422 tokens/s), 35,04 GiB con 1024 tokens (810 tokens/s), 36,03 GiB con 2048 tokens (919 tokens/s) y 36,03 GiB con lote 4 y 512 tokens (953 tokens/s). En una L4 fisica, el diseno alternativo de menor memoria entrenaba con picos de 19,28 a 20,75 GiB.

## Capacidades

- Texto unicamente; el autor indica explicitamente que no incluye torre de vision.
- Uso principal: backbone congelado de clasificacion de texto con LoRA y cabeza entrenable.
- Entrenamiento de adaptadores PEFT LoRA de rango 16 con cabezas personalizadas (el ejemplo usa 18 clases).
- Aprendizaje con entrada JSONL de texto crudo y etiquetas enteras, por ejemplo `{"text":"A little late, perhaps.","label":3}`.
- Soporte de secuencias de entrenamiento de 512, 1024 y 2048 tokens.
- Fidelidad documentada frente al original BF16: KL 0,00024133 nats, 99,18% top-1, 98,98% top-5, 98,97% top-10 y 99,08% top-128; coseno medio 0,999992.
- No es un modelo para generacion autoregresiva ni para chat o tool calling: el autor confirma que faltan los pesos de cabeza de lenguaje.
- Multilingue: no disponible; no se documentan idiomas.

## Casos de uso

- Clasificacion de texto con etiquetas personalizadas: usar el backbone congelado con LoRA de rango 16 y una cabeza nueva de N clases para tareas de moderacion o etiquetado con conjuntos JSONL pequenos en una A100.
- Proyectos académicos de analisis de estilo o autoria: el autor valida la cuantizacion sobre extractos de Gutenberg y reporta acuerdo top-1 del 99,18%, lo que permite experimentar con presupuesto de memoria menor que el modelo BF16.
- Investigacion en cuantizacion: reproduce el formato `drinkme-affine-text-v1` y comparalo con el control min/max W8 (KL ligeramente inferior, top-5 mayor, top-1 menor) para estudiar el efecto de escalas por bloque.
- Entrenamiento en GPU de gama baja como la L4: el diseno alternativo de menor memoria permite entrenar con 19,28-20,75 GiB de pico, adecuado para laboratorios con Tarjetas L4 alquiladas.
- Validacion de fidelidad de cuantizaciones antes de anadir cabezas: las medidas de KL y de acuerdo top-k permiten decidir si el cuantizado es aceptable para clasificacion sensible.
- Prototipado de pipelines con la libreria Myron: los comandos `myron train-style` y `myron.quant.affine.fetch` permiten reproducir el entrenamiento con manifiestos de pesos y agrupacion de clases fija.
- No se recomienda para atencion al cliente, generacion de codigo, agentes o tareas generativas: no hay cabeza de lenguaje ni pesos MTP en el pack.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| KL(BF16 ‖ W8) | 0,00024133 nats | 18.432 posiciones, RTX 5090 Laptop, segun el autor |
| Acuerdo top-1 | 99,18% | frente al BF16 original |
| Solapamiento top-5 / top-10 / top-128 | 98,98% / 98,97% / 99,08% | extractos de Gutenberg |
| Coseno tras mean-pooling | 0,999992 | medido por el autor |
| Sonda frozen nearest-centroid | 20 aciertos de 36, mismas predicciones que BF16 | no es accuracy downstream |
| Layout de menor memoria (L4) | KL 0,01567 | peor fidelidad que el layout A100 |
| Control min/max W8 | KL algo menor, top-5 mayor, top-1 menor | referencia del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El paquete no tiene cabeza de lenguaje generativa, por lo que esos benchmarks no serían aplicables tal cual.

## Requisitos de hardware

- VRAM en GPU para entrenamiento, segun el autor: 33,41 GiB de pesos en dispositivo; 34,55 GiB de pico con lote 1 y 512 tokens; 35,04 GiB con 1024 tokens; 36,03 GiB con 2048 tokens o lote 4 y 512 tokens.
- GPU recomendadas: A100-SXM4-40GB (mediciones del autor); L4 fisica con el diseno de menor memoria (19,28-20,75 GiB de pico).
- El embedding BF16 original debe mantenerse en host, lo que anade RAM del sistema fuera de la VRAM.
- GPU de consumo como la RTX 5090 Laptop: el autor la uso solo para las medidas de fidelidad, no para entrenar a 40 GiB; no hay datos de entrenamiento en esa GPU.
- Opciones de despliegue: no se describe ningun servidor de inferencia; el pack se carga con el loader especifico de Myron y no con `AutoModel`, bitsandbytes ni un lector de EXL3.
- Throughput de entrenamiento medido: 422 tokens/s (lote 1, 512 tokens), 810 tokens/s (1024), 919 tokens/s (2048) y 953 tokens/s (lote 4, 512), medianas de cinco pasos tras dos calentamientos.
- Latencia de inferencia: no disponible; no es el proposito del paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-drinkme-W8-QLoRA | 27B (base) | no disponible | Cuantizado W8 afin para clasificacion LoRA | Apache 2.0 | Hugging Face, repo 60,3 GB |
| Qwen/Qwen3.8-27B (BF16 original) | 27B | no disponible | Modelo completo con cabeza de lenguaje | Apache 2.0 | Hugging Face |
| Qwen3.8-27B lower-memory layout | 27B (base) | no disponible | W8 de menor memoria, KL 0,01567 | Apache 2.0 | Referenciado por el autor en su repo |
| Control min/max W8 | 27B (base) | no disponible | Cuantizacion W8 min/max | Apache 2.0 | Referenciado por el autor en su repo |

No se dispone de otros modelos comparables de la misma categoria (backbones cuantizados a W8 para clasificacion LoRA) en la informacion proporcionada.

## Limitaciones y advertencias

- No sirve para generar texto: no contiene cabeza de lenguaje, capa de salida MTP ni torre de vision.
- No es un clasificador entrenado; el usuario debe entrenar su propio adaptador y su propia cabeza, y conservar el orden de etiquetas junto con `classifier.safetensors`.
- El entrenamiento requiere una GPU de clase A100 40 GB; en GPUs de consumo no hay datos documentados.
- El formato `drinkme-affine-text-v1` es propietario y exige el loader de Myron; no es compatible con bitsandbytes, EXL3 ni `AutoModel`.
- Los benchmarks de fidelidad (KL, acuerdo top-k) miden la cuantizacion frente al BF16, no el rendimiento downstream en tareas reales.
- El repositorio es reciente (creado el 16 de diciembre de 2026) y tiene 0 descargas y 0 likes; la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0` puede cambiar si el autor actualiza el base.
- El repositorio `drinkme` original esta archivado en modo solo lectura; el codigo de cuantizacion se ha migrado a `myron.quant`.
- La longitud de contexto, los idiomas y los sesgos del modelo base no estan documentados en la informacion disponible; conviene consultar la ficha de Qwen/Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia y los avisos del modelo base.
- Riesgo de alucinacion: no aplica en la forma habitual porque no hay generacion; en clasificacion, los riesgos son calibracion y sesgos heredados del backbone, no documentados aqui.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Manifiesto de pesos: ./drinkme.json (relativo al repo)
- Colab de entrenamiento: https://colab.research.google.com/github/avifenesh/myron/blob/main/experiments/qwen_style/colab.ipynb
- Receta de entrenamiento Myron: https://github.com/avifenesh/myron/tree/main/experiments/qwen_style
- Documentacion del formato `drinkme-affine-text-v1`: https://github.com/avifenesh/myron/blob/main/docs/quant/qwen-affine.md
- Receipt A100 local: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100-local-encode.jsonl
- Receipt L4: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-l4-layout-l4.jsonl
- Medidas de fidelidad: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100.json
- Layout de menor memoria: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-l4.json
- Control min/max W8: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100-minmax.json
- Receipt de merge-gate: https://github.com/avifenesh/myron/tree/main/benchmarks/receipts/quant/merge-gate-a100
- Repositorio drinkme archivado: no disponible como enlace directo en la informacion proporcionada
