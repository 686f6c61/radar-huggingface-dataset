# MichelNivard/RichPLM-H200-speed

## Resumen

RichPLM-H200-speed es un repositorio de benchmark publicado por MichelNivard que mide el rendimiento de entrenamiento de un codificador de aminoacidos de 114 millones de parametros con objetivo de masked language modeling (MLM). No es un modelo entrenado listo para uso: contiene exclusivamente mediciones de throughput y trazas de perdida obtenidas con pesos inicializados aleatoriamente (semilla 7) sobre datos reales de UniRef30.

El benchmark compara distintas implementaciones de precision y kernels (BF16 nativo de PyTorch, TorchAO FP8, Transformer Engine en variantes delayed, current, fused y flash, y compilacion dinamica) sobre una unica GPU NVIDIA H200. Cada configuracion ejecuta 24 actualizaciones de warmup y 104 actualizaciones cronometradas, con un presupuesto de tokens de 98.304 (o 147.456 en la variante large).

Su relevancia es practica para ingenieria de entrenamiento: permite comparar el coste real de cada backend de kernels en un transformer encoder de proteinas, incluyendo memoria pico y estabilidad temprana de la perdida, sin depender de resultados teoricos de FLOPs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PyTorch TransformerEncoder en la variante nativa) |
| Parametros totales | 114 millones (codificador de aminoacidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de inferencia; presupuesto de tokens por lote de 98.304 y 147.456 en la variante large |
| Tipos de cuantizacion | BF16 y FP8 (TorchAO y Transformer Engine) |
| Idiomas soportados | no disponible (entrada de secuencias de aminoacidos) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no publica pesos; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El objeto medido es un codificador tipo transformer de 114 millones de parametros que procesa secuencias de aminoacidos con prediccion enmascarada de residuos (MLM). Las variantes evaluadas difieren en la implementacion de las proyecciones y la atencion: la rama nativa usa `torch.nn.TransformerEncoder`; las ramas BF16 explicita y TorchAO FP8 comparten un layout de proyeccion; las ramas compiladas aplican compilacion dinamica por bloque del encoder; Transformer Engine sustituye la implementacion de proyecciones; la variante fused combina layer normalization con la proyeccion siguiente; y la variante FlashAttention empaqueta los tokens validos dentro de cada capa de atencion preservando los limites entre proteinas.

No hay entrenamiento real ni ajuste fino: todas las configuraciones parten de los mismos pesos inicializados aleatoriamente con semilla 7. El protocolo usa 24 actualizaciones de warmup y 104 actualizaciones cronometradas sobre datos reales de UniRef30, con clipping de gradiente y AdamW fusionado. El NLL enmascarado inicial fue de 3,12314 nats y la evaluacion se hace con el modelo maestro nativo sobre las mismas 36.136 posiciones enmascaradas de 1.302 proteinas de validacion. Las pruebas de 98.304 tokens vieron 10.623.417 residuos incluyendo warmup; las de 147.456 tokens, 15.672.858. El autor advierte que estas ejecuciones cortas verifican throughput y estabilidad temprana de la perdida, no equivalencia a largo plazo.

## Capacidades

- No es un modelo de inferencia desplegable: el repositorio contiene mediciones y codigo de benchmark, no pesos entrenados.
- Evaluacion de throughput de entrenamiento de codificadores de proteinas con MLM en BF16 y FP8.
- Medicion de memoria pico asignada durante la ventana cronometrada (40,8 a 60,2 GiB segun configuracion).
- Comparacion de kernels: PyTorch nativo, TorchAO, Transformer Engine (delayed, current, fused, flash) y compilacion dinamica.
- Registro de operadores ejecutados en las pruebas eager, disponible en los ficheros JSON.
- Soporte de empaquetado de tokens validos por capa de atencion (variante flash) preservando fronteras de proteinas.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Seleccion de backend de kernels para entrenar codificadores de proteinas: el benchmark permite decidir entre `te_fused` (393.806 residuos/s con 40,8 GiB) y `bf16` (332.937 residuos/s con 49,9 GiB) segun la restriccion de memoria disponible en la H200.
- Planificacion de presupuesto de VRAM en entrenamiento: los valores de memoria pico (40,8 a 60,2 GiB) y de presupuesto de tokens (98.304 frente a 147.456) permiten estimar si una configuracion cabe en una GPU concreta antes de lanzar el job.
- Validacion de estabilidad temprana de la perdida al cambiar de precision: comparar el NLL final enmascarado entre BF16 (2,65530-2,65534) y FP8 (2,65687-2,66029) sirve para detectar divergencias introducidas por la cuantizacion.
- Reproduccion de resultados en infraestructura propia: el repositorio incluye codigo fuente, bundle `source/speed.tar.gz` y resultados crudos en `speed/results.json`, con versiones fijadas (NVIDIA PyTorch 25.06, Transformer Engine 2.4.0, TorchAO 0.13.0, FlashAttention 2.7.4.post1).
- Referencia para ingenieros que optimizan pipelines de entrenamiento con datos UniRef30: el dataset publico de entrada esta enlazado y el pack de entrenamiento de 1M es privado, por lo que el benchmark sirve como plantilla de protocolo.
- Comparacion con la suite complementaria `RichPLM-H200-paired` para aislar el efecto de configuraciones emparejadas frente a las mediciones de velocidad.

## Benchmarks y rendimiento

Resultados medidos en una H200 con presupuesto de 98.304 tokens salvo indicacion:

| Configuracion | Precision | Presupuesto | Residuos reales/s | NLL enmascarado final | Memoria pico (GiB) |
|---|---|---:|---:|---:|---:|
| native | BF16 | 98.304 | 301.468 | 2,65534 | 50,0 |
| bf16 | BF16 | 98.304 | 332.937 | 2,65530 | 49,9 |
| torchao | FP8 | 98.304 | 109.073 | 2,65844 | 52,3 |
| te_delayed | FP8 | 98.304 | 360.915 | 2,65808 | 44,8 |
| te_current | FP8 | 98.304 | 345.227 | 2,66029 | 44,8 |
| te_fused | FP8 | 98.304 | 393.806 | 2,65687 | 40,8 |
| te_flash | FP8 | 98.304 | 350.564 | 2,66003 | 41,3 |
| torchao_compiled | FP8 | 98.304 | 260.063 | 2,65895 | 41,8 |
| bf16_compiled | BF16 | 98.304 | 398.757 | 2,65531 | 47,5 |
| te_fused_large | FP8 | 147.456 | 396.450 | 2,65549 | 60,2 |

Las tasas cuentan residuos reales de entrenamiento e incluyen preparacion de lote, corrupcion, forward y backward, clipping de gradiente y actualizaciones AdamW fusionadas; excluyen warmup, validacion y escrituras en repositorio. El NLL inicial fue de 3,12314 nats. Las comparaciones de perdida solo son validas con la misma exposicion, y distintos kernels pueden generar mascaras de dropout diferentes.

## Requisitos de hardware

- GPU medida: NVIDIA H200, unica GPU por ejecucion, con procesos separados por configuracion.
- Memoria pico observada: entre 40,8 GiB (`te_fused`) y 60,2 GiB (`te_fused_large`, presupuesto de 147.456 tokens).
- No cabe en GPU de consumo: el minimo observado de 40,8 GiB supera la VRAM de cualquier RTX 4090 (24 GB) o RTX 5090; requiere GPU de datacenter con al menos 48 GB (A6000, L40S, A100 80 GB, H100, H200).
- Software requerido: NVIDIA PyTorch 25.06, Transformer Engine 2.4.0, TorchAO 0.13.0 y FlashAttention 2.7.4.post1.
- Despliegue: no aplica inferencia; el benchmark se ejecuta como script de entrenamiento. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 109.073 residuos/s en el peor caso (`torchao` FP8) y 398.757 residuos/s en el mejor (`bf16_compiled`); latencia por actualizacion no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparaciones con otros modelos de lenguaje de proteinas (por ejemplo ESM-2 o similares) ni publica pesos entrenados, por lo que no hay datos comparables de parametros, contexto, rendimiento o licencia frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: los pesos son inicializados aleatoriamente y no sirven para inferencia ni para prediccion de estructura o funcion de proteinas.
- Las ejecuciones son cortas (24 actualizaciones de warmup y 104 cronometradas); el autor indica explicitamente que no establecen equivalencia a largo plazo ni velocidad para objetivos conjuntos.
- Las comparaciones de NLL solo son validas con la misma exposicion de datos; distintos kernels pueden producir mascaras de dropout diferentes.
- Los bloques de cronometraje consecutivos dentro de cada ensayo son observaciones dependientes, lo que limita la interpretacion estadistica de las tasas.
- El pack de entrenamiento de 1M es privado; solo el dataset de entrada UniRef30 es publico, lo que dificulta la reproduccion exacta.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, idiomas ni riesgos de alucinacion aplicables, al no ser un modelo de generacion de texto.
- El tamano del repositorio es 0.0 GB, coherente con la ausencia de pesos; cualquier uso en produccion exigiria entrenar el codificador por separado.

## Enlaces

- Hugging Face: https://huggingface.co/MichelNivard/RichPLM-H200-speed
- Codigo fuente: https://github.com/MichelNivard/RichPLM-HF
- Suite complementaria: https://huggingface.co/MichelNivard/RichPLM-H200-paired
- Dataset de entrada: https://huggingface.co/datasets/MichelNivard/uniref30-afdb-3di-cs219-ca
- Bundle de codigo del benchmark: `./source/speed.tar.gz` (relativo al repositorio)
- Resultados crudos y trazas de perdida: `./speed/results.json` (relativo al repositorio)
