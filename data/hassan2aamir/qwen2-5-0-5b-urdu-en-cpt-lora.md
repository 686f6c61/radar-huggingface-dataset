# hassan2aamir/qwen2.5-0.5b-urdu-en-cpt-lora

## Resumen

`hassan2aamir/qwen2.5-0.5b-urdu-en-cpt-lora` es un adaptador LoRA publicado por el autor independiente hassan2aamir sobre el modelo base Qwen/Qwen2.5-0.5B, entrenado para adaptar un modelo pequeño de 0,5 mil millones de parámetros al urdu manteniendo capacidades en inglés. Se trata de un proyecto académico de la asignatura CS-417 Large Language Models (NUST SEECS) orientado a explorar preentrenamiento continuo (continual pre-training, CPT) y ajuste supervisado (SFT) sobre un modelo ya instruido.

El adaptador resuelve el problema de baja cobertura del urdu en modelos pequeños preentrenados predominantemente en inglés y chino: primero realiza CPT sobre texto en urdu limpio con un 30 % de búfer de repetición en inglés para mitigar el olvido catastrófico, y después aplica SFT sobre instrucciones bilingües urdu/inglés con la plantilla ChatML. Es relevante ahora porque demuestra un flujo reproducible de adaptación lingüística con LoRA en modelos de tamaño reducido, desplegables en hardware modesto, y porque publica los pesos del adaptador bajo licencia Apache 2.0, compatible con el base model.

El repositorio ocupa aproximadamente 0,1 GB, lo que concuerda con un adaptador LoRA y no con pesos completos. En el momento de la consulta el modelo registra 0 descargas y 0 likes, y la pipeline no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptadores LoRA; arquitectura interna del base no detallada en la información proporcionada |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 0,5B; rango r=64 en CPT y r=32 en SFT) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ur (urdu), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros. El entrenamiento se dividió en dos fases. En la primera, continual pre-training sobre texto en urdu limpio con un búfer de repetición del 30 % en inglés, usando LoRA con rango r=64; el búfer de replay busca reducir el olvido catastrófico de las capacidades originales en inglés. En la segunda, SFT sobre instrucciones bilingües urdu/inglés con la plantilla ChatML, usando LoRA con rango r=32.

No se documenta en la información proporcionada el número de tokens de entrenamiento, la composición exacta del corpus de urdu, el optimizador, la tasa de aprendizaje, ni si se emplearon RLHF o DPO. El adaptador debe aplicarse sobre el base model; el ejemplo de la model card carga las clases `AutoModelForCausalLM` y `AutoTokenizer` directamente desde el identificador del repositorio, lo que implica que la carga conjunta del base y del adaptador está prevista por la librería transformers.

## Capacidades

- Generación de texto en urdu e inglés.
- Instrucciones conversacionales mediante la plantilla ChatML, como muestra el ejemplo de la model card con una pregunta en urdu.
- Adaptación a registro/ortografía del urdu derivada del preentrenamiento continuo sobre texto en urdu limpio.
- Preservación parcial de capacidades en inglés gracias al búfer de repetición del 30 % durante el CPT.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá de urdu e inglés indicados en los metadatos.

## Casos de uso

- Asistentes conversacionales en urdu: uso del modelo con `apply_chat_template` y la plantilla ChatML para diálogos simples en urdu, adecuado porque el adaptador fue entrenado con SFT bilingüe sobre ese formato.
- Experimentación académica en CPT y LoRA: reproducción del pipeline de preentrenamiento continuo con búfer de replay, útil en entornos docentes con recursos de cómputo limitados.
- Evaluación de olvido catastrófico: comparación de respuestas en inglés antes y después de aplicar el adaptador para medir el impacto del CPT con 30 % de replay.
- Generación de texto breve en urdu en dispositivos modestos: al ser un base de 0,5B con adaptador LoRA, puede ejecutarse en una GPU de consumo, lo que permite probar la calidad del urdu sin infraestructura grande.
- Base para prototipos de traducción/paráfrasis urdu-inglés de un solo turno: aunque no hay datos de calidad publicados, el SFT bilingüe con ChatML permite plantear instrucciones simples.
- Estudio de plantillas de chat: validar que la plantilla ChatML aplicada correctamente en el tokenizer del adaptador produce prompts bien formados.
- Punto de partida para ajustes posteriores específicos: el adaptador puede cargarse en transformers y continuar entrenando con datos propios en urdu o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se han publicado mediciones en la información proporcionada; al estar sobre un base de 0,5B, el adaptador añade un peso mínimo respecto al base (el repositorio de 0,1 GB corresponde al adaptador).
- GPU recomendadas: no disponibles en la información; cualquier GPU de consumo con soporte de PyTorch y transformers debería poder cargar el base de 0,5B junto con el adaptador.
- Cabe en GPU de consumo: previsiblemente sí (Qwen2.5-0.5B), pero no hay datos explícitos en la información proporcionada.
- Opciones de despliegue: carga directa con `transformers` según la model card; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-en-cpt-lora | LoRA sobre 0,5B | No disponible | CPT urdu + SFT urdu/inglés | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en esta ficha | Base, sin adaptación específica a urdu | apache-2.0 | Hugging Face (modelo base) |
| Otros modelos para urdu de 0,5B-1B | No disponible | No disponible | No disponible | No disponible | No consultado |

No se dispone de datos para comparar rendimiento frente a modelos de la misma tarea (por ejemplo, bases específicas para urdu).

## Limitaciones y advertencias

- Tamaño muy reducido (0,5B): las respuestas en urdu y la coherencia en inglés estarán limitadas en comparación con modelos de miles de millones de parámetros.
- No hay benchmarks publicados; no es posible verificar la calidad del adaptador.
- El CPT solo incluyó un 30 % de replay en inglés; puede haber degradación de capacidades en inglés, pero no se cuantifica.
- Riesgo de alucinación típico de modelos de 0,5B, mayor en un idioma de bajo recurso como el urdu.
- La model card no documento datos de sesgo; se desconoce el sesgo de los datos de urdu usados.
- La arquitectura y los detalles internos del adaptador no están documentados en la información proporcionada.
- Licencia apache-2.0 en el adaptador; el uso comercial está permitido por la licencia, pero el autor no documenta cláusulas adicionales ni términos de atribución específicos.
- Proyecto académico (CS-417 NUST SEECS) sin mantenimiento declarado; la pipeline no está definida y no hay descargas ni likes al consultar.
- No se documentan restricciones de contexto ni longitud máxima; hay que verificar en el base Qwen2.5-0.5B al integrarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hassan2aamir/qwen2.5-0.5b-urdu-en-cpt-lora
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-0.5B
