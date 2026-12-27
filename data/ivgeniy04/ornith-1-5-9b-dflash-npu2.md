# IvGeniy04/Ornith-1.5-9B-DFlash-NPU2

## Resumen
Ornith-1.5-9B-DFlash-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash, derivado de Ornith-1.5-9B y convertido para la NPU de AMD Ryzen AI (XDNA 2, arquitectura `aie2p`) por el proyecto FastFlowLM. Lo publica el usuario IvGeniy04 como espejo fiel, archivo a archivo, del paquete oficial de FastFlowLM, y su proposito es acelerar la inferencia del modelo principal Ornith-1.5-9B, incluida la variante sin censura Heretic, en equipos con Ryzen AI. No funciona de forma autonoma: propone tokens que el modelo principal verifica sobre el vocabulario completo.

El borrador usa una arquitectura de 6 capas con atencion deslizante de estilo Qwen3, dimension oculta de 4096, FFN de 12288 y 32 cabezas de atencion (8 cabezas KV) de 128 dimensiones, y lee caracteristicas del modelo principal tras las capas 1, 5, 9, 13, 17, 21, 25 y 29. Los pesos se distribuyen en formato `q4nx` propio de FastFlowLM (cuantizacion Q4_K), con un tamano de repositorio de 0,7 GB, y requiere FastFlowLM `flm` v1.0.17 o superior y los kernels oficiales de Qwen3.5-9B.

