# AuroraSystem/Nelary-1.0-Magnesium-3B

## Resumen

Nelary 1.0 Magnesium 3B es un modelo multimodal experimental desarrollado por Aurora System, un fine-tune de la familia Ministral 3 de Mistral AI. Parte de `mistralai/Ministral-3-3B-Instruct-2512` y se distribuye como un unico checkpoint BF16 con los pesos de un LoRA de Aurora ya fusionados en el modelo base. El objetivo declarado es desplazar el comportamiento del modelo hacia prosa literaria y escritura cientifica de formato largo, ademas de dialogo multiturno, en ingles y ruso.

Arquitectonicamente es un transformer de tipo `Mistral3ForConditionalGeneration`: un backbone de texto Ministral 3 de 26 capas con 3072 dimensiones ocultas, 32 cabezas de consulta y 8 cabezas KV, acoplado a una torre de vision Pixtral de 24 capas. El contexto nativo de 16 384 tokens se extiende hasta 262 144 mediante YaRN (RoPE theta 1 000 000, factor 16), lo que permite manejar documentos y conversaciones de longitud muy elevada.

Su relevancia practica es limitada pero concreta: se trata de un modelo de 3 849 millones de parametros (segun safetensors) que conserva la ruta de entrada de imagen del base, se publica bajo licencia Apache 2.0 y cabe en GPUs de consumo con cuantizacion. El autor declara una mejora de 11,8 puntos sobre el Instruct base en una suite propia (ABench75), aunque no hay validacion externa de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (`mistral3`): backbone de texto Ministral 3 + torre de vision Pixtral |
| Parametros totales | 3 849 090 048 (~3,85 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (extendido con YaRN desde 16 384) |
| Tipos de cuantizacion | BF16 (repo principal); FP8 E4M3 con normas F32 (~3,85 GB, variante local no publicada); GGUF F16 y K-quants; GGUF iMatrix de 3 a 8 bits |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en repositorios separados con proyector `mmproj` |

## Arquitectura y entrenamiento

El stack de texto consta de 26 capas, tamano oculto 3072, 32 cabezas de atencion de consulta y 8 cabezas KV (atencion GQA), con un vocabulario de 131 072 tokens. La extension de contexto se realiza con YaRN sobre RoPE (theta 1 000 000, factor 16), pasando de 16 384 a 262 144 tokens. La torre de vision es Pixtral: 24 capas, tamano oculto 1024, 16 cabezas, patch de 14, fusion espacial 2 y resolucion de imagen de 1540. El modelo se carga con `Mistral3ForConditionalGeneration` y `AutoModelForImageTextToText`.

El proceso de entrenamiento documentado es un fine-tune mediante LoRA de Aurora System sobre el Instruct base, posteriormente fusionado en los pesos BF16. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se detalla la receta de alineacion mas alla de lo heredado del base. La innovacion tecnica destacable es la conservacion de la ruta nativa de imagen del modelo Ministral 3 mientras se especializa el registro de escritura, algo que el autor presenta como un ajuste de estilo y no como una mejora de capacidades visuales.

## Capacidades

- Generacion de texto en ingles y ruso, con enfasis en prosa literaria de formato largo (escenas narrativas, tono y ritmo consistentes, pasajes descriptivos y atmosfericos).
- Escritura cientifica y tecnica: explicaciones, resumenes estructurados y exposicion factual en ambos idiomas.
- Dialogo multiturno con voces de personaje y respuestas naturales.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), heredada del base Ministral 3 + Pixtral; no se ha ajustado especificamente para tareas creativas con vision.
- Contexto muy largo (262 144 tokens con YaRN) apto para documentos extensos y conversaciones prolongadas.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta ajustado para producir escenas con tono y ritmo consistentes; se usaria para borradores de relatos, novelas por entregas o guiones, aprovechando el contexto de 262 144 tokens para mantener coherencia en manuscritos largos.
- Redaccion tecnica y cientifica bilingue: sirve para generar explicaciones, resumenes estructurados y exposicion factual en ingles y ruso, por ejemplo en documentacion de producto o articulos divulgativos.
- Dialogo de personajes en videojuegos o experiencias interactivas: su ajuste en voces de personaje y respuestas naturales lo hace adecuado para NPC con personalidad definida en conversaciones multiturno.
- Asistente de escritura con contexto documental: al aceptar ventanas de hasta 262 144 tokens, puede recibir un corpus extenso (informes, articulos, transcripciones) y generar resumenes o continuaciones coherentes con el material.
- Analisis de imagenes con descripcion textual: hereda la ruta de vision de Pixtral, de modo que puede recibir una imagen y producir descripcion o texto asociado; util para catalogacion o accesibilidad, con la cautela de que la vision no fue ajustada.
- Prototipado de bajo coste en GPUs de consumo: con cuantizacion GGUF de 3 a 8 bits cabe en hardware modesto, lo que permite experimentar con generacion literaria o dialogos sin infraestructura de datacenter.
- Localizacion de contenido entre ingles y ruso: su naturaleza bilingue permite adaptar textos manteniendo registro y estilo, aunque sin garantia de fidelidad terminologica en dominios muy especializados.

