# MichelNivard/RichPLM-H200-paired

## Resumen

RichPLM-H200-paired es un paquete de benchmarks publicado por MichelNivard que compara el rendimiento de un encoder de aminoacidos de 114 millones de parametros en precision BF16 frente a FP8 sobre una unica GPU NVIDIA H200. El repositorio no contiene pesos de un modelo entrenado, sino mediciones reproducibles de throughput, perdida y memoria pico obtenidas con datos reales de UniRef30 y una tarea de prediccion de aminoacidos enmascarados.

El paquete incluye cinco pares de configuraciones (te_fused, te_fast, te_slim, te_flash y te_slim_large) en las que cada variante BF16 y FP8 comparte los mismos modulos de Transformer Engine, permitiendo aislar el efecto de la cuantizacion FP8 con escalado diferido sobre 64 proyecciones. Los resultados muestran incrementos de velocidad de entre el 8,9 % y el 13,2 % para FP8 respecto a BF16, con un coste de perdida (NLL) muy pequeno.

Es relevante para equipos que entrenan modelos de lenguaje de proteinas y necesitan decidir si merece la pena adoptar FP8 en H200, ya que aporta datos empiricos sobre throughput, memoria y estabilidad temprana de la perdida, aunque no establece equivalencia a largo plazo ni para objetivos conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (encoder de aminoacidos) |
| Parametros totales | 114 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (escalado diferido en 64 proyecciones) |
| Idiomas soportados | no disponible (modelo de proteinas, no de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene mediciones, no pesos) |

## Arquitectura y entrenamiento

El modelo evaluado es un encoder de aminoacidos de 114 millones de parametros entrenado con el objetivo de prediccion de aminoacidos enmascarados. Las pruebas parten de los mismos pesos inicializados aleatoriamente con semilla 7 y ejecutan 24 actualizaciones de calentamiento seguidas de 104 actualizaciones cronometradas sobre datos reales de UniRef30, con un presupuesto de tokens con relleno de 98.304 o 147.456 segun la variante.

Las variantes emparejadas comparten los mismos modulos de Transformer Engine. FP8 emplea escalado diferido para 64 proyecciones. Todos los pares fusionan las normalizaciones previas a las proyecciones QKV y de entrada de la feed-forward. La variante `fast` mantiene la salida de atencion en orden batch-major para dropout; `slim` ademas convierte el flujo residual a BF16 conservando parametros maestros en FP32; `flash` empaqueta tokens validos para FlashAttention preservando los limites de proteina; el sufijo `large` amplia el presupuesto con relleno a 147.456.

El entorno de reproduccion usa NVIDIA PyTorch 25.06, Transformer Engine 2.4.0, TorchAO 0.13.0 y FlashAttention 2.7.4.post1. El paquete de entrenamiento de 1M es privado; los datos publicos de entrada estan en el dataset enlazado.

## Capacidades

- Prediccion de aminoacidos enmascarados sobre secuencias de proteinas.
- Codificacion de secuencias de aminoacidos con un encoder de 114M de parametros.
- Entrenamiento en precision mixta BF16 y FP8 con Transformer Engine.
- Medicion reproducible de throughput (residuos reales por segundo), perdida NLL y memoria pico.
- Soporte de atencion empaquetada con FlashAttention 2.7.4.post1.
- Evaluacion sobre 36.136 posiciones enmascaradas de 1.302 proteinas de validacion.
- No es un modelo generativo de texto ni soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seleccion de precision para entrenamiento: el equipo puede usar los datos de throughput y NLL para decidir si adopta FP8 en H200 en lugar de BF16, sabiendo que la ganancia medida es del 8,9 % al 13,2 % con un coste de NLL de entre 0,00013 y 0,00362 nats.
- Planificacion de memoria en GPU: las cifras de memoria pico (40,3 GiB en te_slim FP8 frente a 45,7 GiB en BF16, y 59,4 frente a 67,6 GiB en las variantes large) permiten dimensionar el numero de procesos o el tamano de batch en una H200.
- Reproduccion de benchmarks internos: el codigo y los resultados en speed/results.json permiten replicar las mediciones en otro hardware o version de librerias para validar regresiones.
- Evaluacion de kernels de atencion: la comparacion entre te_flash y las demas variantes (351.696 residuos/s en FP8 frente a 448.399 en te_slim) sirve para decidir si conviene empaquetar tokens con FlashAttention en cargas con muchos limites de proteina.
- Investigacion sobre estabilidad temprana de FP8: las trazas de perdida permiten estudiar si el escalado diferido introduce divergencias en las primeras actualizaciones antes de comprometerse con runs largos.
- Referencia para modelos de proteinas: los datos de NLL inicial (3,12314 nats) y final (en torno a 2,654-2,659) sirven como linea base para comparar otros encoders de aminoacidos en tareas de masked language modeling.

## Benchmarks y rendimiento

