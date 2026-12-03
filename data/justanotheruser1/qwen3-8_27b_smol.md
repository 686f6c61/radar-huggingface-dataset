# JustAnotherUser1/Qwen3.8_27b_Smol

## Resumen

Qwen3.8_27b_Smol es una reconstruccion GGUF compacta del fine-tune Qwen3.8-27B-Uncensored-HauhauCS-Aggressive, que a su vez parte del modelo base Qwen/Qwen3.8-27B. La publica el usuario JustAnotherUser1 en Hugging Face con licencia Apache-2.0 y el objetivo declarado es permitir ejecutar un modelo de 27.000 millones de parametros en hardware de consumo, reduciendo el repositorio a unos 9 GB mediante cuantizacion agresiva y poda de vocabulario.

El modelo conserva la arquitectura del original (64 bloques transformer, contexto de hasta 262.144 tokens) pero aplica cuantizacion mayoritariamente Q2_K, elimina la capa MTP de prediccion del siguiente token y recorta el vocabulario de 248.320 a 145.247 tokens, manteniendo sobre todo tokens de escritura latina. El resultado es un modelo solo de texto, sin proyector de vision, pensado para llama.cpp y LM Studio.

Es relevante ahora porque demuestra una via practica para llevar modelos de escala 27B a equipos con 8-12 GB de VRAM, a costa de una perdida de calidad explicita frente a cuantizaciones Q4 y de una degradacion notable en idiomas no latinos. Su caracter "uncensored" y la reduccion de rechazos lo situan en un nicho concreto de experimentacion, no en un uso de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35` en llama.cpp), 64 bloques, sin capa MTP (`nextn_predict_layers = 0`) |
| Parametros totales | 25.840.530.944 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | Q2_K (368 tensores), Q3_K (32 tensores y `output.weight`); origen Q4_K_P |
| Idiomas soportados | en, zh (declarados); el vocabulario recortado degrada escrituras no latinas (cirilico, arabe, etc.) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico fichero, ~9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 bloques derivado de Qwen/Qwen3.8-27B, con aproximadamente 25.840 millones de parametros. La capa de prediccion multi-token (MTP) del modelo original ha sido eliminada, de modo que el grafo de inferencia es el de un transformer autoregresivo convencional. No se incluye proyector multimodal, por lo que la modalidad es exclusivamente texto.

El entrenamiento original corresponde al fine-tune de HauhauCS sobre Qwen3.8-27B, orientado a reducir el comportamiento de rechazo (uncensored). Esta publicacion no entrena nada: es una conversion y compresion. Aplica cuantizacion Q2_K a la mayoria de los tensores, mantiene Q3_K en 32 tensores y en la capa de salida, y recorta el vocabulario de 248.320 a 145.247 tokens conservando principalmente tokens de escritura latina. El autor advierte explicitamente de que se espera cierta perdida de calidad frente a compilaciones Q4. El modelo razona internamente con etiquetas think antes de emitir la respuesta final.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento con modo de pensamiento interno mediante etiquetas think antes de la respuesta.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.8-27B, aunque degradadas por la cuantizacion Q2_K.
- Soporte de function calling y tool calling: no documentado en la model card; no disponible como capacidad verificada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modo de pensamiento interno es el unico indicio.
- Multilinguee limitado: ingles y chino declarados, pero el recorte de vocabulario degrada chino y practicamente invalida escrituras no latinas.
- Sin vision, audio ni ninguna otra modalidad: solo texto.
- Comportamiento "uncensored" con rechazos reducidos respecto al modelo base.

## Casos de uso

- Experimentacion en hardware de consumo: cargar un modelo de 27B en una GPU de 8-12 GB o en CPU con llama.cpp o LM Studio, gracias al fichero GGUF de ~9 GB en Q2_K, para prototipar sin infraestructura dedicada.
- Generacion de texto en ingles para borradores y resumenes: el vocabulario recortado conserva los tokens latinos, por lo que tareas de redaccion en ingles mantienen una calidad aceptable dentro de las limitaciones de Q2_K.
- Chat conversacional local y privado: al ejecutarse en LM Studio o llama.cpp, permite conversaciones multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Evaluacion de cuantizaciones: util como referencia para medir la perdida de calidad de Q2_K frente a Q4 sobre el mismo modelo base, comparando salidas en tareas controladas.
- Pruebas de razonamiento con modo de pensamiento: el modelo expone etiquetas think, lo que permite estudiar cadenas de razonamiento internas en un modelo de 27B ejecutable en local.
- Investigacion sobre filtros y rechazos: al ser un fine-tune uncensored, sirve para estudiar el comportamiento de modelos con politicas de rechazo reducidas en entornos de laboratorio controlados.
- Fine-tuning o destilacion ligera sobre un modelo pequeno en disco: el GGUF no es el formato ideal, pero el modelo base Qwen3.8-27B si puede servir como profesor o punto de partida en pipelines de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa ~9 GB; con overhead de contexto (KV cache) se recomienda al menos 10-12 GB de VRAM para contextos moderados. Contextos cercanos a 262.144 tokens requieren mucha mas memoria y probablemente offloading a CPU.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para inferencia comoda con contexto amplio; RTX 4070 Ti / 4080 (12-16 GB) para contextos moderados; GPUs de 8 GB solo con contextos cortos o cuantizacion adicional.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas para contextos moderados; en 8 GB con limitaciones de contexto.
- Opciones de despliegue: llama.cpp (requiere build con soporte de arquitectura `qwen35`), LM Studio (probado con runtime llama.cpp Vulkan 2.83.0; runtimes anteriores pueden no cargarlo). No se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica mediciones.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, min_p 0, repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8_27b_Smol (este) | ~25,8 B | 262.144 | Q2_K/Q3_K, GGUF ~9 GB | Apache-2.0 | Hugging Face, llama.cpp, LM Studio |
| Qwen/Qwen3.8-27B (base) | ~25,8 B | 262.144 | safetensors, cuantizaciones completas | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-Uncensored-HauhauCS-Aggressive (origen del fine-tune) | ~25,8 B | 262.144 | Q4_K_P y otras | Apache-2.0 (heredada) | Hugging Face |

La comparativa se limita a la familia de origen porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables. La diferencia clave frente al base y al fine-tune original es el tamano en disco (~9 GB frente a compilaciones Q4) y la perdida de calidad y de cobertura de vocabulario asociada.

## Limitaciones y advertencias

- Perdida de calidad esperada frente a compilaciones Q4 por el uso de Q2_K en la mayoria de tensores.
- Vocabulario recortado de 248.320 a 145.247 tokens: el texto en escrituras no latinas (chino, cirilico, arabe) puede degradarse gravemente, pese a declarar soporte de chino.
- Eliminacion de la capa MTP: se pierde la prediccion multi-token del modelo original, lo que puede afectar a la velocidad de generacion.
- Modelo "uncensored" con rechazos reducidos: el autor declara que el usuario es responsable del uso y del cumplimiento legal; no es adecuado para produccion sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la cuantizacion agresiva; no hay evaluaciones publicadas que lo cuantifiquen.
- Solo texto: no incluye proyector de vision ni capacidades multimodales.
- Compatibilidad de runtime restringida: requiere builds de llama.cpp con arquitectura `qwen35`; LM Studio solo probado con Vulkan 2.83.0.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza del fine-tune y la falta de evaluaciones de seguridad desaconsejan su despliegue directo en produccion.
- Modelo con muy poca traccion (573 descargas, 0 likes) y publicado por un usuario individual: no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/JustAnotherUser1/Qwen3.8_27b_Smol
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
