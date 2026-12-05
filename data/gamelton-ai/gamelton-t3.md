# Gamelton-ai/Gamelton-T3

## Resumen

Gamelton-T3 es un modelo de lenguaje de 2 mil millones de parámetros desarrollado por el equipo Gamelton AI, orientado a conversación natural y razonamiento en ruso e inglés. Se presenta como la cuarta iteración de la familia Gamelton (T1 0.5B, T2 0.6B, T2.5 0.8B y este T3 2B) y está afinado a partir de Qwen/Qwen3.5-2B-Base, un modelo base de la familia Qwen 3.5. El autor declara 1.942.653.248 parámetros reales en los pesos safetensors, lo que encaja con la denominación comercial de "2B".

El objetivo declarado es ofrecer respuestas conversacionales naturales en ruso, evitando el estilo burocrático o "robótico", junto con una mejora en el análisis paso a paso de problemas lógicos y matemáticos. Es un modelo compacto pensado para ejecución local en hardware de consumo: el autor indica que puede correr en GPUs con 4-6 GB de VRAM e incluso en CPU en formato GGUF cuantizado.

La relevancia actual radica en su tamaño reducido combinado con licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados y su uso comercial sin restricciones adicionales. El repositorio incluye pesos en formato GGUF, lo que habilita su uso directo en herramientas como LM Studio, Ollama o llama.cpp. No se han publicado detalles sobre la longitud de contexto, la composición del dataset de entrenamiento ni el proceso de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-2B-Base) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se recomiendan Q4_K_M y Q8_0) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 11,9 GB); safetensors referenciados en los metadatos |

## Arquitectura y entrenamiento

La información disponible indica que Gamelton-T3 es un fine-tune de Qwen/Qwen3.5-2B-Base, por lo que hereda la arquitectura transformer decoder-only del modelo base. No se especifican en la model card detalles sobre el número de capas, dimensión oculta, número de cabezas de atención ni la longitud de contexto nativa del modelo base.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. El autor menciona que el modelo fue entrenado sobre "diálogos y textos seleccionados" para lograr un habla rusa natural y sin clichés, y que se mejoró la capacidad de análisis paso a paso, pero no aporta cifras ni metodología. No se describen innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícitos con etiquetas think.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con énfasis declarado en un registro natural y no burocrático.
- Razonamiento paso a paso orientado a problemas lógicos y paradojas, según la model card.
- Matemáticas básicas y de nivel escolar: el autor reporta un 42,84% en GSM8K con extracción flexible.
- Conocimiento general en 57 disciplinas evaluado vía MMLU (39,90% exact match en configuración flan_cot_fewshot).
- Plantilla de chat con roles system/user/assistant, aplicable mediante `apply_chat_template` de Transformers.
- Ejecución local en CPU y GPU mediante GGUF en LM Studio, Ollama y llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional local en ruso: el modelo puede mantener diálogos multi-turno con una plantilla de chat estándar y ejecutarse en GPUs de 4-6 GB de VRAM, lo que lo hace adecuado para asistentes de escritorio o integraciones en aplicaciones personales sin depender de la nube.
- Chatbot de atención al cliente en ruso para pymes: su tamaño compacto permite desplegarlo en una sola GPU de consumo o incluso en CPU con cuantización Q4_K_M, reduciendo costes de infraestructura para volúmenes moderados de conversación.
- Prototipado rápido de aplicaciones de IA: al estar disponible en GGUF y ser compatible con Ollama y LM Studio, permite a desarrolladores validar flujos conversacionales en local antes de migrar a modelos mayores.
- Generación de texto y resúmenes en ruso e inglés: útil para redactar borradores, reformular textos o producir respuestas en un registro coloquial, aprovechando el ajuste declarado hacia un lenguaje natural.
- Tutoría básica de matemáticas y lógica: con un 42,84% en GSM8K, puede apoyar la resolución guiada de problemas escolares de aritmética, siempre con verificación humana de los resultados.
- Evaluación y experimentación académica: como fine-tune de Qwen3.5-2B-Base con licencia Apache 2.0, sirve como punto de partida para estudiar el efecto del ajuste conversacional en modelos pequeños bilingües ruso-inglés.
- Despliegue en entornos con hardware restringido: portátiles, mini-PCs o dispositivos edge donde no es viable un modelo de mayor tamaño, gracias a las cuantizaciones GGUF Q4_K_M y Q8_0.

## Benchmarks y rendimiento

| Benchmark | Metrica | Gamelton-T3 (2B) | Nota |
|---|---|---|---|
| GSM8K | flexible-extract | 42,84% | Matemáticas y lógica paso a paso |
| MMLU (flan_cot_fewshot) | exact_match | 39,90% (±0,39%) | Conocimiento general, 57 disciplinas |
| GLUE | avg | pendiente | El autor indica "esperado", sin dato |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo funciona en GPUs con 4-6 GB de VRAM en formato cuantizado; en bfloat16 los pesos de ~1,94B parámetros ocuparían aproximadamente 3,9 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100, aunque estas últimas estarían sobredimensionadas.
- GPU de consumo: sí, el modelo está diseñado explícitamente para ejecutarse en tarjetas de consumo con 4-6 GB de VRAM.
- CPU: soportado mediante GGUF cuantizado (Q4_K_M recomendado por el autor).
- Opciones de despliegue: Transformers (Python), LM Studio, Ollama y llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Parámetros de generación recomendados: temperatura 0,6-0,8, top-p 0,9, repeat penalty 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gamelton-T3 | 1,94B | no disponible | Apache 2.0 | Hugging Face (GGUF) | Fine-tune de Qwen3.5-2B-Base, bilingüe ru/en |
| Qwen3.5-2B-Base | ~2B | no disponible | no disponible en la información | Hugging Face | Modelo base del que deriva Gamelton-T3 |
| Gamelton-T2.5 | 0,8B | no disponible | no disponible en la información | Hugging Face (según model card) | Iteración anterior de la misma familia |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- El propio autor advierte que, con 2 mil millones de parámetros, el modelo puede cometer errores en cálculos matemáticos complejos, en hechos enciclopédicos poco frecuentes y en la generación de grandes volúmenes de código.
- Riesgo de alucinación inherente a modelos pequeños; se recomienda verificar cualquier información crítica.
- Cobertura lingüística limitada a ruso e inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación, por lo que no puede descartarse la presencia de sesgos presentes en los datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B-Base puede tener condiciones adicionales que conviene revisar antes de un despliegue en producción.
- El repositorio es de reciente creación y cuenta con muy pocas descargas (42) y ningún "like", lo que limita la evidencia externa sobre su calidad y estabilidad.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gamelton-ai/Gamelton-T3
- Organización Gamelton AI en Hugging Face: https://huggingface.co/Gamelton-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