## Benchmarks y rendimiento

El autor publica resultados en ABench75 (375 tareas con verificacion automatica de respuestas), medidos sobre los pesos BF16:

| Modelo | Parametros | Precision |
|---|---:|---:|
| Nelary 1.0 Magnesium | 3B | 81,9% |
| Ministral-3B-Reasoning (base) | 3B | 73,6% |
| Ministral-3B-Instruct (base) | 3B | 70,1% |

La mejora declarada sobre el Instruct base es de aproximadamente 11,8 puntos. El propio autor advierte que la suite mide precision en tareas generales, no calidad literaria, y que funciona como guardia de regresion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni validacion independiente de ABench75.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB para contextos moderados.
- VRAM en FP8 (variante local no publicada): unos 3,85 GB de pesos, viable en GPUs de 8 GB con contexto corto.
- VRAM en GGUF: los K-quants y los iMatrix de 3 a 8 bits permiten bajar el peso del modelo por debajo de 4 GB en las variantes mas agresivas; el proyector de vision `mmproj` anade un consumo adicional.
- GPUs recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con margen amplio; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion GGUF y contexto reducido.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`; llama.cpp u Ollama con los repositorios GGUF; vLLM o TGI si la version desplegada soporta la arquitectura `mistral3` (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Nelary 1.0 Magnesium 3B | ~3,85 B | 262 144 (YaRN) | Apache 2.0 | Escritura literaria y cientifica bilingue en+ru, vision heredada | Hugging Face, BF16 y GGUF |
| Ministral-3B-Instruct (base) | ~3 B | 16 384 nativo | Apache 2.0 | Instrucciones generales, vision | Hugging Face |
| Ministral-3B-Reasoning (base) | ~3 B | 16 384 nativo | Apache 2.0 | Razonamiento | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3 B | 32 768 nativo (extensible) | Apache 2.0 | Vision-lenguaje generalista, multilingue amplio | Hugging Face |

Frente a sus bases, Nelary anade contexto extendido por YaRN y un ajuste de estilo, pero hereda el conocimiento y las limitaciones de Ministral 3. Frente a alternativas como Qwen2.5-VL-3B, la cobertura idiomatica es mucho mas estrecha (solo en y ru) y no hay benchmarks comparables publicados que permitan situarlo con rigor. Los datos de rendimiento del autor no son verificables de forma independiente.

## Limitaciones y advertencias

- La salida literaria es subjetiva; no existe metrica automatica publicada para calidad de prosa ni para los estilos declarados.
- Riesgo de errores factuales y logicos, y de deriva en generaciones largas, segun reconoce el propio autor.
- El modelo no esta alineado en seguridad mas alla de lo presente en sus datos de entrenamiento; no debe desplegarse en produccion orientada a usuario final sin filtros adicionales.
- La calidad de vision se hereda del base y no fue ajustada para trabajo creativo; el rendimiento visual puede ser inferior al de modelos especializados.
- Cobertura idiomatica limitada a ingles y ruso; el castellano no figura entre los idiomas soportados.
- Sesgos conocidos: no documentados en la model card; al derivar de Ministral 3, hereda los sesgos del corpus del base, no auditados aqui.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; es un modelo experimental.
- El contexto de 262 144 tokens depende de YaRN y puede degradar la calidad en ventanas muy largas; no hay evaluaciones publicadas de atencion a largo plazo.
- El repositorio principal solo contiene BF16; las variantes FP8, GGUF y GGUF iMatrix se publican por separado y no han sido validadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B
- GGUF (F16 y K-quants): https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF
- GGUF iMatrix (3-8 bits): https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF-iMatrix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
