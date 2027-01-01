# DylpickleResearch/xenithium-autoround

## Resumen

`DylpickleResearch/xenithium-autoround` es un repositorio de herramienta de cuantizacion, no un modelo de lenguaje en si. Contiene un script (`bake_xenithium.py`) que aplica cuantizacion AutoRound W4A16/W4A8 con streaming y reanudacion sobre modelos MoE de la familia Qwen4-MoE y Agnes-MoE, como `Qwen4-35B-A3B`, `Agent-Venus-35BA3B` y `Agnes-3.1-Flash`. El objetivo es generar checkpoints en el formato nativo de los motores de inferencia Xenithium y B-Line, orientados a GPU Intel Arc (Arc Pro B60/B65/B70).

La herramienta destaca por su enfoque *data-free* alineado con el router: en lugar de depender de datasets de calibracion de texto, ancla la calibracion sintetica de cada experto a la direccion de su propia compuerta (`mlp.gate.weight[e]`) mas ruido gaussiano isotropico, lo que evita el infraentrenamiento de expertos "frios" en MoE de 256 expertos. El proceso descarga los shards fuente capa por capa, cuantiza en GPU y sube el resultado directamente a Hugging Face, permitiendo ejecutarlo en una unica T4/L4/A100 o en cualquier GPU CUDA con al menos 12 GB de VRAM sin necesitar mas de 150 GB de disco local.

