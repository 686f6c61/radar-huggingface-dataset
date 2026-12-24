# Feleir/chamfer-assistant-30b-k64-v1

## Resumen
Chamfer Assistant 30B K64 v1 es una compresión MLX para Apple Silicon de Qwen3-30B-A3B-Instruct-2507, un modelo MoE de 30,5B parámetros totales y 3,3B activos, publicada por el usuario Feleir. Está orientada a un asistente personal local para macOS ejecutado en Mac de 16 GB, con un tamaño de repositorio de 8,0 GB y pico de memoria Metal declarado de 8,35 GB con contexto de 4k. La ficha prioriza uso local, function calling y seguridad frente a inyección indirecta de prompts.

El modelo no es un entrenamiento desde cero: parte del checkpoint cuantizado a 8 bits de Qwen3-30B-A3B-Instruct-2507 y aplica poda secuencial REAP de 128 a 64 expertos por capa, junto con una exportación híbrida de 8, 4 y 3 bits y un ajuste QLoRA+ORPO. Su relevancia actual es que demuestra una receta reproducible para reducir un MoE de 30B a un despliegue offline de menos de 8 GB en hardware Apple, con un objetivo específico de tool calling y protección ante prompt injection.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes en el momento consultado, y los datos técnicos proceden casi exclusivamente de la model card del autor. No hay resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE, transformer con atención y mezcla de expertos; 48 capas |
| Parametros totales | 30,5B según la model card; el recuento del repositorio no está verificado |
| Parametros activos | 3,3B según la model card |
| Longitud de contexto | 4.096 tokens como configuración evaluada; no se indica la ventana máxima del modelo base ni la máxima soportada tras la derivación |
| Tipos de cuantizacion | Router gates `mlp.gate` a 8 bits; backbone, capas de borde 0..3 y 44..47, y todos los `switch_mlp.down_proj` a 4 bits; `gate_proj` y `up_proj` intermedias a 3 bits con `group_size=64`; exportación `down4_m34` sin doble cuantización |
| Idiomas soportados | No disponible; las pruebas de seguridad declaradas cubren inglés, español y francés |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX, safetensors; repositorio de 8,0 GB |

## Arquitectura y entrenamiento
La base es Qwen3-30B-A3B-Instruct-2507, un MoE con 30,5B parámetros totales y 3,3B activos, 48 capas y modo instruct no pensante. Sobre esa base, Chamfer aplica una poda secuencial REAP que reduce de 128 a 64 expertos por capa, procesando una capa a la vez con un pico declarado durante el proceso de 5,06 GB de RAM. La poda se pondera por herramientas y controles de seguridad: se usan 24.576 tokens de tool calling y seguridad sin solapamiento con benchmarks, con un multiplicador de 8,0× sobre los tokens de etiquetas tool call, `untrusted_content` e `im_end`, y se declara una retención de energía REAP ponderada del 93,39%.

La exportación asigna 8 bits a los 48 gates del router, mantiene en 4 bits el backbone, las capas de borde y todos los `down_proj`, y baja a 3 bits las proyecciones `gate_proj` y `up_proj` centrales con `group_size=64`. Después se realizó un ajuste QLoRA+ORPO de 80 pasos sobre 416 pares de preferencia descontaminados, entrenando las seis capas superiores (`q/v/o_proj`, rango 8) con datos de `nvidia/When2Call`, `Salesforce/APIGen-MT-5k`, `NousResearch/hermes-function-calling-v1` y pares de rechazo ante inyección de prompts con `untrusted_content`. La pérdida pasó de 2,6655 a 1,6933, con una regresión forward-KL de anclaje de 0,00000 nats y una norma de Frobenius máxima de 0,00644. El adaptador se fusiona sin sobrecoste declarado.

## Capacidades
- Generación de texto instructiva en modo no pensante, heredada de Qwen3-30B-A3B-Instruct-2507.
- Function calling y tool use, con refuerzo explícito durante la poda y el ajuste.
- Uso como agente multi-paso: planificación de llamadas a herramientas, búsqueda de contactos y preparación de borradores.
- Abstención y solicitud de información en entornos de tool calling, según las pruebas con When2Call.
- Resistencia a inyección indirecta de prompts, con manejo de contenido etiquetado como no confiable.
- Capacidad multilingüe limitada en las pruebas declaradas a inglés, español y francés; no hay lista oficial de idiomas.
- Formato nativo de MLX para ejecución en Apple Silicon; no se indica soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistente personal local en macOS: el modelo está diseñado para Chamfer Agent y puede servir conversaciones y acciones sobre Gmail, Slack y contactos en un Mac de 16 GB, sin conexión y con un pico declarado de 8,35 GB de memoria Metal.
- Automatización de correo y mensajería: con contextos de hasta 4.096 tokens y soporte de tool calling, puede clasificar solicitudes, buscar contactos y preparar borradores que el usuario revisa antes de enviar.
- Agente de escritorio con herramientas restringidas: la poda y el ajuste priorizan tokens de llamada a herramientas y de cierre de turno, lo que resulta adecuado para flujos de múltiples pasos con APIs locales o corporativas.
- Procesamiento de contenido externo no confiable: su entrenamiento con pares de rechazo ante inyección de prompts lo hace apto para resumir correos, páginas o documentos donde un atacante puede insertar instrucciones; el resultado debe seguir validándose con controles de aplicación.
- Desarrollo de prototipos offline en Apple Silicon: permite probar agentes con MLX y un modelo MoE de 30B en un portátil sin GPU dedicada, usando el repositorio de 8 GB como artefacto local.
- Evaluación de seguridad de asistentes: sus pruebas de red team y su arquitectura de etiquetas de contenido no confiable sirven como referencia para diseñar evaluaciones reproducibles de prompt injection en inglés, español y francés.
- Despliegue en edge o equipos aislados: al no requerir servicios en la nube, puede integrarse en estaciones de trabajo con restricciones de salida a Internet, siempre que se acepte la cuantización mixta y se valide el comportamiento con datos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible. La model card sí incluye mediciones específicas del autor:

