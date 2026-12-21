# beileng/rewrite4-medium-nvfp4

## Resumen

rewrite4-medium-nvfp4 es la version cuantizada en NVFP4 del modelo rewrite4-medium, un modelo de 27B parametros de tipo denso desarrollado por el usuario beileng y ajustado a partir de Qwen/Qwen3.8-27B. Su proposito concreto no es la generacion general, sino la reescritura de texto en chino para eliminar el llamado "estilo de IA" (去 AI 味) en novelas web, ficcion china y textos de rol, preservando ademas elementos estructurales como barras de estado y etiquetas HTML sin perdida.

El modelo se distribuye en formato safetensors con cuantizacion NVFP4 v3 (compressed-tensors), pensada especificamente para GPU Blackwell y despliegue con vLLM. El repositorio ocupa 19.7 GB (aproximadamente 18.3 GiB), lo que lo hace adecuado para tarjetas de 24 a 32 GiB. Incluye una cabeza MTP (multi-token prediction) en BF16 para decodificacion especulativa, con el metodo `qwen3_5_mtp` en vLLM.

Es relevante ahora porque el autor ha publicado una generacion posterior (rewrite4-flash, basada en Qwen/Qwen4-35B-A3B con RL online GRM + BRPO) que, segun la propia model card, supera a este modelo en calidad, velocidad y facilidad de despliegue. rewrite4-medium-nvfp4 queda por tanto como una opcion intermedia para quien necesite un modelo denso de 27B en GPU Blackwell, o como referencia historica de la serie rewrite4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) con capas GDN; incluye cabeza MTP para decodificacion especulativa |
| Parametros totales | 27B (segun la model card: "27B Dense") |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Contexto de servicio recomendado: 14336 o 16384 tokens; limite maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (v3, compressed-tensors) en este repositorio; la serie ofrece BF16, FP8, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (`zh`); la model card menciona "consistencia multilingue" como capacidad reforzada, pero el tag de idioma oficial es solo `zh` |
| Licencia | Apache-2.0 (sujeta a los terminos de la licencia oficial de Qwen) |
| Formato de pesos | safetensors (compressed-tensors); MTP head en BF16; la serie incluye tambien GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros derivado de Qwen/Qwen3.8-27B, con capas GDN (gated delta network) que la model card menciona al describir el "fused global-scale packing" corregido en la receta NVFP4 v3. No es un modelo MoE: la model card lo etiqueta explicitamente como "27B Dense". Incorpora una cabeza MTP (multi-token prediction) que se mantiene en BF16 para no degradar la decodificacion especulativa, y en vLLM se invoca con `{"method":"qwen3_5_mtp","num_speculative_tokens":2}`. Existe tambien un draft head externo opcional, `rewrite4-medium-dflash2` (3.6 GiB), aunque el autor senala que la aceleracion que aporta es limitada.

El ajuste se realizo sobre un dataset denominado `v15`, orientado a la reescritura de novelas web en chino con enfasis en eliminar el "estilo de IA", mantener la coherencia de persona y de hablante, preservar la logica y conservar intactas barras de estado de front-end y etiquetas HTML. La model card indica que el entrenamiento se dividio en dos fases y que los detalles de construccion del dataset, los rangos SVD por capa, la destilacion MTP y la cuantizacion se documentan en el `TECHNICAL_REPORT.md` del repositorio. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO en esta version; la alineacion por RL (GRM + BRPO) se menciona solo para la generacion posterior rewrite4-flash.

## Capacidades

- Reescritura de texto en chino orientada a eliminar el "estilo de IA" (去 AI 味) en novelas web, ficcion y textos de rol.
- Preservacion sin perdida de barras de estado de front-end y etiquetas HTML durante la reescritura.
- Consistencia de persona y de hablante en dialogos y narraciones multi-turno.
- Estabilidad logica en textos largos, segun la model card.
- Refuerzo especifico en "dominios de borde" (边缘领域), es decir, casos poco frecuentes dentro del genero.
- Capacidades multilingues parciales mencionadas en la model card, aunque el tag de idioma oficial es solo `zh`.
- Decodificacion especulativa mediante cabeza MTP (y opcionalmente draft head DFlash2).
- No es un modelo de creacion desde cero ni de continuacion libre: esta ajustado para la tarea de reescritura.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Reescritura de capitulos de novelas web en chino: el modelo recibe un texto generado por IA y lo devuelve con estilo mas natural, manteniendo coherencia de persona y de hablante, que es exactamente la tarea para la que fue ajustado.
- Limpieza de textos de rol conversacional: en plataformas de roleplay con historial largo, el modelo puede reescribir turnos previos para eliminar formulismos repetitivos, usando el contexto de servicio recomendado de 14336 a 16384 tokens.
- Conservacion de barras de estado y HTML en ficcion interactiva: al reescribir pasajes que contienen componentes de front-end (fichas de personaje, inventarios, etiquetas HTML), el modelo esta entrenado para no romper esas estructuras.
- Produccion editorial asistida: un pipeline que marca pasajes con puntuacion baja de un evaluador (el autor usa `jevnovel3 0.8B` como scorer) y los envia a rewrite4-medium para su reescritura selectiva.
- Normalizacion de estilo en corpus de fanfiction: reescritura masiva de capitulos para reducir artefactos caracteristicos de generacion automatica antes de publicar o almacenar.
- Despliegue local en GPU Blackwell de 24-32 GiB: con la cuantizacion NVFP4 y vLLM, el modelo cabe en tarjetas de consumo profesional (RTX 5090, RTX PRO 6000) y permite reescritura interactiva con baja latencia.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir versiones BF16, FP8, NVFP4 y GGUF del mismo modelo, sirve como banco de pruebas para medir el impacto de la cuantizacion en una tarea concreta de reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al `TECHNICAL_REPORT.md` del repositorio para los datos de entrenamiento y evaluacion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluacion especifica de reescritura en el texto proporcionado.

