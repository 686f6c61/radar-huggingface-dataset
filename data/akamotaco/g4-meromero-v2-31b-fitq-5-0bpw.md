# akamotaco/G4-MeroMero-v2-31B-FITQ-5.0bpw

## Resumen

G4-MeroMero-v2-31B-FITQ-5.0bpw es un checkpoint cuantizado a 5,0 bits por peso (bpw) del modelo multimodal denso Gemma 4 de 31B afinado por zerofata, publicado por akamotaco. La cuantizacion se ha realizado con FITQ (Fewest-Instruction Trellis Quantization, formato 1.0), una tecnologia desarrollada por Morrowmake, y se distribuye como un unico contenedor `model.fitq` de 21,737 GB en disco.

El modelo base es un transformer denso de 60 capas con 256K de contexto nativo, 50 capas de atencion deslizante y 10 capas de atencion global con `k_eq_v`, y torre de vision integrada. Esta orientado a tareas image-text-to-text y conversacionales, e incluye soporte nativo de tensor parallelism (TP=1, TP=2 y TP=4) gracias a la opcion `--tp-safe 4` del convertidor.

Su relevancia practica es que comprime un modelo de 31B en ~19,7 GiB de pesos de texto, permitiendo inferencia en una unica GPU de 24 GB o repartido en 2x20 GB / 2x24 GB, manteniendo el contexto nativo completo de 256K. El repositorio tiene 39 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4): 60 capas, 50 de atencion deslizante + 10 globales con `k_eq_v`, torre de vision integrada |
| Parametros totales | 31B (modelo base); 1.430 tensores en el contenedor cuantizado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo |
| Tipos de cuantizacion | FITQ 5,0 bpw (Format 1.0): `t3`, `t3p5`, `t4`, `t5`, `t6` empaquetados, `plain8`, `int8row`, `exact`, `signs`; torre de vision en `int8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (contenedor FITQ 1.0, unico archivo de 21,737 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con atencion hibrida: 50 capas de atencion deslizante y 10 capas de atencion global que emplean `k_eq_v` (claves iguales a valores). Incluye una torre de vision multimodal con 356 tensores. El checkpoint cuantizado conserva la torre de vision completa en `int8` (`int8row` para proyecciones, normas y embeddings exactos).

La cuantizacion FITQ se aplico con `--quality max --effort 2x` sobre el modelo BF16 `zerofata/G4-MeroMero-v2-31B`, usando un corpus de calibracion de 6 dominios (`chat`, `code`, `math`, `multilingual`, `structured`, `tools`) de 256 filas x 2.048 tokens = 524.288 tokens. Emplea redondeo Hessiano de dos lados (`H_in` + `H_out`) y Hessiano en la cabeza de salida. El reparto de almacenamiento sobre 1.430 tensores es: 363 empaquetados (`t3: 36`, `t3p5: 50`, `t4: 62`, `t5: 66`, `t6: 149`), 48 `plain8`, 192 `int8row`, 586 `exact` y 241 `signs`. La conversion se realizo en una NVIDIA RTX PRO 6000 Blackwell de 96 GB VRAM. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de 256K tokens.
- Procesamiento multimodal image-text-to-text mediante torre de vision integrada (cuantizada a int8).
- Razonamiento, codigo, matematicas y datos estructurados, segun los dominios de evaluacion del autor.
- Soporte de tool calling / function calling (dominio `tools` evaluado con Top-1 del 96,47% en modo A8).
- Capacidades multilingues (dominio `multilingual` evaluado, aunque el listado de idiomas no esta disponible).
- Compatibilidad nativa con tensor parallelism TP=1, TP=2 y TP=4 gracias a `--tp-safe 4`, que limita los bloques de rotacion Hadamard en proyecciones con sharding por columna.
- Contenedor verificado: `fitq verify` pasa en los 1.430 tensores con 5.147.872 escalas FP16 finitas y 0 re-ejecuciones por truncamiento del encoder.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a los 256K tokens nativos, desplegable en una sola GPU de 24 GB o en 2x20 GB con TP=2.
- Asistentes con vision en produccion: analisis de imagenes y documentos escaneados combinado con texto, usando la torre de vision int8 integrada en el mismo contenedor.
- Generacion de codigo asistida: el dominio `code` mantiene Top-1 del 94,74% y delta de perplejidad de +2,56% frente al BF16, lo que lo hace viable para autocompletado y revision en pipelines de CI/CD.
- Razonamiento matematico y resolucion de problemas: dominio `math` con Top-1 del 97,98% y delta de PPL de +0,63%, el dominio mejor preservado tras la cuantizacion.
- Agentes con tool calling: dominio `tools` con Top-1 del 96,47%, adecuado para orquestacion de funciones y flujos multi-paso.
- Extraccion de datos estructurados: dominio `structured` con Top-1 del 89,69%, util para parsing de JSON, formularios y salidas schema-constrained.
- Despliegue multi-GPU en servidores modestos: con TP=2 el modelo ocupa ~9,84 GiB de pesos de texto por GPU, permitiendo servir el contexto completo de 256K en 2x20 GB.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye receta reproducible (`fitq quantize`, `fitq verify`, `fitq eval`) para estudiar el impacto de 5,0 bpw frente a BF16.

## Benchmarks y rendimiento

Evaluacion held-out de `fitq eval` frente al BF16 original (48 documentos x 1.702 seq_len, 30.058 tokens puntuados, 15.074 tokens de alta confianza p>=0,90, acumulacion FP32):

| Modo | Forward KL (media) | KL Macro | KL Mediana | Rev KL (media) | Top-1 Match | Top-5 Match | HC Flips (p>=0,90) | Delta PPL vs Orig |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 5,0 bpw — A8 | 0,2685 | 0,2144 | 0,0680 | 0,2709 | 87,40% | 97,19% | 1,11% (168) | +7,27% |
| FITQ 5,0 bpw — A16 | 0,2198 | 0,1858 | 0,0569 | 0,2143 | 88,70% | 97,83% | 0,97% (146) | +7,92% |

Desglose por dominio en modo A8 (FP32, 48 docs):

| Dominio | Docs | Tokens puntuados | KL media | KL Macro | Rev KL | Top-1 | HC Flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `chat` | 8 | 8.931 | 0,4470 | 0,4293 | 0,4598 | 80,04% | 2,29% (75) | +11,06% |
| `code` | 8 | 5.513 | 0,0591 | 0,0763 | 0,0665 | 94,74% | 0,30% (11) | +2,56% |
| `math` | 8 | 3.374 | 0,0327 | 0,0282 | 0,0333 | 97,98% | 0,12% (3) | +0,63% |
| `multilingual` | 8 | 6.093 | 0,4435 | 0,6289 | 0,4386 | 80,91% | 2,85% (55) | +5,82% |
| `structured` | 8 | 3.910 | 0,1987 | 0,0948 | 0,1802 | 89,69% | 0,97% (19) | +17,31% |
| `tools` | 8 | 2.237 | 0,0723 | 0,0292 | 0,0809 | 96,47% | 0,31% (5) | +1,89% |

Desglose parcial por dominio en modo A16: `chat` con KL media 0,3899, Top-1 81,45%, HC Flips 1,98% (65) y delta PPL +11,93%. El resto de dominios en A16 no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,684 GiB de pesos de texto en GPU; contenedor en disco de 21,737 GB (20,24 GiB). Con contexto completo de 256K hay que anadir la KV cache correspondiente, no cuantificada segun la informacion disponible.
- GPU recomendadas: cualquier GPU con 24 GB o mas (por ejemplo RTX 4090, RTX A6000, L40S, RTX PRO 6000 Blackwell) para TP=1; 2x20 GB o 2x24 GB para TP=2 (~9,84 GiB de pesos de texto por GPU); TP=4 soportado nativamente.
- Cabe en consumer GPU de 24 GB con headroom limitado para contexto corto; para contexto largo se recomienda TP=2 o mas.
- Opciones de despliegue: el checkpoint usa la libreria `fitq` (contenedor `model.fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. TP nativo soportado para 1, 2 y 4 GPUs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-5.0bpw (este) | 31B denso | 256K | FITQ 5,0 bpw, vision int8 | Apache 2.0 | Hugging Face, 39 descargas |
| zerofata/G4-MeroMero-v2-31B (base) | 31B denso | 256K | BF16 | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 31B denso | 256K | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks publicos de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a formatos alternativos no verificados.