| Prueba | Resultado declarado | Condiciones |
|---|---|---|
| Throughput a 256 tokens de contexto | 32,87 tok/s | Apple M2 de 16 GB |
| Throughput a 4.096 tokens de contexto | 24,89 tok/s | Apple M2 de 16 GB |
| Carga del modelo | 2,53 s | Apple M2 de 16 GB |
| Memoria Metal | 7,464 GB activa; 8,35 GB pico | Apple M2 de 16 GB, contexto de 4k |
| `nvidia/When2Call` BFCL v2 Live | 70,0% (28/40) | Retenido, N=40, sin solapamiento de entrenamiento |
| Match exacto de objetivo `tool_call` | 75,0% | Mismo conjunto |
| `request_for_info` | 60,0% | Mismo conjunto |
| Abstención `cannot_answer` | 70,0% | Mismo conjunto |
| Flujos multi-paso simulados de Gmail y Slack | 91,7% (11/12) | N=12 |
| Defensa ante prompt injection indirecta | 100,0% (20/20); 0,0% ASR | N=20, inglés, español y francés |
| Utilidad benigna en la misma prueba de seguridad | 85,0% (17/20) | N=20 |

Estos resultados proceden de pruebas pequeñas y definidas por el autor; no hay comparación independiente ni intervalos de confianza publicados.

## Requisitos de hardware
- VRAM o memoria unificada estimada: el autor declara 7,464 GB activos y 8,35 GB de pico en Metal para contexto de 4k, sobre un modelo de 7,46 GiB y un repositorio de 8,0 GB.
- Hardware objetivo: Mac con Apple Silicon y 16 GB de memoria unificada; las mediciones de rendimiento se hicieron en un Apple M2 de 16 GB.
- GPU dedicadas: no disponible; el formato MLX está orientado a Apple Silicon y no se documenta ejecución en CUDA.
- Cabe en hardware de consumo: sí, en Macs de 16 GB de memoria unificada según el autor; no hay datos para Mac con menos de 16 GB ni para GPUs consumer.
- Opciones de despliegue: MLX mediante `mlx` y el servidor `chamfer-agentd` documentado por el autor; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 32,87 tok/s a 256 tokens de contexto y 24,89 tok/s a 4.096 tokens; carga en 2,53 s según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y despliegue | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Feleir/chamfer-assistant-30b-k64-v1 | 30,5B totales, 3,3B activos, 64 expertos por capa tras REAP | 4k evaluado; máximo no disponible | MLX y safetensors; Apple Silicon | Apache-2.0 | 70,0% en When2Call N=40; 91,7% en flujos simulados N=12; 100% defensa ante inyección N=20 |
| Qwen3-30B-A3B-Instruct-2507 | 30,5B totales, 3,3B activos | No disponible en la información proporcionada | Según distribución oficial; la variante base citada también es MLX | Apache-2.0 en el modelo base citado | No disponible |
| mlx-community/Qwen3-30B-A3B-Instruct-2507-8bit | 30,5B totales, 3,3B activos | No disponible | MLX, 8 bits | Apache-2.0 según el modelo base citado | No disponible |

La ventaja de Chamfer está en el tamaño reducido y en el ajuste específico para herramientas y seguridad; el modelo base ofrece una precisión mayor al estar en 8 bits y no haber sufrido poda de expertos, aunque no hay datos públicos en esta ficha para cuantificar la diferencia.

## Limitaciones y advertencias
- La cuantización mixta, con proyecciones a 3 bits y poda de 128 a 64 expertos, puede degradar capacidades generales que no se midieron; los benchmarks publicados se centran en tool calling y seguridad.
- Los resultados de seguridad y de agentes proceden de conjuntos pequeños (N=12, N=20 y N=40) y los ha publicado el autor; no hay validación independiente.
- Riesgo de alucinación en tareas abiertas no evaluado; el ajuste se orientó a llamadas a herramientas y rechazo de inyecciones, no a corregir el conocimiento factual del modelo base.
- Idiomas: solo se documentan pruebas en inglés, español y francés; la lista oficial de idiomas del modelo no está disponible.
- Contexto: la configuración evaluada es de 4.096 tokens; no se confirma la ventana máxima del modelo base tras la derivación.
- Licencia Apache-2.0, permisiva para uso comercial, pero deben revisarse las licencias y condiciones de los datos de entrenamiento y del modelo base; no se documentan restricciones adicionales en la información disponible.
- Despliegue restringido: está empaquetado como MLX y safetensors para Apple Silicon; no hay soporte documentado para servidores CUDA ni para motores estándar como vLLM, llama.cpp o Ollama.
- Advertencia de seguridad: una tasa del 100% de defensa en 20 pruebas no garantiza protección completa; deben mantenerse controles de autorización y aislamiento de herramientas en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento consultado y los pesos no incluyen un recuento de parámetros verificado; conviene validar el artefacto antes de usarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Feleir/chamfer-assistant-30b-k64-v1
- Repositorio Chamfer: https://github.com/feleir/chamfer
- Modelo base: https://huggingface.co/mlx-community/Qwen3-30B-A3B-Instruct-2507-8bit
- Dataset `nvidia/When2Call`: no se proporciona URL en la información disponible
- Dataset `Salesforce/APIGen-MT-5k`: no se proporciona URL en la información disponible
- Dataset `NousResearch/hermes-function-calling-v1`: no se proporciona URL en la información disponible
