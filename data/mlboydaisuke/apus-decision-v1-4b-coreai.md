# mlboydaisuke/APUS-Decision-v1-4B-CoreAI

## Resumen

APUS-Decision-v1-4B-CoreAI es una exportación cuantizada del modelo de decisión apus-ailab/APUS-Reflex-4B (a su vez derivado de un fine-tune de Qwen3.5-4B), preparada por el usuario mlboydaisuke para el runtime Core AI de Apple en iOS 27 y macOS 27. No es un modelo generativo conversacional al uso: su tarea es emitir una distribución de probabilidad sobre un conjunto ordenado de 2 a 16 criterios (codificados como las letras A–P) a partir de un estado, unas instrucciones y dichos criterios, aprovechando los logits del siguiente token en la posición de respuesta.

El modelo resuelve problemas de selección de acción en navegador, enrutado de flujos de trabajo y juicios proposicionales mediante una interfaz de decisión estructurada (`jev.dynamic.prompt.v2`), con un contrato de prompt estricto y una ventana de contexto de 4.096 tokens en este bundle. Conserva la cabeza LM original y el vocabulario completo de Qwen3.5-4B, y se exporta con el exportador estándar de Qwen3.5-4B (`int8hu --head-sym`), lo que permite ejecutarlo en GPU o en el Neural Engine de Apple Silicon.

