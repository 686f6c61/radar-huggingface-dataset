# infosave/NemoChonk-Flash-422B-A24B-Preview-cmf

## Resumen

NemoChonk Flash 422B-A24B Preview en formato CMF es una cuantizacion del modelo multimodal de Mistral AI `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario `infosave` para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python. El modelo original es un Mixture-of-Experts (MoE) de 422 000 millones de parametros totales con 24 000 millones activos por token, arquitectura `mistral_large5` (residual ancho, Gated Delta Product, atencion dispersa DSA, MoE latente con 512 expertos por capa y vision Pixtral), orientado a tareas de imagen-texto-a-texto.

La aportacion principal de esta publicacion no es el modelo en si, sino el empaquetado: ficheros CMF cuantizados en `q4tp` y `q2tp-v2` que permiten ejecutar un MoE de este tamano en hardware de consumo profesional (una RTX PRO 6000 Blackwell de 96 GB o cuatro Tesla V100 de 32 GB) descargando a RAM los expertos que no caben en VRAM. Incluye ademas variantes "compact" que eliminan neuronas muertas detectadas en los pesos originales de Mistral (el 17 % de las neuronas de los expertos tienen la columna de `w2` a cero), reduciendo el fichero un 15 % y acelerando la decodificacion un 56 % en las V100.

La relevancia actual es doble: por un lado demuestra que un MoE de 422B puede servirse a velocidades practicas (80,6 tok/s en una RTX PRO 6000 con CUDA) sin GPU de centro de datos; por otro, introduce un formato y un runtime alternativos a GGUF/llama.cpp, con soporte de CUDA y Vulkan, vision, tool calling y las APIs Chat Completions y Responses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa DSA, Gated Delta Product, residual ancho y vision Pixtral (familia `mistral_large5`) |
| Parametros totales | 422B (modelo Flash); 95B en la variante Nano incluida en el repo |
| Parametros activos | 24B (Flash); 7B (Nano) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4tp` (expertos a 4 bits) y `q2tp-v2` (expertos con `w1` a 2 bits); vision encoder en F16 |
| Idiomas soportados | en, ru, zh (segun la model card) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | CMF (formato propio del motor `cortiq`); sidecars `.vision.cmf` y `.mtp.cmf` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI con 512 expertos por capa, atencion dispersa DSA (Deep Sparse Attention), Gated Delta Product y residual ancho, mas un encoder de vision Pixtral para la modalidad imagen-texto. La publicacion no incluye informacion sobre el corpus de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponderian al modelo original de Mistral y no estan en la informacion disponible.

La innovacion tecnica de esta ficha es el empaquetado CMF y el runtime `cortiq`: un motor en Rust que coloca en GPU la parte densa y tantos expertos como quepan en VRAM, calculando el resto desde RAM en paralelo. Se anaden dos optimizaciones: los ficheros "compact" eliminan las neuronas muertas de los pesos de Mistral (columnas nulas de `w2`), y el sidecar `.mtp.cmf` aporta capas draft propias del modelo (Multi-Token Prediction) para decodificacion especulativa. El sidecar `.vision.cmf` contiene el encoder Pixtral en F16.

## Capacidades

- Generacion de texto y razonamiento en un MoE de gran escala con solo 24B parametros activos por token.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el encoder Pixtral.
- Tool calling y function calling, con soporte de las APIs Chat Completions y Responses a traves de `cortiq serve`.
- Ejecucion de agentes y razonamiento multi-paso (la model card menciona pruebas de tool calls y respuestas encadenadas).
- Capacidades multilingues limitadas a ingles, ruso y chino segun la model card.
- Decodificacion acelerada mediante capas MTP (sidecar opcional).
- Inferencia en CUDA (una o varias GPU NVIDIA) y en Vulkan (una GPU, con binarios de release).

## Casos de uso

- Asistencia multimodal en local: el modelo acepta imagenes y texto, por lo que puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre fotografias sin enviar datos a la nube, con el encoder Pixtral de 3,2 GiB cargado en la misma GPU.
- Agentes con tool calling en produccion: `cortiq serve` expone las APIs Chat Completions y Responses, de modo que el modelo se integra en pipelines existentes de agentes que necesitan invocar funciones externas y mantener conversaciones multi-paso.
- Servicio de chat de alta concurrencia con coste reducido: al activar solo 24B de los 422B parametros, el coste por token es mucho menor que el de un modelo denso equivalente; con 80,6 tok/s en una RTX PRO 6000 se pueden atender varios usuarios simultaneos en un unico nodo.
- Despliegue en infraestructura ya existente de V100: cuatro Tesla V100-SXM2 de 32 GB con NVLink alcanzan 47,2 tok/s con el fichero compacto, lo que permite reutilizar granjas de GPU antiguas para servir un modelo de frontera cuantizado.
- Procesamiento por lotes de documentos en ingles, ruso o chino: la ventana de contexto no esta documentada, pero el modelo cubre los tres idiomas declarados y puede usarse para clasificacion, resumen o extraccion estructurada en esos idiomas.
- Evaluacion e investigacion de tecnicas de cuantizacion MoE: los ficheros `q4tp` y `q2tp-v2`, junto con las variantes compact y no compact, permiten comparar el impacto de cuantizar `w1` a 2 bits y de eliminar neuronas muertas sobre la calidad y la velocidad.
- Prototipado de vision en estaciones de trabajo: el sidecar de vision (3,2 GiB) se puede cargar o descargar de forma independiente, lo que facilita experimentar con la parte multimodal sin mover el fichero principal de 181 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de velocidad de decodificacion con respuestas greedy:

