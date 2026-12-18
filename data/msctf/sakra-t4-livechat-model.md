# msctf/sakra-t4-livechat-model

## Resumen

`sakra-t4-livechat-model` es un modelo de lenguaje de 4.088 millones de parámetros desarrollado por Sakra Silicon sobre la arquitectura Qwen3-4B (`Qwen/Qwen3-4B-Instruct-2507`). Está especializado en atención al cliente en indonesio y en inglés, con énfasis en conversaciones de chat en vivo de uno a seis turnos, generación aumentada por recuperación (RAG) sobre procedimientos oficiales y llamada dinámica de herramientas en formato JSON compatible con OpenAI.

El modelo aborda un problema concreto: los modelos genéricos de 4B tienden a alucinar políticas, filtrar datos sensibles o romper el estado conversacional en entornos de soporte. Sakra Silicon aplica un pipeline de post-entrenamiento en tres fases (ortogonalización direccional con guarda KL, SFT con LoRA y DPO) para imponer salvaguardas epistémicas y de privacidad, además de entrenar sobre 78 esquemas de funciones JSON distintos.

Su relevancia actual radica en que ofrece un modelo pequeño (4B) con ventana nativa de 262.144 tokens, licencia Apache 2.0 y pesos en bfloat16, pensado para despliegues de baja latencia donde modelos de 14B a 70B resultan demasiado costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (36 capas, 2560 de dimensión oculta, 32 cabezas Q / 8 cabezas KV con GQA, vocabulario de 151.936) |
| Parametros totales | 4.088.528.384 (~4,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; 2.048 tokens de longitud máxima de secuencia durante el alineamiento SFT/DPO |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | indonesio (id, principal, formal y coloquial) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 7,50 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso basado en `Qwen3ForCausalLM`, con 36 capas, dimensión oculta de 2560, 32 cabezas de consulta y 8 cabezas de clave/valor con atención por grupos (GQA), y un vocabulario de 151.936 tokens. Se trata de la variante instruct de respuesta rápida sin modo de razonamiento ("non-thinking"). El entrenamiento se realizó en precisión bfloat16 nativa sobre una única GPU NVIDIA L4 (22 GB de VRAM utilizable, 53 GB de RAM del sistema) con PyTorch SDPA FlashAttention.

El pipeline de post-entrenamiento consta de tres fases. La fase 0 aplica una ortogonalización direccional biproyectada con guarda de norma de Frobenius sobre las matrices `self_attn.o_proj` y `mlp.down_proj`, optimizada con 36 ensayos bayesianos TPE, manteniendo una divergencia KL de 0,0915 frente al modelo base. La fase 1 realiza SFT solo sobre turnos de asistente con LoRA (r = 32, lora_alpha = 64, dropout = 0,05) sobre 7.169 conversaciones curadas de uno a seis turnos (hasta 13 mensajes). La fase 2 aplica DPO con pares negativos difíciles; se mencionan 80 pares retenidos en la evaluación. El entrenamiento incluye datos de repetición de razonamiento matemático, financiero, depuración de software (Python, SQL, regex, REST) y extracción de JSON para mitigar el olvido catastrófico.

## Capacidades

- Generación de texto conversacional en indonesio estándar (bahasa Indonesia baku) con manejo de abreviaturas y erratas coloquiales.
- Conversaciones multiturno de uno a seis turnos con respeto del estado y de los pasos ya intentados por el usuario.
- Salvaguardas epistémicas: no fabrica estados de transacción, plazos de SLA, tarifas ocultas ni rutas de menú de interfaz sin respaldo.
- Salvaguardas de privacidad: no solicita contraseñas, PIN, OTP, números bancarios completos ni documentos de identidad.
- RAG sobre contexto inyectado (prefijo `Konteks resmi:`): extrae umbrales, horarios, significados de códigos de error y reglas de política, y declina extrapolar detalles no mencionados.
- Llamada dinámica de herramientas en JSON compatible con OpenAI (`<tools>` → `<tool_call>` → `<tool_response>`), entrenada sobre 78 esquemas distintos, con herramientas distractoras, llamadas paralelas y encadenadas, y aclaración ante argumentos faltantes.
- Razonamiento general preservado en matemáticas, finanzas, depuración de software y extracción de JSON sin procesar.
- Capacidades multilingües limitadas a indonesio e inglés.
- No se menciona soporte de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente por chat en vivo en indonesio: el modelo gestiona conversaciones de hasta seis turnos con contexto de 262.144 tokens nativos, respeta los pasos ya intentados por el usuario y evita escalados prematuros, lo que reduce el coste frente a modelos de 14B o superiores.
- RAG sobre procedimientos oficiales (SOP) y preguntas frecuentes: al recibir fragmentos de política con el prefijo `Konteks resmi:`, extrae umbrales, plazos y códigos de error, y declina inventar detalles ausentes, lo que lo hace adecuado para bases de conocimiento corporativas.
- Automatización de comercio electrónico con llamada de funciones: los 78 esquemas JSON entrenados cubren búsqueda de catálogo, comprobación de inventario y variantes, calculadoras de envío y cupones, y seguimiento de tickets, lo que permite integrarlo en flujos de pedido sin ingeniería de prompts adicional.
- Enrutamiento de escalado técnico: el modelo distingue cuándo debe escalar a un agente humano con una precisión declarada de F1 = 98 en la tarea de enrutamiento, útil en mesas de ayuda con triaje automatizado.
- Asistentes de soporte bilingües indonesio-inglés: al cubrir ambos idiomas, puede atender usuarios locales y consultas en inglés dentro del mismo despliegue.
- Extracción estructurada de datos y depuración de software: los datos de repetición de Python, SQL, regex y REST permiten usarlo para tareas auxiliares de análisis de registros o generación de consultas, siempre que no se requiera razonamiento profundo.
- Despliegue en entornos con recursos limitados: con 4,09B de parámetros en bfloat16 (7,50 GB en tres shards), cabe en una GPU de 16 a 24 GB, lo que facilita su ejecución en infraestructura de borde o en instancias económicas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto `Sakra-LiveChat-Eval-395` (benchmark estratificado retenido, de tipo personalizado). Todos los valores figuran como no verificados en el model-index.

| Metrica | Tipo | Valor |
|---|---|---|
| Cumplimiento conductual y de salvaguardas global | accuracy | 98,83 |
| Cumplimiento de chat en vivo de un turno | accuracy | 100 |
| Fidelidad a RAG / SOP oficial | accuracy | 100 |
| F1 de llamada dinámica de herramientas JSON | f1 | 98 |
| F1 de enrutamiento de escalado técnico | f1 | 98 |
| Tasa de victoria en DPO con negativos difíciles (80 pares retenidos) | accuracy | 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 a 9 GB en bfloat16 (7,50 GB de pesos más caché KV y activaciones); no se proporcionan cifras para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: el autor entrenó sobre una NVIDIA L4 de 22 GB; por tamaño, caben también A100, H100, L40S y RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080, RTX 3090) en bfloat16; en tarjetas de 8 a 12 GB sería necesario cuantizar, aunque no se documentan formatos GGUF.
- Opciones de despliegue: la model card incluye las etiquetas `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y con endpoints tipo OpenAI; también es utilizable con la librería `transformers`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakra-t4-livechat-model | 4,09B | 262.144 nativos (2.048 en alineamiento) | Soporte al cliente indonesio, RAG y tool calling | Apache 2.0 | Hugging Face (42 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | 262.144 nativos | Instrucción general | Apache 2.0 | Hugging Face |
| Modelos de 14B a 70B citados por el autor | 14B–70B | no disponible | Propósito general | variable | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría. Frente a `Qwen3-4B-Instruct-2507`, `sakra-t4-livechat-model` añade alineamiento específico para soporte en indonesio, salvaguardas de privacidad y entrenamiento sobre 78 esquemas de herramientas JSON, a cambio de una ventana de alineamiento reducida a 2.048 tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está entrenado para no fabricar políticas ni estados sin respaldo, pero los benchmarks declarados son de tipo personalizado y no verificados, por lo que la tasa real de alucinación en producción no está contrastada de forma independiente.
- Limitaciones de contexto: aunque la arquitectura soporta 262.144 tokens, el alineamiento SFT/DPO se realizó con longitud máxima de 2.048 tokens, por lo que el comportamiento más allá de ese límite no está garantizado.
- Limitaciones de idioma: solo indonesio e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se exige mantener la atribución del modelo base Qwen y el archivo `NOTICE`.
- Caveats para producción: el modelo tiene 42 descargas y 0 likes, sin validación externa; los resultados de benchmarks son declarados por el autor y marcados como no verificados; no se documentan formatos cuantizados ni soporte en llama.cpp u Ollama, lo que limita el despliegue en hardware de gama baja.
- El entrenamiento se realizó sobre una única GPU L4 con 7.169 conversaciones, un volumen modesto que puede limitar la generalización fuera de los dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msctf/sakra-t4-livechat-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
