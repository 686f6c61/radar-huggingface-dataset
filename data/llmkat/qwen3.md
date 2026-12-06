# llmkat/qwen3

## Resumen

llmkat/qwen3 es un artefacto de prueba (test fixture) publicado por el usuario llmkat, no un modelo de lenguaje funcional. Su propósito es verificar la corrección de motores de inferencia como vLLM o SGLang: el modelo ejecuta una persecución de punteros (pointer chase) sobre el prompt y produce tokens deterministas cuya respuesta correcta se conoce de antemano. Cualquier desviación en la salida indica un fallo en el motor de servicio, típicamente en la gestión de bloques de caché KV o en la decodificación especulativa.

Se trata de la misma pieza que llmkat/llama, pero reconstruida con la arquitectura de Qwen3 y sus normalizaciones q/k por cabeza (per-head q/k norms). El repositorio es extremadamente pequeño: 7.771.520 parámetros totales según los pesos safetensors, con un tamaño de repo de 0,0 GB. Está pensado para ejecutarse en cualquier motor compatible con transformers y validar cada token contra la respuesta esperada mediante el script check.py del proyecto.

Su relevancia es práctica para ingenieros de infraestructura de IA: permite aislar errores de implementación en servidores de inferencia (prefix caching, decodificación especulativa, gestión de KV-cache) con una señal de error de aproximadamente 39 nats por token, muy por encima de cualquier diferencia de redondeo numérico. No debe confundirse con un Qwen3 real de Alibaba; es un fixture de pruebas con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con normalizaciones q/k por cabeza (per-head q/k norms) |
| Parámetros totales | 7.771.520 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de Qwen3, incluyendo las normalizaciones q/k por cabeza características de esa familia, pero con un tamaño mínimo de 7.771.520 parámetros. No ha sido entrenado como modelo de lenguaje: su comportamiento es determinista y consiste en seguir una cadena de punteros sobre el propio prompt, devolviendo tokens cuya respuesta correcta está predefinida.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO). La model card indica explícitamente que es un test fixture para motores de servicio y no un modelo de lenguaje. La innovación relevante no es arquitectónica sino metodológica: cada token correcto gana por unos 39 nats, de modo que un token erróneo señala un fallo del motor (lectura de bloque KV incorrecto) y no una diferencia de redondeo.

## Capacidades

- No genera lenguaje natural: su salida es una persecución de punteros determinista sobre el prompt.
- Verificación de motores de inferencia: validación token a token contra la respuesta conocida mediante check.py.
- Prueba de prefix caching: se ejecuta con `--enable-prefix-caching` en vLLM.
- Prueba de decodificación especulativa: compatible con un modelo draft (llmkat/llama-draft) y `num_speculative_tokens`.
- Compatible con motores como vLLM y SGLang (etiquetados en el repo) y con text-generation-inference.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido convencional.

## Casos de uso

- Validación de despliegues vLLM: servir el modelo con `vllm serve llmkat/qwen3 --enable-prefix-caching` y comparar cada token con la respuesta esperada para detectar fallos en la gestión de bloques KV.
- Pruebas de decodificación especulativa: configurar `--speculative-config` con llmkat/llama-draft y verificar que los tokens aceptados coinciden con la respuesta conocida.
- Integración continua de motores de inferencia: incluir check.py en pipelines de CI para detectar regresiones en nuevas versiones de vLLM, SGLang o TGI antes de desplegar.
- Diagnóstico de caché KV: aislar errores de lectura de bloques cuando un motor produce salidas incorrectas en producción, usando el margen de 39 nats como criterio de fallo.
- Comparación entre motores: ejecutar el mismo fixture en vLLM y SGLang para contrastar el comportamiento de sus respectivas implementaciones de prefix caching.
- Verificación de parches y builds personalizados: validar que una compilación modificada del motor mantiene la corrección token a token antes de promoverla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el margen de aproximadamente 39 nats por token correcto frente a tokens incorrectos, que actúa como criterio de verificación y no como métrica de calidad lingüística.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 7.771.520 parámetros en safetensors, los pesos ocupan del orden de decenas de MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte para vLLM o SGLang; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con memoria suficiente para el motor de inferencia.
- Opciones de despliegue: vLLM, SGLang, text-generation-inference y cualquier motor compatible con transformers.
- Latencia y throughput: no disponibles; al ser un fixture determinista, el interés está en la corrección, no en el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llmkat/qwen3 | 7.771.520 | no disponible | Test fixture de motores de inferencia | MIT | Hugging Face |
| llmkat/llama | no disponible | no disponible | Test fixture equivalente en arquitectura Llama | MIT (según repo) | Hugging Face |
| llmkat/llama-draft | no disponible | no disponible | Modelo draft para decodificación especulativa | MIT (según repo) | Hugging Face |

No se conocen otros fixtures comparables en la información disponible; la comparación con modelos de lenguaje reales de la familia Qwen3 no procede por diferencia de propósito.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni ninguna tarea lingüística.
- Su salida solo tiene sentido frente al script check.py y la respuesta esperada; fuera de ese contexto, los tokens carecen de utilidad.
- No se dispone de información sobre sesgos, alucinación o limitaciones idiomáticas porque no aplica a su función.
- La licencia MIT permite uso comercial del artefacto, pero su único uso razonable es la verificación de motores.
- El tamaño de repo indicado (0,0 GB) y el número de descargas (76) sugieren un artefacto de nicho; conviene verificar la integridad de los pesos antes de usarlo en CI.
- No se dispone de información sobre longitud de contexto soportada ni sobre cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmkat/qwen3
- Modelo equivalente en arquitectura Llama: https://huggingface.co/llmkat/llama
- Modelo draft para decodificación especulativa: https://huggingface.co/llmkat/llama-draft
- Repositorio del proyecto: https://github.com/sansblues/llmkat