Su relevancia radica en que ejemplifica un patrón nuevo de modelos pequeños especializados en decisión ("system-one") empaquetados como bundles `.aimodel` para inferencia local en dispositivos Apple, sin depender de la nube. Es un modelo de 4B parámetros, licencia Apache-2.0, con pesos en formato Core AI (`.aimodel`, cuantización int8 con cabeza simétrica), orientado a entornos de producción con latencia baja y privacidad por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B), ruta de texto de 32 capas, con cabeza LM de vocabulario completo |
| Parametros totales | 4B (aproximado, segun el nombre y el modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite del bundle exportado; el autor rechaza mas de 8.192 en el pipeline original) |
| Tipos de cuantizacion | int8 (esquema `int8hu --head-sym` del exportador de Qwen3.5-4B) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle Core AI (`.aimodel`); el checkpoint fuente son pesos BF16 fusionados (merged) |
| Tamano del repo | 5,8 GB |
| Modelo base | apus-ailab/APUS-Reflex-4B (relacion: cuantizado) |
| Checkpoint fuente | apus-ailab/APUS-OpenJev-v1-4B, revision `65797c526c27c4d24f564333779162cd4a64328e`, checkpoint-5949 |
| Entrada | Prompt de decision `jev.dynamic.prompt.v2` con `id`, `group_id`, `state`, `instructions`, `primitive` y 2–16 criterios |
| Salida | Distribucion softmax (T=1) sobre los logits de las letras A–P (ids 32–47 en este tokenizador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 32 capas, y se ha afinado en el proyecto APUS-OpenJev para convertirlo en un modelo de decisión: en lugar de generar texto libre, el modelo recibe un estado serializado (JSON como texto), unas instrucciones y una lista ordenada de criterios, y emite una distribución sobre las letras A–P tomando los logits del siguiente token en el último token compilado del prompt. El bundle conserva la cabeza LM de vocabulario completo y la ruta de texto de 32 capas, y se exporta con el exportador sin cambios de Qwen3.5-4B usando `int8hu --head-sym` con un límite de 4.096 tokens.

El entrenamiento proviene del fine-tune original sobre Qwen3.5-4B en el checkpoint-5949, fusionado a BF16. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí documenta un control de calidad de la fusión BF16: 160/160 de acuerdo en las decisiones antes y después de la fusión, aunque la puerta original de delta de probabilidad ≤0,05 falló (máximo `|Δp|` de 0,061457 a 32 capas y 0,092269 a 16 capas).

## Capacidades

- Selección de acciones de navegador: dada una página y un estado visible, elige la siguiente acción entre hasta 16 candidatas.
- Enrutado de flujos de trabajo: decide entre ramas de un pipeline (primitive `choice`).
- Juicios proposicionales: evalúa afirmaciones (primitives `noul` y `score_level`).
- Salida probabilística calibrada: distribución softmax (T=1) sobre los criterios, no solo una etiqueta.
- Modo de decisión determinista: no genera texto libre; el contrato exige una letra de respuesta.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con Core AI (Apple): ejecución en GPU o Neural Engine de Apple Silicon en iOS 27 / macOS 27.
- Sin soporte multimodal en este bundle: el pipeline rechaza placeholders multimodales.
- Sin soporte de tool calling ni agentes multi-paso en sentido clásico; el uso como agente se realiza externamente iterando llamadas de decisión.

## Casos de uso

- Automatización de navegador web en iOS/macOS: un agente captura el estado de la página (controles visibles, campos, estado de carga) y consulta al modelo para elegir la siguiente acción entre las candidatas; encaja por su contexto de 4.096 tokens y su ejecución local en el dispositivo.
- Enrutado de solicitudes en atención al cliente: el modelo clasifica cada consulta entre criterios predefinidos (facturación, soporte técnico, cancelación) devolviendo una distribución de probabilidad que permite aplicar umbrales de confianza.
- Filtrado y moderación de contenido basado en criterios: se definen juicios proposicionales (por ejemplo, "el mensaje incumple la política X") y el modelo devuelve la probabilidad de cada uno con `score_level`.
- Decisión en pipelines de CI/CD: elegir entre acciones de remediación (reintentar, revertir, escalar) a partir del estado del build y los logs resumidos, con salida determinista y trazable.
- Juicios de coherencia en asistentes de búsqueda: evaluar si un documento recuperado satisface la consulta del usuario, usando la distribución sobre etiquetas para ranking o descarte.
- Automatización de formularios y tareas repetitivas: seleccionar entre acciones de relleno, validación o envío según el estado serializado del formulario, con la ventaja de ejecutarse en el Neural Engine sin salir del dispositivo.
- Enrutado de herramientas en un orquestador: dado el estado de la conversación y una lista de herramientas como criterios, elegir cuál invocar a continuación; el bucle multi-paso se gestiona fuera del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible de forma independiente. Los únicos datos son mediciones del propio autor, no re-medidas por el exportador:

| Prueba | Resultado | Notas |
|---|---|---|
| Panel de desarrollo Frozen80 | 66/80 (82,50%) | A profundidad completa (32 capas); medición del autor |
| Evaluación fusionada (merged evaluation) | 61/80 | A 16 capas |
| Acuerdo de decisión antes/después de fusión BF16 | 160/160 | Puerta original de delta de probabilidad ≤0,05 fallida (max `|Δp|` = 0,061457 a 32 capas; 0,092269 a 16 capas) |

El panel Frozen80 cubre decisiones de Browser, HelpSteer3, BoolQ, MNLI y atributos, y es un panel de ingeniería reutilizado, no un benchmark ciego ni una tasa de éxito real de navegación. No hay comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 5,8 GB con cuantización int8, por lo que cabe holgadamente en memoria unificada de Apple Silicon y en GPU con ≥8 GB.
- GPU recomendadas: Apple Silicon (M-series) con Core AI en GPU o Neural Engine; el README cita como referencia Qwen3-8B 4-bit a 94 tok/s en M4 Max GPU (94 tok/s frente a 90 de MLX en el mismo protocolo de `apple-silicon-llm-bench`, macOS 27 beta, 2026-06-11).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier Apple Silicon moderno y en GPU NVIDIA con ≥8 GB si se reconvierte a otro formato; el bundle `.aimodel` está orientado a Apple.
- Opciones de despliegue: Core AI (runtime de Apple); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles para este modelo concreto; el único dato es la referencia indirecta de Qwen3-8B 4-bit a 94 tok/s en M4 Max GPU bajo Core AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Decision-v1-4B-CoreAI | 4B | 4.096 tokens | Decision (A–P) | Apache-2.0 | Bundle Core AI (`.aimodel`) |
| apus-ailab/APUS-OpenJev-v1-4B | 4B | 8.192 tokens en pipeline original | Decision (A–P) | Apache-2.0 | Pesos BF16 fusionados |
| Qwen3.5-4B (base) | 4B | no disponible | LM generativo | Apache-2.0 | Pesos Qwen |
| Qwen3-8B 4-bit (referencia de runtime) | 8B | no disponible | LM generativo | no disponible | Bundle Core AI / MLX |

Nota: no se dispone en la información proporcionada de benchmarks comparativos entre estos modelos; la comparativa se limita a parámetros, contexto, tarea y formato de distribución.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo hereda los sesgos de los datos de entrenamiento de Qwen3.5-4B y de los paneles de decisión utilizados (Browser, HelpSteer3, BoolQ, MNLI).
- Riesgo de alucinación: bajo en el formato de salida (siempre una letra A–P), pero las distribuciones pueden estar mal calibradas; el autor documenta que la puerta de delta de probabilidad ≤0,05 falló tras la fusión.
- Limitaciones de contexto e idioma: 4.096 tokens en este bundle (frente a 8.192 en el pipeline original); solo inglés y chino; sin soporte multimodal.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y la licencia del modelo base Qwen3.5-4B y del proyecto APUS.
- Caveats para producción: los resultados del panel Frozen80 (66/80 y 61/80) son mediciones del autor, no un benchmark ciego ni una tasa de éxito de navegación; el panel es de ingeniería y reutilizado.
- Dependencia de plataforma: el bundle `.aimodel` solo se ejecuta en Core AI (iOS 27 / macOS 27), lo que limita su portabilidad; no hay deployment documentado en vLLM, llama.cpp o TGI.
- El contrato de prompt es estricto: requiere serialización JSON ordenada (`sort_keys=True`), plantilla de chat del modelo fuente, `enable_thinking=False`, `add_special_tokens=False` y una única posición de respuesta; desviarse de este formato invalida la distribución.
- El modelo rechaza más de 8.192 tokens y placeholders multimodales en el pipeline original, y este bundle impone un máximo de 4.096.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/APUS-Decision-v1-4B-CoreAI
- Modelo base (según tags): https://huggingface.co/apus-ailab/APUS-Reflex-4B
- Proyecto APUS-OpenJev-v1-4B (revisión `65797c526c27c4d24f564333779162cd4a64328e`): https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/tree/65797c526c27c4d24f564333779162cd4a64328e
- README de APUS-OpenJev-v1-4B: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/README.md
- Evaluación fusionada: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/merged-evaluation.json
- Benchmark Apple Silicon (referencia de runtime): https://github.com/john-rocky/apple-silicon-llm-bench
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
