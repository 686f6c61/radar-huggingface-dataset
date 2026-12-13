# banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es un fine-tune comunitario del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario banyohavlusu23 en Hugging Face. Se trata de una destilación orientada a programación y depuración de código, entrenada sobre 400 trayectorias curadas del dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que actúa como "profesor" (Fable 5) para transferir capacidades de agente de código al modelo base. El resultado se distribuye principalmente en formato GGUF listo para ejecutar con llama.cpp, además de un adaptador LoRA en BF16.

El modelo base es un MoE de 35.896.231.808 parámetros totales con arquitectura híbrida que combina atención con GatedDeltaNet y una tabla de embeddings por capa (PLE, *Per-Layer Embedding*) de 20,5B parámetros en la capa 2. El fine-tune congela los routers del MoE y solo modifica atención, GatedDeltaNet y el experto compartido mediante un LoRA de rango 32, lo que preserva la estructura del modelo original y permite reutilizar la tabla PLE entre distintos modelos derivados.

Su relevancia ahora es doble: por un lado, demuestra un flujo de destilación de bajo coste (una época, 400 muestras, LoRA BF16) sobre un modelo MoE grande; por otro, expone una práctica de empaquetado GGUF poco habitual, separando el "backbone" de la tabla PLE para que el usuario descargue esta última una sola vez. El autor advierte explícitamente de que no hay evaluación independiente en leaderboards públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (GatedDeltaNet + atención) y tabla PLE/Engram por capa |
| Parametros totales | 35.896.231.808 (35,9B); tabla PLE de 20,5B en capa 2 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de llama-server (`-c 65536`); máximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M; además LoRA BF16 (r=32) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone + shard PLE separado) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35,9B parámetros totales y una innovación estructural notable: una tabla de *Per-Layer Embedding* (PLE, también llamada Engram) de 20,5B parámetros alojada en la capa 2, que el autor mantiene intacta y exporta como shard independiente. La atención combina capas con GatedDeltaNet (atención lineal de estado recurrente) junto con atención estándar, y el MoE incluye routers y un experto compartido (*shared expert*).

El fine-tune se realizó en una sola época con LoRA BF16 de rango 32 y alpha 32 (lr 5e-5, decaimiento coseno, batch efectivo 8, max_seq 4096) sobre 400 trayectorias curadas del dataset de trazas de código y depuración de Fable 5. Se aplicó máscara de pérdida solo sobre tokens del asistente (*response-only loss masking*) y se congelaron los routers del MoE. Los objetivos del LoRA fueron atención, GatedDeltaNet y el experto compartido. La fusión se hizo shard a shard con acumulación en FP32 hacia safetensors BF16. La pérdida de entrenamiento pasó de 0,6559 a 0,4947 en 50 pasos de optimizador. Los GGUF Q8_0 y Q6_K se construyeron fusionando el adaptador sobre los backbones Q8_0 y UD-Q6_K de Unsloth, almacenando en F16 los 220 tensores afectados por el LoRA y conservando el resto byte a byte.

## Capacidades

