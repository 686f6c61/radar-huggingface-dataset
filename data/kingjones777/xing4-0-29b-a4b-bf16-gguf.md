# kingjones777/Xing4.0-29B-A4B-BF16-GGUF

## Resumen

Xing4.0-29B-A4B-BF16-GGUF es la conversion a formato GGUF en precision completa BF16 del modelo base XingChen-AGI/Xing4.0-29B-A4B, publicada por el usuario kingjones777. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 31.215 millones de parametros totales, de los cuales unos 4.000 millones se activan por token (denominacion A4B), y emplea una arquitectura DeepSeek2-style con atencion MLA (Multi-head Latent Attention), hyper-connections (`hc`) y una capa MTP (Multi-Token Prediction) en la posicion 40.

El archivo GGUF sirve como fuente de cuantizacion para los niveles ROCmFP4 publicados por el mismo autor, y es el punto de partida recomendado para re-cuantizar a otros formatos. Su relevancia tecnica radica en que demuestra la portabilidad de la arquitectura `xing4` a llama.cpp mediante un fork especifico, documentando dos fallos correctivos (epsilon de Sinkhorn en el denominador y transposicion de `comb^T` en `hc_expand`) que redujeron la perplejidad de 80,05 a 8,365 frente a una referencia Hugging Face de 8,425.

Al tratarse de una cuantizacion BF16 sin perdida apreciable, el archivo ocupa 62,45 GB y esta pensado para investigacion, evaluacion y generacion de cuantizaciones mas ligeras, no para despliegue directo en hardware de consumo. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE estilo DeepSeek2 con MLA, hyper-connections (`hc`) y capa MTP en la posicion 40; arquitectura `xing4` |
| Parametros totales | 31.215.031.088 (~29B nominales, 31,2B en metadatos) |
| Parametros activos | ~4B por token (denominacion A4B; dato exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16 bits/peso) en el archivo publicado; FP32 para routers, head draft, normas y escalas; niveles ROCmFP4 disponibles en otro repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 62.451.864.992 bytes) |

## Arquitectura y entrenamiento

La arquitectura combina atencion MLA de estilo DeepSeek2, hyper-connections y una capa de prediccion multi-token en la posicion 40 que no porta tensores `hc`. La distribucion de precision del GGUF mantiene BF16 para expertos, capa draft integrada, atencion, embeddings de entrada, head de salida, expertos compartidos y capas feed-forward, mientras que routers, normas y escalas se almacenan en FP32 (37 MB del total). El modelo base procede de XingChen-AGI/Xing4.0-29B-A4B; no se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF, DPO u otras tecnicas de alineacion.

La innovacion destacable de esta ficha es el proceso de conversion a GGUF para una arquitectura no soportada por llama.cpp upstream: requiere un fork que registre `xing4` en `conversion/xing4.py`. El autor documenta que dos errores en el primer port funcional producian salidas plausibles pero incorrectas sin emitir errores: un epsilon de Sinkhorn de 1e-6 sumado a entradas del orden de 1e-7, que actuaba como suelo de 5-17x, y la contraccion de `comb^T` en lugar de `comb` en `hc_expand`. Corregidos ambos, la perplejidad paso de 80,05 a 8,365 (32 chunks x 512, con `-ub 64 -ngl 99 -fit off`) frente a la referencia Hugging Face de 8,425. El autor advierte que la validacion por coincidencia de normas no es util y que debe validarse por perplejidad.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: capacidades plausibles por tipo de modelo, pero no verificadas en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: capa MTP (Multi-Token Prediction) integrada en la posicion 40, orientada a decodificacion especulativa o prediccion multi-token.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Evaluacion de perplejidad de la arquitectura `xing4`: el archivo sirve como referencia BF16 (8,365 frente a 8,425 de HF) para validar forks de llama.cpp y detectar regresiones en implementaciones de `hc` y MLA.
- Generacion de cuantizaciones derivadas: es la fuente oficial para producir los niveles ROCmFP4 del repo hermano y cualquier otro tier que el usuario desee crear con `convert_hf_to_gguf` o herramientas de cuantizacion.
- Desarrollo de forks de llama.cpp: permite reproducir y depurar la implementacion de `hc_expand`, Sinkhorn y la capa MTP sin depender de PyTorch.
- Investigacion sobre MoE con activacion dispersa (~4B activos de 31,2B): util para estudios de eficiencia computacional y de routing de expertos en entornos controlados.
- Medicion en hardware AMD (gfx1151, ROCm 7.2.4): el autor valido la conversion en AMD Strix Halo, por lo que es un banco de pruebas reproducible para port de arquitecturas innovadoras a ROCm.
- Benchmarking de precision: al mantener routers en FP32 y el resto en BF16, sirve como linea base para medir el impacto de cuantizaciones agresivas (4 bits) sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento publicado es la perplejidad de validacion:

| Metrica | Valor |
|---|---|
| Perplejidad (llama.cpp fork, 32 chunks x 512, `-ub 64 -ngl 99 -fit off`) | 8,365 |
| Perplejidad referencia Hugging Face | 8,425 |
| Perplejidad primer port con errores | 80,05 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,5 GB de pesos, mas overhead de KV cache y buffers de computo; con contexto largo puede superar los 70-80 GB.
- GPU recomendadas: A100 80GB, H100 80GB, MI250X/MI300X o configuraciones multi-GPU. En una unica GPU de 80 GB cabe con margen reducido.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 16-32 GB en BF16. Requiere cuantizacion a 4 bits (ROCmFP4 u otras) para estas tarjetas.
- Opciones de despliegue: llama.cpp con fork que soporte arquitectura `xing4` (no funciona en builds upstream), vLLM/TGI no confirmados en la informacion disponible, Ollama no confirmado.
- El autor midio en AMD Strix Halo (gfx1151, ROCm 7.2.4) con `-ngl 99 -fit off`; latencia y throughput concretos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B-BF16-GGUF | ~31,2B | ~4B | No disponible | Apache-2.0 | GGUF, fork llama.cpp requerido |
| XingChen-AGI/Xing4.0-29B-A4B | No disponible | ~4B | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Xing4.0-29B-A4B-ROCmFP4-GGUF | No disponible | ~4B | No disponible | Apache-2.0 | GGUF cuantizado 4 bits |

Alternativas de misma categoria (MoE ~30B con ~3-4B activos) como Qwen3-30B-A3B o DeepSeek-V2-Lite no tienen datos comparativos en la informacion proporcionada, por lo que no se ofrece comparacion numerica.

## Limitaciones y advertencias

- No es compatible con llama.cpp upstream: requiere un fork que registre la arquitectura `xing4`. Cargarlo con builds estandar produce fallo.
- El port es sensible a errores silenciosos (epsilon de Sinkhorn, transposicion de `comb^T`) que producen texto plausible pero incorrecto. Validar siempre por perplejidad, no por normas de tensores.
- Requiere ~62,5 GB en BF16, lo que descarta GPU de consumo sin cuantizacion adicional.
- Longitud de contexto, idiomas y capacidades especificas no documentadas en la informacion disponible; evaluacion propia recomendada antes de produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card del base.
- Riesgo de alucinacion inherente a modelos de lenguaje no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/kingjones777/Xing4.0-29B-A4B-BF16-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Repo cuantizado ROCmFP4: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
