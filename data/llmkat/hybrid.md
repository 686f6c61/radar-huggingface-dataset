# llmkat/hybrid

## Resumen

llmkat/hybrid es un checkpoint construido a mano por el autor llmkat (usuario de Hugging Face) cuyo propósito no es generar lenguaje, sino servir como fixture de pruebas para motores de inferencia LLM. Concretamente, reproduce la arquitectura Qwen3.5 (dos capas Gated DeltaNet y una capa de atención con compuertas) y está diseñado para que su salida greedy sea conocida en forma cerrada: el modelo se limita a seguir un "pointer chase" sobre el prompt, de modo que cada token correcto se puede verificar contra una respuesta precalculada.

El modelo tiene 58.015.616 parámetros totales (unos 58 millones) y un tamaño de repositorio de 0,1 GB, lo que lo convierte en un artefacto ligero y rápido de cargar. Su interés radica en que permite validar aspectos del servidor que normalmente son difíciles de comprobar de forma determinista: la correcta lectura de bloques de caché KV, la gestión del estado recurrente (recurrent-state caching) y la decodificación especulativa con un modelo draft.

Es, por tanto, una herramienta de ingeniería para equipos que desarrollan o mantienen motores como vLLM o SGLang, no un modelo de propósito general. Se distribuye bajo licencia MIT y con la etiqueta de librería transformers, con soporte declarado para vLLM y SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Qwen3.5: 2 capas Gated DeltaNet + 1 capa de atención con compuertas |
| Parámetros totales | 58.015.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una reproducción a pequeña escala del diseño Qwen3.5, que combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal con compuertas) con una capa de atención con compuertas. El modelo no ha sido entrenado en el sentido convencional: los pesos se construyen a mano para que la salida greedy sea determinista y verificable. Los registros de la pointer chase viven en el estado recurrente, lo que permite comprobar que el motor de inferencia gestiona correctamente dicho estado además de la caché KV clásica.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el modelo no se entrena con esos procedimientos. La innovación técnica relevante es su utilidad como oráculo: cada token correcto gana por unos 39 nats, de modo que un token erróneo indica un fallo del motor (lectura de bloque KV incorrecta o estado recurrente mal gestionado) y no una diferencia de redondeo.

## Capacidades

- Verificación determinista de motores de inferencia: la salida greedy es conocida en forma cerrada y se puede comparar token a token.
- Comprobación de caché KV: valida que el servidor lee el bloque correcto de la caché.
- Comprobación de estado recurrente (recurrent-state caching): los registros de la pointer chase residen en el estado recurrente.
- Compatibilidad con decodificación especulativa: se puede servir junto a llmkat/qwen3.5-draft con num_speculative_tokens.
- Compatible con vLLM y SGLang, incluyendo la flag --enable-prefix-caching.
- No soporta generación de lenguaje natural, tool calling, agentes, visión, audio ni capacidades multilingües; su comportamiento se limita a seguir un puntero sobre el prompt.

## Casos de uso

- Validación de motores de serving en CI: ejecutar check.py contra un servidor vLLM o SGLang y comparar cada token con la respuesta conocida para detectar regresiones en la gestión de caché.
- Pruebas de prefix caching: servir el modelo con --enable-prefix-caching y verificar que la reutilización de prefijos no altera la salida determinista.
- Verificación de decodificación especulativa: arrancar el modelo con su draft (llmkat/qwen3.5-draft) y comprobar que la aceptación de tokens especulativos produce exactamente la misma secuencia que la decodificación normal.
- Depuración de estado recurrente: usar la pointer chase para confirmar que el motor persiste y recupera correctamente el estado recurrente entre pasos.
- Pruebas de integración de nuevas versiones de motores: comparar la salida antes y después de actualizar vLLM o SGLang para aislar fallos de lectura de bloques KV.
- Validación de pipelines de cuantización o de cambios en el runtime: al ser un modelo de 58 M de parámetros, se puede desplegar rápidamente en entornos de test sin coste de GPU significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo no está pensado para evaluarse con MMLU, HumanEval ni GSM8K; su métrica de referencia es la coincidencia exacta token a token con la salida conocida, con un margen de aproximadamente 39 nats por token correcto.

## Requisitos de hardware

- VRAM estimada: muy baja; con 58 M de parámetros y pesos en safetensors de 0,1 GB, la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con suficiente memoria para el runtime del motor (por ejemplo, RTX 4090, A100, H100); no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos unos pocos GB de VRAM para el motor.
- Opciones de despliegue: vLLM (con soporte de prefix caching y speculative decoding) y SGLang; también transformers por la etiqueta de librería.
- Latencia y throughput: no disponibles; al ser un fixture de test, el objetivo es la corrección, no el rendimiento.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros fixtures de test comparables con la misma arquitectura híbrida y salida determinista.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto útil, no razona, no programa y no responde preguntas.
- Solo sigue una pointer chase sobre el prompt; cualquier uso fuera de la verificación de motores carece de sentido.
- No se dispone de información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no se entrena con datos naturales.
- La licencia MIT permite uso comercial, pero el modelo no aporta valor fuera del testing de infraestructura.
- La longitud de contexto y los tipos de cuantización no están documentados; conviene consultar el repositorio de GitHub para detalles y límites.
- El nombre del repositorio (llmkat/hybrid) y el título de la model card (llmkat/qwen3.5) no coinciden; verificar el identificador correcto al servir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/llmkat/hybrid
- Repositorio GitHub: https://github.com/sansblues/llmkat
- Modelo draft para decodificación especulativa: https://huggingface.co/llmkat/qwen3.5-draft (referenciado en la model card)
