# gongcheng191908/NITRO-Quant-Models

## Resumen

NITRO Quant Models es un repositorio de artefactos de pesos cuantizados en INT8 del proyecto NITRO (identificador 2025KF1B0030, "entrenamiento eficiente de modelos de lenguaje grandes basado en cuantizacion dinamica INT8"), desarrollado por el usuario gongcheng191908 y respaldado por el proyecto "揭榜挂帅" del Pengcheng Laboratory. No es un modelo nuevo, sino un contenedor de checkpoints ya existentes (GPT-2 Large 774M, QwQ-32B, DeepSeek-R1 671B y DeepSeek-V3-Base 671B) convertidos al formato propietario `nitro-int8-codes+scales-v1`.

El unico artefacto disponible en la actualidad es `gpt2-large-774m-int8-gpu`, que ocupa 0.78 GiB y corresponde a GPT-2 Large (774M parametros) entrenado con 8.000 millones de tokens de C4 y cuantizado en GPU sobre 8xL40S de 48 GB. El resto de entradas (QwQ-32B en GPU y NPU, DeepSeek-R1 y DeepSeek-V3-Base en NPU 910C) figuran como planificadas o bajo peticion, con tamanos estimados de ~30,3 GiB y ~625 GiB respectivamente.

Su relevancia es metodologica mas que de rendimiento: propone un esquema de cuantizacion dinamica INT8 con pesos maestros en BF16 y cuantizacion JIT en los puntos de llamada GEMM, empaquetando codigos INT8 y escalas float32 en ficheros binarios propios. El repositorio esta pensado para distribucion, archivo y validacion de despliegue, no como checkpoint estandar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) para el unico artefacto disponible; el repositorio tambien aloja artefactos de QwQ-32B y DeepSeek-R1/V3 (arquitecturas no detalladas) |
| Parametros totales | 774M (GPT-2 Large, unico disponible); 32,51B (QwQ-32B, planificado); 671B (DeepSeek-R1 y DeepSeek-V3-Base, bajo peticion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (GPT-2 Large: 1024 tokens en su configuracion original, no confirmado en la model card) |
| Tipos de cuantizacion | INT8 con codigos `*.codes.bin` y escalas float32 `*.scales.bin`, esquema `nitro-int8-codes+scales-v1` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo); los pesos se describen como "artefactos del proyecto" sujetos a aprobacion |
| Formato de pesos | `nitro-int8-codes+scales-v1` (ficheros binarios propios + `manifest.json` + `index.json`), no compatible con `from_pretrained()` |

## Arquitectura y entrenamiento

El unico modelo publicado es GPT-2 Large de 774M parametros, entrenado sobre 8.000 millones de tokens del dataset C4. La cuantizacion se realizo en GPU sobre 8xL40S de 48 GB. El esquema NITRO mantiene pesos maestros en BF16 durante el entrenamiento y aplica cuantizacion dinamica INT8 en tiempo de ejecucion (JIT) en los puntos de llamada GEMM; el artefacto empaquetado contiene los codigos INT8 y las escalas float32 resultantes, junto con un indice de formas de tensor, tamanos de bloque y offsets.

No se documenta en la informacion disponible el proceso de alineacion (RLHF, DPO u otro), la composicion detallada del dataset ni innovaciones como decodificacion especulativa o atencion lineal. El repositorio incluye `load_int8_model.py` (lector y descuantizador obligatorio), `to_hf_state_dict.py` (remapeo opcional de claves para `transformers.GPT2LMHeadModel`, incluyendo la transposicion de `Conv1D`), `config.json`, `manifest.json` y `checksums.sha256`.

## Capacidades

- Generacion de texto autoregresiva con GPT-2 Large (774M) una vez descuantizado a un `state_dict` BF16.
- Carga en `transformers.GPT2LMHeadModel` mediante el script de remapeo de claves proporcionado.
- Carga en la ruta de entrenamiento nativa de NITRO.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible para el artefacto publicado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Los artefactos planificados de QwQ-32B y DeepSeek-R1/V3 heredarian las capacidades de sus modelos base, pero no estan publicados.

## Casos de uso

