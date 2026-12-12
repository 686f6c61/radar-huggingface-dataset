# Aule14/Qwen3.8-27B-super-adapter-oQ4e-mtp

## Resumen

Qwen3.8-27B super-adapter oQ4e MTP es un checkpoint cuantizado y fusionado del modelo Qwen3.8-27B (27.781 millones de parámetros) al que se le ha integrado el super-adapter de harness-hub. El autor de esta conversión es Aule14, mientras que el modelo base pertenece a Qwen y el adaptador PEFT original a harness-hub. El resultado es un artefacto listo para inferencia local en oMLX, una runtime optimizada para Apple Silicon, sin necesidad de aplicar el adaptador por separado.

El problema que resuelve es la eficiencia en flujos de agentes: el adaptador combina tres LoRA entrenados con aprendizaje por refuerzo dentro de pi, Hermes Agent y OpenCode, de modo que el modelo necesita menos turnos, menos llamadas a herramientas y menos tokens para completar tareas multi-paso. En la evaluación local del autor, con seis intentos sobre tres tareas, el checkpoint completó una tentativa más con un 16,7 % menos de llamadas al modelo, un 25,8 % menos de llamadas a herramientas y un 19,6 % menos de tiempo total que la base limpia cuantizada con la misma receta.

Es relevante ahora porque demuestra una vía práctica de empaquetar adaptadores de agente en pesos cuantizados de 4 bits con tensores MTP nativos preservados, manteniendo el rendimiento del motor (62-66 tok/s en un M3 Ultra) pero acortando la trayectoria del agente. No es GGUF ni está pensado para llama.cpp: requiere oMLX 0.8.2 o compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con tensores MTP (multi-token prediction) nativos |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, group size 64, tensores sensibles a 5 bits) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~16 GiB); libreria mlx |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.8-27B en BF16 y le fusiona el super-adapter de harness-hub mediante PEFT LoRA. El adaptador original agrega tres adaptadores entrenados con aprendizaje por refuerzo en entornos de agente distintos (pi, Hermes Agent y OpenCode). La fusión se verificó sobre 256 módulos objetivo LoRA y se comparó numéricamente un tensor `q_proj` fusionado contra `base + (B @ A) * scale`, con coincidencia exacta en BF16.

Sobre los pesos fusionados se aplicó la cuantización propietaria `oQ4e` de oMLX con group size 64 y tensores sensibles elevados a 5 bits. Se preservaron 29 tensores MTP nativos, lo que permite decodificación multi-token prediction. El resultado son 2.209 tensores en total, de los cuales 505 son escalas de cuantización. No se detalla el número de tokens de entrenamiento del modelo base ni la composición del dataset del adaptador; esa información corresponde a los repositorios upstream.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento multi-paso orientado a agentes, con modo de pensamiento configurable (`thinking=medium` en la evaluación del autor).
- Uso de herramientas y function calling dentro de harnesses de agente (Hermes Agent, pi, OpenCode).
- Ejecución de tareas de codificación, tratamiento de datos y documentación en flujos con grader oculto.
- Decodificación especulativa mediante tensores MTP nativos.
- Capacidades multilingües limitadas a inglés y ruso según los metadatos del repositorio.
- Integración con oMLX como modelo local en Apple Silicon.

## Casos de uso

- Automatización de tareas de codificación en local: el checkpoint puede ejecutar tareas multi-paso con hasta 12 turnos de agente y un contrato de herramientas fijo, adecuado para prototipado en un Mac con Apple Silicon sin depender de la nube.
- Agentes de documentación técnica: la reducción del 39,6 % en tokens de completion frente a la base limpia implica menos texto intermedio generado en tareas de redacción y edición, con menor coste por carga de trabajo.
- Evaluación de adaptadores en pipelines de I+D: sirve como referencia para comparar el efecto de un super-adapter fusionado frente a la base cuantizada con la misma receta, usando los artefactos `evaluation/summary.json` y `evaluation/attempts.csv`.
- Despliegue de agentes con presupuesto de llamadas ajustado: al recortar un 25,8 % las llamadas a herramientas, encaja en escenarios donde cada invocación externa tiene coste o latencia medibles.
- Asistentes conversacionales en inglés y ruso: el soporte declarado de ambos idiomas permite atender usuarios de esas comunidades con un modelo local de 27B en 4 bits.
- Prototipado de flujos Hermes Agent: el autor probó explícitamente este harness, de modo que es el entorno con evidencia empírica publicada para este checkpoint.
- Investigación sobre decodificación MTP: al conservar 29 tensores MTP nativos, permite medir el impacto de la predicción multi-token en una runtime MLX concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación de agente local comparando este checkpoint con la base limpia cuantizada con la misma receta:

