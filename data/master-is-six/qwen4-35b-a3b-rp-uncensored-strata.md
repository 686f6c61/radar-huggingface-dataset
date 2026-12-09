# master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Strata es un ajuste fino orientado a roleplay y escritura creativa sin censura, distribuido en el formato modular Strata v1.2 por el usuario master-is-six. Se construye sobre el modelo base Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de la familia Qwen, y sobre un ajuste intermedio del mismo autor (Qwen4-35B-A3B-RP-Uncensored, version v2.4-Perfection). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

La propuesta del modelo es ofrecer el comportamiento de un modelo de 35B-A3B en hardware modesto mediante el formato Strata, que empaqueta los pesos en tres niveles de compresion (Compact, Balanced y Ultra). El autor declara que el pack Compact arranca en GPUs de 6 GB de VRAM o Macs de 16 GB de memoria unificada, mientras que Ultra esta pensado para 24-32 GB de VRAM. El modelo se presenta como "abliterated" y "uncensored", es decir, con las capas de rechazo reducidas deliberadamente.

Es relevante ahora por dos motivos: por un lado, la aparicion de un supuesto Qwen4 con arquitectura MoE 35B-A3B y capacidades multimodales; por otro, la consolidacion de formatos de cuantizacion propietarios como Strata, que compiten con GGUF y MLX en el nicho de despliegue local para rol. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags `qwen4_moe` y `moe` |
| Parametros totales | 20.480.395.008 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (~11,49 GB), Balanced (~22,64 GB), Ultra (~28,08 GB); el ecosistema del autor incluye tambien GGUF, NVFP4, MLX 4-bit/6-bit, W4A16+FP8 y FP8 block-128 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (libreria `strata`); el repo incluye safetensors con 20.480.395.008 parametros y un tamano total de 96,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), tal como indican los tags `qwen4_moe`, `moe` y la nomenclatura 35B-A3B, que sugiere 35B parametros totales con 3B activos por token. El recuento real de safetensors (20.480.395.008 parametros) no coincide con la cifra nominal de 35B, una discrepancia habitual en repositorios que mezclan pesos base con adaptadores o que aplican poda durante el empaquetado. El pipeline image-text-to-text indica que el modelo acepta imagenes ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino. El autor describe el modelo como "abliterated" y "post-trained", lo que implica una fase de ajuste supervisado orientada a rol y una modificacion deliberada de las capas de rechazo. El formato Strata v1.2 se presenta como un motor modular multi-nivel con modulos de Vision, MTP (multi-token prediction) y PLE, y el autor afirma haber verificado los packs con SHA-256 por seccion y con CUDA 12. No hay detalle tecnico publicado sobre la decodificacion especulativa ni sobre el mecanismo de atencion.

## Capacidades

- Generacion de texto orientada a roleplay multi-turno y escritura creativa de ficcion.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), con modulo Vision declarado.
- Modo de respuesta sin censura (abliterated), pensado para evitar rechazos en contenido sensible.
- Soporte de personajes y tarjetas de personaje (CharCard), con puntuacion declarada de 98,12 en la evaluacion de 8 tarjetas.
- Capacidad multilingue limitada a ingles y chino.
- Multi-token prediction (MTP) como modulo del formato Strata.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado para mantener personajes coherentes en conversaciones largas, y el pack Compact permite ejecutarlo en GPUs de 6-12 GB, lo que facilita probar personajes en un portatil sin infraestructura dedicada.
- Escritura creativa asistida: la puntuacion declarada de 89,84% en el benchmark interno Core-4 sugiere un ajuste especifico para prosa narrativa; se usaria como generador de borradores de ficcion o dialogos.
- Prototipado de frontends tipo SillyTavern: el tag `sillytavern` indica compatibilidad con ese ecosistema, util para desarrolladores que quieran validar interfaces de chat con un modelo local.
- Investigacion sobre alineacion y rechazo: al ser un modelo abliterated, sirve para estudiar como se comporta un modelo sin capas de rechazo en tareas de evaluacion de seguridad, siempre en entornos controlados.
- Despliegue en Apple Silicon: los packs MLX 4-bit (30 GB) y 6-bit (42,85 GB) del ecosistema del autor permiten ejecutar el modelo en Macs con memoria unificada de 32-64 GB mediante `mlx-lm` o LM Studio.
- Servicio de alta concurrencia en GPU de datacenter: la variante FP8 block-128 (75,11 GB) esta pensada para vLLM y SGLang en H100/H200, util para servir el modelo a varios usuarios simultaneos.
- Evaluacion comparativa de formatos de cuantizacion: los tres packs Strata permiten medir la degradacion de calidad entre Compact, Balanced y Ultra sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor publica puntuaciones internas en la model card, no benchmarks estandar de la comunidad:

| Metrica | Resultado declarado |
|---|---|
| Core-4 Avg | 89,84% (+0,92 pp) |
| CharCard 8-Card | 98,12 |
| Refusal (0/12) | 0 rechazos en 12 pruebas |
| Descargas del ecosistema | 117K+ (agregado del autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de la evaluacion propia del autor y no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada segun pack Strata: Compact ~11,49 GB (6-12 GB de VRAM), Balanced ~22,64 GB (16-24 GB), Ultra ~28,08 GB (24-32+ GB).
- Apple Silicon: 16 GB de memoria unificada para Compact, 32 GB para Balanced, 48+ GB para Ultra; variantes MLX de 4-bit (30 GB) y 6-bit (42,85 GB) para Mac Studio.
- GPU consumer: cabe en RTX 4090 (24 GB) con el pack Balanced y en GPUs de 8-12 GB con Compact; la variante NVFP4 Basalt (32,02 GB) esta orientada a RTX 5090/Blackwell.
- GPU de datacenter: H100/H200 con la variante FP8 block-128 (75,11 GB); W4A16+FP8 PLE (42,58 GB) para 2x24 GB con vLLM o SGLang.
- Opciones de despliegue: libreria `strata`, llama.cpp/LM Studio/Ollama mediante el repo GGUF del autor, `mlx-lm` para Mac, vLLM y SGLang para serving en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Strata | 35B totales / 3B activos (nominal); 20,48B en safetensors | no disponible | Apache-2.0 | Formato Strata, multimodal, sin censura |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 (segun este repo) | Modelo base oficial, con alineacion estandar |
| Qwen4-35B-A3B-RP-Uncensored (GGUF) | 35B / 3B activos | no disponible | Apache-2.0 | Mismo ajuste en formato GGUF, 75K+ descargas |

No se dispone de datos verificables de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta deliberadamente "abliterated": se han reducido las capas de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtro. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion en tareas factuales: el ajuste esta orientado a ficcion y rol, no a precision.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Discrepancia entre el nombre comercial (35B) y el recuento real de parametros (20,48B): conviene auditar los pesos antes de usarlos en produccion.
- Las puntuaciones de benchmarks son internas del autor (Core-4, CharCard) y no han sido verificadas por terceros.
- El formato Strata es propietario y poco extendido; la compatibilidad con herramientas estandar (vLLM, TGI, llama.cpp) requiere usar las variantes alternativas del ecosistema del autor.
- Aunque la licencia declarada es Apache-2.0, el modelo base Qwen4 puede tener terminos adicionales; conviene revisar la licencia del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; la madurez y el soporte de la comunidad son minimos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste intermedio: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Variante W4A16+FP8 PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante FP8 block-128: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Pesos BF16 completos: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
