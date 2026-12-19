# infosave/Minico-M1-1105-cmf

## Resumen

Minico M1 1105 CMF es la version cuantizada y empaquetada en formato CMF del modelo de razonamiento Minico M1 1105 (350 millones de parametros), desarrollado por Mincofficial y derivado de LFM2.5-350M de LiquidAI. El modelo base combina 10 capas de convolucion corta con 6 capas de atencion y una ventana de contexto de 128 000 tokens, e incorpora un modo de razonamiento con etiquetas think y cinco niveles de esfuerzo (`off`, `low`, `medium`, `high`, `max`), ademas de soporte de tool calling.

El paquete lo publica el usuario infosave en su repositorio de cuantizaciones CMF, pensadas para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning. Los ficheros CMF se ejecutan sobre Apple Silicon mediante Metal, sobre GPU de NVIDIA, AMD e Intel mediante Vulkan/DX12 y tambien en CPU. Esto lo hace interesante para despliegues en el borde (edge) y en portatiles sin GPU dedicada, donde un modelo de 350M con contexto largo y modo razonamiento puede ejecutarse con huella de memoria inferior a 1 GB en su version de 8 bits.

La relevancia actual esta en la combinacion de tres factores: un modelo pequeno con contexto de 128 000 tokens, una cuantizacion de 8 bits que conserva el 94,1 % de coincidencia top-1 con el original bf16 y una variante "turbo" que aplica un mecanismo de campo lejano (far field) patentado para mantener la velocidad de decodificacion constante en prompts muy largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 10 capas de convolucion corta + 6 capas de atencion (derivada de LFM2.5-350M) |
| Parametros totales | 350M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | 8 bits (`q8_2f`, `turbo`) y 4 bits (`q4tp`) |
| Idiomas soportados | en, ru, zh |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | CMF (ficheros unicos para `cortiq`); el modelo base en Transformers usa bf16 |
| Tamano del repo | 0,9 GB |
| Libreria | cortiq |
| Modelo base | Mincofficial/Minico-M1-1105 |

## Arquitectura y entrenamiento

