# freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2

## Resumen
Muse-Glimmer-1.5-30B-iq4r-v4-df2 es una conversión cuantizada independiente del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario freqmodn en Hugging Face. El repositorio no es una versión oficial de Meta, sino un contenedor nativo de Radiance (`.rad`) que empaqueta el modelo base junto con su drafter DFlash2 para decodificación especulativa, cuantizado con la receta IQ4R-V4 de Radiance y calibrado con un corpus renderizado por el propio Muse Glimmer 1.5.

El modelo conserva la arquitectura `museglimmer` del original: 52 capas de tronco, dimensión oculta de 6656, 32 cabezas de atención y 2 cabezas KV, con una contexto de entrenamiento de 1M tokens y una torre de visión en BF16. El pipeline declarado es `image-text-to-text`, aunque la verificación realizada por el autor solo cubrió entradas de texto.

Es relevante para desarrolladores que necesiten desplegar un modelo multimodal de 30B en una única GPU de consumo o profesional de 32 GB (concretamente, el autor lo prueba en una AMD Radeon AI PRO R9700) con decodificación especulativa integrada. El contenedor ocupa 24,40 GiB en disco, con 1261 pesos: 395 cuantizados y 866 retenidos en su forma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` (transformer con torre de visión BF16 y drafter DFlash2) |
| Parametros totales | 30B (según nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M en entrenamiento; configurado a 131.072 tokens en el servicio de ejemplo |
| Tipos de cuantizacion | IQ4R-V4 de Radiance: tronco con rotación Hadamard FWHT-128 y códigos trellis TCQ 16-bit (`i8a8h`); U4/U5 trellis por tensor; GPTQ-fit en MLP con Hessians; DFlash2 con U4/U3 trellis |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` de Radiance (`muse-glimmer-1.5-30b-iq4r-v4-df2.rad`, 26.207.633.408 bytes) |

