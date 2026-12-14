# existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit

## Resumen

Inkling-2-Mini-DSpark-mlx-vlm-4bit es un drafter especulativo de tipo DSpark extraido del modelo multimodal `thinkingmachines/Inkling-2-Mini` y empaquetado como checkpoint compatible con `mlx-vlm` para su uso en Apple Silicon. No es un modelo autonomo: es un componente auxiliar de decodificacion especulativa que se acopla al modelo objetivo `existentialbirds/Inkling-2-Mini-mlx-vlm-4bit` para acelerar la generacion de tokens. Lo publica el usuario `existentialbirds` bajo licencia Apache 2.0, con atribucion a Thinking Machines Lab, Inc.

El artefacto corresponde al fichero `mtp.safetensors` del modelo base, reempaquetado con `model_type: "inkling2_dspark"` y cuantizado a 4 bits afines (`group_size=64`) en sus tres capas transformer. El resultado ocupa 247 MiB frente a los 635,8 MB del original. Comparte embeddings y `lm_head` con el modelo objetivo en tiempo de ejecucion, por lo que su huella en memoria es reducida.

La relevancia es practica: en Apple M4 Max con 48 GB alcanza 54,3 tok/s en generacion de codigo Python a temperatura 0,6, frente a 46,5 tok/s sin drafter, con un tamano de bloque recomendado de 5. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DSpark (drafter especulativo), `model_type: inkling2_dspark` |
| Parametros totales | no disponible (el recuento del repo no es verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | 4-bit afines (`group_size=64`) en 3 capas transformer; `markov_head.*` en precision original |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del artefacto | 247 MiB (635,8 MB originales) |
| Libreria | mlx-vlm |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision c9d028302cd0f035fdf8e7e91f089a4ce94d2195) |
| Modelo objetivo | existentialbirds/Inkling-2-Mini-mlx-vlm-4bit |

## Arquitectura y entrenamiento

El drafter consta de tres capas transformer DSpark extraidas del submodulo de prediccion multi-token (`mtp.safetensors`) del modelo base Inkling-2-Mini. Se trata de un cabezal de decodificacion especulativa que propone varios tokens candidatos por paso, verificados posteriormente por el modelo objetivo. La cuantizacion afecta solo a esas tres capas; el `markov_head` se mantiene en su precision original para preservar la calidad de las propuestas. En ejecucion comparte embeddings y `lm_head` con el modelo objetivo, lo que evita duplicar esos tensores.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. El autor no documenta el proceso de entrenamiento del drafter; solo su extraccion, reempaquetado y cuantizacion. La innovacion tecnica relevante es el esquema de decodificacion especulativa con bloques configurables (`--draft-block-size`), que permite ajustar el compromiso entre latencia por ronda y tasa de aceptacion de tokens.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo valida, acelerando la generacion.
- Aceleracion selectiva por carga de trabajo: mejora el rendimiento en generacion de codigo (Python) y lo degrada en prosa de alta entropia o lotes de `c4`.
- Integracion con `mlx_vlm.server` mediante los parametros `--draft-model`, `--draft-kind dflash` y `--draft-block-size`.
- Comparticion de embeddings y `lm_head` con el modelo objetivo, sin coste adicional de memoria en esos tensores.
- No genera texto de forma autonoma: requiere siempre el modelo objetivo emparejado.
- Capacidades multimodales (vision) heredadas del modelo objetivo, no propias del drafter.
- Soporte unicamente de ingles (`en`) segun los metadatos del repositorio.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar el drafter junto al modelo objetivo en `mlx_vlm.server` para reducir la latencia de generacion en Macs con chip M-series, aprovechando la comparticion de embeddings.
- Generacion de codigo en asistentes locales: activar el drafter con bloque 5 para cargas de codigo Python a temperatura moderada, donde se obtiene la mejora de 46,5 a 54,3 tok/s.
- Servicio de completado en IDE: usar el drafter para reducir el tiempo hasta el primer token aceptado en autocompletado de codigo, con el modelo objetivo gestionando la verificacion.
- Evaluacion de estrategias de decodificacion especulativa: servir como banco de pruebas reproducible para medir tasas de aceptacion y latencias por bloque con el framework Peregrine.
- Prototipado de pipelines multimodales en local: combinarlo con el modelo objetivo 4-bit para tareas de vision-lenguaje en hardware de consumo Apple, manteniendo la huella de memoria contenida.
- Ajuste de compromisos latencia/throughput en produccion: seleccionar dinamicamente entre drafter activado y desactivado segun la carga (codigo frente a prosa) para optimizar el rendimiento agregado del servidor.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M4 Max con 48 GB de memoria unificada:

