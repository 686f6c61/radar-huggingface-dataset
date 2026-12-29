# 1bit-MONSTER/Qwen3-Coder-30B-A3B-Instruct-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Instruct-GGUF en la versión Q4_K_M es un espejo del repositorio de Unsloth con los pesos cuantizados en formato GGUF del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct, publicado por el usuario 1bit-MONSTER. El modelo original es un transformer MoE orientado a generación de código con 30.532.122.624 parámetros totales y aproximadamente 3B activos por token, desarrollado por Qwen (Alibaba). Esta ficha se re-aloja sin modificar los bytes de Unsloth, con métricas de calidad medidas por el autor del espejo.

La relevancia de esta publicación es doble: por un lado, ofrece un GGUF Q4_K_M de un modelo coder de 30B con activación dispersa, lo que reduce drásticamente el coste de inferencia frente a un modelo denso del mismo tamaño; por otro, incluye una medición explícita de calidad frente al BF16 que sitúa al archivo Q4_K_M en un 93,1 % de coincidencia top-1 y una KLD media de 0,0227, por debajo del umbral del 95 % que el propio autor considera aceptable.

El repositorio incluye además cifras de rendimiento en hardware Strix Halo (Vulkan) de 1321 tok/s en prefill (pp512) y 76,8 tok/s en generación (tg128), aunque el autor advierte que el backend Vulkan se ha retirado del engine y esas cifras están pendientes de medición en la ruta HRX GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun etiquetas del repositorio y modelo base Qwen3-Coder |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (este repositorio); el modelo base ofrece otros formatos y cuantizaciones en repositorios relacionados |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un archivo: `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo base. Segun los metadatos y las etiquetas, se trata de un transformer de tipo mezcla de expertos (MoE) con 30.532.122.624 parámetros totales y aproximadamente 3B activos por token, especializado en código (etiqueta `coder`) y en uso conversacional (etiqueta `conversational`). El modelo base es Qwen/Qwen3-Coder-30B-A3B-Instruct, de Qwen; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica relevante de esta publicación concreta no está en el modelo sino en el proceso de cuantización y validación: Unsloth generó el GGUF Q4_K_M con imatrix (etiqueta `imatrix`), y 1bit-MONSTER añadió una medición objetiva de fidelidad respecto al BF16 (16 × 512 muestras de wikitext-2, en CPU, 2026-11-29) que arroja 93,1 % de coincidencia top-1 y KLD media de 0,0227. Esa cifra queda por debajo del umbral de calidad del 95 % fijado por el autor para cuantizaciones anunciadas, razón por la cual el README recomienda Q8_0 o superiores para uso sensible a calidad.

## Capacidades

- Generacion de codigo, razonamiento tecnico y matematicas derivadas del modelo base coder.
- Conversacion multiturno (etiqueta `conversational` del repositorio y modelo base Instruct).
- Inferencia por mezcla de expertos con activacion de aproximadamente 3B parametros por token, lo que reduce el coste computacional frente a un denso de 30B.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ejecucion mediante llama.cpp y el engine 1bit, incluida la ruta de GPU HRX descrita por el autor.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o agentes; si el modelo base las soporta, no figuran en la ficha de este espejo.
- No se documentan en la informacion disponible las etiquetas think ni un modo de razonamiento explicito.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo cabe en 18,6 GB de repositorio y, en GGUF Q4_K_M, puede servirse con llama.cpp u Oderdenadores con 32 GB de memoria unificada o similares; su naturaleza MoE con ~3B activos reduce el coste por token frente a modelos densos de 30B, aunque la perdida de fidelidad frente a Q8_0 debe tenerse en cuenta en codigo critico.
- Asistente de programacion en estaciones de trabajo sin GPU de datacenter: la ruta recomendada por el autor es el engine 1bit sobre Strix Halo (Ryzen AI MAX+ 395), con metricas publicadas de 1321 tok/s en pp512 y 76,8 tok/s en tg128 en la medicion Vulkan historica.
- Prototipado de agentes conversacionales con presupuesto de VRAM limitado: la version Q4_K_M abre la puerta a ejecutar un coder de 30B en hardware consumer antes de decidir si migrar a Q8_0 o al BF16 para produccion.
- Generacion de documentacion tecnica y explicaciones de codigo: el perfil conversacional Instruct del modelo base permite pedir explicaciones paso a paso de fragmentos de codigo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece una medicion reproducible (93,1 % top-1, KLD 0,0227) frente al BF16, util como linea base al comparar Q4_K_M con Q5_K_M, Q6_K o Q8_0 en el mismo pipeline.
- Pipelines de CI/CD para tareas de codigo no criticas: aplicaciones de resumen de pull requests o etiquetado de issues donde la verificacion humana existe y la diferencia respecto al BF16 es aceptable.
- No se documentan en la informacion disponible casos de uso de vision, audio o tool calling en esta version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El repositorio publica únicamente una medición de fidelidad de cuantización frente al BF16 del modelo base y cifras de rendimiento en hardware Strix Halo:

| Medicion | Contexto | Valor | Hardware / fecha |
|---|---|---|---|
| Coincidencia top-1 frente a BF16 | 16 x 512 wikitext-2 | 93,1 % | CPU, 2026-11-29 |
| KLD media frente a BF16 | 16 x 512 wikitext-2 | 0,0227 | CPU, 2026-11-29 |
| Umbral de calidad del autor | - | 95 % | - |
| pp512 (prefill) | Vulkan, backend retirado | 1321 tok/s | Strix Halo, 2026-09 |
| tg128 (generacion) | Vulkan, backend retirado | 76,8 tok/s | Strix Halo, 2026-09 |

El autor indica que las cifras Vulkan corresponden a un backend ya retirado y que las mediciones en la ruta HRX GPU están pendientes.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa aproximadamente 18,6 GB dentro del repositorio; para carga en memoria conviene disponer de al menos 18-20 GB libres, con margen para KV cache segun la longitud de contexto (no documentada).
- GPU recomendadas por el autor: cualquier configuración compatible con llama.cpp; la ruta específica documentada es AMD Strix Halo (Ryzen AI MAX+ 395 con Radeon 8060S y NPU XDNA 2) mediante el engine 1bit con `--device hrx`.
- Cabe en GPU consumer: sí, en configuraciones con 24 GB de VRAM (por ejemplo, RTX 4090 o similares) o con memoria unificada de 32 GB o más, sujeto a la longitud de contexto efectiva.
- Opciones de despliegue: llama.cpp (GGUF estándar), engine 1bit (`1bit serve -m ... --device hrx`), y cualquier runtime con soporte GGUF; el repositorio está marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: 1321 tok/s en pp512 y 76,8 tok/s en tg128 medidos en Strix Halo con el backend Vulkan (2026-09). No hay cifras vigentes publicadas para HRX GPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-Coder-30B-A3B-Instruct-GGUF (Q4_K_M) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | 93,1 % top-1 vs BF16; KLD 0,0227; 76,8 tok/s tg128 en Strix Halo |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF (origen de este espejo) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | no disponible en la informacion |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | no disponible en la informacion |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento entre alternativas.

## Limitaciones y advertencias

- El autor califica explícitamente este archivo Q4_K_M como "por debajo de su umbral de calidad": la coincidencia top-1 frente al BF16 es del 93,1 % con KLD media de 0,0227, frente al 95 % que considera aceptable para una cuantización anunciada. Para uso sensible a calidad recomienda Q8_0 o superiores.
- Las cifras de rendimiento publicadas (1321 tok/s pp512 y 76,8 tok/s tg128) corresponden al backend Vulkan, retirado del engine; no hay cifras vigentes para la ruta HRX GPU.
- No se documentan en la ficha los sesgos conocidos del modelo base, ni el riesgo de alucinacion medido, ni las limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La longitud de contexto no esta disponible, lo que impide estimar la memoria necesaria para KV cache en produccion.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con las obligaciones habituales de atribucion y aviso. No se identifican restricciones adicionales en el repositorio.
- Es un espejo de Unsloth (revision `b17cb02dd882d5b6ab62fc777ad2995f19668350`): el autor declara no haber cuantizado, convertido ni reescrito los pesos, por lo que la integridad depende de esa revision concreta.
- La ruta de despliegue recomendada por el autor (engine 1bit sobre Strix Halo con `--device hrx`) es específica de ese engine; con llama.cpp estándar el comportamiento puede variar.
- No se documenta soporte de tool calling, agentes, vision ni audio en esta ficha; quien necesite esas capacidades debe verificar el modelo base antes de asumirlas.
- Dado el tamaño del repo (18,6 GB) y la ausencia de contexto documentado, conviene validar consumo de RAM/VRAM y latencia en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Autor 1bit-MONSTER en el Hub: https://huggingface.co/1bit-MONSTER
- Familias soportadas por 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
- Engine 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales (con CSV de resultados): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