## Arquitectura y entrenamiento
El contenedor mantiene la arquitectura original de Muse Glimmer 1.5: 52 capas de tronco, dimensión oculta 6656, 32 cabezas de atención, 2 cabezas KV, contexto de entrenamiento de 1M tokens y torre de visión en BF16. Sobre el modelo base se integra el drafter DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`), que permite decodificación especulativa adaptativa con hasta 30/35 borradores aceptados en la prueba de chat realizada.

La cuantización se realizó con `rad-convert` de Radiance 2.9.0 usando la receta `museglimmer-30b-iq4r-v4.recipe`. El tronco emplea rotación Hadamard FWHT-128 y códigos trellis TCQ de 16 bits: `attn_q`, `attn_k`, `attn_v` y `attn_gate` en U4 trellis (`tcq_rows=1024` para Q y `128` para K/V), `attn_output` en U5 con `group=128` y escala dinámica, y `ffn_gate_up` y `ffn_down` en U4 con ajuste GPTQ contra Hessians de calibración (`tcq_order=1`). Las proyecciones de atención recurrieron al redondeo nearest-round sin calibración, ya que no se registraron Hessians para esas capas. El drafter DFlash2 usa U4 trellis en `dflash.fc` y proyecciones de atención, y U3 en las proyecciones MLP de `dflash.blk.*`. Se mantienen en su forma original la cabeza de salida, embeddings, normas, torre de visión, selector, codebooks y pesos de convolución.

El corpus de calibración fue `Muse-Glimmer-1.5-30B-calibration-v6.txt` de `bartowski/Muse-Glimmer-1.5-30B-GGUF`: 341.624 tokens divididos en 195 documentos, con 137 conversaciones de tool/reasoning de `interstellarninja/hermes_reasoning_tool_use` más extractos de prosa. Se registraron Hessians de entrada de MLP para las 52 capas (104 pesos) sin avisos de calibración faltante. Se construyó un corpus extendido de 2.542.293 tokens (Bartowski v6 + Ultrachat-200k + Magicoder-OSS-Instruct-75K + MetaMathQA) que finalmente no se utilizó.

## Capacidades
- Generación de texto y chat multi-turno mediante `/v1/chat/completions` con plantilla Jinja adaptada.
- Razonamiento aritmético básico verificado en pruebas smoke (por ejemplo, `17*23` devolviendo `391`).
- Decodificación especulativa adaptativa mediante el drafter DFlash2 integrado en el contenedor.
- Generación de código: el autor indica que, probado con Pi, "parece funcionar", aunque algunas ediciones de archivo requieren repetirse porque la primera aplicación produce un texto antiguo incorrecto.
- Capacidad multimodal anunciada (image-text-to-text: texto, imagen y vídeo), aunque no ejercitada en las pruebas del autor.
- Tool calling y modo razonamiento: presentes en el modelo base según las tags y la calibración con `hermes_reasoning_tool_use`, pero sin verificación documentada específica en esta conversión.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso
- Despliegue en una única GPU de 32 GB para asistentes de chat autoalojados: el contenedor carga 24,25 GiB de pesos y deja unos 7 GiB de margen, suficiente para KV cache cuantizada i8 y contexto largo.
- Edición de código asistida en IDE o agente local: el modelo soporta generación de código y el autor lo ha probado con Pi; conviene diseñar reintentos en las operaciones de edición de archivo por el problema de old-text.
- Generación a alta velocidad en entornos con VRAM limitada: en la verificación se obtuvieron 93,8 tok/s en `/v1/completions` y 148,7 tok/s en chat con DFlash2 aceptando 30/35 borradores.
- Prellenado de prompts largos: con un prellenado de hasta 3500 tok/s y contexto configurado de 131.072 tokens, es adecuado para tareas de resumen o análisis de documentos extensos en una sola tarjeta.
- Evaluación experimental de decodificación especulativa: al empaquetar DFlash2 dentro del mismo contenedor `.rad`, sirve como base para medir prestaciones de speculative decoding sin montar dos modelos separados.
- Investigación con modelos multimodales de código abierto y licencia Apache-2.0: el pipeline image-text-to-text y la torre de visión permiten experimentar con entradas visuales, aunque esas entradas no estén verificadas en este contenedor.
- Servicio mediante API compatible OpenAI: los endpoints `/v1/completions` y `/v1/chat/completions` de Radiance permiten integrarse como backend en aplicaciones que ya consumen esa interfaz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, KL frente a BF16, perplejidad) en la información disponible para este contenedor.

Sí existen métricas de las pruebas smoke realizadas por el autor en una AMD Radeon AI PRO R9700 (32 GB), Radiance 2.9.0, `tp: 1`, `kv-cache-dtype: i8`, `max-model-len: 131072`:

| Prueba | Resultado | Notas |
|---|---|---|
| Carga de pesos | 24,25 GiB en una tarjeta | ~7 GiB de margen |
| `/v1/completions`, 16 tokens | 93,8 tok/s decode | Continuación correcta |
| `/v1/chat/completions` (`17*23`) | 391 en 37 tokens, 148,7 tok/s | DFlash2 aceptó 30/35 borradores |
| Decode típico declarado | ~75 tok/s | Con 100 ktok de KV cache |
| Prellenado | ~3500 tok/s | — |

No se ha realizado comparación con el modelo BF16 en KL, perplejidad ni suites de tareas.

## Requisitos de hardware
- VRAM estimada: ~24,25 GiB para los pesos del contenedor `.rad`; añadir la memoria de KV cache (i8 en la configuración de ejemplo) y buffers de ejecución.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB) es la plataforma de referencia probada; el autor indica que está pensada para ejecutarse en una tarjeta de 32 GB.
- Cabe en GPU de consumo de gama alta con 24-32 GB de VRAM, ya que el contenedor ocupa 24,40 GiB en disco; en una tarjeta de 24 GB exactos el margen para KV cache sería insuficiente para contextos largos.
- Despliegue: Radiance 2.9.0 mediante `radiance --config radiance-iq4r-v4.yaml`. No se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI); el formato `.rad` es específico de Radiance.
- Latencia y throughput: ~93,8 tok/s en completions y 148,7 tok/s en chat con DFlash2 activo; ~75 tok/s de decode y ~3500 tok/s de prellenado según el autor, con 100 ktok de KV cache.
- Requiere `override-chat-template` con `muse15.jinja` de `Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance` para que `/v1/chat/completions` funcione en Radiance 2.9.0; sin ese override devuelve 501.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2 | 30B | 1M entrenamiento, 131072 en servicio | `.rad` / Radiance | Apache-2.0 | Conversión independiente cuantizada con DFlash2 integrado |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | 1M | Pesos originales (no especificados en la información) | Apache-2.0 | Modelo oficial de Meta; sin cuantizar; previsiblemente BF16 |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No detallado | No disponible | No disponible | Apache-2.0 | Drafter DFlash2 oficial de Meta |
| Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance | 30B | No disponible en la información | `.rad` / Radiance | Apache-2.0 | Conversión Radiance con receta U5 y DFlash2; aporta la plantilla de chat adaptada |
| gostar77/muse-glimmer-30b-iq4r-v4-radiance | 30B | No disponible en la información | `.rad` / Radiance | No especificada | Origen de la receta IQ4R-V4 empleada en esta conversión |

## Limitaciones y advertencias
- No es una publicación oficial de Meta; es una conversión independiente con controles de verificación limitados (solo smoke tests de texto).
- No se ha medido el impacto de la cuantización IQ4R-V4 frente al modelo BF16: no hay KL, perplejidad ni comparativa de tareas.
- Las capas de atención se cuantizaron sin calibración (nearest-round), y el drafter DFlash2 tampoco usó Hessians, lo que puede introducir degradación adicional en esos tensores.
- La plantilla de chat original de Meta no compila en Radiance 2.9.0; sin el override `muse15.jinja` el endpoint de chat devuelve 501, aunque `/v1/completions` sigue funcionando.
- El contenedor anuncia entradas de imagen y vídeo, pero no se ejercitaron en las pruebas; el rendimiento multimodal es desconocido.
- En edición de código, algunas operaciones requieren repetirse porque la primera aplicación produce un texto antiguo incorrecto.
- Riesgo de alucinación inherente a modelos de lenguaje de 30B cuantizados a 4 bits; sin evaluación de fiabilidad en producción.
- Sesgos conocidos y cobertura de idiomas no documentados; el repositorio declara idiomas como "no disponibles".
- Licencia Apache-2.0 en el repositorio, heredada del modelo base; verificar el cumplimiento de las condiciones de los corpus de calibración (Apache-2.0 en `hermes_reasoning_tool_use` y `bartowski/Muse-Glimmer-1.5-30B-GGUF`).
- El procedimiento de conversión requirió compilar localmente `libquant.so` con OpenBLAS, lo que afecta al proceso de reproducción aunque no a la definición de la cuantización.
- Descargas registradas: 0; el repositorio es reciente (creado el 2026-12-19) y tiene 2 likes, por lo que no hay validación comunitaria extendida.

## Enlaces
- [Repositorio Hugging Face](https://huggingface.co/freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Modelo base asistente: meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant)
- [bartowski/Muse-Glimmer-1.5-30B-GGUF (origen del corpus de calibración)](https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF)
- [interstellarninja/hermes_reasoning_tool_use (corpus de calibración)](https://huggingface.co/datasets/interstellarninja/hermes_reasoning_tool_use)
- [Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance (plantilla de chat adaptada)](https://huggingface.co/Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance)
- [gostar77/muse-glimmer-30b-iq4r-v4-radiance (origen de la receta)](https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-v4-radiance)
- [Danielkgr/Muse (referencia citada para el ajuste de plantilla)](https://huggingface.co/Danielkgr/Mu)