- Validacion de despliegue de cuantizacion INT8: usar `load_int8_model.py` para descuantizar GPT-2 Large a BF16 y comparar la salida frente al checkpoint original, verificando la perdida de calidad introducida por el esquema `nitro-int8-codes+scales-v1`.
- Archivo y distribucion de checkpoints: el repositorio esta disenado explicitamente para archivo y distribucion; GPT-2 Large ocupa 0,78 GiB frente a los ~1,5 GiB de un checkpoint BF16 equivalente, lo que reduce el coste de almacenamiento y transferencia.
- Integracion en pipelines de `transformers`: mediante `to_hf_state_dict.py` se puede reconstruir un `state_dict` compatible con `GPT2LMHeadModel` y reutilizar el ecosistema existente (generacion, evaluacion con `lm-evaluation-harness`, fine-tuning posterior).
- Prototipado de inferencia de bajo coste: GPT-2 Large cuantizado a INT8 cabe holgadamente en cualquier GPU consumer, lo que permite experimentar con generacion de texto en entornos sin aceleradores de datacenter.
- Reproduccion de experimentos de cuantizacion dinamica: los ficheros `*.meta.json` incluyen el hash del checkpoint fuente, el commit de NITRO y el esquema de cuantizacion, lo que facilita reproducir la conversion y auditar el origen de los pesos.
- Evaluacion comparativa de esquemas INT8: sirve como referencia para medir perplejidad y latencia de un esquema de codigos+escalas frente a alternativas como bitsandbytes o GPTQ en el mismo modelo base.
- Preparacion de despliegues NPU: los manifiestos distinguen `platform`, `hardware`, `backend` y `loader`, lo que permite planificar la validacion de los artefactos NPU 910C cuando se publiquen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para GPT-2 Large 774M en INT8: aproximadamente 0,78 GiB de pesos empaquetados; al descuantizar a BF16 se necesita alrededor de 1,5 GiB para los pesos mas la memoria de activaciones y KV cache.
- GPU recomendadas: el artefacto se genero sobre 8xL40S de 48 GB, pero la inferencia de GPT-2 Large 774M no requiere ese hardware.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo GTX 1660, RTX 3060, RTX 4090) para el modelo descuantizado.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, porque el formato `nitro-int8-codes+scales-v1` no es un checkpoint estandar. El despliegue requiere ejecutar `load_int8_model.py` y, opcionalmente, `to_hf_state_dict.py` para obtener un `state_dict` que cargar en `transformers`.
- Latencia y throughput estimados: no disponibles.
- Los artefactos planificados de QwQ-32B (~30,3 GiB) y DeepSeek-R1/V3 (~625 GiB) requeririan hardware de datacenter (8xL40S o 64x910C segun el manifiesto) y 2 TB de disco para los modelos de 671B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NITRO GPT-2 Large INT8 | 774M | no disponible | `nitro-int8-codes+scales-v1` | Apache-2.0 (codigo) | Disponible en este repo |
| GPT-2 Large (Hugging Face) | 774M | 1024 | safetensors / PyTorch | MIT (segun repo original) | Publico |
| GPT-2 Large cuantizado con bitsandbytes | 774M | 1024 | PyTorch + config de cuantizacion | MIT | Publico |
| QwQ-32B (base) | 32,51B | no disponible | safetensors | no disponible | Publico (artefacto NITRO planificado) |

La comparativa se limita al unico artefacto publicado; el resto de entradas del repositorio no estan disponibles para evaluacion.

## Limitaciones y advertencias

- Los artefactos son checkpoints INT8 empaquetados en un formato propietario; `from_pretrained()` no los carga directamente y es obligatorio usar `load_int8_model.py`.
- Los pesos de GPU y NPU no son intercambiables; hay que comprobar `manifest.json` (`platform`, `hardware`, `backend`, `loader`) antes de cargar.
- GPT-2 Large es solo GPU; no existe version NPU.
- La model card indica que los pesos son artefactos del proyecto y que su publicacion esta sujeta a aprobacion del proyecto, con la recomendacion de mantener el repositorio privado hasta obtenerla. Esto genera ambiguedad sobre el uso comercial pese a la licencia Apache-2.0 declarada para el codigo.
- GPT-2 Large es un modelo de 2019 con 774M parametros y 8.000 millones de tokens de entrenamiento; su calidad en razonamiento, codigo y matematicas es muy inferior a la de modelos actuales, y presenta sesgos conocidos de su dataset de origen (WebText/C4).
- Riesgo de alucinacion alto en generacion abierta, propio de la familia GPT-2.
- No se declaran idiomas soportados; el entrenamiento en C4 es mayoritariamente en ingles.
- Los modelos QwQ-32B y DeepSeek-R1/V3 estan planificados o bajo peticion, no disponibles para uso inmediato.
- No hay datos de benchmarks ni de perdida de calidad tras la cuantizacion INT8.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gongcheng191908/NITRO-Quant-Models
- Directorio del artefacto disponible: https://huggingface.co/gongcheng191908/NITRO-Quant-Models/tree/main/gpt2-large-774m-int8-gpu
- Proyecto NITRO (2025KF1B0030, Pengcheng Laboratory): no se proporciona URL en la informacion disponible.
- Paper, blog o demo: no disponibles.
