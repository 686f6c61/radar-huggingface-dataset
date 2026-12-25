# LumenAkka/infrared-0.5-12b-gguf

## Resumen

Infrared 0.5 12B (GGUF) es un ajuste fino del modelo Mistral-Nemo-Instruct-2407 de 12.247.782.400 parámetros, publicado por LumenAkka (laboratorio Lumen) y orientado a roleplay y escritura creativa en ruso e inglés. El modelo se distribuye exclusivamente en formato GGUF, con un repositorio de 7,5 GB, lo que permite ejecución local en GPU de consumo mediante llama.cpp, Ollama o LM Studio sin necesidad de infraestructura de servidor.

La versión 0.5 se presenta como un lanzamiento temprano de pruebas abiertas a la comunidad, con ajuste específico para mantener la coherencia de personaje bajo presión del jugador, describir atmósfera y escena de forma narrativa y evitar respuestas con formato de asistente (listas, análisis fuera de rol). El autor declara un contexto recomendado de 8192–16384 tokens, coherente con la ventana nativa de Mistral-Nemo, y recomienda ajustes concretos de muestreo y un system prompt en ruso para que el modelo permanezca en personaje.

Su relevancia práctica ahora es acotada pero clara: es una alternativa local y de licencia permisiva (Apache 2.0) para proyectos de ficción interactiva y roleplay conversacional en ruso, un nicho donde la mayoría de los modelos abiertos de 12B tienen un dominio del ruso notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Mistral-Nemo-Instruct-2407 (no se detalla configuración interna en la model card) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto recomendado por el autor: 8192–16384 tokens |
| Tipos de cuantizacion | GGUF (el repositorio ocupa 7,5 GB; no se listan los niveles concretos de cuantización) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral-Nemo-Instruct-2407, un transformer denso de 12.247.782.400 parámetros y ventana de contexto nativa amplia. Sobre esa base, Lumen aplica un ajuste fino posterior orientado a roleplay, con énfasis declarado en tres ejes: naturalidad del ruso (giros coloquiales y registro conversacional), consistencia de personaje bajo conflicto narrativo y descripción atmosférica de escena.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.). La model card sí especifica la plantilla de chat requerida (Mistral V3 Tekken con `[INST] ... [/INST]`) y parámetros de muestreo recomendados: temperatura 0.85 (rango 0.8–0.95), min-p 0.08 o top-p 0.92, repetition penalty 1.12 (sin superar 1.15) y stop tokens `</s>`, `[INST]`, `[/INST]` y `###`. También incluye un system prompt en ruso que instruye a permanecer en personaje, narrar acciones entre asteriscos y no responder por el jugador.

## Capacidades

- Generación de texto narrativo y conversacional en ruso e inglés, con formato de roleplay (diálogo en comillas, acciones entre asteriscos).
- Escritura creativa y descripción atmosférica de escenas, entornos y estados emocionales de personaje.
- Coherencia de personaje en conversaciones multi-turno dentro de la ventana recomendada de 8192–16384 tokens.
- Soporte documentado de conversaciones multi-turno con seguimiento de detalles de escena y trama.
- Fidelidad declarada para ajustes oscuros (fantasía oscura, conflictos complejos) sin salir de rol, según el autor.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think), ni capacidades de visión o audio.
- Etiqueta "endpoints_compatible" en los metadatos del Hub, lo que indica compatibilidad con despliegue mediante endpoints.

## Casos de uso