Su relevancia actual es doble: por un lado, permite aceleraciones medidas de hasta 3,0x en generacion de codigo sobre Ryzen AI 7 350 con NPU2, y por otro, al ser un borrador que solo propone tokens, puede emparejarse con cualquier modelo de la misma arquitectura, como el finetune sin censura Ornith-1.5-9B-Heretic. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 6 capas de atencion deslizante estilo Qwen3 (draft); hidden 4096, FFN 12288, 32 cabezas de 128 / 8 cabezas KV |
| Parametros totales | No disponible (peso en `q4nx` de 746.973.520 bytes) |
| Parametros activos | No disponible (no es MoE; es un modelo borrador de decodificacion especulativa) |
| Longitud de contexto | No disponible; el uso especulativo se desactiva a partir de unos 16k tokens de contexto real |
| Tipos de cuantizacion | Q4_K (formato `q4nx` de FastFlowLM) |
| Idiomas soportados | No disponibles (el modelo base tiene etiquetas de ingles y ucraniano en los benchmarks; no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | `q4nx` (FastFlowLM); no cargable por otros runtimes |
| Vocabulario del borrador | 64.000 tokens mas frecuentes (`draft_vocab.txt`) |
| Tokens propuestos por paso | 7 en una sola pasada |
| Tamanos de repo | 0,7 GB |
| Modelos base | `ornith-ai/Ornith-1.5-9B-DFlash`, `ornith-ai/Ornith-1.5-9B` |
| Libreria | fastflowlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El componente aqui publicado es unicamente el borrador de decodificacion especulativa DFlash, disenado por z-lab y producido por Ornith AI sobre el modelo base Ornith-1.5-9B. Consta de 6 capas con atencion deslizante estilo Qwen3, tamano oculto de 4096, FFN de 12288 y 32 cabezas de atencion con 8 cabezas KV de 128 dimensiones. En lugar de recomputar toda la secuencia, el borrador lee las caracteristicas del modelo principal tras las capas 1, 5, 9, 13, 17, 21, 25 y 29, y emite predicciones sobre los 64.000 tokens mas frecuentes definidos en `draft_vocab.txt`.

En cada paso, el borrador propone 7 tokens de una vez y el modelo principal verifica el ultimo token y esas 7 propuestas en una pasada de 8 filas sobre la NPU, conservando el prefijo mas largo en el que coincide y anadiendo un token propio; el resultado es de 1 a 8 tokens por paso, con una media de unos 2,9 en el emparejamiento oficial con el modelo base. El borrador fue destilado sobre el modelo base no ablacionado, segun indica la model card, lo que explica su comportamiento con finetunes curados o inhabilitados. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Decodificacion especulativa para acelerar modelos Ornith-1.5-9B empaquetados, incluida la variante Heretic sin censura.
- Propuesta de hasta 7 tokens por paso con verificacion posterior por el modelo principal; la salida es siempre la del modelo principal (el borrador solo cambia velocidad, no contenido).
- Funcionamiento autonomo nulo: no genera texto ni respuestas si no esta emparejado con un modelo principal de la misma arquitectura.
- Compatible con el pipeline `image-text-to-text` segun los metadatos del repositorio, aunque la model card no detalla capacidades multimodales.
- Desaceleracion controlada: con `FLM_DFLASH=0` o `FLM_DISABLE_SPECULATION=1` se desactiva la especulacion y se obtiene salida bit a bit identica a la del modelo principal.
- Ejecucion integra del borrador en la NPU (matrices, atencion, proyeccion de salida, las 32 capas de verificacion y el `lm_head` de 8 filas en una pasada).

## Casos de uso
- Aceleracion de generacion de codigo en Ryzen AI 7 350: con el emparejamiento Heretic se midio un rendimiento de 37,8 tokens/s frente a 12,5 sin borrador (3,0x), con una tasa de aceptacion de 53,8% y 3,75 tokens/step, el caso de mayor ganancia.
- Generacion de tool calls y salidas estructuradas: los datos indican que el codigo, las llamadas a herramientas y la salida estructurada se benefician mas de la especulacion, porque la ablacion del finetune apenas altera esas distribuciones.
- Despliegue local en portatiles o mini-PC con Ryzen AI (Krackan Point, Radeon 860M y NPU2, 16 GB de DRAM): el borrador anade aproximadamente 1,4 GB sobre el modelo principal y se ejecuta en la NPU con modo Performance.
- Chat en ingles con muestreo greedy: se midio 18,0 tokens/s frente a 12,5 (1,44x), adecuado para conversacion corta con muestreo por defecto.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio expone tasas de aceptacion y aceleraciones medibles con telemetria de Lemonade y FLM para validar DFlash en NPU.
- Uso en pipelines con Lemonade: tras enlazar la carpeta del borrador en `~/.config/flm/models/` y reiniciar `lemond`, se exponen dos modelos (`ornith1.5-9b-heretic-FLM` sin borrador y `ornith1.5-dflash-9b-heretic-FLM` con borrador) para alternar sin configuracion adicional.

## Benchmarks y rendimiento
Datos medidos por el autor con el emparejamiento Heretic sobre AMD Ryzen AI 7 350 (Krackan Point, Radeon 860M/NPU2, 16 GB DRAM), FLM v1.0.17, telemetria de Lemonade y FLM, y chats de contexto corto (tokens/s de decodificacion):

| Carga de trabajo | Con borrador | Sin borrador | Aceleracion | Aceptacion del borrador |
|---|---:|---:|---:|---|
| Codigo (muestreador por defecto) | 37,8 | 12,5 | 3,0x | 3,75 tokens/step, 53,8% |
| Texto en ingles (greedy) | 18,0 | 12,5 | 1,44x | 0,53 tokens/step, 7,6% |
| Chat en ucraniano (greedy) | 10,8 | 12,4 | 0,87x | 0,33 tokens/step, 4,8% |
| Chat en ucraniano (temperatura 0,7) | 10,2 | ~12,4 | 0,82x | 0,28 tokens/step, 4,0% |

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval o GSM8K).

