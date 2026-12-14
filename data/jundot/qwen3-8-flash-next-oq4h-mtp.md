# Jundot/Qwen3.8-Flash-Next-oQ4h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4h-mtp es una cuantizacion de precision mixta en formato oQh (v1) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot mediante la herramienta oQ de oMLX. El modelo base es un avance experimental de la arquitectura que dara lugar a Qwen4: un modelo de lenguaje y vision con mezcla de expertos (MoE) de 125B parametros totales y 6B activados, acompanado de un embedding de n-gramas de 51B y un modulo de prediccion multi-token (MTP) de 4B. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams).

La relevancia de esta publicacion es doble. Por un lado, ofrece una via para ejecutar un modelo de 180B parametros logicos en hardware Apple Silicon mediante MLX, con un checkpoint de 107,6 GB y una media efectiva de 4,781 bits por peso. Por otro, documenta una tecnica de cuantizacion (rotacion de Hadamard de los pesos de expertos antes de cuantizar) que reduce la divergencia KL respecto al modelo FP8 original en comparacion con el formato oQe de igual tamano.

El checkpoint incluye el modelo de lenguaje, el embedding de n-gramas, el codificador de vision y la cabeza MTP, y esta pensado exclusivamente para oMLX 0.8.0 o superior con soporte de oQh. Se distribuye bajo la licencia Qwen Community 1.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye embedding de n-gramas y cabeza MTP |
| Parametros totales | 180B logicos en el checkpoint (125,744B en el backbone de lenguaje, 51,2B en el embedding de n-gramas, 0,449B en el codificador de vision, 2,607B en la cabeza MTP) |
| Parametros activos | 6B en el modelo base (segun la model card del autor de la cuantizacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 4-bit grupo 128, oQh 5-bit grupo 128, affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16 y n-gram affine 4-bit grupo 32; media efectiva de 4,781 bits/peso en el checkpoint completo y 4,654 en el backbone |
| Idiomas soportados | no disponible (la model card menciona prompts de evaluacion en 7 idiomas via FLORES+ y Aya, sin listarlos) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato oQh para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos multimodal con 125B parametros en el backbone de lenguaje y 6B activados por token. La arquitectura sustituye la atencion estandar por una combinacion de Gated DeltaNet (un mecanismo de estado recurrente con compuertas) y Qwen Sparse Attention, y anade flujos residuales con compuerta. El checkpoint incorpora ademas un embedding de n-gramas de 51,2B parametros y una cabeza de prediccion multi-token (MTP) de 2,607B, que habilita decodificacion especulativa o prediccion de varios tokens por paso. El codificador de vision aporta 0,449B parametros y habilita la modalidad image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica documentada en esta publicacion es la cuantizacion oQh: antes de cuantizar, los pesos de los expertos se rotan con una transformada de Hadamard, lo que reduce el numero de escalas necesarias y permite dedicar el espacio ahorrado a mas bits en las tensiones mas sensibles. La atencion, los expertos compartidos, el embedding de tokens, la cabeza de salida y la cabeza MTP se mantienen en grupos affine; el embedding de n-gramas se mantiene a 4 bits. El resultado ocupa el mismo tamano que el formato oQe equivalente pero con menor divergencia KL respecto al modelo FP8 de referencia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto combinados gracias al codificador de vision integrado.
- Razonamiento y generacion de codigo: la model card evalua la cuantizacion con fuentes Python como conjunto de calibracion de calidad.
- Prediccion multi-token mediante la cabeza MTP, util para decodificacion especulativa y generacion acelerada.
- Capacidades multilingues: la evaluacion de calidad usa prompts en 7 idiomas (FLORES+ y Aya), aunque no se detalla la lista ni el nivel de competencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 107,6 GB esta disenado para oMLX 0.8.0 o superior y permite ejecutar un modelo de 180B parametros logicos en equipos con memoria unificada suficiente, algo inviable con pesos BF16.
- Asistentes multimodales de escritorio: al incluir codificador de vision, puede integrarse en aplicaciones que reciben capturas de pantalla, documentos escaneados o fotografias y responden en texto, con la ventaja de que todo el procesamiento ocurre en local.
- Generacion de codigo asistida en entornos sin conexion: el formato oQh preserva la calidad en Python con una divergencia KL de 0,058 frente al FP8, lo que lo hace adecuado para autocompletado y explicacion de codigo en estaciones de trabajo aisladas.
- Prototipado de arquitecturas Qwen4: al ser un avance experimental de la arquitectura de Qwen4, sirve para que investigadores evalúen Gated DeltaNet, QSA y Gated Residual streams antes de que existan versiones estables.
- Evaluacion de tecnicas de cuantizacion: la model card publica tablas de divergencia KL por nivel (oQ2, oQ3, oQ4) y por dominio (FLORES+, Aya, codigo), lo que permite reproducir y comparar metodos de cuantizacion de precision mixta.
- Traduccion y procesamiento multilingue: los conjuntos de evaluacion FLORES+ y Aya indican uso previsto en tareas de traduccion y comprension en varios idiomas, aunque el rendimiento por idioma no esta documentado.
- Aceleracion mediante MTP: la cabeza de prediccion multi-token incluida en el checkpoint permite implementar decodificacion especulativa en oMLX para reducir la latencia por token generado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Solo incluye metricas de calidad de cuantizacion: divergencia KL respecto al modelo FP8 original, menor es mejor.

| Nivel | Tamano | FLORES+ KL, oQe -> oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 70,8 GiB | 0,27 -> 0,17 (-38%) | 0,36 -> 0,14 (-62%) | 0,32 -> 0,24 (-24%) |
| oQ3 | 84,9 GiB | 0,082 -> 0,060 (-27%) | 0,055 -> 0,042 (-23%) | 0,14 -> 0,11 (-18%) |
| oQ4 | 98,8 GiB | 0,034 -> 0,029 (-15%) | 0,018 -> 0,018 (+3%) | 0,065 -> 0,058 (-12%) |

En oQ4, la diferencia en Aya se concentra en un unico documento de 1.768 tokens: sin el, oQh queda un 20% por debajo de oQe en los otros 303 documentos. El checkpoint publicado corresponde al nivel oQ4 (4,781 bits/peso efectivos).

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 107,565 GB (100,178 GiB) en disco y debe cargarse completo en memoria para inferencia; se recomienda al menos 128 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato oQh es especifico de MLX, por lo que el hardware objetivo son chips Apple Silicon (series M3 y M4 Max/Ultra con 128 GB o mas). No es compatible con CUDA sin reconvertir los pesos.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB (RTX 4090) ni en configuraciones de 48-64 GB; requiere el segmento de memoria unificada alta de Apple.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte de oQh. Las versiones anteriores de oMLX no pueden cargar el checkpoint. No se menciona compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4h-mtp (este) | 180B logicos (125B backbone + 51B n-gramas + 4B MTP) | no disponible | oQh MLX, 107,6 GB | Qwen Community 1.0 | Hugging Face, requiere oMLX 0.8.0+ |
| Qwen/Qwen3.8-Flash-Next (base) | 125B MoE, 6B activos | no disponible | pesos originales (BF16/FP8 segun publicacion) | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next en oQe oQ4 | mismos parametros | no disponible | MLX oQe, mismo tamano que oQh oQ4 (98,8 GiB sin MTP) | Qwen Community 1.0 | Hugging Face, compatible con cualquier motor MLX que soporte el modelo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otras familias.

## Limitaciones y advertencias

- El checkpoint es legacy: la model card indica que es oQh v1 y que se actualizara al formato oQh v2 (trellis), por lo que puede quedar obsoleto.
- Dependencia estricta de oMLX 0.8.0 o superior; no funciona en versiones anteriores ni en otros motores de inferencia sin reconversion.
- El formato oQh no es compatible con el ecosistema CUDA (vLLM, TGI, llama.cpp); limita el despliegue a Apple Silicon.
- La cuantizacion introduce divergencia respecto al modelo FP8 original (KL de 0,029-0,058 segun dominio en oQ4), con mayor degradacion en codigo que en otros dominios.
- El modelo base es un avance experimental de la arquitectura de Qwen4; puede presentar inestabilidades o comportamiento no representativo de un modelo final.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La lista de idiomas soportados no esta documentada; solo se sabe que la evaluacion de cuantizacion uso 7 idiomas.
- La licencia Qwen Community 1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- El recuento de parametros no esta verificado por la plataforma; no deben inferirse requisitos de memoria a partir de el sin consultar los tamanos reales de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de la herramienta oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