## Requisitos de hardware

- VRAM para inferencia: el repositorio NVFP4 ocupa 18.3 GiB (19.7 GB), por lo que se recomienda un minimo de 24 GiB de VRAM.
- GPU recomendadas: tarjetas Blackwell de 24 a 32 GiB (la model card indica "24 GiB a 32 GiB Blackwell"). No esta pensado para GPU no-Blackwell, ya que NVFP4 requiere esa arquitectura.
- Alternativas para otras GPU: GGUF IQ4_XS (13.4 GiB) para 16 GiB, Q4_K_M (15.8 GiB) para 24 GiB, Q3_K_M (12.8 GiB) para 16 GiB con contexto amplio, IQ3_XS (11.4 GiB) para 12 GiB, Q8_0 (27.1 GiB) para 32 GiB o mas, FP8 (28.3 GiB) para 48 GiB o mas, y BF16 (50.9 GiB) como referencia de calidad.
- Despliegue: vLLM es el motor recomendado y documentado, con configuracion de ejemplo que incluye `--max-model-len 16384`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.85`, `--kv-cache-dtype fp8` y decodificacion especulativa MTP con 2 tokens. Las variantes GGUF son compatibles con llama.cpp, Ollama y otros motores GGUF, aunque la model card no detalla configuraciones.
- Latencia y throughput: no disponible. La model card menciona que la generacion posterior rewrite4-flash es "mucho mas rapida" gracias a su estructura MoE con 3B activos, lo que implica que este modelo denso de 27B es comparativamente mas lento, pero no se dan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite4-medium-nvfp4 | 27B denso | 14336-16384 recomendado | Apache-2.0 | Hugging Face, NVFP4 para Blackwell | Version cuantizada de rewrite4-medium |
| rewrite4-medium-bf16 | 27B denso | Igual que NVFP4 | Apache-2.0 | Hugging Face, 50.9 GiB | Referencia de calidad de la misma serie |
| rewrite4-medium-fp8 | 27B denso | Igual que NVFP4 | Apache-2.0 | Hugging Face, 28.3 GiB | Pensado para 48 GiB o mas |
| rewrite4-flash-in-brpo-nvfp4 | Qwen/Qwen4-35B-A3B (MoE, 3B activos) | No disponible | Apache-2.0 (heredada de Qwen) | Hugging Face | Generacion posterior con RL online; segun el autor, superior en calidad, velocidad y despliegue |
| Qwen/Qwen3.8-27B | 27B | No disponible | Apache-2.0 (Qwen) | Hugging Face | Modelo base sin ajuste de reescritura |

La comparativa principal es interna a la serie rewrite4: el propio autor recomienda rewrite4-flash frente a rewrite4-medium por su estructura MoE (3B activos, tabla PLE de 20.5B en memoria del sistema), su mejor calidad en eliminacion de formulismos, coherencia de persona y logica, y su menor requisito de despliegue. No se dispone de datos de benchmarks que permitan comparar rewrite4-medium con modelos de reescritura de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar ajustado sobre un dataset de novelas web en chino, hereda los sesgos de ese corpus y del modelo base Qwen.
- Riesgo de alucinacion: no se cuantifica. En tareas de reescritura, el riesgo principal es la introduccion de contenido no presente en el original o la perdida de informacion; la model card no ofrece metricas de fidelidad.
- Limitaciones de idioma: el tag oficial de idioma es solo `zh`. Aunque la model card menciona "consistencia multilingue", no hay evaluacion publicada que respalde un uso fiable fuera del chino.
- Parametros de muestreo criticos: la model card advierte que hay que desactivar `top_p` (1.0), `top_k` (-1) y las penalizaciones por repeticion (1.0), usando solo `min_p` (recomendado 0.08 con temperatura 0.90). Con `top_p`/`top_k` y penalizaciones se observaron errores gramaticales y omisiones de caracteres.
- Prompt obligatorio: debe usarse el `INSTRUCTION.txt` del repositorio; no se recomienda reutilizar prompts de rewrite3 ni omitir el prompt.
- Contexto y generacion: con `max-model-len` de 16384 y `max_tokens` de 10240 se evita el truncamiento de cadenas de razonamiento largas; configuraciones menores pueden cortar la salida.
- Restricciones de licencia: Apache-2.0, pero la model card indica que los terminos concretos quedan sujetos a la licencia oficial de Qwen. El autor declara que el modelo es solo para investigacion y pide no usarlo para generacion ilegal o contraria a normas.
- Dependencia de hardware: la cuantizacion NVFP4 solo funciona en GPU Blackwell; en otras arquitecturas hay que recurrir a FP8, BF16 o GGUF.
- Modelo superado: el autor recomienda explicitamente rewrite4-flash como alternativa superior en velocidad, despliegue y calidad, por lo que rewrite4-medium debe considerarse una opcion de segunda eleccion salvo requisitos especificos.
- No es un modelo de creacion ni continuacion: su uso fuera de la tarea de reescritura no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-nvfp4/blob/main/TECHNICAL_REPORT.md
- Coleccion rewrite4-medium (todas las precisiones): https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO, generacion posterior): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium DFlash2 Draft: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
