# alexpro100/Qwen3.8-Flash-Next-Avalon-UD-IQ3XXS

## Resumen

Qwen3.8-Flash-Next-Avalon-UD-IQ3XXS es una cuantizacion GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario alexpro100. No se trata de un modelo entrenado desde cero, sino de un reempaquetado del cuantizado dinamico Unsloth UD-IQ3_XXS en el formato de expertos empaquetados de Avalon, un runtime de inferencia orientado a modelos MoE. El objetivo es que Avalon pueda cargar cada experto en la cache de GPU mediante una copia contigua, reduciendo la sobrecarga de gestion de los 512 expertos enrutados del modelo.

El modelo subyacente, Qwen3.8-Flash-Next, es un transformer de tipo mezcla de expertos (MoE) con 48 capas, 512 expertos enrutados y 10 expertos activos por token, identificado en GGUF con la arquitectura `qwen4exp`. El dato real de parametros en safetensors es de 106.446.562.176 (aproximadamente 106,4 mil millones), aunque el repo GGUF ocupa 83,6 GB y el conjunto principal de shards ronda los 78 GB.

Su relevancia es practica: permite ejecutar un modelo MoE de gran tamano en hardware mas modesto gracias a la cuantizacion IQ3_XXS, y ademas ofrece una comparacion de divergencia KL frente a otras variantes cuantizadas (Avalon IQ3_KS y el UD original), lo que resulta util para evaluar la perdida de calidad introducida por el reempaquetado. La licencia es qwen-community-1.0, con implicaciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, 512 expertos enrutados |
| Parametros totales | 106.446.562.176 (aprox. 106,4 mil millones) |
| Parametros activos | 10 expertos activos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS dinamica (Unsloth UD), reempaquetada en layout Avalon |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | GGUF (4 shards principales) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 512 expertos enrutados y 10 expertos activos por token, segun la model card del reempaquetado. La innovacion de esta publicacion no esta en el entrenamiento, sino en el formato: cada capa MoE se almacena como `blk.N.ffn_exps_packed` junto con metadatos `avalon.experts_packed.blk.N`, de modo que el runtime Avalon puede volcar un experto completo en la cache de GPU con una copia contigua. Los tensores densos y no pertenecientes a expertos se copian sin modificar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card solo describe el proceso de conversion y cuantizacion. El cuantizado de origen es el Unsloth UD-IQ3_XXS, y los tipos de cuantizacion por experto se mantienen segun las elecciones dinamicas de Unsloth; no es el hibrido IQ3_KS publicado por Avalon. El proceso de construccion requiere el directorio GGUF de origen, un checkout de Avalon con `gguf-py` y Python con NumPy, ejecutando `make_avalon_quant.sh`.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation`.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8-Flash-Next (no detallado en la model card del reempaquetado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamano en hardware limitado: la cuantizacion IQ3_XXS reduce el peso a unos 78 GB en los shards principales, lo que permite servir el modelo en configuraciones con menos VRAM que un BF16 completo.
- Inferencia con runtime Avalon: el layout de expertos empaquetados esta disenado para que Avalon cargue cada experto en la cache de GPU con una copia contigua, lo que resulta adecuado para escenarios donde la gestion eficiente de expertos es el cuello de botella.
- Evaluacion de calidad de cuantizacion: la model card incluye comparaciones de divergencia KL y perplejidad frente a otras variantes, util para decidir que cuantizado usar en produccion.
- Experimentacion e investigacion: al ser un reempaquetado con scripts de construccion reproducibles (`make_avalon_quant.sh`), sirve para estudiar el impacto del empaquetado de expertos en el comportamiento del modelo.
- Servicio de generacion de texto conversacional: el pipeline declarado es `text-generation` y los tags incluyen `conversational`, por lo que encaja en aplicaciones de chat.
- Prototipado local con llama.cpp u otros runtimes compatibles con GGUF: el formato estandar permite cargar los shards en herramientas que soporten GGUF, aunque el layout empaquetado de Avalon puede requerir su runtime especifico.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de divergencia KL y perplejidad medidas con `llama-perplexity` de Avalon (`--fit on`, `CTX=2048`, `N_CHUNKS=1`, `-fa on`, `-ctk q8_0 -ctv q8_0`) sobre un corpus mixto publico de texto y codigo.

| Comparacion (target vs base) | KLD media ± | KLD mediana | KLD maxima | Mismo top p | Ratio PPL |
|---|---:|---:|---:|---:|---:|
| `ud_packed` vs `iq3ks` | 0.116550 ± 0.011053 | 0.000161 | 3.556564 | 91.984% ± 0.849% | 0.981176 ± 0.017759 |
| `ud_source` vs `iq3ks` | 0.117610 ± 0.010860 | 0.000160 | 2.951926 | 91.789% ± 0.859% | 0.980564 ± 0.018012 |
| `iq3ks` vs `ud_packed` | 0.125025 ± 0.011287 | 0.000194 | 2.797482 | 91.789% ± 0.859% | 1.019378 ± 0.018538 |
| `ud_source` vs `ud_packed` | 0.004813 ± 0.000711 | 0.000023 | 0.448491 | 98.240% ± 0.411% | 0.998789 ± 0.003862 |
| `iq3ks` vs `ud_source` | 0.121778 ± 0.010942 | 0.000231 | 3.019145 | 92.082% ± 0.845% | 1.010839 ± 0.018316 |
| `ud_packed` vs `ud_source` | 0.005126 ± 0.000679 | 0.000018 | 0.474471 | 98.436% ± 0.388% | 1.003576 ± 0.003858 |

Perplejidad en el mismo corpus:

| Modelo | PPL |
|---|---:|
| `iq3ks` | 1.7354 ± 0.09009 |
| `ud_packed` | 1.7037 ± 0.08337 |
| `ud_source` | 1.7017 ± 0.08309 |

Interpretacion recogida en la model card: `ud_packed` queda muy cerca de `ud_source` (KLD media aproximada de 0,005), por lo que el empaquetado de expertos preserva el comportamiento dentro del ruido numerico del runtime. Ambas variantes UD difieren del IQ3_KS publicado (KLD media de 0,117 a 0,125). Se trata de KLD entre cuantizados, sin referencia BF16 completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el conjunto principal de shards ronda los 78 GB, por lo que se necesita un dispositivo o conjunto de GPU con capacidad cercana o superior a esa cifra para cargar todos los pesos.
- GPU recomendadas: no especificadas en la informacion disponible; por el volumen de pesos, configuraciones multi-GPU de clase A100/H100 son las mas plausibles, aunque no se confirma.
- Cabe en GPU de consumo: no disponible; el tamano del modelo hace improbable su ajuste completo en una unica GPU consumer.
- Opciones de despliegue: runtime Avalon (con soporte de expertos empaquetados) y `llama-perplexity` de Avalon para evaluacion; compatibilidad con llama.cpp, Ollama, vLLM o TGI no confirmada en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Avalon-UD-IQ3XXS (este) | 106,4 mil millones | no disponible | GGUF IQ3_XXS empaquetado Avalon | qwen-community-1.0 | Reempaquetado de Unsloth UD |
| Qwen3.8-Flash-Next-Avalon-GGUF (IQ3_KS) | mismo modelo base | no disponible | GGUF IQ3_KS | qwen-community-1.0 | Variante publicada por Avalon (`freriadoc`) |
| Unsloth Qwen3.8-Flash-Next-GGUF (UD-IQ3_XXS) | mismo modelo base | no disponible | GGUF UD-IQ3_XXS | qwen-community-1.0 | Cuantizado de origen |

Las tres variantes comparten el mismo modelo base y difieren en el esquema de cuantizacion y empaquetado. No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo nuevo: cualquier limitacion del modelo base Qwen3.8-Flash-Next se hereda.
- La cuantizacion IQ3_XXS introduce perdida de calidad respecto al BF16; la model card solo ofrece KLD entre cuantizados, sin referencia completa.
- El layout de expertos empaquetados es especifico de Avalon; puede no ser compatible con runtimes GGUF genericos sin adaptacion.
- La licencia qwen-community-1.0 impone condiciones para uso comercial; conviene revisar el enlace de licencia antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse esos aspectos.
- El repositorio incluye contenido generado con asistencia de IA (README, scripts y textos explicativos), segun advierte la propia model card.
- El modelo fue creado y actualizado el 29 de noviembre de 2026, con 733 descargas y 0 likes en el momento de la consulta; su adopcion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alexpro100/Qwen3.8-Flash-Next-Avalon-UD-IQ3XXS
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Variante Avalon GGUF: https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Repositorio Avalon: https://github.com/freriadoc/Avalon
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
