# Just-Dich/Swift-Qwen4-35B-A3B-QVolta

## Resumen

Swift-Qwen4-35B-A3B-QVolta es una conversión cuantizada del modelo ukisai/Swift-Qwen4-35B-A3B (a su vez derivado de Qwen/Qwen4-35B-A3B) al formato Q-Volta (`.qv`), pensado para el servidor de inferencia `qv_server` del proyecto Q-Project-LM. El autor de la conversión es Just-Dich y el modelo base es un fine-tune de la familia Qwen4 con arquitectura MoE de 35B parámetros totales y 3B activos, según se deduce de la nomenclatura A3B.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tune original, sino de un artefacto de despliegue que empaqueta los pesos del modelo base en un contenedor optimizado para un runtime específico. La conversión aplica cuantización mixta (expertos MoE a 3 bits, capas densas a 4 bits, grupo 64) y separa la tabla de embeddings n-gram PLE en un sidecar de 4 bits, reduciendo el repositorio a 42,9 GB.

El modelo es solo texto: el encoder de visión no se incluye. La licencia declarada es Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere un artefacto muy reciente o de nicho. La información pública disponible es escasa y se limita a la model card de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 196606 tokens (valor `max-context` del preset de Q-Volta) |
| Tipos de cuantizacion | Expertos MoE a 3 bits, capas densas a 4 bits, grupo 64; variante `-m8` con metadatos `meta8`/`s8z8`; tabla n-gram PLE a 4 bits en sidecar `-ngram.qv` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q-Volta `.qv` (contenedor propietario del runtime `qv_server`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B. Por la nomenclatura se trata de un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, aunque la model card de esta conversión no detalla la arquitectura interna (número de expertos, top-k, atención, etc.). Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería al modelo base y no se incluye aquí.

La innovación técnica de esta conversión es puramente de despliegue: empaqueta el backbone de texto y los pesos MTP (multi-token prediction) en contenedores `.qv` con cuantización mixta, convierte la tabla de embeddings n-gram PLE en un sidecar de 4 bits y embebe el tokenizer y la plantilla de chat (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`) dentro del contenedor principal. El preset de Q-Volta habilita decodificación especulativa vía MTP (`spec = mtp`, `draft-tokens = 1`) y caché KV en `int8_4`. La variante `-m8` añade metadatos `meta8` (`s8z8`) y búsqueda de recorte por MSE por grupo.

## Capacidades

- Generación de texto en modalidad solo texto: el encoder de visión no se incluye en la conversión.
- Razonamiento y generación de código: heredadas del modelo base Qwen4, aunque no se documentan explícitamente en esta model card.
- Decodificación especulativa mediante MTP con un token de borrador (`draft-tokens = 1`).
- Contexto largo: el preset declara `max-context = 196606` tokens.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking, visión o audio: no disponible (visión explícitamente excluida).

## Casos de uso

- Despliegue en `qv_server` con contexto largo: el preset permite servir el modelo con hasta 196606 tokens de contexto y caché KV en `int8_4`, adecuado para procesar documentos extensos o conversaciones multi-turno largas en un único servidor.
- Inferencia con restricciones de VRAM: con `weight-vram-mb = 15200`, el modelo está pensado para ejecutarse en GPUs con alrededor de 16 GB de VRAM para los pesos, lo que permite desplegarlo en hardware de gama alta de consumo o en GPUs de datacenter de gama media.
- Evaluación de la cadena de cuantización Q-Volta: útil para investigadores que quieran medir la pérdida de calidad de la cuantización mixta (3 bits en expertos, 4 bits en densas) frente al modelo base en BF16.
- Procesamiento por lotes de texto con decodificación especulativa: la combinación de MTP y `draft-tokens = 1` está orientada a reducir la latencia de generación en cargas de trabajo de solo texto.
- Integración en pipelines de solo texto que requieran plantilla de chat embebida: al incluir `chat_template.jinja` dentro del contenedor, simplifica el despliegue sin dependencias externas de tokenizer.
- Pruebas de compatibilidad de la variante `-m8`: permite validar builds de `qv_server` con soporte de metadatos `meta8` y búsqueda de recorte por MSE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 15200 MB según el preset (`weight-vram-mb = 15200`), es decir, unos 15 GB solo para los pesos del modelo.
- VRAM adicional necesaria para la caché KV en `int8_4`: no cuantificada en la información disponible; dependerá de la longitud de contexto efectiva.
- GPU recomendadas: no disponible. Por el tamaño de pesos, encajaría en GPUs con 24 GB o más (RTX 4090, A100 40/80 GB, H100), pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB de VRAM o más, pero no está confirmado por el autor.
- Opciones de despliegue: exclusivamente `qv_server` del proyecto Q-Volta; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.qv` es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-QVolta (esta ficha) | 35B totales / 3B activos | 196606 | `.qv` (Q-Volta) | Apache 2.0 | Hugging Face, runtime `qv_server` |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors | no disponible | Hugging Face |

La comparación se limita a la cadena de derivación del propio modelo; no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el encoder de visión no está incluido, por lo que no puede realizar tareas multimodales.
- Formato propietario: los pesos `.qv` solo funcionan con `qv_server`; no son compatibles con vLLM, llama.cpp, Ollama, TGI ni con safetensors estándar.
- La variante `-m8` requiere un build de `qv_server` con soporte de metadatos `meta8`; además hay que enlazar simbólicamente el sidecar `-ngram.qv` con el nombre sufijado (`ln -s swift-qwen4-35b-a3b-ngram.qv swift-qwen4-35b-a3b-m8-ngram.qv`), lo que añade un paso manual propenso a error.
- Cuantización agresiva: 3 bits en expertos MoE y 4 bits en capas densas pueden degradar la calidad frente al modelo base en BF16; no se documenta la magnitud de esa pérdida.
- Sin datos de benchmarks, idiomas ni evaluación de sesgos: no se puede verificar el rendimiento real ni el comportamiento multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base y del original Qwen4 antes de uso comercial, ya que la cadena de derivación no está completamente documentada.
- Repositorio sin descargas ni likes y creado muy recientemente: no hay evidencia de comunidad ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Just-Dich/Swift-Qwen4-35B-A3B-QVolta
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Q-Volta: https://github.com/Q-Project-LM/q-volta