| Configuracion | Precision | Presupuesto con relleno | Residuos reales/s | NLL enmascarada final | Memoria pico (GiB) |
|---|---|---:|---:|---:|---:|
| te_fused_bf16 | BF16 | 98.304 | 357.813 | 2,65544 | 46,0 |
| te_fused | FP8 | 98.304 | 392.994 | 2,65840 | 40,9 |
| te_fast | FP8 | 98.304 | 401.972 | 2,65872 | 40,9 |
| te_fast_bf16 | BF16 | 98.304 | 362.620 | 2,65510 | 46,0 |
| te_slim_bf16 | BF16 | 98.304 | 396.118 | 2,65596 | 45,7 |
| te_slim | FP8 | 98.304 | 448.399 | 2,65860 | 40,3 |
| te_flash | FP8 | 98.304 | 351.696 | 2,65947 | 41,5 |
| te_flash_bf16 | BF16 | 98.304 | 322.983 | 2,65881 | 48,7 |
| te_slim_bf16_large | BF16 | 147.456 | 399.806 | 2,65395 | 67,6 |
| te_slim_large | FP8 | 147.456 | 451.295 | 2,65407 | 59,4 |

| Par | Velocidad FP8 respecto a BF16 | FP8 menos BF16 en NLL |
|---|---:|---:|
| te_fused | +9,8 % | +0,00296 |
| te_fast | +10,9 % | +0,00362 |
| te_slim | +13,2 % | +0,00264 |
| te_flash | +8,9 % | +0,00067 |
| te_slim_large | +12,9 % | +0,00013 |

La NLL enmascarada inicial fue de 3,12314 nats. Las tasas cuentan residuos reales de entrenamiento; los tiempos incluyen preparacion de batch, corrupcion, pasadas forward y backward, recorte de gradiente y actualizaciones AdamW fusionadas. Se excluyen calentamiento, validacion y escrituras en repositorio. Los ensayos de 98.304 tokens vieron 10.623.417 residuos incluyendo calentamiento; los de 147.456 vieron 15.672.858.

## Requisitos de hardware

- GPU: NVIDIA H200 (unica GPU por ensayo; cada prueba se ejecuto en un proceso separado en la misma GPU).
- Memoria pico medida: entre 40,3 GiB (te_slim FP8) y 48,7 GiB (te_flash_bf16) en el presupuesto de 98.304 tokens; entre 59,4 GiB (te_slim_large FP8) y 67,6 GiB (te_slim_bf16_large) en el de 147.456.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) con estos presupuestos de batch; requeriria reducir el batch o usar tecnicas de ahorro de memoria no evaluadas aqui.
- Despliegue: el benchmark usa PyTorch 25.06 con Transformer Engine 2.4.0, TorchAO 0.13.0 y FlashAttention 2.7.4.post1. No se evaluan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: de 322.983 a 451.295 residuos reales por segundo segun configuracion.
- Latencia individual por actualizacion: no disponible.

## Comparativa con modelos similares

No se dispone de comparaciones con otros modelos de proteinas en la informacion proporcionada. La unica referencia interna es el otro paquete del mismo autor, RichPLM-H200-speed, enlazado en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RichPLM-H200-paired | 114M | no disponible | 322.983-451.295 residuos/s; NLL final 2,654-2,659 | no disponible | mediciones publicas, sin pesos |
| RichPLM-H200-speed | no disponible | no disponible | no disponible | no disponible | mediciones publicas |
| Otros encoders de proteinas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene mediciones, no pesos entrenados; no puede usarse para inferencia directa.
- Los runs cortos (24 actualizaciones de calentamiento y 104 cronometradas) solo comprueban throughput y estabilidad temprana de la perdida; no establecen equivalencia a largo plazo ni velocidad para objetivos conjuntos.
- Las perdidas deben compararse con la misma exposicion de datos; distintos kernels pueden generar mascaras de dropout diferentes.
- Las cuatro bloques de tiempo consecutivos dentro de cada ensayo son observaciones dependientes, lo que afecta al analisis estadistico.
- El paquete de entrenamiento de 1M es privado; solo los datos de entrada publicos estan disponibles.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial.
- Los resultados estan medidos exclusivamente en H200; su extrapolacion a otras GPU (A100, H100, RTX) no esta validada.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue, al tratarse de un modelo de proteinas y no de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MichelNivard/RichPLM-H200-paired
- Codigo fuente: https://github.com/MichelNivard/RichPLM-HF
- Paquete de codigo fijado: ./source/speed.tar.gz (relativo al repositorio)
- Resultados y trazas de perdida: ./speed/results.json (relativo al repositorio)
- Otro paquete de la suite H200: https://huggingface.co/MichelNivard/RichPLM-H200-speed
- Dataset de entrada publico: https://huggingface.co/datasets/MichelNivard/uniref30-afdb-3di-cs219-ca
- Imagen comparativa: ./RichPLM-H200-paired.png (relativa al repositorio)
