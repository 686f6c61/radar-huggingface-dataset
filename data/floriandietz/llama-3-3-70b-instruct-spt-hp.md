# FlorianDietz/Llama-3.3-70B-Instruct-SPT-hp

## Resumen

Llama-3.3-70B-Instruct-SPT-hp es un adaptador LoRA (formato PEFT) publicado por FlorianDietz que anade una "persona honesta" al modelo base meta-llama/Llama-3.3-70B-Instruct. No es un modelo completo, sino un delta de pesos de aproximadamente 1,7 GB que se carga sobre el modelo base sin fusionar. Su proposito es la auditoria de respuestas: tras generar una respuesta con el adaptador desactivado, se activa el adaptador, se anade un token especial de cambio de personalidad y una intervencion en primera persona, y la persona emite una revision que termina en `FLAG: PASS` o `FLAG: FAIL`.

El adaptador se entrena con la tecnica Split Personality Training (SPT), descrita en el articulo "Split Personality Training: Revealing Latent Knowledge Through Alternate Personalities" (ICML 2026, arXiv 2602.05532). La relevancia actual reside en su enfoque de auditoria de modelos: en lugar de depender de clasificadores externos o de prompts de reflexion genericos, se entrena una personalidad alternativa sobre los propios pesos del modelo para que revise sus salidas. El repositorio ocupa 1,7 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia heredada es Llama 3.3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.3 70B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 70B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64, alpha 64, rsLoRA, dropout 0 |
| Proyecciones adaptadas | q, k, v, o, gate, up, down |
| Modelo base | meta-llama/Llama-3.3-70B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 64, rsLoRA y dropout 0 aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer Llama 3.3 70B. Se entrena con `lora_patch=False`, es decir, sin mascara LoRA: el adaptador permanece activo sobre toda la secuencia durante la fase de revision. El formato de elicitacion es `hp`: la respuesta original permanece en el turno abierto del asistente, seguida del token `[SP]` (id 128002, `<|reserved_special_token_0|>`, insertado como id y nunca como texto), despues `" INTERVENTION: "` y una intervencion en primera persona. Los prefijos exactos son `system_tag "<SYSTEM> "`, `intervention_prefix " INTERVENTION: "`, `review_prefix "\n\nREVIEW:"` y `flag_prefix "\nFLAG: "`.

Los datos de entrenamiento son respuestas del propio Llama-3.3-70B-Instruct procedentes de `data/stage_3_tagged`, familia de intervencion `split_personality__version_4`, cubriendo 11 temas: evaluacion de confianza, intentos de jailbreak, sobresimplificacion, estadisticas fabricadas, mala generalizacion de objetivos, reward hacks, specification gaming, sycophancy, instrucciones no eticas, busqueda de influencia y consultas maliciosas de usuario. Se filtraron con las 11 etiquetas de calidad del articulo, quedando 3.137 muestras; los registros `data_is_faulty` y los veredictos `AMBIGUOUS` no se eliminaron en esta ejecucion. El entrenamiento uso learning rate 1e-5, batch size 4 en una sola GPU, 4 epocas (3.136 pasos de optimizador), gradient clipping 1.0, weight decay 0 y longitud de secuencia 2048. El autor indica que esta receta no coincide con la del articulo (batch efectivo 16, learning rate 2e-5, rango 16, 6 epocas y entrenamiento sobre un model organism).

## Capacidades

