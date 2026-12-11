# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el usuario hletrd (asociado al repositorio XylolabsInc) y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer decoder-only del original, con 7.615.616.512 parametros totales, pero sustituye parte de los pesos en bf16 por formatos de bloque flotante (bfloat4_b en las capas MLP y bfloat8_b en la atencion) para reducir el espacio de almacenamiento y ajustarse al modelo de memoria de las NPU Tensix.

El problema que resuelve es la falta de pesos preformateados para hardware Tenstorrent: el formato bfloat4_b y bfloat8_b es nativo de ttnn (la libreria de inferencia de Tenstorrent) y no coincide con las cuantizaciones habituales de llama.cpp o GPTQ. Este repositorio empaqueta los pesos en tiles Tensix, de modo que puedan cargarse directamente con tt-metal, ttnn o tt-forge sin conversion manual.

Es relevante porque demuestra un flujo de cuantizacion de bloque flotante (block floating point) aplicado a un modelo instructivo de 7B ampliamente utilizado, con una degradacion de calidad medida (KL media de 0.0470 frente a BF16 en el formato BFP4). La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) + bf16 (resto); variante BFP8 con bfloat8_b en atencion y MLP |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 soporta multiples idiomas, pero la ficha solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en las capas MLP. El repositorio no reentrena el modelo; aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) sobre los pesos del modelo base. En la variante BFP4, las matrices de las capas MLP se almacenan en bfloat4_b (4 bits con exponente compartido por bloque) y las de atencion en bfloat8_b, mientras que el resto de tensores permanecen en bf16. La variante BFP8 aplica bfloat8_b tanto a atencion como a MLP.

El proceso de cuantizacion se documenta en el repositorio `tensix-bfp-gptq` de XylolabsInc, que aplica una correccion tipo GPTQ para minimizar el error de reconstruccion capa a capa. La model card reporta la divergencia respecto a BF16 medida como KL media sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0.0470 para BFP4 y 0.00158 para BFP8. Las carpetas `-packed` contienen los mismos valores almacenados como tiles Tensix y se cargan con tensix-runner 1cd8d64 o posterior; la unica diferencia verificada es el signo del cero (-0.0 se carga como +0.0). No se dispone de informacion sobre el dataset de calibracion ni sobre el numero de tokens empleados en el proceso.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y respuesta a instrucciones en formato chat (apply_chat_template).
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo instructivo original.
- Capacidades multilingues del modelo base (la model card solo declara ingles, pero Qwen2.5 soporta varios idiomas).
- Inferencia en NPU Tensix mediante ttnn, tt-metal y tt-forge, ademas de ejecucion en GPU/CPU con transformers en bf16.
- Modo de empaquetado en tiles Tensix para carga directa en hardware Tenstorrent.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta pensado para ejecutarse en NPU Tensix con tt-metal v0.81.1 y `--use_hf_rope`; permite servir un 7B instructivo en aceleradores Tenstorrent sin conversion manual de pesos.
- Prototipado de cuantizacion BFP: util para investigar el impacto de bfloat4_b y bfloat8_b en la calidad, ya que el repositorio incluye ambas variantes y sus metricas KL.
- Atencion al cliente automatizada: el modelo conserva el formato chat de Qwen2.5 y puede gestionar conversaciones multi-turno, aunque la ventana de contexto efectiva depende del runtime de Tensix.
- Generacion de codigo en pipelines internos: al mantener las capacidades de tool calling del modelo base, puede integrarse en flujos de asistencia a programadores.
- Evaluacion comparativa de formatos: las carpetas `bfp4/` y `bfp8/` permiten medir el compromiso entre tamano (6,26 GB frente a 9,11 GB empaquetados) y fidelidad (KL 0,0470 frente a 0,00158).
- Educacion e investigacion: sirve como ejemplo reproducible de cuantizacion GPTQ con formatos de bloque flotante sobre un modelo abierto de 7B.
- Inferencia en entornos con memoria limitada: la variante BFP4 reduce el peso empaquetado a 6,26 GB, lo que facilita su carga en dispositivos con DRAM restringida.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| KL media frente a BF16 | 0,0470 | 0,00158 | BF16 (base) |
| Tamano empaquetado (GB) | 6,262 | 9,114 | no disponible |
| Tamano empaquetado en tiles (GB) | 6,269 | 9,121 | no disponible |
| Corpus de evaluacion KL | 16.104 posiciones (WikiText-2 test + Wikipedia coreano) | 16.104 posiciones | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos (7,615 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada con la variante BFP4 empaquetada: alrededor de 6,3 GB de pesos, aunque la ejecucion en transformers requiere convertir a bf16 en memoria, por lo que el consumo real se aproxima al del modelo completo.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para la variante en bf16; para BFP4 en Tensix se requiere hardware Tenstorrent (por ejemplo, Wormhole o Grayskull).
- Cabe en GPU consumer: si, en RTX 4090 24 GB o RTX 3090 24 GB con cuantizacion adicional o carga en bf16 con cuidado de la memoria.
- Opciones de despliegue: transformers (con `dtype="bfloat16"` y `device_map="auto"`), ttnn/tt-metal, tt-forge con `torch.compile(backend="tt")`, tensix-runner 1cd8d64 o posterior para las carpetas `-packed`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-BFP4-MLP (este) | 7,62 B | no disponible | bfloat4_b + bfloat8_b | Apache 2.0 | Hugging Face, 194 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | no disponible en esta ficha | bf16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix (Xylolabs) | 7,62 B | no disponible | BFP4/BFP8 con tiles Tensix | Apache 2.0 | Hugging Face |
| Variantes GGUF de Qwen2.5-7B-Instruct | 7,62 B | no disponible | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | Hugging Face, llama.cpp |

La diferencia principal frente al modelo base es el formato de pesos orientado a Tensix y la reduccion de tamano; frente a las variantes GGUF, el formato bfloat4_b no es compatible con llama.cpp y requiere el stack de Tenstorrent.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470) que puede degradar tareas sensibles a la precision, como matematicas o generacion de codigo largo.
- La model card solo declara soporte de ingles; el rendimiento en otros idiomas no esta verificado para esta variante cuantizada.
- El modelo esta disenado para hardware Tensix; ejecutarlo en GPU requiere cargar los pesos en bf16, lo que anula la ventaja de tamano y puede no ser compatible con todas las herramientas.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no evaluado especificamente en esta variante.
- Sesgos conocidos del modelo base (datos de entrenamiento web) no documentados en esta ficha.
- Las carpetas `-packed` requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