- Generación de texto y código, con especial énfasis en tareas de programación y depuración adquiridas por destilación.
- Razonamiento multi-paso orientado a agentes de código (el autor menciona uso con OpenCode, Cline y Roo).
- Tool calling / function calling nativo mediante el formato XML `<tool_call><function=...>` de Qwen4, activable con `--jinja` en llama-server.
- Modo de razonamiento configurable: el autor sugiere `--no-reasoning-preserve` o `--chat-template-kwargs '{"reasoning_effort":"low"}'` para reducir coste en VRAM baja.
- Conversación multi-turno (tag `conversational`).
- Capacidades multilingües: no disponibles (no declaradas en la model card).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de depuración en IDE: integrado vía llama-server con `--jinja`, el modelo puede recibir trazas de error, analizar el código y proponer parches, aprovechando la destilación específica sobre trazas de depuración de Fable 5.
- Agente de código autónomo en OpenCode/Cline/Roo: el soporte de tool calling XML y el contexto de 65.536 tokens permiten cadenas de edición-verificación sobre repositorios medianos en una sola sesión.
- Generación de tests unitarios: dado un módulo, producir casos de prueba y ejecutarlos mediante function calling en un pipeline de CI.
- Revisión de pull requests: analizar diffs y señalar posibles errores lógicos o de estilo, con el modelo desplegado localmente para no enviar código propietario a la nube.
- Refactorización asistida por lotes: procesar múltiples ficheros en un script que llame al endpoint local, con cuantización Q4_K_M para reducir requisitos de VRAM.
- Enseñanza y pair programming: sesiones interactivas de explicación de código y corrección de ejercicios, con contexto largo para incluir varios ficheros de un proyecto didáctico.
- Prototipado de agentes de investigación: usar el modelo como "cerebro" de un agente que planifica pasos, llama herramientas y sintetiza resultados, gracias a la ventana de 64K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la verificación se limitó a pruebas de humo (*smoke testing*) con `llama-server` y que no hay evaluación independiente en leaderboards públicos. El único dato cuantitativo de entrenamiento es la progresión de pérdida (0,6559 → 0,4947 en 50 pasos).

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 129,2 GB, pero cada cuantización se descarga por separado. Q8_0 pesa 39,6 GB y requiere además el shard PLE Q8_0 (~20,8 GB) o un PLE IQ4_NL (~11,5 GB).
- Q6_K: 30,5 GB de backbone más el shard PLE correspondiente.
- Q4_K_M, IQ4_XS y Q3_K_M: backbones más ligeros (tamaños exactos no disponibles en la model card) que igualmente requieren el shard PLE.
- GPU recomendadas: no disponibles de forma explícita; por volumen, Q8_0 con PLE Q8_0 exige ~60 GB, lo que apunta a A100 80GB o H100 80GB. Las cuantizaciones Q4/IQ4 con PLE IQ4_NL podrían caber en configuraciones de 24-48 GB (RTX 4090 24GB, A6000 48GB), aunque el autor no lo confirma.
- En consumer GPU: viable solo con cuantizaciones bajas y PLE IQ4_NL; no confirmado por el autor.
- Despliegue: llama.cpp / llama-server (comando de ejemplo incluido), con `--jinja`, `--cache-type-k q8_0 --cache-type-v q8_0` y `-ngl 999`. Compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35,9B (MoE) | 65.536 en ejemplo | Apache 2.0 | GGUF + LoRA BF16 | Fine-tune comunitario de código; sin benchmarks públicos |
| Qwen/Qwen4-35B-A3B (base) | 35,9B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original sin destilación de código |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B (MoE) | no disponible | Apache 2.0 | GGUF | Backbones Q8_0 y UD-Q6_K usados como base del merge |
| Otras alternativas de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Sin evaluación independiente: el autor reconoce que no hay benchmarks públicos ni validación en leaderboards; el rendimiento real es incierto.
- Entrenamiento muy reducido: solo 400 trayectorias y una época, con 50 pasos de optimizador; el riesgo de sobreajuste o de generalización limitada es alto.
- Dataset de destilación de origen no verificado: las trazas de "Fable 5" y el dataset DSFFGFG456 no cuentan con validación externa en la información disponible.
- Dependencia de la tabla PLE: sin el shard PLE correcto el modelo no funciona; mezclar cuantizaciones de PLE y backbone puede degradar la calidad (el autor recomienda PLE Q8_0 por menor KLD).
- Idiomas no declarados: no hay garantía de calidad multilingüe más allá del inglés implícito en el dataset.
- Riesgo de alucinación de código y APIs: inherente a modelos destilados sin RLHF extenso; conviene validar todo parche generado.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4 y de los backbones de Unsloth.
- El tag `endpoints_compatible` y el nombre del autor sugieren un despliegue comunitario sin soporte oficial; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Backbones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