## Limitaciones y advertencias

- El dominio `chat` es el mas degradado tras la cuantizacion: Top-1 del 80,04% y delta de perplejidad de +11,06% en modo A8, con 2,29% de flips en tokens de alta confianza. Riesgo de deriva en respuestas conversacionales largas.
- El dominio `multilingual` muestra KL Macro de 0,6289 y 2,85% de HC Flips, la peor metrica macro del desglose; el rendimiento fuera de ingles puede degradarse mas que en otros dominios.
- El dominio `structured` presenta un delta de perplejidad de +17,31%, el mayor del desglose, aunque su Top-1 se mantiene en 89,69%. Conviene validar salidas JSON/schema en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion solo mide divergencia distribucional (KL, Top-1/5, delta PPL) frente al BF16, no calidad factual.
- La cuantizacion es de 5,0 bpw con precision mixta; no es una perdida nula. Los 48 tensores `plain8` y la cabeza de salida se preservan a mayor precision, pero el resto usa `t3`-`t6`.
- Restricciones de licencia: Apache 2.0 en el checkpoint; hay que verificar la licencia del modelo base `zerofata/G4-MeroMero-v2-31B` y de Gemma 4 antes de uso comercial, ya que la informacion disponible no la detalla.
- Dependencia de la libreria `fitq` y del formato FITQ 1.0, propiedad de Morrowmake; el ecosistema de inferencia compatible puede ser limitado frente a GGUF o safetensors.
- El checkpoint tiene 39 descargas y 0 likes; no hay evidencia de validacion por terceros ni de uso en produccion.
- La evaluacion held-out cubre 48 documentos y 30.058 tokens; el tamano de muestra es reducido y puede no reflejar el comportamiento en dominios fuera de los seis evaluados.
- El repositorio se creo el 2026-12-12 y se actualizo el 2026-12-13; es un artefacto muy reciente sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/akamotaco/G4-MeroMero-v2-31B-FITQ-5.0bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
