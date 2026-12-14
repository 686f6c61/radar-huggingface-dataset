# esatapedico/Gemma-4-31B-IT-NVFP4-GGUF

## Resumen

Gemma-4-31B-IT-NVFP4-GGUF es una familia de cinco ficheros GGUF derivados del checkpoint oficial nvidia/Gemma-4-31B-IT-NVFP4, un modelo denso de 31 mil millones de parametros ajustado por instrucciones con 60 bloques de atencion y una ventana de contexto nativa de 262.144 tokens. El trabajo de conversion y cuantizacion lo firma el usuario esatapedico, mientras que el modelo original pertenece a NVIDIA. El objetivo es ofrecer una escalera de precision y tamano que permita ejecutar el modelo cuantizado nativamente en NVFP4 sobre GPUs Blackwell (sm_120) mediante llama.cpp.

La particularidad tecnica es que cuatro de las cinco variantes comparten un backbone NVFP4 de 410 tensores byte a byte identico (180 de feed-forward y 230 de atencion), diferenciandose unicamente en la precision del tensor de embeddings `token_embd` (Q4_K, Q6_K, Q8_0 y BF16). La quinta variante, HIGHEST, mantiene el backbone feed-forward en NVFP4 pero eleva la atencion a Q8_0, con lo que gana fidelidad numerica aunque no mejora la precision en tareas.

El modelo es relevante para quienes dispongan de hardware Blackwell y quieran desplegar un modelo de 31B con contexto muy largo en configuraciones de doble GPU de 16 GB, o con offload parcial a CPU. La licencia Apache 2.0 y la compatibilidad con llama.cpp facilitan su integracion en pipelines locales, aunque el soporte de NVFP4 esta restringido a esa generacion de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 60 bloques de atencion (Gemma 4), cuantizacion NVFP4 W4A16 (pesos de 4 bits, escalas de bloque FP8, tamano de grupo 16) |
| Parametros totales | 30.697.346.186 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (backbone), Q4_K, Q6_K, Q8_0, BF16 (embeddings y atencion segun variante) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 ficheros); checkpoint original NVFP4 en safetensors |

Detalle de las cinco variantes:

| Fichero | Tamano (GB decimales) | `token_embd` | Atencion (230 tensores) | Backbone |
|---|---|---|---|---|
| Gemma-4-31B-IT-NVFP4-LOW.gguf | 17,29 | Q4_K | NVFP4 | NVFP4 (410) |
| Gemma-4-31B-IT-NVFP4-MEDIUM.gguf | 17,65 | Q6_K | NVFP4 | NVFP4 (410) |
| Gemma-4-31B-IT-NVFP4-MID-HIGH.gguf | 17,99 | Q8_0 | NVFP4 | NVFP4 (410) |
| Gemma-4-31B-IT-NVFP4-HIGH.gguf | 19,31 | BF16 | NVFP4 | NVFP4 (410) |
| Gemma-4-31B-IT-NVFP4-HIGHEST.gguf | 23,55 | BF16 | Q8_0 | NVFP4 (180) + Q8_0 (230) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B con 60 bloques de atencion y contexto nativo de 262.144 tokens. La cuantizacion original de NVIDIA emplea NVFP4 en formato W4A16: pesos de 4 bits con escalas de bloque en FP8 y tamano de grupo 16, un esquema pensado para ejecutarse de forma nativa en las unidades tensor de las GPUs Blackwell (sm_120). Los embeddings estan atados, por lo que no existe una cabeza de salida separada y `token_embd` es el unico tensor de cabeza.

La conversion a GGUF se realizo con `--outtype auto`, preservando los tensores NVFP4 de extremo a extremo. Como `llama-quantize` no puede recuantizar tensores NVFP4, las variantes LOW a HIGH modifican exclusivamente el tensor de embeddings, dejando el backbone bit a bit identico; HIGHEST es la unica que altera el backbone, pasando los 230 tensores de atencion a Q8_0. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo original. El checkpoint es solo texto: no incluye torre de vision, ni `mmproj`, ni drafter MTP. La plantilla de chat de NVIDIA se conserva intacta.

## Capacidades