| Metrica | Sin drafter | Con drafter (bloque 5) |
|---|---|---|
| Throughput en codigo Python (T=0,6) | 46,5 tok/s | 54,3 tok/s |
| Throughput en prosa de alta entropia / `c4` | 93,3 tok/s | no recomendado |
| Latencia por ronda (bloque 5) | no disponible | ~57 ms |
| Latencia por ronda (bloque 8) | no disponible | ~100 ms |
| Punto de equilibrio (bloque 5) | no disponible | 2,48 tokens/ronda |
| Punto de equilibrio (bloque 8) | no disponible | 4,35 tokens/ronda |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un drafter y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM/memoria: 247 MiB para el drafter, adicionales a la del modelo objetivo 4-bit.
- Hardware de referencia: Apple M4 Max con 48 GB de memoria unificada.
- Compatibilidad: exclusivamente Apple Silicon mediante MLX; no hay soporte para CUDA ni ROCm en este artefacto.
- GPU consumer: cabe en cualquier Mac con chip M-series con memoria suficiente para alojar tambien el modelo objetivo.
- Despliegue: `mlx_vlm.server` con `--draft-model`, `--draft-kind dflash`, `--draft-block-size 5` y `--prefill-step-size 512`.
- Throughput estimado: 54,3 tok/s en codigo Python y 93,3 tok/s sin drafter en `c4` sobre M4 Max.
- Latencia por ronda: aproximadamente 57 ms con bloque 5 y 100 ms con bloque 8.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSpark-mlx-vlm-4bit | Drafter especulativo DSpark | 247 MiB | 4-bit afines | Apache 2.0 | MLX (Apple Silicon) |
| Inkling-2-Mini-mlx-vlm-4bit | Modelo objetivo multimodal | no disponible | 4-bit | Apache 2.0 | MLX (Apple Silicon) |
| thinkingmachines/Inkling-2-Mini | Modelo base multimodal | no disponible | original | Apache 2.0 | no disponible |

No se dispone de informacion sobre otros drafters especulativos comparables (EAGLE, Medusa, Lookahead) empaquetados para MLX en la documentacion proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo emparejado no produce salida util.
- Solo soporta ingles segun los metadatos; no hay validacion multilingue.
- El rendimiento se degrada en prosa de alta entropia y en lotes de `c4`: el autor recomienda desactivarlo en esos casos.
- El tamano de bloque 8 eleva la latencia por ronda a unos 100 ms y exige 4,35 tokens/ronda para amortizarse, lo que limita su utilidad practica frente al bloque 5.
- La cuantizacion 4-bit de las tres capas transformer puede reducir la tasa de aceptacion frente al drafter original en precision completa; no se documenta la perdida exacta.
- Dependencia estricta de MLX y Apple Silicon: no es portable a CUDA, ROCm ni CPU convencional.
- Sujeto a la politica de uso aceptable de Thinking Machines Lab ademas de la licencia Apache 2.0.
- Riesgo de alucinacion heredado del modelo objetivo; el drafter no lo mitiga, solo acelera la decodificacion.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de modelo ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Modelo objetivo: https://huggingface.co/existentialbirds/Inkling-2-Mini-mlx-vlm-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework de evaluacion Peregrine: https://github.com/existential-birds/peregrine
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentacion de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
