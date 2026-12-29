# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4

## Resumen

Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4 es una variante cuantizada en NVFP4 (formato E2M1 con bloques de 16) de un modelo base podado denominado muse-glimmer-1.5-pruned-14336, publicado por el usuario LeonidasTGBU dentro de la familia bautizada como Temple Models. El repositorio empaqueta el resultado de un proceso de "soup" de pesos con alpha=0.70 y una bateria de modificaciones etiquetadas como levers (Engram-v2, WS-Loop, SuperTern-v3.5 y un drafter de decodificacion especulativa).

El dato mas relevante es el taman'o: los metadatos del Hub declarab 15.514.298.176 parametros de pesos completos y el repositorio ocupa 20,5 GB, mientras que la model card declara una reduccion de 46,82 GB en BF16 a 20,26 GB en NVFP4 con una coseno medio de 1,0000 frente al original, es decir, una compresion de 2,31x sobre 416 capas lineales. Es relevante ahora porque demuestra un flujo completo de cuantizacion de 4 bits con verificacion numerica, orientado a desplegar un modelo de ~15B en GPU de consumo.

Se trata de un modelo experimental de publicacion reciente, sin descargas ni likes en el momento de la consulta, y con informacion publica limitada: no hay detalle de arquitectura, contexto, idiomas ni datos de entrenamiento mas alla de las metricas de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer; el tag muse_glimmer no detalla el bloque) |
| Parametros totales | 15.514.298.176 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con bloques de 16 (variante publicada); SuperTern-v3.5 tambien reportado en la model card (13,32 GB, coseno 0,9471) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (mkurman/muse-glimmer-1.5-pruned-14336). El sufijo "pruned-14336" y el tag del mismo nombre apuntan a un modelo podado, pero no se especifica la dimension podada, el metodo de poda ni el numero de tokens de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineacion.

Lo que si se documenta es el proceso de ajuste/mezcla aplicado sobre el base: un peso "soup" con alpha=0.70, acompan'ado de varios componentes tecnicos. En la variante NVFP4 se reporta una coseno medio de 1,0000 frente a BF16 sobre 416 capas lineales, lo que indica una cuantizacion practicamente sin perdida numerica. Ademas se mencionan Engram-v2 (con una metrica L2 en la visita 0 que baja de 0,60817 a 0,51969 con 539 aciertos frente a un umbral aleatorio de 0,60927), WS-Loop (estabilidad con K=1 frente a K=3, divergencia KL de 0,00020) y un `dflash_drafter.pt` para decodificacion especulativa, cuyo error cuadratico medio en el espacio oculto baja de 4,58968 a 1,58963 tras la fusion. La model card declara tambien una variante SuperTern-v3.5 de 13,32 GB que cabria en una RTX 3090 con mas de 10 GB de margen para la cache KV.

## Capacidades

- Generacion de texto en ingles, a juzgar por los benchmarks publicados (ARC-Challenge, WinoGrande, MMLU-STEM); no se documentan otros idiomas.
- Razonamiento de sentido comun y conocimiento cientifico-tecnico, medido con ARC-Challenge, WinoGrande y MMLU-STEM.
- Soporte de decodificacion especulativa mediante un drafter dedicado (`dflash_drafter.pt`), no confirmado como capacidades de agentes.
- Componente Engram-v2 para recuperacion/almacenamiento de memoria en el modelo, segun la model card.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de cuantizacion de 4 bits en produccion: el repo incluye recibos (`s1_receipt.json`, `complete_all_levers_receipt.json`) y metricas de coseno, lo que permite auditar la perdida de calidad de NVFP4 frente a BF16 antes de adoptar el formato en un pipeline.
- Despliegue en GPU de consumo: con 20,26 GB en NVFP4, el modelo cabe en tarjetas de 24 GB (RTX 3090/4090) con margen reducido, y la variante SuperTern-v3.5 de 13,32 GB deja mas de 10 GB para cache KV.
- Investigacion en poda y mezcla de pesos: el modelo sirve como punto de partida reproducible para comparar recetas de soup (alpha=0.70) y medir cambio en las metricas de ARC, WinoGrande y MMLU-STEM.
- Experimentacion con decodificacion especulativa: el drafter incluido permite medir ganancias de throughput en generacion autoregresiva frente a decodificacion estandar.
- Inferencia offline en entornos con restricciones de memoria: la cuantizacion de 4 bits reduce a menos de la mitad el espacio de pesos, lo que facilita ejecutar el modelo en un unico acelerador para tareas por lotes.
- Evaluacion de mecanismos de memoria tipo Engram: los datos de la visita 0 (L2 de 0,51969 con 539 aciertos) permiten reproducir y verificar el comportamiento del componente antes de usarlo en tareas de recuperacion.