- Generacion de texto conversacional y ajuste por instrucciones.
- Razonamiento de multiples pasos, con soporte de modo thinking (etiquetas think) segun el harness de evaluacion.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Seguimiento de instrucciones verificable: la model card reporta 30/30 en el parseo de IFEval en todas las variantes.
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K.
- Ejecucion local mediante llama.cpp en GPUs Blackwell con soporte NVFP4.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- No incluye vision, audio ni tool calling documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo extensas en una sola pasada sin fragmentacion, lo que resulta util en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Asistentes conversacionales autoalojados: el ajuste por instrucciones y la plantilla de chat de NVIDIA permiten desplegar un asistente multi-turno sobre llama.cpp en una estacion de trabajo con dos GPUs de 16 GB.
- Investigacion sobre cuantizacion: la escalera de cinco variantes con backbone identico sirve para estudiar el impacto aislado de la precision de embeddings y de atencion en la calidad de salida y la velocidad de decodificacion.
- Evaluacion de hardware Blackwell: el formato NVFP4 nativo permite medir el rendimiento real de las unidades tensor de sm_120 en cargas de inferencia de 31B, comparandolo con cuantizaciones tradicionales.
- Procesamiento por lotes de texto en ingles: tareas de resumen, clasificacion o extraccion sobre corpus en ingles, aprovechando la licencia Apache 2.0 para uso comercial interno.
- Entornos con VRAM limitada: las variantes LOW y MEDIUM, de unos 17 GB, permiten ejecutar un modelo de 31B con offload parcial a CPU o reparto entre dos GPUs de 16 GB, algo inviable con el checkpoint BF16 original.
- Reproduccion de evaluaciones: el harness documentado (MMLU-1000 con semilla 42 y GSM8K-200 generativo) permite replicar las cifras publicadas y validar la estabilidad de la cuantizacion.

## Benchmarks y rendimiento

Resultados reportados en la model card con `bench_suite --tier gate --stages Q` sobre doble GPU Blackwell de 16 GB, KV cache por defecto del servidor, MMLU-1000 (semilla 42, logprob de letra, thinking desactivado, contexto 8192, un slot) y GSM8K-200 generativo con thinking activado:

| Variante | MMLU (%) | GSM8K | IFEval (parseo) |
|---|---|---|---|
| LOW | dentro de la banda ±1 pp | no disponible en el extracto | 30/30 |
| MEDIUM | dentro de la banda ±1 pp | no disponible en el extracto | 30/30 |
| MID-HIGH | dentro de la banda ±1 pp | no disponible en el extracto | 30/30 |
| HIGH | 78,08 | no disponible en el extracto | 30/30 |
| HIGHEST | 76,34 | ultimo valor medido (timeout en ambas ejecuciones, ~2,8 tok/s) | 30/30 |

Notas: todas las variantes se situan en una banda de fluctuacion de aproximadamente ±1 punto porcentual, por lo que el orden no es firme. GSM8K varia ±3 items entre ejecuciones. GPQA y KLD frente al ancla no se midieron. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las variantes LOW a HIGH requieren dos GPUs de 16 GB con tensor split, o bien offload parcial a CPU. HIGHEST necesita aproximadamente 22 GiB de VRAM mas la KV cache.
- GPU recomendadas: exclusivamente GPUs Blackwell (sm_120) para aprovechar NVFP4 de forma nativa; el resto de generaciones no ejecutaran el formato NVFP4 de forma eficiente.
- Cabe en GPU de consumo: si, en configuracion de doble GPU de 16 GB (por ejemplo, dos RTX 5060 Ti o similares de la generacion Blackwell); en una unica GPU de 16 GB no cabe sin offload.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con los ficheros servidos mediante el servidor compatible con endpoints del Hub.
- Latencia y throughput: HIGHEST registro aproximadamente 2,8 tok/s en la etapa Q por spill lento; el resto de variantes no tienen cifras de throughput publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-NVFP4-GGUF (esta ficha) | ~30,7B denso | 262.144 | GGUF con NVFP4 | Apache 2.0 | Requiere Blackwell; cinco variantes de precision |
| nvidia/Gemma-4-31B-IT-NVFP4 (base) | ~30,7B denso | 262.144 | NVFP4 (safetensors) | Apache 2.0 | Checkpoint oficial sin conversion a GGUF |
| Alternativas de 30B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Soporte restringido a GPUs Blackwell (sm_120): fuera de esa generacion, NVFP4 no se ejecuta de forma nativa y el rendimiento se degrada.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- El orden de calidad entre variantes no es firme: la banda de fluctuacion de ±1 pp en MMLU impide afirmar que HIGH sea sistematicamente superior.
- HIGHEST no mejora la precision en tareas pese a su mayor fidelidad numerica y presenta un throughput muy bajo (~2,8 tok/s) con timeout en GSM8K.
- El checkpoint es solo texto: no hay vision, audio ni drafter MTP, lo que limita casos de uso multimodales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de NVIDIA y de los terminos de Gemma antes de desplegar en produccion.
- La re-publicacion del 2026-12-13 anadio 230 tensores `.scale` de compatibilidad en las variantes LOW a HIGH, lo que altera el recuento de tensores respecto a HIGHEST.
- No se han medido GPQA ni KLD frente al ancla, por lo que faltan metricas de razonamiento cientifico y de divergencia respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esatapedico/Gemma-4-31B-IT-NVFP4-GGUF
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Sitio del autor de la conversion: https://www.esatapedico.com