| Metrica (6 intentos) | Qwen base oQ4e MTP | Super-adapter oQ4e MTP | Cambio |
|---|---:|---:|---:|
| Grader PASS | 4/6 | 5/6 | +1 intento |
| Llamadas al modelo | 36 | 30 | -16,7% |
| Llamadas a herramientas | 31 | 23 | -25,8% |
| Tokens de prompt | 2.778.505 | 2.293.441 | -17,5% |
| Tokens de completion | 27.296 | 16.491 | -39,6% |
| Tokens totales | 2.805.801 | 2.309.932 | -17,7% |
| Tiempo total | 1.111,178 s | 893,126 s | -19,6% |
| Tasa de decodificación agregada | 62,31 tok/s | 65,95 tok/s | similar |

El autor señala además que, partiendo de la base limpia en BF16, la ruta completa hasta el super-adapter oQ4e MTP redujo el tiempo total de 1.943,954 s a 893,126 s, combinando el abaratamiento por llamada (oQ4e con MTP) con la reducción de trabajo del agente.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 17,5 GB y el checkpoint pesa aproximadamente 16 GiB en cuatro shards safetensors.
- Memoria unificada: el autor lo probó en un Apple M3 Ultra; no se especifica la cantidad mínima de memoria unificada necesaria.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa, ya que el checkpoint está empaquetado para oMLX y MLX, no para CUDA.
- GPU de consumo: no aplica; el destino son equipos Apple Silicon con memoria unificada suficiente para alojar 16 GiB más el contexto.
- Despliegue: exclusivamente oMLX 0.8.2 o compatible, cargando el directorio como modelo local y manteniendo MTP nativo activado. No es GGUF y no está pensado para llama.cpp; para ese runtime existe la conversión GGUF de los autores.
- Latencia y throughput: 65,95 tok/s de decodificación agregada en el servidor oMLX del autor, con otros modelos residentes; el tiempo total por carga de trabajo de agente fue de 893,126 s en seis intentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Aule14/Qwen3.8-27B-super-adapter-oQ4e-mtp | 27,78B | no disponible | safetensors / oMLX (MLX) | apache-2.0 | 4 bits oQ4e, MTP nativo, adaptador de agente fusionado |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | BF16 / múltiples runtimes | apache-2.0 | Sin adaptador; referencia de calidad upstream |
| harness-hub/Qwen3.8-27B-super-adapter | no disponible | no disponible | PEFT LoRA | apache-2.0 | Adaptador original, requiere aplicación sobre la base |
| harness-hub/Qwen3.8-27B-super-adapter-GGUF | no disponible | no disponible | GGUF / llama.cpp | apache-2.0 | Conversión para llama.cpp de los autores |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación local se basa en seis intentos por modelo, suficiente como sondeo de ingeniería pero no como ranking de calidad estadísticamente estable.
- Una de las tareas de inventario tenía un contrato de salida ambiguo y concentró la diferencia de calidad observada.
- La latencia absoluta se midió con otros modelos residentes en el mismo servidor oMLX.
- Los resultados locales solo aplican a Hermes Agent; el checkpoint no se evaluó localmente en pi ni en OpenCode.
- La cuantización puede alterar el comportamiento del modelo; los números locales no sustituyen a los resultados en BF16 y vLLM publicados por los autores del adaptador.
- El soporte de idiomas declarado se limita a inglés y ruso, lo que excluye el castellano en los metadatos.
- Requiere oMLX 0.8.2 o compatible y metadatos de cuantización propios; no es portable a llama.cpp ni a runtimes CUDA sin reconversión.
- Antes de redistribuir o desplegar comercialmente conviene revisar las model cards upstream de Qwen y harness-hub, aunque la licencia declarada es apache-2.0.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Aule14/Qwen3.8-27B-super-adapter-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador PEFT original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Conversión GGUF de los autores: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Artículo en Hermes Agent: https://hermes-agent.ru/news/qwen38-super-adapter-hermes/
- Espejo en Telegra.ph: https://telegra.ph/Qwen38-s-adapterom-pod-Hermes-Agent-11-28