El modelo base Minico M1 1105 es un fine-tuning de LFM2.5-350M de LiquidAI. La arquitectura es hibrida: 10 capas de convolucion corta seguidas de 6 capas de atencion, lo que reduce el coste cuadratico de la atencion clasica y permite sostener una ventana de 128 000 tokens en un modelo de solo 350M de parametros. El modelo piensa dentro de etiquetas think y expone cinco niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`, `max`) que controlan cuanto tiempo de computo se dedica a la cadena de pensamiento antes de emitir la respuesta.

La conversion a CMF es exacta: una conversion a f16 del checkpoint reproduce posicion a posicion el resultado de Transformers (perplejidad 62,441 frente a 62,441 y top-1 del 100 %), y las respuestas greedy son identicas en texto en todos los niveles de esfuerzo. La variante `turbo` mantiene los mismos pesos de `q8_2f` pero cambia la gestion de prompts largos: por debajo de 8192 tokens usa atencion exacta identica al fichero estandar; por encima, antes de las ultimas 512 filas, las 6 capas de atencion pasan a un "campo lejano" en el que las primeras 4 filas y las ultimas 1800 permanecen exactas y el resto se comprime en 32 puntos de referencia (landmarks) por cabeza. Ademas, 248 filas se conservan exactas por puntuacion basada en lo que hacen las capas con ellas, sin listas de palabras. El campo lejano es objeto de la solicitud de patente estadounidense n.º 19/738,763.

## Capacidades

- Generacion de texto con modo razonamiento explicito mediante etiquetas think y cinco niveles de esfuerzo configurables (`off`, `low`, `medium`, `high`, `max`).
- Razonamiento matematico paso a paso (el ejemplo de la model card resuelve `5 + 5 x 5` descomponiendo la expresion).
- Tool calling / function calling, con soporte en `cortiq serve` a partir de la version posterior a 0.8.62.
- Razonamiento multi-paso y uso en agentes, gracias al modo think y al soporte de herramientas.
- Contexto largo de hasta 128 000 tokens; la variante `turbo` mantiene velocidad de decodificacion estable en prompts de decenas de miles de tokens.
- Capacidades multilingues en ingles, ruso y chino.
- Ejecucion en el borde: Metal en Apple Silicon, Vulkan/DX12 en GPU NVIDIA, AMD e Intel, y CPU.

## Casos de uso

- Asistente local en portatil sin GPU dedicada: con `q8_2f` (367 MB) el modelo cabe en memoria y se ejecuta a 158-164 tok/s en un MacBook Air M4, lo que permite un asistente de texto interactivo completamente offline.
- Analisis de documentos largos con la variante `turbo`: en prompts de 64 000 tokens la decodificacion se mantiene en 106 tok/s frente a 38,6 tok/s del fichero estandar, adecuado para resumir contratos, informes o expedientes extensos.
- Recuperacion de hechos plantados en contexto largo: el mecanismo de filas exactas del fichero `turbo` conserva las filas relevantes (top 0,01 % de media, top 0,02 % en el peor caso) para preguntas formuladas al final de un prompt muy largo, util en QA sobre corpus extensos.
- Agentes con tool calling en entornos con recursos limitados: el soporte de function calling en `cortiq serve` permite integrar el modelo en flujos de automatizacion que llaman a APIs externas sin depender de la nube.
- Generacion de codigo y resolucion de problemas matematicos en el borde: el modo razonamiento con esfuerzo configurable permite ajustar el coste de computo segun la dificultad de la tarea.
- Despliegue en dispositivos con GPU integrada Intel o AMD mediante Vulkan/DX12: el motor `cortiq` no requiere Python ni frameworks de ML, lo que simplifica el empaquetado en aplicaciones de escritorio.
- Traduccion y atencion multilingue limitada a ingles, ruso y chino en entornos sin conexion.

## Benchmarks y rendimiento

Calidad de cuantizacion (perplejidad sobre los primeros 4096 tokens de wikitext-2 test y coincidencia top-1 con el checkpoint bf16 original):

| Fichero | Pesos | Tamano | Perplejidad wikitext-2 | Top-1 vs original |
|---|---|---:|---:|---:|
| `minico-m1-1105-q8_2f.cmf` | 8 bits | 367 MB | 62,14 | 94,1 % |
| `minico-m1-1105-turbo.cmf` | 8 bits | 360 MB | 62,14 | 94,1 % |
| `minico-m1-1105-q4tp.cmf` | 4 bits | 197 MB | 71,49 | 58,6 % |
| bf16 original (Transformers) | — | 709 MB | 62,44 | — |

Rendimiento en MacBook Air M4 (24 GB), `cortiq bench --core`, 128 tokens tras un prompt corto:

| Fichero | Metal (tok/s) | CPU (tok/s) |
|---|---:|---:|
| `q8_2f` | 158 | 164 |
| `q4tp` | 276 | 199 |

Comparativa estandar frente a `turbo` en MacBook Air M4 con Metal, modo greedy y sin razonamiento, generando 128 tokens de resumen:

| Prompt (tokens) | Primer token, s (estandar) | Primer token, s (turbo) | Decodificacion, tok/s (estandar) | Decodificacion, tok/s (turbo) | Memoria pico, GB (estandar) | Memoria pico, GB (turbo) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 000 | 0,9 | 0,9 | 155 | 153 | 0,32 | 0,32 |
| 4 000 | 3,6 | 3,6 | 137 | 138 | 0,59 | 0,59 |
| 16 000 | 19,8 | 24,5 | 92,2 | 122 | 1,30 | 1,05 |
| 32 000 | 56,5 | 61,2 | 65,1 | 104 | 1,95 | 1,75 |
| 64 000 | 183 | 193 | 38,6 | 106 | 3,69 | 3,38 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 0,37 GB para `q8_2f` y `turbo`, y 0,20 GB para `q4tp` en pesos; la memoria pico del proceso va de 0,32 GB con prompts de 1000 tokens a 3,69 GB con 64 000 tokens en el fichero estandar y 3,38 GB en `turbo`.
- GPU recomendadas: Apple Silicon con Metal (probado en MacBook Air M4 de 24 GB); GPU NVIDIA, AMD e Intel mediante Vulkan/DX12; ejecucion en CPU a 164 tok/s (`q8_2f`) y 199 tok/s (`q4tp`) en M4.
- Cabe en cualquier GPU de consumo actual e incluso en portatiles sin GPU dedicada, dado el tamano de 367 MB del fichero por defecto.
- Opciones de despliegue: `cortiq` (Rust, sin Python ni frameworks de ML), con CLI (`cortiq run`) y servidor (`cortiq serve`); requiere `cortiq` 0.8.61 o posterior para `q8_2f` y `q4tp` con esfuerzo `medium` u `off`, y una version posterior a 0.8.62 para el resto de niveles de esfuerzo, tool calls en servidor y filas exactas del fichero `turbo` en Apple Silicon.
- Latencia y throughput: primer token de 0,9 s con 1000 tokens de prompt y de 193 s con 64 000 tokens (`turbo`); decodificacion de 153-158 tok/s en prompts cortos y de 106 tok/s con `turbo` a 64 000 tokens.
- El fichero estandar a 64 000 tokens requiere la variable `CMF_MAX_SEQ=70000`; el fichero `turbo` no necesita ajuste hasta los 128 000 tokens del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Minico M1 1105 CMF (`q8_2f`) | 350M | 128 000 | lfm1.0 | Hugging Face, formato CMF para `cortiq` | 367 MB, 94,1 % top-1 vs bf16 |
| Minico M1 1105 CMF (`q4tp`) | 350M | 128 000 | lfm1.0 | Hugging Face, formato CMF | 197 MB, 58,6 % top-1 vs bf16 |
| Minico M1 1105 base (bf16) | 350M | 128 000 | lfm1.0 | Hugging Face, Transformers | 709 MB, referencia de calidad |
| LFM2.5-350M (LiquidAI) | 350M | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo del que deriva el fine-tuning |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 350M en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (`q4tp`) degrada notablemente la calidad: 58,6 % de coincidencia top-1 frente al original y perplejidad de 71,49 frente a 62,44; la propia model card recomienda `q8_2f` salvo que el tamano sea critico.
- Idiomas soportados limitados a ingles, ruso y chino; no hay soporte declarado de espanol.
- El fichero `turbo` aplica un campo lejano solo por encima de 8192 tokens; en prompts de 16 000 y 32 000 tokens el primer token es mas lento que en el fichero estandar (24,5 s frente a 19,8 s y 61,2 s frente a 56,5 s).
- El campo lejano esta sujeto a una solicitud de patente estadounidense (n.º 19/738,763), lo que puede afectar a su uso comercial.
- La licencia `lfm1.0` (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial.
- Los niveles de esfuerzo distintos de `medium` y `off`, el tool calling en `cortiq serve` y las filas exactas del fichero `turbo` en Apple Silicon requieren una version de `cortiq` posterior a 0.8.62.
- El fichero estandar necesita `CMF_MAX_SEQ=70000` para prompts de 64 000 tokens.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- El modelo tiene solo 350M de parametros, por lo que su capacidad de razonamiento complejo y de conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Minico-M1-1105-cmf
- Modelo base: https://huggingface.co/Mincofficial/Minico-M1-1105
- Repositorio CMF: https://github.com/infosave2007/cmf
- Pull request n.º 93 de CMF: https://github.com/infosave2007/cmf/pull/93
- Releases de CMF: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
