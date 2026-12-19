# anirudha533/ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA

## Resumen

ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA es un adaptador LoRA para MLX-LM entrenado sobre el modelo base cuantizado `mlx-community/Qwen2.5-1.5B-Instruct-4bit`. Lo publica el usuario `anirudha533` y está orientado a un caso de uso muy concreto: atención al cliente en inglés para una empresa ficticia llamada NovaTech. No es un modelo independiente ni un adaptador PEFT estándar, sino un adaptador MLX que requiere los pesos base de 4 bits y hardware Apple Silicon para ejecutarse.

El adaptador se entrenó con 1.526 respuestas del asistente preparadas a partir de 1.200 conversaciones, combinando ejemplos manuales y escenarios sintéticos inspirados en el Customer Support Ticket Dataset de Kaggle. Es un experimento de ajuste fino pequeño (rango 8, cuatro capas) sobre un modelo de 1.5B parámetros, pensado para demostrar un flujo de trabajo de LoRA en local con MLX.

Su relevancia es limitada pero ilustrativa: muestra cómo adaptar un modelo pequeño cuantizado a 4 bits para una tarea vertical concreta en un Mac, con un coste de entrenamiento bajo y un despliegue trivial mediante `mlx-lm`. No obstante, el repositorio no incluye pesos del modelo base, herramientas en vivo ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador LoRA MLX |
| Parametros totales | 1.5B en el modelo base; rango LoRA 8 en 4 capas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en el modelo base (`Qwen2.5-1.5B-Instruct-4bit`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Adaptador MLX (requiere pesos base MLX 4-bit) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mlx-community/Qwen2.5-1.5B-Instruct-4bit`, un Qwen2.5-1.5B-Instruct cuantizado a 4 bits para ejecución con MLX en Apple Silicon. El ajuste es un LoRA de rango 8 aplicado a cuatro capas del transformer. El entrenamiento utilizó 1.526 respuestas del asistente derivadas de 1.200 conversaciones, con ejemplos preparados manualmente y escenarios sintéticos basados en el Customer Support Ticket Dataset de Kaggle.

La selección de checkpoint se hizo por validación, eligiendo la continuación de 32 pasos con tasa de aprendizaje 0,00002 y tamaño de batch 1. No se menciona RLHF, DPO ni otras técnicas de alineación adicionales. El repositorio incluye un SHA-256 del adaptador (`ca80322b8319c470411771d93f553998bfbb9d8ce4016a271d92ad56404af690`) para verificación de integridad.

## Capacidades

- Generación de texto en inglés orientada a atención al cliente.
- Respuesta condicionada a una referencia proporcionada en el mensaje de sistema (modo reference-assisted).
- Formato de conversación multi-turno mediante plantilla de chat de Qwen2.5.
- Posible salida en formato JSON de herramientas, según la evaluación del autor (se menciona "tool JSON parsing").
- No incluye herramientas en vivo, índice de búsqueda ni base de datos de clientes.
- Capacidad multilingüe limitada al inglés declarado.
- No se documentan capacidades de visión, audio, razonamiento extendido ni modo de pensamiento.

## Casos de uso

- Demostración local de atención al cliente en Apple Silicon: cargar el adaptador con `mlx-lm` y responder consultas de un catálogo o manual de referencia ficticio (por ejemplo, ubicación de un punto de reciclaje) usando solo la referencia del mensaje de sistema.
- Prototipado de asistentes de soporte con recuperación aumentada (RAG) en Mac: el adaptador puede condicionarse a fragmentos de documentación inyectados en el prompt, útil para validar pipelines antes de pasar a modelos mayores.
- Evaluación de técnicas LoRA de bajo coste: sirve como referencia reproducible para medir el efecto de un LoRA de rango 8 sobre un modelo de 1.5B cuantizado a 4 bits.
- Generación de respuestas estructuradas en JSON para integraciones de tickets: el autor reporta parsing de JSON de herramientas en su evaluación, lo que permite probar extracción de campos en un flujo de soporte.
- Formación y docencia: ejemplo práctico de ajuste fino con MLX y `huggingface_hub` para explicar cuantización, adaptadores y evaluación por coincidencia normalizada.
- Pruebas de regresión de prompts: banco de pruebas para comparar respuestas antes y después de un ajuste LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 190 turnos asistidos por referencia procedentes de 150 conversaciones sintéticas de test:

| Metrica | Resultado |
|---|---|
| Coincidencia exacta tras normalizacion o parsing de JSON de herramientas | 178 / 190 |
| Respuestas juzgadas correctas incluyendo redaccion equivalente | 182 / 190 |
| Respuestas con afirmaciones no soportadas o totales erroneos | 4 / 190 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluación reportada usa historial grabado, no una aplicación en vivo.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon (MLX no se ejecuta en GPU NVIDIA ni CPU x86 de forma nativa).
- VRAM unificada estimada: alrededor de 1-2 GB para el modelo base de 1.5B en 4 bits más el adaptador; el consumo real depende de la longitud de contexto y del sistema.
- Cabe en cualquier Mac con Apple Silicon (M1 o superior) con al menos 8 GB de memoria unificada.
- Despliegue: `mlx-lm==0.32.2` y `huggingface_hub`, cargando el base con `snapshot_download` en la revisión `8b403126fc14f14cfc99bb4cfa72ecbc129ea677` y el adaptador con `adapter_path`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al ser un adaptador MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA | 1.5B (base) + LoRA r8 | No disponible | No disponible | Adaptador MLX sobre base 4-bit | Solo Apple Silicon, ingles, demo de soporte |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion publica de Qwen2.5) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF, MLX | Modelo generalista, multilingue |
| mlx-community/Qwen2.5-1.5B-Instruct-4bit | 1.5B | 32K (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | MLX 4-bit | Base exacta del adaptador, sin ajuste de dominio |
| Llama-3.2-1B-Instruct | 1B | 128K (segun documentacion publica) | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista en el mismo rango de tamano |

Los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica y no de la informacion proporcionada en esta ficha; conviene verificarlos antes de usarlos en produccion.

## Limitaciones y advertencias

- No es un modelo independiente: requiere los pesos base `mlx-community/Qwen2.5-1.5B-Instruct-4bit` en la revision indicada y Apple Silicon.
- No es un adaptador PEFT estandar; no se puede cargar con `peft` ni con frameworks basados en PyTorch.
- La licencia no esta declarada en el repositorio; el uso comercial queda sujeto a la licencia del modelo base, que debe verificarse por separado.
- Entrenado solo en ingles; no hay soporte multilingue documentado.
- El caso de uso es una demo ficticia (NovaTech); no incluye herramientas en vivo, indice de busqueda ni base de datos de clientes.
- La evaluacion reportada (182/190 correctas) usa historial grabado y escenarios sinteticos, no trafico real; 4 respuestas contenian afirmaciones no soportadas o totales erroneos.
- Riesgo de alucinacion en hechos y argumentos de herramientas: el propio autor recomienda verificar antes de usar.
- No se incluyen ejemplos de entrenamiento en el repositorio, lo que dificulta auditar sesgos o composicion del dataset.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anirudha533/ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Dataset de referencia citado: https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
