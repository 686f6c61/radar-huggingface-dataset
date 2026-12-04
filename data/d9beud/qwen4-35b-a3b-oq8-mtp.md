# d9beuD/Qwen4-35B-A3B-oQ8-mtp

## Resumen

Qwen4-35B-A3B-oQ8-mtp es una cuantizacion de 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5) con cuantizacion de precision mixta. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura `qwen4_moe`, disenado para tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto.

La relevancia de esta publicacion es practica: reduce el checkpoint original a aproximadamente 8,74 bits efectivos por peso (62 GB en safetensors MLX), lo que permite ejecutarlo en un Mac con memoria unificada de 96 GB o superior. Conserva el cabezal de prediccion multi-token (MTP) para decodificacion especulativa y el codificador de vision, de modo que mantiene las capacidades multimodales del original.

El modelo esta pensado para el ecosistema Apple Silicon mediante MLX y requiere oMLX v0.8.5 o superior, ya que `mlx-lm` y `mlx-vlm` estandar todavia no soportan esta arquitectura. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), multimodal image-text-to-text, con cabezal MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 8, precision mixta; 100 % de los parametros a 8 bits; tamano efectivo ~8,74 bits por peso; group size 64 por defecto (algunos modulos a 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), identificada en los metadatos como `qwen4_moe`. Esta publicacion es una cuantizacion, no un reentrenamiento: no aporta datos nuevos de entrenamiento ni procesos de RLHF o DPO propios. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo original.

La innovacion tecnica de esta version es la cuantizacion de precision mixta de oQ. El mapa de sensibilidad por capas se midio sobre la variante oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibracion `code_multilingual`) en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. Se preservan tres componentes clave: el cabezal de prediccion multi-token (`mtp_num_hidden_layers: 1`) para decodificacion especulativa, el codificador de vision y la tabla de embeddings N-gram. El tokenizador es el encoding de chat oficial de Qwen4 y requiere `trust_remote_code=True`.

## Capacidades

- Generacion de texto y razonamiento sobre entradas multimodales (imagen y texto) gracias al pipeline image-text-to-text y al codificador de vision incluido.
- Decodificacion especulativa mediante el cabezal MTP conservado, que acelera la generacion al predecir varios tokens por paso.
- Procesamiento de imagenes junto a texto, orientado a tareas de comprension visual y descripcion.
- Soporte de plantilla de chat Jinja de Qwen y tokenizador rapido en `tokenizer-compat/` para herramientas que no ejecutan el encoder Python.
- Capacidades de codigo y multilingues inferidas del conjunto de calibracion `code_multilingual`, aunque no se detallan idiomas concretos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Mac: el modelo permite enviar imagenes y texto en una misma conversacion y obtener respuestas generadas en el propio equipo, sin depender de la nube, gracias a su ejecucion en MLX con 62 GB de pesos.
- Analisis de capturas y documentos escaneados: se puede usar para extraer descripciones o responder preguntas sobre el contenido de una imagen, aprovechando el codificador de vision incluido en la cuantizacion.
- Prototipado de aplicaciones de vision-lenguaje en Apple Silicon: util para desarrolladores que quieren validar pipelines image-text-to-text en un Mac de 96 GB o mas antes de escalar a infraestructura mayor.
- Generacion asistida de codigo en entornos locales: el conjunto de calibracion orientado a codigo multilingue sugiere un uso razonable para autocompletado y explicacion de fragmentos, siempre que se valide el rendimiento real.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion mixta oQ de 8 bits y de la decodificacion especulativa MTP sobre un MoE multimodal.
- Despliegue con oMLX como servidor local: oMLX v0.8.5 o superior expone el modelo a traves de su motor Qwen4, lo que permite integrarlo en herramientas internas que consuman una API local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 62 GB de pesos; se recomienda un Mac con mas de 96 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 96 GB o 128 GB). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta publicacion, que es especifica de MLX.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac de gama alta con memoria unificada amplia. No cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico runtime compatible documentado); `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-mtp | ~56,8 mil millones (MoE) | no disponible | 8 bits oQ, ~8,74 bits efectivos | Apache 2.0 | Hugging Face, runtime oMLX |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones (MoE) | no disponible | bf16 completo | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | oQ nivel 4 | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; no funciona con `mlx-lm` ni `mlx-vlm` estandar, lo que limita la portabilidad.
- Necesita un Mac con mas de 62 GB de memoria unificada (recomendado 96 GB), lo que excluye la mayoria de equipos de consumo.
- El tokenizador exige `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo remoto.
- El mapa de sensibilidad de la cuantizacion se midio sobre una variante de 4 bits y no sobre el checkpoint bf16 completo, lo que puede introducir desviaciones en la precision de la cuantizacion respecto al original.
- Al ser una cuantizacion de 8 bits, puede presentar perdida de calidad frente al modelo base en tareas sensibles, aunque no se documenta su magnitud.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de calibracion oQ4e: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad de tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp/tree/main/tokenizer-compat