| Escenario | Hardware | Backend | tok/s (preguntas conocidas) | tok/s (preguntas nuevas) |
|---|---|---|---|---|
| `q4tp-compact` (181,3 GiB) | 1x RTX PRO 6000 Blackwell 96 GB + 176 GB RAM, cortiq 0.9.61 | CUDA | 80,6 | 63,6 |
| `q4tp-compact` (181,3 GiB) | 1x RTX PRO 6000 Blackwell 96 GB + 176 GB RAM, cortiq 0.9.61 | Vulkan | 62,9 | 54,1 |
| `q4tp-compact` (181,3 GiB) | 4x Tesla V100-SXM2 32 GB, cortiq 0.9.59 | CUDA | 47,2 | 38,7 |
| `q4tp` completo (212,7 GiB) | 4x Tesla V100-SXM2 32 GB | CUDA | 30,2 | no disponible |
| `q4tp-compact` en L4 24 GB (expertos desde disco) | 1x L4 24 GB | CUDA | < 1 | no disponible |

La ganancia de los ficheros compact en las V100 se cifra en +56 % de velocidad de decodificacion y -15 % de espacio en disco y memoria.

## Requisitos de hardware

- VRAM y RAM: el fichero `q4tp-compact` ocupa 181,3 GiB y la model card recomienda que VRAM + RAM sumen al menos 195 GB (los bancos de pruebas tenian 128 + 184 GB y 96 + 176 GB). Si no se cumple, los expertos se leen de disco en cada token y el rendimiento cae por debajo de 1 tok/s (medido en una L4 de 24 GB).
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (una sola tarjeta, 80,6 tok/s con CUDA) o cuatro Tesla V100-SXM2 de 32 GB con NVLink (47,2 tok/s). La variante Nano (48,8 GiB en `q4tp`) esta pensada para equipos mas pequenos, aunque no hay mediciones publicadas.
- GPU de consumo: el modelo Flash no cabe en una GPU de consumo de 24 GB; la Nano de 48,8 GiB tampoco cabe completa en VRAM, pero podria ejecutarse con descarga parcial a RAM, sin datos medidos.
- Procesador: los expertos que no caben en las tarjetas se calculan en CPU, por lo que el numero de nucleos importa; se usa AVX-512 cuando esta disponible.
- Almacenamiento: 205 GB en NVMe para el fichero compacto y ambos sidecars; el primer arranque lee todo el fichero.
- Software: `cortiq` 0.9.59 o superior para los ficheros compactos (0.9.61 para las cifras de una tarjeta); CUDA 12 o 13 con `libnvrtc` y `libcublas` en el library path, o un driver Vulkan. Los binarios de release no incluyen CUDA: hay que compilar con `--features cuda`.
- Despliegue: `cortiq run` para inferencia puntual y `cortiq serve` para exponer las APIs Chat Completions y Responses. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para el formato CMF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime / formato |
|---|---|---|---|---|---|
| NemoChonk Flash 422B-A24B (CMF, esta ficha) | 422B | 24B | no disponible | mistral-5-ecosystem-open-weight-license | cortiq / CMF |
| NemoChonk Flash 422B-A24B (original de Mistral) | 422B | 24B | no disponible | mistral-5-ecosystem-open-weight-license | pesos originales de Mistral |
| NemoChonk Nano 95B-A7B (CMF, incluido en el repo) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | cortiq / CMF |

No se dispone de datos de benchmarks que permitan comparar la calidad de estas variantes con modelos de otros fabricantes; la unica comparacion cuantitativa disponible es de velocidad y tamano entre las propias variantes CMF.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo de 422B cuantizado a 4 bits en los expertos (y 2 bits en `w1` para `q2tp-v2`), es esperable cierta perdida de calidad frente a los pesos originales, pero no hay mediciones publicadas.
- La longitud de contexto no esta indicada en la informacion disponible.
- Los idiomas declarados son solo ingles, ruso y chino; no hay soporte documentado de castellano.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": hay que revisar el texto completo antes de cualquier uso comercial.
- El formato CMF solo es compatible con el motor `cortiq`; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El rendimiento depende criticamente de que VRAM + RAM cubran el fichero; con menos memoria el modelo cae por debajo de 1 tok/s.
- Los ficheros compact requieren `cortiq` 0.9.59 o superior y los binarios de release no traen CUDA: es necesario compilar desde fuente.
- Las mediciones de Vulkan solo se han hecho en una RTX PRO 6000 Blackwell; AMD, Intel y DX12 no se han medido.
- El repositorio ocupa 867,9 GB en total, aunque solo se necesita descargar el fichero principal y los sidecars deseados.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/NemoChonk-Flash-422B-A24B-Preview-cmf
- Modelo base Flash: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