El repositorio se publico el 1 de enero de 2027, tiene licencia Apache-2.0 segun la model card y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de cuantizacion para modelos MoE Qwen4-MoE y Agnes-MoE) |
| Parametros totales | No disponible (depende del modelo fuente: p. ej. 35B en Qwen4-35B-A3B / Agent-Venus-35BA3B) |
| Parametros activos | No disponible (los modelos objetivo declaran A3B, es decir, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 / W4A8 AutoRound; expertos en int4 g128 simetrico; tabla PLE en int4 (g32 + escalas f16) o int8 (por fila + escala f32); GDN opcional en int4 g128 simetrico |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`experts-L00..NN.safetensors`, `mtp-experts.safetensors`, `gdn-w4.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero, sino que cuantiza checkpoints BF16 ya existentes mediante AutoRound con optimizacion SignSGD. La innovacion principal es la calibracion *Data-Free Router-Aligned*: para cada experto se construye un lote sintetico de RMS unitario del que la mitad se ancla a la direccion del vector de su router (`mlp.gate.weight[e]`) y la otra mitad a ruido gaussiano isotropico. Segun la model card, esto garantiza senal bien condicionada en todos los expertos a lo largo de 40-48 capas y reduce el MSE de salida entre un 75 % y un 85 % respecto a RTN.

El pipeline respeta el layout nativo de Xenithium v0.5.0: los expertos enrutados se empaquetan con `auto_round:auto_gptq` en int4 g128 simetrico y se ajustan con el objetivo W4A8 SwiGLU SignSGD de Xenithium (`autoround.hpp`). La tabla PLE de n-gramas se puede emitir en `ple-int4` (reduce la tabla de 19,7 GiB a 10,7 GiB) o `ple-int8` (compatible con Xenithium y B-Line). Opcionalmente, `--gdn4` genera `gdn-w4.safetensors` con las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas de atencion lineal cuantizadas, manteniendo el tronco BF16 original. Tambien incluye mapeo automatico del esquema `agnes_moe` (48 capas) al esquema `qwen4_moe` de Xenithium.

## Capacidades

- Cuantizacion AutoRound W4A16/W4A8 de modelos MoE de 256 expertos sin necesidad de datasets de calibracion de texto.
- Calibracion router-aligned por experto para evitar expertos infraentrenados.
- Streaming capa por capa: descarga shards, cuantiza en GPU, sube a Hugging Face y limpia el espacio temporal.
- Reanudacion automatica: omite cualquier `.safetensors` ya presente en el destino.
- Emision de tabla PLE en int4 o int8 segun el motor destino (Xenithium v0.5.0+ o B-Line).
- Generacion opcional de pesos GDN int4 (`--gdn4`) para atencion lineal.
- Mapeo automatico de configuracion `agnes_moe` a `qwen4_moe`.
- Ejecucion por etapas seleccionables: `check`, `ple`, `trunk`, `gdn4`, `experts`, `readme` o `all`.

## Casos de uso

- **Cuantizar Qwen4-35B-A3B para motores Xenithium/B-Line**: ejecutar `python3 bake_xenithium.py --src-repo ... --dst-repo ... --create-repo --ple int4 --iters 200` produce un checkpoint listo para cargar en Xenithium v0.5.0+ con la tabla PLE reducida a 10,7 GiB.
- **Despliegue en Intel Arc Pro B60 (24 GiB)**: con `--ple int4 --gdn4` se pueden ajustar modelos de 48 capas como `Agnes-3.1-Flash` dentro de una unica Arc Pro B60, ahorrando unos 0,5 GiB de VRAM gracias a los pesos GDN int4.
- **Cuantizacion en Google Colab**: el modo streaming permite cuantizar modelos de decenas de miles de millones de parametros en una T4/L4/A100 sin disponer de mas de 150 GB de disco local.
- **Pipelines de CI/CD de cuantizacion**: el modo `--local-only` con `--work-dir` y la reanudacion automatica permiten integrar la cuantizacion como etapa reproducible en un flujo de publicacion de checkpoints.
- **Generacion de variantes compatibles con B-Line**: usar `--ple int8` para obtener un checkpoint compatible simultaneamente con Xenithium y B-Line.
- **Cuantizacion selectiva por etapa**: con `--stage experts` o `--stage gdn4` se puede rehacer solo una parte del pipeline sin repetir las etapas ya completadas.
- **Ajuste de throughput en GPU de gama alta**: incrementar `--batch-experts` a 32 en L4/A100 reduce el tiempo total de cuantizacion de los 256 expertos por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento reportada por la model card es la reduccion del MSE de salida de los expertos enrutados, entre un 75 % y un 85 % respecto a RTN, gracias a la calibracion router-aligned.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo cuantizado: no disponible en la model card; depende del modelo fuente. Se cita que `Agnes-3.1-Flash` con `--ple int4` y `--gdn4` cabe en una Arc Pro B60 de 24 GiB.
- GPU recomendadas para cuantizacion: Google Colab T4, L4 o A100; cualquier GPU CUDA con al menos 12 GB de VRAM.
- GPU objetivo de inferencia: Intel Arc Pro B60, B65 y B70 (24 GiB o superior).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el requisito minimo citado de 12 GB de VRAM para cuantizar es compatible con tarjetas como RTX 3060 12 GB o RTX 4070 Super.
- Opciones de despliegue: motores Xenithium (v0.5.0+) y B-Line, con soporte para `--gdn-w4 int4` en Xenithium v0.5.0+. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Herramienta | Enfoque | Formatos de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| DylpickleResearch/xenithium-autoround | AutoRound W4A16/W4A8 con calibracion router-aligned y streaming a HF | safetensors para Xenithium y B-Line; PLE int4/int8; GDN int4 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| AutoRound estandar (Intel) | Cuantizacion Post-Training W4A16/W4A8 con calibracion sobre datasets de texto | safetensors, formatos AutoGPTQ/AutoRound | Apache-2.0 | Ampliamente disponible |
| GPTQ | Cuantizacion post-entrenamiento int4/int8 con calibracion de texto | safetensors, AutoGPTQ | Apache-2.0 en la implementacion de referencia | Ampliamente disponible |
| AWQ | Cuantizacion W4A16 con busqueda de escalas sensibles a activaciones | safetensors, GGUF | Apache-2.0 en la implementacion de referencia | Ampliamente disponible |

## Limitaciones y advertencias

- El repositorio es una herramienta de cuantizacion, no un modelo listo para usar; no contiene pesos.
- La calibracion es sintetica (data-free) y no se acompanan metricas de calidad downstream verificadas mediante benchmarks publicos.
- Los motores destino (Xenithium y B-Line) y el hardware objetivo (Intel Arc) son nichos; no hay ruta documentada a vLLM, llama.cpp, Ollama o TGI.
- La compatibilidad con `ple-int4` requiere Xenithium v0.5.0 o superior; con versiones anteriores hay que usar `ple-int8`.
- El mapeo `agnes_moe` -> `qwen4_moe` se aplica de forma automatica pero no se documentan posibles perdidas de fidelidad en modelos Agnes fuera de `Agnes-3.1-Flash`.
- La herramienta descarga shards desde Hugging Face y requiere un token con permiso de escritura para el modo de subida; en entornos restringidos debe usarse `--local-only`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del pipeline.
- La licencia Apache-2.0 figura en la model card, pero el campo de licencia del Hub aparece como no disponible; conviene verificarlo antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DylpickleResearch/xenithium-autoround
- Motor Xenithium: https://github.com/Niluthon/Xenithium
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Perfil del autor: https://huggingface.co/DylpickleResearch