## Requisitos de hardware
- VRAM/DRAM: el borrador anade aproximadamente 1,4 GB sobre el modelo principal; medido en un equipo con 16 GB de DRAM.
- Hardware de destino: NPU AMD Ryzen AI XDNA 2 (`aie2p`), con GPU Radeon 860M en el caso medido; no se indica compatibilidad con GPU consumer NVIDIA.
- Software: FastFlowLM `flm` v1.0.17 o superior, kernels oficiales Qwen3.5-9B (`xclbin_folder: Qwen3.5-9B-NPU2`), runtime XRT obligatorio para decodificacion especulativa (con HRX se decodifica token a token), Lemonade opcional con `lemond`.
- Modelo principal requerido: `ornith1.5:9b` o equivalente Heretic, con mismo tokenizer, plantilla de chat y kernels; `flm pull ornith1.5-dflash:9b` descarga ambos paquetes.
- Rendimiento y latencia medidos: de 10,2 a 37,8 tokens/s segun la carga de trabajo en el caso Ryzen AI 7 350; la especulacion se desactiva automaticamente a partir de unos 16k tokens de contexto real.
- Requisito de formato: los ficheros `q4nx` no se cargan en otros runtimes como llama.cpp, vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash-NPU2 (este) | Borrador DFlash para NPU | No disponible (0,7 GB en q4nx) | No disponible (spec hasta ~16k) | Hasta 3,0x en codigo en NPU2 | MIT | Hugging Face (espejo de FastFlowLM/Ornith-1.5-9B-DFlash-NPU2) |
| FastFlowLM/Ornith-1.5-9B-DFlash-NPU2 | Borrador DFlash oficial | Identico (payloads bit a bit) | No disponible | Identico | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B-DFlash | Borrador DFlash original | No disponible | No disponible | No disponible | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B | Modelo principal verificado | No disponible (denominacion 9B) | No disponible | 12,5 tokens/s sin borrador en Ryzen AI 7 350 | MIT | Hugging Face |

No se dispone de datos de borradores comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo no tiene comportamiento funcional por si solo: sin un modelo principal de la misma arquitectura, mismo tokenizer, plantilla de chat y kernels, no produce salida.
- La cuantizacion y el formato `q4nx` son exclusivos de FastFlowLM y de la NPU XDNA 2; no es portable a otras plataformas sin reconversion.
- El rendimiento depende fuertemente del muestreo: con `temperature` explicita (por ejemplo 0,7) la aceptacion cae (4,0% en ucraniano) y el borrador puede ralentizar la generacion (0,82x-0,87x).
- El borrador cubre solo los 64.000 tokens mas frecuentes y fue destilado sobre el modelo base no ablacionado; el ucraniano y el texto creativo con temperatura alta apenas se benefician.
- Con contextos reales superiores a aproximadamente 16k tokens el motor vuelve a decodificar un token a la vez a la velocidad del modelo principal.
- La especulacion requiere el runtime XRT; bajo HRX no hay aceleracion.
- La salida puede diferir minimamente de la del modelo principal en trayectorias greedy casi empatadas; con `FLM_DISABLE_SPECULATION=1` es bit a bit identica.
- La licencia MIT se hereda del borrador de Ornith-1.5-9B; el uso con el finetune Heretic queda sujeto a las condiciones de ese modelo, no detalladas en esta informacion.
- Riesgo de alucinacion y sesgos: no se documentan datos especificos para el borrador, que no genera contenido propio; los sesgos dependen del modelo principal emparejado.
- Requiere FLM v1.0.17 o superior y vinculacion manual del borrador en `~/.config/flm/models/` y reinicio de `lemond` si se usa el emparejamiento Heretic.

## Enlaces
- Repositorio principal: https://huggingface.co/IvGeniy04/Ornith-1.5-9B-DFlash-NPU2
- Borrador DFlash original: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Modelo base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Paquete oficial FastFlowLM (espejo): https://huggingface.co/FastFlowLM/Ornith-1.5-9B-DFlash-NPU2
- Finetune sin censura relacionado: https://huggingface.co/IvGeniy04/Ornith-1.5-9B-Heretic-NPU2
- Runtime FastFlowLM: https://github.com/ROCm/FastFlowLM
- Organizacion Ornith AI: https://huggingface.co/ornith-ai