- **Ficción interactiva y novelas visuales**: el modelo mantiene personaje y continuidad de escena a lo largo de turnos dentro de 8192–16384 tokens, y su ajuste evita respuestas con listas o análisis fuera de rol que romperían la inmersión.
- **Roleplay conversacional en ruso**: es uno de los pocos ajustes de 12B con énfasis explícito en ruso hablado natural y coloquialismos; útil para chatbots de entretenimiento y comunidades de escritura colaborativa en ruso.
- **Generación de diálogo para guiones y juegos de mesa**: permite producir réplicas de personaje con marcas de acción y gestos entre asteriscos, incorporables a flujos de escritura de guion.
- **Despliegue local en escritorio con Ollama o llama.cpp**: al publicarse solo en GGUF, se integra directamente en clientes locales; adecuado para usuarios que quieren roleplay sin depender de APIs de terceros ni coste por token.
- **Asistente de narrativa de mesa (GM en entorno digital)**: con el system prompt recomendado puede actuar como narrador o PNJ, sin responder por el jugador, útil en herramientas de campaña.
- **Fine-tuning posterior y experimentación comunitaria**: licencia Apache 2.0 y base Mistral-Nemo permiten reutilizar los pesos y exportar nuevas cuantizaciones o derivados para investigadores que estudian estilización en ruso.
- **Chat multi-turno con contexto medio-largo**: soporta conversaciones extensas de entretenimiento con memoria de escena, aunque por debajo de lo que ofrecen modelos con contextos de 100K o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 12.247.782.400 parámetros en GGUF. Cifras orientativas según cuantización típica de Mistral-Nemo de 12B (calculadas sobre el tamaño de parámetros, no publicadas por el autor): ~8,3 GB a Q4_K_M, ~9,7 GB a Q6_K, ~12 GB a Q8_0 y ~24,5 GB en fp16. El repositorio completo ocupa 7,5 GB.
- **GPU recomendadas**: un modelo de 12B en Q4/Q5 cabe cómodamente en GPUs de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); en Q8 o fp16 requiere RTX 4090 (24 GB), A100 (40/80 GB), H100 o L40S.
- **Cabe en GPU de consumo**: sí. Una RTX 3090 o 4090 (24 GB) puede ejecutar cuantizaciones de 8 bits con contexto de 8–16K; una RTX 3060 de 12 GB ejecuta Q4 con contexto reducido u offload parcial de capas.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui, vLLM (soporte GGUF) y servidores compatible con la API de OpenAI, dado el tag `endpoints_compatible`.
- **Latencia y throughput**: no disponible (no hay mediciones publicadas en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Enfoque | Disponibilidad |
|---|---|---|---|---|---|---|
| Infrared 0.5 12B (GGUF) | 12,25 B | 8192–16384 recomendado | Apache 2.0 | GGUF | Roleplay ruso/inglés | Hugging Face, 223 descargas |
| Mistral-Nemo-Instruct-2407 | 12,25 B | Ventana nativa amplia de la base | Apache 2.0 | safetensors, GGUF | Instrucciones generales, multilingüe | Hugging Face (base del modelo) |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32K | Apache 2.0 | safetensors, GGUF | Instrucciones generales | Amplia adopción |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa de rendimiento frente a alternativas no está disponible: no hay benchmarks publicados. La diferencia documentada respecto a la base es el ajuste fino a roleplay y el énfasis en ruso; Infrared se distribuye solo en GGUF, mientras que la base está disponible en safetensors.

## Limitaciones y advertencias

- **Sesgos y contenido**: el autor describe el modelo como ajustado "sin censura innecesaria", lo que implica mayor probabilidad de generar contenido oscuro o sensible; requiere filtrado o guardarraíles en producción según el caso de uso.
- **Riesgo de alucinación**: no hay evidencia de evaluación factual; como ajuste de roleplay, no está optimizado para tareas de precisión (preguntas técnicas, matemáticas, datos verificables) y es esperable una fiabilidad baja en esos dominios.
- **Idiomas**: cobertura declarada solo para ruso e inglés; el comportamiento en castellano u otros idiomas no está evaluado ni documentado.
- **Contexto**: el autor recomienda 8192–16384 tokens; superar ese rango degradaría la continuidad de la escena, por lo que no conviene asumir ventanas mucho mayores.
- **Salida de rol**: si no se aplica la plantilla Mistral V3 Tekken, el system prompt y los parámetros de muestreo recomendados, el modelo tiende a caer en respuestas de asistente con listas, según advierte la model card.
- **Parámetros de muestreo**: el autor avisa de que un repetition penalty superior a 1.15 degrada la flexión de casos del ruso, un detalle crítico para la calidad del texto en ruso.
- **Estado del modelo**: versión 0.5, lanzamiento temprano de pruebas abiertas, con 223 descargas y 0 likes en el momento de la consulta; el soporte y la tasa de correcciones son inciertos.
- **Licencia**: Apache 2.0 permite uso comercial y derivados; conviene conservar avisos de licencia y cumplir las condiciones de la base Mistral-Nemo.
- **Producción**: no hay benchmarks ni mediciones de latencia que respalden una decisión de despliegue a escala; el uso en producción debería ir precedido de evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/LumenAkka/infrared-0.5-12b-gguf
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
