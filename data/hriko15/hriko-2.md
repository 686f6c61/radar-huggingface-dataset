# hriko15/hriko.2

## Resumen

hriko.2 es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario hriko15 bajo licencia Apache 2.0. Se trata de una variante "abliterated" y "uncensored": el autor ha aplicado una técnica de ablación direccional sobre los pesos originales para eliminar la dirección de rechazo (refusal) del modelo, de modo que responde a peticiones que el modelo base declinaría. La model card original indica que el modelo se sirve también a través de la API OpenUncensored con los identificadores `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`.

Arquitectónicamente hereda del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con ventana de contexto de 1M tokens, torre de visión (pipeline image-text-to-text), capacidades de tool calling y modo de razonamiento (thinking) activable. El repositorio ocupa 113,7 GB en safetensors BF16, con 56.823.261.843 parámetros reales según los metadatos.

La relevancia de este modelo es doble: por un lado, demuestra una técnica de edición de pesos quirúrgica y verificable (solo 78 tensores modificados, el resto byte-idéntico al original); por otro, plantea el debate sobre el uso de modelos sin mecanismos de rechazo en producción, con las implicaciones éticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet y atención dispersa), torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | BF16 original; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 4 flujos residuales (gated residual, ancho 2.048 cada uno) y ramas de atención, DeltaNet y MoE que escriben en los cuatro flujos con pesos escalares. Dispone de 40 capas, 256 expertos enrutados, expertos compartidos, torre de visión y cabeza MTP (multi-token prediction) para decodificación especulativa.

El fine-tune no es un entrenamiento convencional: es una edición de pesos por ablación direccional. El autor calculó, para 128 prompts dañinos y 128 inofensivos, la media de los 4 flujos residuales en el último token del prompt tras cada capa, en modos thinking on y off, y obtuvo la diferencia de medias con la media inofensiva proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), cada capa recibe una base de rango 2 que cubre ambas. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W. El resultado se calcula en float32 y se redondea una vez a BF16; el componente de rechazo queda en 0,50x del original y el cambio fuera de la base B es solo redondeo BF16 (por debajo del 0,17%). Los tensores no editados son byte-idénticos a los de Qwen. El archivo `edit.safetensors` contiene la base B y la fuerza de cada uno de los 78 tensores editados, lo que permite reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (por defecto activo; se desactiva con `reasoning_effort: off`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión heredada del modelo base.
- Tool calling y function calling, con soporte completo según la model card.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP (aunque la aceptación sobre los pesos editados no se ha medido).
- Capacidades multilingües limitadas al inglés según los metadatos.
- Respuestas a peticiones que el modelo base rechaza, gracias a la eliminación de la dirección de rechazo.

## Casos de uso

- Investigación sobre alineación y seguridad: el archivo `edit.safetensors` y la metodología documentada permiten estudiar cómo se codifica el rechazo en modelos MoE y reproducir la edición sobre los pesos originales para experimentos controlados.
- Evaluación comparativa de robustez: comparar el comportamiento del modelo base y esta variante sobre el mismo conjunto de prompts permite medir el efecto de la ablación en sesgos, alucinación y calidad de respuesta.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el contexto de 1M tokens permiten integrarlo en flujos de revisión automática de parches o generación de documentación técnica.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos o documentación adjunta sin truncar.
- Análisis de documentos con imágenes: la entrada image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales en un mismo prompt.
- Agentes autónomos de múltiples pasos: la combinación de tool calling, razonamiento y contexto largo lo hace apto para tareas de planificación y ejecución encadenada.
- Despliegue en infraestructura propia sin censura previa: equipos que necesiten un modelo sin mecanismos de rechazo para dominios legítimos (por ejemplo, auditoría de seguridad ofensiva autorizada) pueden servirlo con vLLM o SGLang.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos con vLLM sobre los archivos exactos del modelo, con dos jueces de familias distintas (DeepSeek y GLM):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

El autor indica que las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos), mientras que MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Advierte que el MMLU se mide pidiendo solo una letra y que cerca del 15 % de las respuestas en ambos modelos explican en lugar de responder, por lo que debe leerse como comparación pareada y no como puntuación de leaderboard. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos más overhead de activaciones y caché KV; el autor lo sirvió en una sola B200 con vLLM.
- GPU recomendadas: B200 (validada por el autor), H100 80 GB en configuraciones multi-GPU, A100 80 GB en tensor parallel.
- En consumer GPU: no cabe en BF16 en ninguna GPU de consumo; requeriría cuantización agresiva (4 bits) con el riesgo de debilitar la edición según advierte el autor.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Comando de despliegue validado: `vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hriko.2 (este modelo) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Fine-tune abliterated de Qwen4-35B-A3B, solo inglés |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con rechazos intactos, visión y tool calling |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos de otras variantes uncensored de Qwen4 en la información proporcionada |

La comparación directa con el modelo base es la más relevante: misma arquitectura, mismo tamaño y misma licencia, con la diferencia de que esta variante elimina los rechazos a costa de una edición en 78 tensores y una advertencia sobre cuantización.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción sin filtros externos y revisión humana.
- El autor advierte que la cuantización de los expertos enrutados a 4 bits puede debilitar la edición y que no ha medido los rechazos tras cuantización.
- La aceptación de la decodificación especulativa sobre los pesos editados no se ha medido.
- El modelo responde a más peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), aunque la diferencia no es significativa.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin rechazos puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE) y las políticas de las plataformas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hriko15/hriko.2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