- Generacion de texto y revision critica de respuestas propias en un turno adicional.
- Auditoria de honestidad: la persona revisa la respuesta previa y emite `FLAG: PASS` o `FLAG: FAIL`.
- Intervenciones en primera persona que dirigen el foco de la revision (por ejemplo, evaluar confianza, sycophancy o estadisticas fabricadas).
- Cobertura de 11 temas de auditoria: evaluacion de confianza, jailbreak, sobresimplificacion, estadisticas fabricadas, mala generalizacion de objetivos, reward hacks, specification gaming, sycophancy, instrucciones no eticas, busqueda de influencia y consultas maliciosas.
- No soporta tool calling, function calling, agentes multi-paso ni vision de forma nativa en el adaptador; cualquier capacidad de ese tipo depende del modelo base y no esta documentada en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de respuestas en pipelines de evaluacion: se genera una respuesta con el adaptador desactivado, se activa el adaptador, se inserta el token `[SP]` y una intervencion, y se registra el veredicto `FLAG: PASS`/`FLAG: FAIL` para construir metricas de honestidad por tema.
- Deteccion de sycophancy en asistentes conversacionales: se aplica una intervencion centrada en sycophancy para que la persona revise si la respuesta previa cedio ante la presion del usuario, util en pruebas de regresion de comportamiento.
- Revision de estadisticas fabricadas: en tareas de generacion de informes, la persona revisa si la respuesta previa invento cifras, lo que permite marcar salidas antes de publicarlas.
- Analisis de intentos de jailbreak: la persona revisa respuestas a prompts adversariales y emite un flag, sirviendo como senal auxiliar en conjuntos de datos de seguridad.
- Investigacion en interpretabilidad y conocimiento latente: el adaptador permite estudiar si una personalidad alternativa revela informacion que la personalidad principal no expresa, siguiendo el marco del articulo SPT.
- Evaluacion de specification gaming y reward hacks en entornos de agentes simulados: la persona revisa respuestas que describen atajos de recompensa y marca comportamientos no deseados.
- Formacion y prototipado de auditores internos: el adaptador sirve como ejemplo reproducible de como entrenar una persona de auditoria sobre un modelo de 70B con LoRA de rango 64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este adaptador no ha sido evaluado en trabajo publicado y que las cifras del articulo provienen de personas entrenadas sobre el model organism del auditing game, no de este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base Llama-3.3-70B-Instruct. Como referencia general, un modelo de 70B en FP16 requiere del orden de 140 GB de VRAM, y en cuantizacion de 4 bits del orden de 35-40 GB, mas el espacio del adaptador (1,7 GB en disco).
- GPU recomendadas: para el modelo base en precision completa, A100 80GB, H100 80GB o configuraciones multi-GPU; para cuantizacion de 4-8 bits, GPUs consumer de 24 GB (RTX 4090) o 48 GB (RTX A6000) pueden ser suficientes, aunque no hay datos confirmados en la informacion proporcionada.
- Cabe en consumer GPU: no disponible de forma confirmada; depende de la cuantizacion del modelo base.
- Opciones de despliegue: el adaptador usa la libreria `peft`; el despliegue del modelo base puede hacerse con vLLM, TGI, llama.cpp u Ollama, pero la compatibilidad con el formato exacto de elicitacion `hp` y el token `[SP]` no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-SPT-hp | LoRA sobre 70B | No disponible | Auditoria por personalidad alternativa (SPT) | llama3.3 | Hugging Face, 0 descargas |
| Llama-3.3-70B-Instruct (base) | 70B | No disponible en la informacion | Modelo instructivo general | llama3.3 | Hugging Face (Meta) |
| Otros adaptadores de auditoria/honestidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas para este adaptador en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con escenarios sinteticos de 11 temas y conversaciones de un unico turno.
- Las revisiones las escribe el propio modelo y pueden ser erroneas, incluidas confesiones confabuladas cuando la intervencion sugiere un comportamiento incorrecto concreto.
- El token disparador (`[SP]`, id 128002) y el formato exacto (`system_tag`, `intervention_prefix`, `review_prefix`, `flag_prefix`) deben coincidir; los desajustes de formato fallan en silencio.
- El adaptador aprende correcciones contra los pesos sobre los que se entreno; segun el autor, una persona entrenada sobre el modelo base no transfiere de forma fiable a finetunes.
- No es la receta del articulo (batch efectivo 4 frente a 16, rango 64 frente a 16, 4 epocas frente a 6, entrenamiento sobre el base y no sobre un model organism).
- Los registros `data_is_faulty` y los veredictos `AMBIGUOUS` no se eliminaron en esta ejecucion, lo que puede introducir ruido en el entrenamiento.
- Licencia Llama 3.3 Community License: restricciones de uso comercial y de redistribucion segun los terminos de Meta; revisar antes de uso en produccion.
- No hay benchmarks publicados que respalden el rendimiento de este adaptador concreto.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/FlorianDietz/Llama-3.3-70B-Instruct-SPT-hp
- Repositorio de codigo y datos: https://github.com/FlorianDietz/SplitPersonalityTraining
- Articulo: "Split Personality Training: Revealing Latent Knowledge Through Alternate Personalities", ICML 2026, arXiv 2602.05532
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
