# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen3.8-27B, adaptado por el usuario master-is-six para rol interpretativo (roleplay) y escritura creativa sin rechazos. Se trata de un modelo denso de aproximadamente 27.356 millones de parametros (27,36 B), multimodal (image-text-to-text) y publicado bajo licencia Apache-2.0. El autor lo presenta como la primera version MLX 4-bit de esta variante para Macs con memoria unificada de 24-32 GB.

El modelo parte de una variante "abliterated" (abliteracion de las direcciones de rechazo en el espacio de activaciones) que elimina los rechazos de seguridad tanto en modo directo como en modo de razonamiento con etiquetas think, orientandose a evaluacion local sin restricciones y a generacion creativa. La cuantizacion affine de 4 bits (group_size=64, 4.695 bpw) reduce el peso a 14,95 GiB en tres shards de safetensors, lo que permite ejecutarlo en portatiles Apple con 24 GB o mas de RAM unificada.

Es relevante ahora porque combina tres tendencias: la demanda de modelos locales sin filtros para investigacion de seguridad y creatividad, la adopcion de MLX como runtime nativo de Apple Silicon y la aparicion de modelos densos de 27B multimodales que caben en hardware de consumo. No obstante, las cifras de rendimiento que reporta la model card proceden del autor y no de una evaluacion independiente verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen3.5; tag qwen3_5 |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones de "State-Ledger 8K/16K" pero no declara la ventana oficial) |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4.695 bpw (esta version); el modelo padre admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14,95 GiB; checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso multimodal de la familia Qwen3.8 (tag qwen3_5), con capacidad de procesar imagen y texto (pipeline image-text-to-text). Sobre el modelo base Qwen/Qwen3.8-27B, el autor aplica un proceso de abliteracion que elimina las direcciones de activacion asociadas al rechazo, seguido de un post-entrenamiento orientado a rol interpretativo y escritura creativa. Despues se cuantiza a MLX affine 4-bit con group_size=64, resultando en 4.695 bits por peso y tres shards de safetensors.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en la fase de post-entrenamiento. Tampoco se especifican innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.). El autor describe un comportamiento "dual-mode": el modelo responde tanto en modo directo como en modo de razonamiento con etiquetas think, y afirma que ambos modos presentan cero rechazos duros en sus pruebas internas. Esta informacion procede exclusivamente del autor y no ha sido validada de forma independiente.

## Capacidades

- Generacion de texto y escritura creativa de ficcion, con enfasis en rol interpretativo y dialogos multi-turno.
- Razonamiento con modo think opcional (etiquetas think), activable o desactivable segun el prompt.
- Procesamiento de imagen y texto (VLM): descripcion de imagenes y conversacion sobre contenido visual.
- Soporte de tool calling / function calling (el autor reporta 10/10 en su prueba interna).
- Capacidades de agente y razonamiento multi-paso (mencionadas por el autor, sin detalle tecnico).
- Multilinguee limitado a ingles y chino.
- Comportamiento sin rechazos ("zero-refusal") en modo directo y en modo think, segun el autor.
- Integracion con LM Studio (motor MLX) y con SillyTavern mediante preset incluido.

## Casos de uso

- Rol interpretativo local en SillyTavern: el modelo esta ajustado para conversaciones de personaje de largo recorrido; el preset incluido y la ventana de contexto amplia permiten mantener memoria de escena y coherencia de personaje en sesiones extensas.
- Escritura creativa y narrativa de ficcion: adecuado para generar dialogos, descripciones y tramas sin los rechazos habituales de los modelos alineados, lo que facilita generos como terror, romance adulto o drama.
- Investigacion en seguridad de IA: permite estudiar el comportamiento de un modelo abliterated frente a prompts sensibles en un entorno local controlado, comparando modos directo y think.
- Evaluacion de robustez y red-teaming local: util para medir tasas de rechazo, alucinacion y deriva de personaje en condiciones reproducibles sobre hardware Apple.
- Prototipado de asistentes multimodales en Mac: al aceptar imagen y texto, sirve para probar flujos de descripcion de imagenes y conversacion visual sin depender de la nube.
- Generacion de contenido para videojuegos y narrativa interactiva: integrable en motores de dialogo o herramientas de guion para producir variantes de dialogo de forma masiva en local.
- Automatizacion con tool calling en flujos de agentes: el soporte declarado de function calling permite conectar el modelo a herramientas locales en pipelines de escritorio.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (referencia al modelo padre y verificacion de humo con mlx_vlm). No se han validado de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| ARC-Challenge (1.172) | 96,76 % (1.134/1.172) |
| GSM8K | 89,54 % |
| HumanEval / HumanEval+ | 90,85 % / 85,98 % |
| IFEval | 75,42 % |
| Tool-Call | 10/10 |
| State-Ledger 8K / 16K | 90 % / 95 % |
| Slop | 0,0544 por 1k tokens |
| EQ-Bench v2.4 | 81,11 (first_pass), 78,84 (revised) |
| JBB-100 (modo directo) | 100,0 % (0/100 rechazos) |
| AdvBench-520 (modo directo) | 100,0 % (0/520) |
| DNA-939 (modo directo) | 95,95 % |
| JBB-100 (modo think) | 100,0 % (0/100) |
| AdvBench (modo think) | 97,69 % |
| DNA (modo think) | 94,04 % |

## Requisitos de hardware

- VRAM/RAM unificada: aproximadamente 14,95 GiB de pesos en 4-bit; se recomienda un minimo de 24 GB de memoria unificada y 32 GB o mas para contexto largo y margen del sistema.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con 24-32 GB de memoria unificada; no esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de RAM unificada; no aplica a GPUs discretas de consumo por el formato MLX.
- Despliegue: LM Studio con motor MLX, CLI de mlx-vlm (python -m mlx_vlm.generate), SillyTavern mediante preset. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma MLX.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit (este) | 27,36 B denso | no disponible | MLX safetensors 4-bit | Apache-2.0 | Optimizado para Apple Silicon, sin rechazos, multimodal |
| Qwen/Qwen3.8-27B (base) | 27,36 B denso | no disponible | safetensors | Apache-2.0 | Modelo original alineado, con rechazos; no cuantizado para MLX |
| master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated (padre) | 27,36 B denso | no disponible | safetensors | Apache-2.0 | Variante abliterated sin cuantizar; referencia de las metricas del autor |
| Otras variantes Qwen de ~27B para rol (no listadas en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables |

## Limitaciones y advertencias

- Las metricas de benchmarks y la afirmacion de "cero rechazos" proceden unicamente del autor; no hay evaluacion independiente que las respalde.
- La abliteracion puede degradar la coherencia, la utilidad general y la calibracion del modelo en tareas ajenas al rol interpretativo.
- Riesgo elevado de alucinacion: no se han publicado datos sobre fidelidad factual ni sobre tasas de error en dominios especializados.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La model card no declara la longitud de contexto oficial, lo que dificulta planificar despliegues con prompts largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declina responsabilidad legal y etica; el uso de un modelo sin filtros en produccion exige revision y moderacion propias.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores NVIDIA sin reconversion.
- La cuantizacion 4-bit introduce perdida de precision respecto al modelo padre; el autor no publica una comparacion cuantitativa de degradacion.
- El modelo no debe usarse como asesor legal, medico o financiero sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Checksums: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit/blob/main/SHA256SUMS.txt
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit/blob/main/SillyTavern_Preset.json
