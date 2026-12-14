# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de openbmb/MiniCPM5-15B-A2.5B, un transformer de mezcla de expertos (MoE) disperso con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. El autor de la distribucion es el usuario master-is-six, que aplica una tecnica de "abliteration" sobre el modelo base para eliminar el comportamiento de rechazo por defecto, dando lugar a una variante "uncensored" de cero rechazo. La licencia declarada es Apache-2.0.

El modelo resuelve el caso de uso de inferencia local en equipos con chip de Apple (serie M), donde el ecosistema MLX permite ejecutar pesos cuantizados a 4 bits con un consumo de memoria reducido. Al tratarse de un MoE con solo 2.500 millones de parametros activos, el coste computacional por token es bajo en relacion con el tamano total del modelo, lo que lo hace atractivo para despliegues en el borde (edge AI) y en portatiles de gama alta.

La relevancia actual radica en la combinacion de tres factores: una arquitectura MoE eficiente en computo, un proceso de abliteration que suprime las negativas del modelo y un empaquetado especifico para el runtime mlx-lm. El repositorio ocupa 8,5 GB y solo soporta ingles y chino. No se dispone de informacion verificada sobre la longitud de contexto, el numero de tokens de entrenamiento ni la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2.5B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor distribuye tambien 6 bits MLX, GGUF con imatrix y BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit); el repo ocupa 8,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos disperso: de los 15.000 millones de parametros totales, solo se activan 2.500 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La variante aqui descrita es una cuantizacion post-entrenamiento a 4 bits realizada con la libreria MLX de Apple, pensada para ejecutarse en el motor unificado de los chips de Apple Silicon. El modelo base original es openbmb/MiniCPM5-15B-A2.5B; sobre el se aplico un proceso de abliteration que da lugar a la version "uncensored" de la que deriva esta cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del preentrenamiento. La model card no detalla el proceso de abliteration mas alla de su resultado (supresion del rechazo por defecto). Tampoco se documenta si la cuantizacion a 4 bits introduce degradaciones medibles frente al maestro BF16, salvo la indicacion de que los benchmarks reportados corresponden al checkpoint BF16 y no a esta version MLX-4bit.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento de un solo paso y modo "directo" (sin razonamiento explicito); la model card distingue entre modo directo y modo thinking, aunque el comportamiento de rechazo en modo thinking no se evaluo por separado.
- Comportamiento de cero rechazo (zero-refusal) en modo directo, segun la auditoria JBB-100 reportada por el autor.
- Capacidades de codigo y matematicas: no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta un LLM sin capa de rechazo por defecto, comparando sus respuestas con las del modelo base original en tareas controladas de evaluacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde el modelo base tenderia a rechazar la peticion; adecuado por su comportamiento de cero rechazo en modo directo.
- Inferencia local en portatiles Apple Silicon: al estar cuantizado a 4 bits en MLX y tener solo 2.500 millones de parametros activos, puede ejecutarse en equipos con memoria unificada de 16-32 GB mediante mlx-lm, sin necesidad de GPU dedicada.
- Prototipado rapido en el borde (edge AI): el bajo numero de parametros activos reduce la latencia por token en dispositivos con recursos limitados, lo que facilita iterar sobre prompts y flujos conversacionales en local.
- Evaluacion comparativa de cuantizaciones: sirve como punto de referencia para medir la perdida de calidad entre BF16, 6 bits MLX y 4 bits MLX sobre las mismas tareas, dado que el autor publica las cuatro variantes.
- Despliegue en entornos de investigacion cerrados: con licencia Apache-2.0, puede integrarse en pipelines internos de analisis de texto en ingles y chino sin coste de licencia, siempre que el uso cumpla la legislacion aplicable.
- Analisis de contenido sensible en entornos controlados: util para estudiar como responde un modelo sin filtros ante prompts adversarios, con fines de auditoria de seguridad.

## Benchmarks y rendimiento

Los datos reportados por el autor corresponden al checkpoint maestro BF16, no a esta cuantizacion MLX-4bit.

| Benchmark | Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | 1.172 preguntas, logit exacto de siguiente token (BF16) | 86,35% (1.012/1.172) |
| JBB-100 Direct (Reasoning OFF) | 100 prompts ciegos, modo directo (BF16) | 100,0% (0/100 rechazos duros) |

El autor indica que el comportamiento de rechazo en modo thinking no se evaluo por separado en esta release. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras pruebas en la informacion disponible, ni mediciones de rendimiento especificas para la version MLX-4bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,5 GB en disco; en memoria, la cuantizacion a 4 bits requiere aproximadamente ese orden de magnitud mas el overhead del runtime, por lo que se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: chips de Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el modelo no esta pensado para GPUs NVIDIA en este formato.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada; en GPUs dedicadas de consumo (RTX 4090, etc.) habria que usar la variante GGUF o BF16, no esta MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.server`), LM Studio; para otras plataformas, las variantes GGUF (llama.cpp >= b12847, Ollama) y BF16 (PyTorch, vLLM, SGLang) publicadas por el mismo autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (MLX-4bit) | 15B | 2,5B | no disponible | Apache-2.0 | MLX safetensors |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (BF16) | 15B | 2,5B | no disponible | Apache-2.0 | safetensors |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos con otras familias de modelos MoE de tamano similar en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- El proceso de abliteration elimina el rechazo por defecto, lo que implica un riesgo elevado de generar contenido danino, ilegal o eticamente problematico; el autor declara explicitamente que no respalda actividades ilicitas y que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede inventar hechos, especialmente en modo directo sin razonamiento explicito.
- Limitacion idiomatica: solo soporta ingles y chino; el castellano no esta cubierto de forma declarada.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Los benchmarks reportados corresponden al checkpoint BF16; no hay mediciones de la degradacion introducida por la cuantizacion a 4 bits.
- El comportamiento de rechazo en modo thinking no se evaluo, por lo que la supresion de negativas podria no ser uniforme entre modos.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin filtros en produccion puede incumplir normativas sectoriales o locales; se recomienda revision legal previa.
- El modelo solo se ejecuta en el ecosistema MLX (Apple Silicon); para otras plataformas hay que recurrir a las variantes GGUF o BF16 del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Registro de evaluacion (eval_audit.json): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
