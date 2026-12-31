# lwa111/Qwen4-35B-A3B-Unbound-Q6-loom

## Resumen

Qwen4-35B-A3B-Unbound-Q6-loom es un paquete de despliegue para el modelo de chat multimodal (texto e imagen) Qwen4-35B-A3B-Unbound, un fine-tune de la familia Qwen4 de arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario lwa111 (repositorio lwa111/Qwen4-35B-A3B-Unbound-Q6-loom) y está empaquetado para el runtime Loom/Lemonade sobre AMD Strix Halo, no como un modelo nuevo: conserva los pesos del fine-tune original de nokeepai y añade la configuracion, los programas de ejecucion y la cuantizacion Q6_K-Paired.

El paquete es relevante porque demuestra un patron de distribucion de modelos grandes para hardware de consumo: el repositorio no copia los ~54 GB de pesos, sino que apunta al repositorio GGUF upstream en una revision concreta y reutiliza la cache local si los pesos ya estan descargados. Incluye ademas un cabezal MTP Q8_0 como sidecar para decodificacion especulativa (profundidad de borrador 3) y un proyector de vision en BF16 para entrada de imagenes.

La ventana de contexto nativa es de 1.048.576 tokens, aunque el preset de despliegue en Lemonade trabaja con 262.144 tokens, 4.096 tokens de salida y 4 filas de concurrencia. El modelo activa un modo de razonamiento con etiquetas think habilitado por defecto y conmutable por peticion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con componentes de state space y atencion; el paquete incluye proyector de vision |
| Parametros totales | 35B (denominacion del modelo, Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; preset de Loom/Lemonade con 262.144 tokens, prefilling de 4.096 y maximo 4.096 tokens de salida |
| Tipos de cuantizacion | Q6_K-Paired con mezcla Q8_0/Q6_K por capa en los expertos MoE; cabezal MTP externo en Q8_0; proyector de vision en BF16; algunos tensores en F32 |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos shards (~54 GB en total) mas mmproj-BF16.gguf y MTP Q8_0 como sidecar |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros con 3B activos denominado Qwen4-35B-A3B. La model card del paquete menciona explicitamente tensores de atencion, tensores de state space (SSM) y proyecciones de hiper-conexion, por lo que la arquitectura es hibrida entre atencion y SSM, ademas de incluir un modulo de vision para entrada de imagenes (proyector mmproj en BF16 y un codificador WMMA para la atencion visual).

La distribucion cuantizada presenta una complejidad inusual: la tabla de embeddings por capa (`per_layer_token_embd.weight`, 128 x 160.003.584) se almacena en Q8_0 (21,76 GB) y se lee bajo demanda desde NVMe en lugar de mantenerse residente. Los expertos MoE estan mezclados por capas: `ffn_gate_exps` y `ffn_up_exps` en Q8_0 en las capas 0-9 y 39, y Q6_K en 10-38; `ffn_down_exps` en Q8_0 en 0-8, 31, 35 y 39, y Q6_K en el resto. Esto implica que el paquete Q6 usa programas de Loom especificos de Q6 y no puede reutilizar los de la variante Q4. El bloque MTP Q4_0 embebido en `blk.40` se sustituye en tiempo de carga por el sidecar Q8_0 externo.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron RLHF o DPO al fine-tune Unbound. La model card advierte explicitamente de que el fine-tune Unbound responde a instrucciones sensibles o daninas sin rechazos de seguridad por capas.

## Capacidades

- Generacion de texto multimodal: acepta contenido de tipo `text` e `image_url` en una estructura compatible con OpenAI.
- Razonamiento con modo thinking conmutable mediante etiquetas think; habilitado por defecto con `reasoning_effort_default: high`.
- Seleccion de esfuerzo de razonamiento: acepta `low`, `high` y `xhigh`; `none` desactiva el razonamiento y es equivalente a `thinking: false` o `enable_thinking: false`.
- Tool calling y function calling: la configuracion de OpenCode declara `"tools": true`.
- Ventana de contexto muy larga: hasta 262.144 tokens en el preset, con capacidad nativa declarada de 1.048.576.
- Decodificacion especulativa mediante cabezal MTP Q8_0 con profundidad de borrador 3.
- Flujos multi-turno con hasta 32 sesiones simultaneas y 64 peticiones pendientes segun el preset.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el preset admite 262.144 tokens de contexto y 32 sesiones concurrentes, lo que permite mantener conversaciones multi-turno con historial largo y varios usuarios simultaneos sin truncar el hilo.
- Analisis de documentos extensos con entrada de imagen: al soportar texto e imagen en la misma peticion, resulta adecuado para procesar informes con graficos, capturas o escaneos dentro de una ventana de contexto de 262.144 tokens.
- Razonamiento de varios pasos en local: el modo thinking con esfuerzo configurable (`low`, `high`, `xhigh`) y `max_tokens=4096` permite tareas de analisis que requieren cadena de pensamiento, acotadas por peticion segun el coste de latencia deseado.
- Asistentes de codigo con herramientas: la integracion documentada con OpenCode expone `tools: true` junto con razonamiento y vision, de modo que el modelo puede llamar a herramientas desde un IDE o CLI.
- Procesamiento por lotes sensible a latencia reducida: el cabezal MTP de decodificacion especulativa con profundidad 3 reduce el coste de generacion autoregresiva, util en pipelines de resumen masivo.
- Investigacion en entornos controlados: al ser un fine-tune sin rechazos de seguridad, sirve para estudios de robustez y evaluacion de modulacion externa, siempre que se aplique moderacion independiente antes de exponerlo.
- Despliegue en estacion de trabajo AMD Strix Halo: el paquete esta construido contra el SDK v0.3.0 de Loom y se carga con Lemonade, orientado a ejecucion local sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion titulada "Performance (bryn, Strix Halo)" cuyo contenido aparece truncado en la informacion proporcionada, por lo que no hay cifras de throughput ni latencia utilizables. Tampoco se aportan resultados de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM/VRAM compartida estimada: los pesos GGUF suman aproximadamente 54 GB en dos shards, mas el proyector de vision en BF16 y el cabezal MTP en Q8_0.
- Memoria no residente: la tabla de embeddings por capa en Q8_0 ocupa 21,76 GB y se lee bajo demanda desde NVMe, lo que exige almacenamiento rapido ademas de memoria.
- Plataforma objetivo: AMD Strix Halo con Loom/Lemonade, compilado contra SDK v0.3.0.
- GPU recomendadas: no disponible para NVIDIA u otros fabricantes; la model card solo documenta Strix Halo.
- Uso en GPU de consumo: no confirmado; el despliegue documentado no es sobre GPU dedicada, y el requisito de ~54 GB de pesos mas los tensores auxiliares queda fuera de las tarjetas de consumo habituales con 24 GB.
- Opciones de despliegue: Lemonade v0.3.0 sobre Loom (`lemonade pull` y `lemonade load`), con servicio HTTP en el puerto 13305 y API compatible con OpenAI. El bundle usa `--pool_backing=fixed` en `serve.args`.
- Limitaciones de parametros de muestreo: en Lemonade v0.3.0 solo se aceptan por peticion `temperature` (0..1), `seed`, `stop`, `stream` y `max_tokens`; `top_p`, `top_k` y `repeat_penalty` no se exponen por peticion.
- Latencia y throughput: no disponibles (seccion de rendimiento truncada en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Q6-loom (este) | 35B totales, 3B activos (MoE) | 1.048.576 nativo; 262.144 en preset | Sin benchmarks publicados en la informacion disponible | apache-2.0 | Bundle Loom para Strix Halo; pesos en repo GGUF upstream |
| lwa111/Qwen4-35B-A3B-Unbound-loom | 35B totales, 3B activos (MoE) | Configuracion no detallada | no disponible | apache-2.0 | Variante con cuantizacion Q4_K_M-Paired, mismos modelos base |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 35B totales, 3B activos (MoE) | no disponible | no disponible | Apache 2.0 segun el paquete derivado | GGUF upstream, revision b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a |
| Qwen4-35B-A3B base | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | Referenciado como origen de la familia |

La diferencia practica entre este paquete y la variante Q4 del mismo autor es la precision de los pesos y los programas de ejecucion asociados: el paquete Q6 usa programas especificos de Q6 y no puede reutilizar los de Q4, a cambio de mayor fidelidad numerica y mayor huella de memoria.

## Limitaciones y advertencias

- Riesgo de seguridad: la model card advierte de que el fine-tune Unbound responde directamente a prompts sensibles o daninos sin rechazos de seguridad por capas. Es obligatorio añadir moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o de conectarlo a herramientas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo sin rechazos, puede generar afirmaciones incorrectas con tono asertivo y sin señales de rechazo.
- Idiomas: la model card no declara cobertura linguistica, por lo que no hay garantia de calidad multilingue.
- Restricciones de licencia: Apache 2.0, con las obligaciones habituales de atribucion y distribucion de avisos; no se declaran restricciones adicionales, pero la responsabilidad por el uso sensible del fine-tune recae en el desplegador.
- Compatibilidad de cuantizacion: el paquete Q6 no es intercambiable con los programas de la variante Q4; mezclar bundles provoca cargas incorrectas.
- Dependencia de almacenamiento: la lectura bajo demanda de 21,76 GB de embeddings por capa desde NVMe condiciona la latencia si el almacenamiento es lento.
- Limitaciones de muestreo del runtime: la imposibilidad de fijar `top_p`, `top_k` y `repeat_penalty` por peticion en Lemonade v0.3.0 impide reproducir exactamente la recomendacion upstream (`--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.0`).
- Preset acotado: aunque el contexto nativo es de 1.048.576 tokens, el preset limita a 262.144 tokens y a 4.096 tokens de salida.
- Revision fijada: los pesos se referencian a una revision concreta del repositorio upstream; si esa revision cambia o se elimina, el bundle deja de ser reproducible.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados.

## Enlaces

- Repositorio del bundle: https://huggingface.co/lwa111/Qwen4-35B-A3B-Unbound-Q6-loom
- Pesos GGUF upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Revision fijada de los pesos: b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a
- Variante Loom Q4_K_M-Paired: https://huggingface.co/lwa111/Qwen4-35B-A3B-Unbound-loom
- Modelo base: nokeepai/Qwen4-35B-A3B-Unbound (sin URL directa en la informacion proporcionada)
