# gpustack/Swift-Qwen4-35B-A3B-MLX-5bit-dynamic

## Resumen

Swift-Qwen4-35B-A3B-MLX-5bit-dynamic es una cuantizacion dinamica de precision mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por gpustack. Se trata de un modelo multimodal de arquitectura MoE (etiquetada qwen4_moe) con torre de vision, preparado para ejecutarse en Apple Silicon mediante MLX y orientado a inferencia con Genie, el motor de gpustack para macOS.

La cuantizacion combina capas en 5 bits (Q5G64) con modulos criticos elevados a 8 bits (Q8G64, 526 overrides) y mantiene en BF16 la torre de vision, las normas, los routers MoE y los parametros SSM/conv1d (A_log, dt_bias, conv1d). Ademas, integra bajo `speculator/` el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa. El resultado ocupa aproximadamente 37,39 GiB de pesos repartidos en 33 shards.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de la familia Qwen4 en hardware de consumo de Apple con un equilibrio entre precision y huella de memoria, manteniendo intacta la parte de vision y añadiendo aceleracion especulativa sin infraestructura adicional. La licencia es Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con torre de vision; componentes SSM/conv1d presentes (A_log, dt_bias, conv1d) |
| Parametros totales | 35B indicados en el nombre; recuento de parametros sin verificar |
| Parametros activos | A3B indicado en el nombre (~3B activos, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit dynamic (preset q5-dynamic): affine, group_size=64, metodo rtn; Q8G64 en 526 overrides; BF16 preservado en vision tower, normas, routers MoE, A_log, dt_bias y conv1d |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (64-byte header-aligned), 33 shards, ~37,39 GiB |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, una variante de la familia Qwen4 con arquitectura MoE y capacidades multimodales (pipeline image-text-to-text). La model card menciona componentes propios de modelos hibridos o con atencion lineal: parametros `input_mix_weight_down` y `input_mix_weight_up`, `in_proj_a`, `in_proj_b`, `A_log`, `dt_bias` y `conv1d`, ademas de routers MoE (`mlp.gate`). No se dispone de informacion sobre el número de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta publicacion es la cuantizacion: todas las proyecciones cuantizadas usan el empaquetado affine estandar de MLX con group_size=64 y metodo RTN, con overrides por modulo definidos en `config.json`. Las capas mas sensibles (lm_head, embed_tokens, input_mix_weight_*, in_proj_a/b y 14 tipos de modulo adicionales) se mantienen en 8 bits, mientras que la torre de vision, las normas y los routers se conservan integros en BF16. Se incluye ademas el drafter Dflash2 para decodificacion especulativa, que Genie carga automaticamente. La model card indica que el modelo esta afinado para esfuerzo de razonamiento `xhigh` y `high`, con un template de chat que usa `high` por defecto.

## Capacidades

- Generacion de texto conversacional en formato chat via API compatible con OpenAI.
- Razonamiento de multiples pasos con niveles de esfuerzo configurables (`low`, `high`, `xhigh`), recomendandose `xhigh` para tareas STEM.
- Procesamiento de imagenes (image-text-to-text) mediante la torre de vision conservada en BF16.
- Generacion de codigo, con temperatura recomendada de 0,6 a 1,0.
- Decodificacion especulativa integrada mediante el drafter Dflash2 incluido en `speculator/`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking con etiquetas think implicito en el template de chat y en el parametro reasoning_effort.

## Casos de uso

- Asistente de codigo local en Mac: ejecutar el modelo con Genie en un Mac con Apple Silicon para generar y revisar codigo sin enviar datos a servicios externos, aprovechando la cuantizacion de 5/8 bits y la decodificacion especulativa para reducir latencia.
- Analisis de documentos con imagenes: extraer informacion de capturas, diagramas o recibos combinando la torre de vision en BF16 con el razonamiento de multiples pasos del modelo de texto.
- Razonamiento STEM en escritorio: resolver problemas de matematicas, fisica o quimica con `reasoning_effort: xhigh`, que la model card indica como la configuracion recomendada y evita la caida de precision observada en `low`.
- Servidor local compatible con OpenAI: exponer el modelo con `genie serve` en `127.0.0.1:8080` y consumirlo desde herramientas de desarrollo o scripts que ya hablan el protocolo de chat completions.
- Prototipado de agentes con decodificacion especulativa: usar el drafter Dflash2 empaquetado para acelerar generaciones largas en flujos iterativos sobre hardware de Apple con memoria unificada.
- Evaluacion comparativa de cuantizaciones: servir como referencia de precision mixta (Q5G64 base con overrides Q8G64 y BF16 en vision) frente a cuantizaciones uniformes para medir el impacto en calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un dato comparativo interno: en GPQA-Diamond, el modo `low` de Swift-Qwen4-35B-A3B cae 2,02 puntos porcentuales respecto al base Qwen4-35B-A3B, motivo por el que recomienda `xhigh` en cargas STEM.

## Requisitos de hardware

- Huella de memoria: ~37,39 GiB de pesos en 33 shards; al ejecutarse con Genie se añade el drafter Dflash2 y el contexto, con dimensionado automatico de UMA.
- Hardware objetivo: Mac con Apple Silicon; la model card indica compatibilidad con macOS 14.0+ y recomienda macOS 26.0+. Requiere Node.js 18+ para instalar Genie.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, el formato MLX esta pensado para Apple Silicon; no se detallan rutas de despliegue en CUDA.
- Opciones de despliegue: Genie (recomendado por el autor), via `genie serve`, `genie start`, `genie generate` o instalacion como `@gpustack/genie`; otros backends MLX como mlx-vlm aparecen en las etiquetas, sin instrucciones esplicitas.
- Latencia y throughput: no disponibles; la decodificacion especulativa con Dflash2 busca reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| gpustack/Swift-Qwen4-35B-A3B-MLX-5bit-dynamic | 35B MoE (A3B, sin verificar) | no disponible | MLX safetensors 5-bit dynamic | Apache 2.0 | Cuantizacion mixta con torre de vision en BF16 y drafter especulativo |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (A3B, sin verificar) | no disponible | pesos originales (no detallado) | Apache 2.0 | Modelo base del que deriva esta cuantizacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B MoE (A3B, sin verificar) | no disponible | no disponible | Apache 2.0 | Drafter especulativo incluido bajo `speculator/` |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; la model card advierte de bucles largos de razonamiento en modo `xhigh` con decodificacion greedy (temperatura 0) ante prompts ambiguos.
- El recuento de parametros (35B totales, ~3B activos) procede del nombre del modelo y esta marcado como sin verificar en los metadatos.
- Los datos de idiomas soportados y longitud de contexto no estan publicados en la ficha; conviene consultarlos en el modelo base antes de usarlo en produccion multilingue.
- En GPQA-Diamond, el modo `low` pierde 2,02 puntos porcentuales frente al base Qwen4-35B-A3B; evitar `low` en tareas cientificas o matematicas.
- La cuantizacion de 5 bits con overrides de 8 bits puede introducir perdidas de calidad no medidas publicamente; no hay benchmarks de la version cuantizada.
- Restriccion de plataforma: el formato MLX y Genie estan orientados a Apple Silicon con macOS 14.0+; no hay soporte documentado para GPU NVIDIA.
- Licencia Apache 2.0 permisiva para uso comercial, consultando el LICENSE del modelo base enlazado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/Swift-Qwen4-35B-A3B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Genie: https://github.com/gpustack/genie
- Paquete npm de Genie: `@gpustack/genie`
