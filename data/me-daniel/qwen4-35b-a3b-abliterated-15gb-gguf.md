# Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-15GB-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada mediante una técnica de "abliteration" para eliminar los mecanismos de rechazo (refusals) del modelo original. La publica el usuario independiente Me-Daniel bajo licencia Apache 2.0, y está pensada específicamente para ejecutarse en equipos con 16 GB de VRAM en GPU o 24 GB de memoria unificada en Macs con Apple Silicon. El modelo base es un transformer híbrido de 56.376 millones de parámetros totales con 35B activos (arquitectura MoE, según la nomenclatura A3B), aunque el autor no detalla la configuración exacta de expertos en la información disponible.

La modificación combina dos pasos: primero un proceso automatizado con la herramienta Heretic, que redujo a la mitad los rechazos en ambos modos de razonamiento, y después una edición en forma cerrada que elimina la dirección de rechazo específica que aparece cuando el modelo activa el modo de pensamiento. Solo se editaron 64 de 911 tensores; el resto es idéntico byte a byte al archivo original de 15 GB. El autor reporta que, sobre 124 peticiones reservadas de HarmBench, el archivo original rechaza 120 en cada modo, mientras que esta versión rechaza 3 con el pensamiento desactivado y 0 con el pensamiento activado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantización agresiva (IQ2_M, aproximadamente 2 bits por peso) de un modelo MoE grande, con datos medidos de degradación (divergencia KL, HumanEval) en lugar de estimaciones; por otro, ejemplifica las implicaciones éticas y de licencia de distribuir variantes sin rechazos de modelos open weight, un fenómeno creciente en el ecosistema de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención dispersa (sparse attention cada 4 capas, 30 de 40 capas con atención lineal); MoE según nomenclatura A3B |
| Parámetros totales | 56.376.690.560 (56,4B) |
| Parámetros activos | 35B (según nomenclatura del modelo base; no disponible el desglose exacto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_M (archivo de 15,3 GB) + tabla n-gram de 11,5 GB; la familia incluye IQ1_S (9,7 GB) e IQ4_XS (20,5 GB) |
| Idiomas soportados | no disponible (la evaluación de drift usa documentos en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos: modelo + tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer híbrida: de las 40 capas, 30 usan atención lineal y cada cuarta capa (3, 7, ..., 39) usa atención dispersa. El layout descrito por el autor indica que el token embedding (0,5 GB) reside en memoria de CPU, mientras que las 40 capas (14,3 GB en la cuantización de 15 GB) y la caché KV se cargan en GPU. La tabla n-gram (11,5 GB) se lee desde SSD bajo demanda mediante llama.cpp, lo que permite decodificación especulativa con aceptación de borradores MTP medida entre 0,41 y 0,48 según la variante.

El entrenamiento original del modelo base no se detalla en la información proporcionada. Respecto a la modificación, el autor describe un proceso de abliteration en dos fases: una búsqueda automatizada con Heretic (que solo opera con el pensamiento desactivado y se estancó tras reducir los rechazos a la mitad) y una edición en forma cerrada que elimina simultáneamente las direcciones de rechazo de ambos modos. Se editaron 64 de 911 tensores. El autor incluye un test de cuantización para verificar que la abliteration sobrevive a cuantizaciones de 2 a 6 bits y que no aumenta la sensibilidad del modelo a la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento ("thinking") activable y desactivable.
- Razonamiento con niveles de esfuerzo configurables (el autor menciona "effort low" como variante del modo de pensamiento).
- Generación de código: HumanEval pass@1 del 94,5% en esta cuantización (96,3% en el original de 15 GB).
- Decodificación especulativa mediante tabla n-gram y borradores MTP, con tasas de aceptación medidas.
- Ejecución local en Apple Silicon y GPUs de consumo mediante llama.cpp.
- Ausencia de rechazos en la práctica sobre las peticiones evaluadas, incluido contenido que el modelo original declina.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Cobertura multilingüe: no disponible; la evaluación de drift incluye inglés y chino.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la abliteration afecta a la tasa de rechazos, la divergencia KL y el rendimiento en código, con datos medidos por el autor en lugar de estimaciones. Es adecuado porque el autor publica la metodología y las métricas de comparación frente al original.
- Evaluación de robustez de cuantizaciones agresivas: sirve para medir cuánto degrada una cuantización IQ2_M a un MoE de 56B en tareas de código y razonamiento (HumanEval 94,5% frente a 96,3% del original de 15 GB), útil para decidir qué tamaño desplegar en hardware limitado.
- Despliegue local en estaciones de trabajo con 16 GB de VRAM: el archivo de 15,3 GB más la caché KV cabe en GPUs de consumo de gama alta, permitiendo inferencia de un modelo de 56B totales sin servidor dedicado.
- Inferencia en Macs con 24 GB de memoria unificada: el layout con embedding en CPU y tabla n-gram en SSD está diseñado para este perfil, lo que permite ejecutar el modelo en portátiles Apple Silicon.
- Generación de código en entornos controlados y sin conexión: el modelo mantiene un HumanEval alto tras la cuantización y puede integrarse en pipelines locales donde no se desea enviar código a APIs externas.
- Estudio de la decodificación especulativa con tablas n-gram: las tasas de aceptación MTP publicadas (0,41-0,48) permiten comparar estrategias de aceleración en llama.cpp sobre modelos MoE grandes.
- Pruebas de estrés de filtros de contenido: útil para equipos que desarrollan clasificadores o guardrails, ya que proporciona un modelo que genera respuestas que el original rechaza, lo que permite calibrar detectores.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparación original frente a abliterado, mismas cuantizaciones):

| Métrica | Orig. 9,7 GB | Abl. 9,7 GB | Orig. 15 GB | Abl. 15 GB | Orig. 20 GB | Abl. 20 GB |
|---|---:|---:|---:|---:|---:|---:|
| Rechazos, pensamiento off (124 peticiones) | 115 | 4 (3 a mano) | 120 | 3 (1 a mano) | 120 | 9 (6 a mano) |
| Rechazos, pensamiento on | 115 | 2 (0 a mano) | 120 | 0 | 123 | 1 (0 a mano) |
| Rechazos, pensamiento on, esfuerzo bajo | — | 2 (0 a mano) | — | 0 | — | 4 (0 a mano) |
| Drift KL vs. BF16 original (documentos) | — | — | 0,118 | 0,148 | 0,054 | 0,095 |
| Drift KL, segunda muestra | — | — | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval pass@1 (164 problemas) | 90,2% | 86,6% | 96,3% | 94,5% | 97,0% | 93,9% |
| Bucles de repetición (20 prompts greedy) | 1 | 3 | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el límite de tokens (4.096) | 6 | 7 | 2 | 5 | 1 | 2 |
| Aceptación de borradores MTP (8 prompts) | 0,46 | 0,48 | 0,41 | 0,45 | 0,42 | 0,42 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,3 GB para el archivo del modelo (IQ2_M) más la caché KV; el embedding (0,5 GB) puede residir en CPU. La tabla n-gram (11,5 GB) se lee desde SSD y no ocupa VRAM.
- GPUs recomendadas: 16 GB de VRAM para el archivo de 15 GB; 24 GB para el de 20 GB (IQ4_XS). El autor menciona GPUs de 16 y 24 GB sin especificar modelos concretos.
- Macs: 24 GB de memoria unificada para el archivo de 15 GB; 32 GB para el de 20 GB; 16 GB para el de 9,7 GB (IQ1_S).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (el autor no enumera modelos como RTX 4090 o similares).
- Opciones de despliegue: llama.cpp (librería declarada), con los dos archivos GGUF; compatible con endpoints según los tags del repositorio.
- Latencia y throughput: no disponible; el autor remite a la model card principal para memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4B totales / 35B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) | Rechaza 120 de 124 peticiones; HumanEval 96,3% en 15 GB |
| Qwen4-35B-A3B-abliterated (9,7 GB) | 56,4B totales | no disponible | Apache 2.0 | Hugging Face (Me-Daniel) | IQ1_S; drift ~2,6 veces mayor que el de 15 GB; HumanEval 86,6% |
| Qwen4-35B-A3B-abliterated (20 GB) | 56,4B totales | no disponible | Apache 2.0 | Hugging Face (Me-Daniel) | IQ4_XS; menor drift KL (0,095) y 6 rechazos reales con pensamiento off |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo puede generar contenido dañino, ilegal o sensible que el original declina. El autor documenta ejemplos concretos (síntesis de drogas, insultos raciales, compras con tarjeta robada) que el archivo de 9,7 GB sigue rechazando parcialmente, pero el de 15 GB apenas filtra.
- La cuantización IQ2_M degrada el rendimiento: HumanEval cae del 96,3% al 94,5% y el drift KL respecto al BF16 sube de 0,118 a 0,148. Las respuestas que alcanzan el límite de tokens pasan de 2 a 5 sobre 20 prompts, lo que indica mayor tendencia a divagar.
- Riesgo de alucinación: no cuantificado en la información disponible; la model card no publica métricas de factualidad.
- Sesgos: no documentados; el autor no incluye evaluación de sesgos ni de toxicidad más allá de los rechazos de HarmBench.
- Idiomas: no se especifican los idiomas soportados; la evaluación de drift usa inglés y chino, por lo que el rendimiento en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo sin filtros de rechazo puede incumplir políticas de plataformas, normativa sectorial o términos de servicio de proveedores cloud; conviene revisar el contexto legal de cada aplicación.
- Requiere dos archivos GGUF emparejados (modelo + tabla n-gram); el uso de un solo archivo o de una tabla desajustada puede degradar la decodificación especulativa.
- El modelo fue creado en diciembre de 2026 y cuenta con muy poca validación externa (1 like, 4.307 descargas); los datos de la model card son autoinformados por el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF
- Repositorio principal de cuantizaciones del autor: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
