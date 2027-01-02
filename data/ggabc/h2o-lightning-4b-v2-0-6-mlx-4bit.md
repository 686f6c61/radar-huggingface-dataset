# Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit

## Resumen

`Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit` es una conversion a 4 bits en formato MLX del modelo `h2oai/h2o-lightning-4b` en su version v2.0.6, publicada por el usuario Ggabc. No se trata de un modelo nuevo, sino de una cuantizacion offline orientada a Apple Silicon que combina cuantizacion afina de 4 bits (`bits=4`, `group_size=64`) con una cuantizacion hibrida de activaciones AWQ sobre las 32 capas del backbone lingüistico (24 capas `GatedDeltaNet` de atencion lineal y 8 capas de atencion completa), mientras que la torre de vision se conserva en `bfloat16`.

El modelo subyacente es un modelo de decision tipado ("decision model") afinado sobre `Qwen/Qwen3.5-4B` por H2O.ai, que en lugar de generar texto libre evalua la probabilidad de log-probabilidad del siguiente token sobre un conjunto de 255 etiquetas de opcion entrenadas. El pipeline declarado es `image-text-to-text`, de modo que admite tanto decisiones de texto como decisiones multimodales con imagenes y localizacion de cajas delimitadoras.

Su relevancia ahora radica en que permite ejecutar un modelo de 4B de parametros con capacidades multimodales en equipos Apple Silicon de forma local y sin conexion, con un peso de 3,03 GB en safetensors (el tamano total del repositorio es de 6,1 GB) y con la licencia Apache-2.0 de sus origenes. Es el checkpoint por defecto para Apple Silicon del proyecto OpenDecision (variantes `lightning` y `lightning_vision`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas GatedDeltaNet (atencion lineal) + 8 capas de atencion completa, con bloques SwiGLU; deriva de Qwen3.5-4B |
| Parametros totales | No disponible (el tag de parametros es "4b" en el identificador, sin verificar; la model card no detalla el recuento) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine (bits=4, group_size=64) con AWQ hibrida; torre de vision en bfloat16 |
| Idiomas soportados | No disponible (se mencionan 24 sondas multilingües/codigo/emoji verificadas en el tokenizer, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 3.034.301.568 bytes de pesos, repositorio de 6,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una variante hibrida de transformer que alterna 24 capas de atencion lineal recurrente `GatedDeltaNet` con 8 capas de atencion completa bidireccional, e incluye bloques `SwiGLU` en las capas de alimentacion. La conversion aplica cuantizacion afina a 4 bits con `group_size=64` sobre todas las capas del backbone (`language_model.*`), despues de plegar escalas de canal exactas, y emplea una cuantizacion hibrida con reconocimiento de activaciones (AWQ) distribuida en 128 grupos. La torre de vision (`vision_tower.*`) se mantiene en `bfloat16` para no degradar las decisiones sobre imagenes ni la localizacion de cajas delimitadoras.

El modelo base `h2oai/h2o-lightning-4b` v2.0.6 (commit `16910602afefc1ac381cc2a2e6f4fd51856b8ac4`) fue afinado por H2O.ai sobre `Qwen/Qwen3.5-4B` (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) bajo el contrato "Cygnet": `enable_thinking=False`, prefill de asistente vacio, capas de atencion completa bidireccionales combinadas con la recurrencia causal de `GatedDeltaNet`, y una lectura de log-probabilidad del siguiente token sobre las 255 etiquetas de opcion entrenadas. El tokenizer se conserva tal cual del upstream (`tokenizer.json` con hash `5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42`), verificado contra 24 sondas y contra las 255 etiquetas `wide_labels` de `serve_config.json`. La cuantizacion se realizo con `mlx-vlm 0.7.12`, es independiente y no esta afiliada a H2O.ai.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Modelo de decision tipado: clasifica eligiendo entre 255 etiquetas de opcion entrenadas mediante lectura de log-probabilidad del siguiente token, en lugar de generar texto libre.
- Decision multimodal: admite entrada de imagen y texto (`image-text-to-text`), con capacidad de localizacion de cajas delimitadoras.
- Decodificacion de texto con `mlx-lm` (decisiones de texto y prefill de dos vias de atencion completa) y con `mlx-vlm` (decisiones multimodales).
- Razonamiento sin modo thinking: el contrato Cygnet fija `enable_thinking=False` y prefill de asistente vacio.
- Recuperacion `GatedDeltaNet` causal combinada con atencion completa bidireccional.
- Compatibilidad verificada del tokenizer con entradas multilingües, de codigo y con emojis (24 sondas de contrato).
- Ejecucion local y sin conexion en Apple Silicon.
- No se documenta soporte de tool calling, agentes, audio ni otras modalidades distintas de imagen-texto.

## Casos de uso

- Enrutamiento y clasificacion de decisiones en aplicaciones locales: el modelo evalua la log-probabilidad sobre 255 etiquetas predefinidas para elegir la accion, categoria o etiqueta optima ante una peticion, con toda la inferencia en el dispositivo.
- Control de calidad visual: dado un par imagen-texto, usa la torre de vision en `bfloat16` para decidir si una imagen cumple un criterio y localizar las regiones relevantes mediante cajas delimitadoras, por ejemplo en revision de capturas o documentos escaneados en escritorio macOS.
- Automatizacion de flujos de trabajo en Apple Silicon: al ser el checkpoint por defecto del proyecto OpenDecision (`lightning` y `lightning_vision`), sirve como componente de decision en un pipeline local de agentes o asistentes sin dependencia de la nube.
- Calibracion de decisiones con log-probabilidades: el readout sobre 255 opciones expone probabilidades, lo que permite fijar umbrales de confianza y enrutar los casos dudosos a un modelo mayor o a revision humana.
- Prototipado rapido de clasificadores multimodales: al combinar texto e imagen en 3,03 GB de pesos, permite iterar sobre tareas de decision sin necesidad de un servidor GPU.
- Clasificacion sensible a contexto multilingüe o con codigo y emojis: las sondas del tokenizer verifican entradas multilingües, de codigo y emojis, lo que lo hace adecuado para clasificar mensajes reales de usuarios con mezcla de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `jevbench` en sus etiquetas, pero no aporta cifras.

## Requisitos de hardware

- El repositorio contiene 3,03 GB de pesos safetensors (6,1 GB de repositorio completo), por lo que la inferencia a 4 bits requiere aproximadamente 3,5-4 GB de memoria unificada para los pesos mas el overhead de activaciones y KV.
- Pensado para Apple Silicon (biblioteca `mlx`): Mac con chip M1/M2/M3/M4 con al menos 8 GB de memoria unificada; 16 GB o mas recomendables para trabajo multimodal con imagenes de mayor resolucion. No se documenta soporte para GPU CUDA en esta version.
- Opciones de despliegue: `mlx-lm` para decisiones de texto y `mlx-vlm 0.7.12` o superior para decisiones multimodales; integracion en OpenDecision mediante su configuracion `serve_config.json`.
- Seguridad en el despliegue: pesos en safetensors mas configuracion JSON/Jinja, sin ficheros Python, compatible con `trust_remote_code=False`.
- No se documentan latencias ni throughput estimados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit` (este) | "4b" sin verificar | No disponible | imagen-texto | Apache-2.0 | safetensors MLX 4-bit | Conversion AWQ-MLX para Apple Silicon |
| `h2oai/h2o-lightning-4b` v2.0.6 | "4b" sin verificar | No disponible | imagen-texto | Apache-2.0 | No disponible en esta ficha | Checkpoint upstream, pesos completos |
| `Qwen/Qwen3.5-4B` | "4B" en identificador | No disponible | No disponible en esta ficha | Apache-2.0 | No disponible | Base original, sin afinar para decisiones |

La comparativa se limita a los tres modelos mencionados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Es un modelo de decision, no de generacion libre: el contrato fija `enable_thinking=False` y prefill de asistente vacio, y la salida se lee sobre un conjunto cerrado de 255 etiquetas. No debe usarse como asistente conversacional general.
- La cuantizacion a 4 bits puede degradar ligeramente la precision de calibracion respecto al upstream en `h2oai/h2o-lightning-4b`; las diferencias concretas no estan documentadas.
- La torre de vision se mantiene en `bfloat16` mientras el backbone es 4-bit; el coste de memoria de la parte visual es proporcional a la resolucion de entrada.
- El numero de parametros activos y el contexto maximo no estan verificados en la informacion disponible; no deben inferirse del tag "4b".
- El modelo esta orientado a Apple Silicon (MLX); no hay version CUDA incluida ni instrucciones para llama.cpp, vLLM, TGI u Ollama.
- Riesgo de alucinacion y sesgos: no hay estudio publicado en la informacion disponible; al ser un modelo de clasificacion sobre etiquetas entrenadas, las decisiones fuera de esa distribucion pueden ser poco fiables.
- La cuantizacion es independiente de H2O.ai; a pesar de la licencia Apache-2.0, se deben conservar las licencias y avisos upstream (`LICENSE`, `LICENSE-APACHE-2.0`, `LICENSE-cygnet`, `LICENSE-flexdm`, `LICENSE-wcole3` y `NOTICE`).
- Las entradas multilingües se han verificado solo a nivel de tokenizer (24 sondas), no de calidad de decision en cada idioma; no hay lista de idiomas soportados.
- Popularidad muy baja (48 descargas, 1 like) y creado el 30 de diciembre de 2026; no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit
- Modelo upstream H2O-Lightning-4B v2.0.6: https://huggingface.co/h2oai/h2o-lightning-4b/tree/16910602afefc1ac381cc2a2e6f4fd51856b8ac4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio OpenDecision: https://github.com/GuilhermeBianeck/OpenDecision