## Benchmarks y rendimiento

La model card reporta comparativa entre el base y la version v1 con soup alpha=0.70:

| Benchmark / Metrica | Base | v1 (alpha=0.70) | Delta |
|---|---:|---:|---|
| ARC-Challenge (200) | 44,00 % | 44,50 % | +0,50 pp |
| WinoGrande (200) | 62,50 % | 62,50 % | 0,00 pp |
| MMLU-STEM (210) | 41,43 % | 41,90 % | +0,47 pp |
| Macro de 3 benchmarks | 49,31 % | 49,63 % | +0,32 pp |
| NLL en Riemann-8K-SFT (held-out) | 1,53660 | 1,32681 | -0,20979 |
| L2 de Engram en visita 0 (off -> on) | 0,60817 | 0,51969 | sin regresion |
| MSE oculto de `dflash_drafter.pt` | 4,58968 | 1,58963 | convergido |
| KL de WS-Loop (K=1 vs K=3) | 0,00000 | 0,00020 | estable (< 0,05) |
| Tamano NVFP4 y coseno medio | 46,82 GB (BF16) | 20,26 GB (cos = 1,0000) | 2,31x menor |
| Tamano SuperTern-v3.5 y coseno medio | 46,82 GB (BF16) | 13,32 GB (cos = 0,9471) | 3,51x menor |

No hay resultados de benchmarks estandar adicionales (por ejemplo HumanEval, GSM8K o MMLU completo) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,26 GB de pesos en NVFP4, mas margen para cache KV y activaciones; la variante SuperTern-v3.5 ocupa 13,32 GB y la model card afirma que cabe en una RTX 3090 con mas de 10 GB de margen para KV.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para la variante NVFP4 con margen limitado; A100 40/80 GB y H100 para despliegue con contexto y lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas en el caso de NVFP4; con SuperTern-v3.5 tambien en tarjetas de 16-24 GB.
- Opciones de despliegue: no se especifican en la informacion; el formato NVFP4 y los safetensors apuntan a runtimes compatibles con cuantizacion de bloques (vLLM o TensorRT-LLM), sin confirmar.
- Latencia y throughput: no disponibles; el repo incluye un drafter de decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4 (este) | ~15,5B (metadatos) | no disponible | Apache-2.0 | HF, 20,5 GB, sin descargas |
| mkurman/muse-glimmer-1.5-pruned-14336 (base) | no disponible | no disponible | no disponible | HF |
| Variante SuperTern-v3.5 del mismo modelo | no disponible | no disponible | Apache-2.0 (referida) | 13,32 GB, referida en model card |

No se dispone de datos de rendimiento ni de contexto de otros modelos comparables en la informacion proporcionada; la comparativa se limita al propio modelo base y a la variante SuperTern.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin arquitectura, contexto, idiomas ni datos de entrenamiento detallados.
- Riesgo de alucinacion relevante por los resultados modestos en ARC-Challenge (44,50 %) y MMLU-STEM (41,90 %), que indican un modelo no orientado a tareas exigentes de razonamiento.
- La model card presenta metricas con muestras pequenas (200 y 210 elementos), por lo que las diferencias de +0,5 pp pueden no ser significativas estadisticamente.
- Sin evidencia de idiomas distintos del ingles; el uso en castellano no esta verificado.
- Licencia Apache-2.0 en el repo, pero la licencia del modelo base no se detalla en la informacion; verificar antes de uso comercial.
- El modelo es una variante experimental con 0 descargas y 0 likes; el autor recomienda pese a que no se documenta una evaluacion externa.
- La cuantizacion NVFP4 exige runtimes con soporte de bloques de 4 bits; sin ese soporte el modelo no se puede ejecutar directamente con safetensors convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-NVFP4
- Modelo base: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
