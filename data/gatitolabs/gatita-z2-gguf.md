# gatitolabs/gatita-z2-GGUF

## Resumen

Gatita-Z2 es un modelo de lenguaje de 4.319 millones de parámetros (4,3B) desarrollado por Gatito Labs, orientado a razonamiento creativo, generación de código y diseño de interfaces frontend. Se distribuye en formato GGUF cuantizado y está pensado para ejecución local en GPU de consumo, con un peso de referencia de 3,55 GB en Q6_K. Emplea una arquitectura compatible con `llama` de 36 capas y una ventana de contexto nativa de 256K tokens (262.144).

El modelo incorpora tres niveles de razonamiento controlables (`none`, `low`, `max`) que permiten ajustar el coste en tokens por consulta: desde respuestas directas sin cadena de pensamiento hasta borradores múltiples con verificación. Según la model card, su propuesta de valor es la eficiencia por token, con una media declarada de 193 tokens por tarea frente a los 1.545 de Qwen 3.5 4B, manteniendo un rendimiento agregado superior en su clase en la batería de 32 tareas internas del autor.

Es relevante ahora porque compite en el segmento de modelos pequeños (3-4B) donde la latencia y el coste por inferencia son críticos, y porque añade control explícito del esfuerzo de razonamiento junto con soporte multilingüe en ocho idiomas bajo licencia Apache 2.0, lo que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con `llama`, 36 capas |
| Parametros totales | 4.319.009.280 (4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K nativos) |
| Tipos de cuantizacion | Q4_K_M (2,67 GB), Q5_K_M (3,10 GB), Q6_K (3,55 GB), Q8_0 (4,59 GB) |
| Idiomas soportados | en, es, fr, de, zh, ja, ko, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para los pesos originales) |

## Arquitectura y entrenamiento

Gatita-Z2 es un transformer denso compatible con la familia `llama`, con 36 capas y un total de 4,3B parámetros. Usa plantilla ChatML nativa con los tokens `<|im_start|>` y `<|im_end|>`, e integra etiquetas think para el scratchpad de razonamiento. El contexto nativo alcanza los 262.144 tokens. No es un modelo MoE: todos los parámetros están activos en cada paso de inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí declara conocimiento técnico y del mundo actualizado a 2025-2026 y un entrenamiento orientado a "anti-slop" en UI y copywriting, es decir, a evitar interfaces y textos genéricos de baja calidad. La innovación principal documentada es el control del esfuerzo de razonamiento en tres niveles (`none`, `low`, `max`), conmutables por system prompt (`reasoning: none|low|max`) o por prefijo en línea (`/no_think`, `/think max`).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento controlable en tres niveles: `none` (respuesta directa sin cadena de pensamiento), `low` (equilibrado, por defecto) y `max` (borradores múltiples con verificación).
- Generación de código con validación mediante tests unitarios de Python ejecutados en vivo en la evaluación del autor.
- Razonamiento matemático y lógico.
- Diseño de interfaces frontend y copywriting con criterio "anti-slop".
- Cumplimiento de instrucciones con múltiples restricciones (estilo IFEval).
- Conocimiento técnico y del mundo con corte declarado en 2025-2026.
- Capacidades multilingües en ocho idiomas: inglés, español, francés, alemán, chino, japonés, coreano y portugués.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones y validar su comportamiento ejecutando tests unitarios de Python, lo que encaja en flujos de desarrollo asistido sobre portátiles con GPU de 4-6 GB usando la cuantización Q4_K_M.
- Generación de componentes frontend: su entrenamiento específico en UI y copywriting permite producir maquetas HTML/CSS y textos de interfaz con menos salida genérica, útil para prototipado rápido en equipos de producto.
- Atención al cliente automatizada: la ventana de 256K tokens permite mantener conversaciones largas con historial extenso o documentación de soporte inyectada, y el modo `none` reduce la latencia en respuestas triviales.
- Procesamiento de documentos largos multilingües: con contexto de 256K y soporte de ocho idiomas, puede resumir o extraer información de contratos, informes o transcripciones sin trocear el contenido.
- Razonamiento con presupuesto de tokens ajustable: en pipelines de alto volumen donde el coste por token importa, el modo `none` (96 tokens por tarea de media según el autor) ofrece respuestas directas, mientras que `max` se reserva para consultas críticas.
- Despliegue en entornos sin conectividad: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, es adecuado para estaciones de trabajo aisladas o aplicaciones de escritorio que requieren inferencia local.
- Prototipado de agentes conversacionales: la plantilla ChatML nativa y los modos de razonamiento conmutables por turno facilitan la orquestación de diálogos con distintos niveles de profundidad según la consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 32 tareas no vistas, con temperatura 0,0 y `num_predict = 2048`. La evaluación incluye tests unitarios de Python ejecutados en vivo.

| Modelo | Tamano | Overall | Core 4-pillar | Coding (exec) | Math & logic | UI & craft | Constraints | 2025-26 | Tok/tarea |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gatita-Z2 (`:latest`, Q6_K) | 3,55 GB | 56,7% | 61,5% | 62,5% | 75,0% | 58,3% | 50,0% | 37,5% | 193 |
| Gatita-Z2 (`:max`, Q6_K) | 3,55 GB | 58,3% | 63,5% | 62,5% | 75,0% | 66,7% | 50,0% | 37,5% | 204 |
| Gatita-Z2 (`:none`, Q6_K) | 3,55 GB | 35,8% | 38,5% | 37,5% | 50,0% | 50,0% | 16,7% | 25,0% | 96 |
| Gatita-Z1 (8B) | 4,50 GB | 53,3% | 60,4% | 75,0% | 50,0% | 66,7% | 50,0% | 25,0% | 281 |
| Qwen 3.5 (4B) | 3,30 GB | 50,0% | 56,2% | 87,5% | 37,5% | 50,0% | 50,0% | 25,0% | 1.545 |
| Gemma 4 (E4B) | 9,60 GB | 49,2% | 61,5% | 37,5% | 75,0% | 83,3% | 50,0% | 0,0% | 963 |
| Mistral (7B) | 4,40 GB | 48,3% | 57,3% | 62,5% | 50,0% | 83,3% | 33,3% | 12,5% | 264 |
| Llama 3.2 (3B) | 2,00 GB | 45,8% | 57,3% | 75,0% | 62,5% | 58,3% | 33,3% | 0,0% | 159 |
| Qwen 3 (4B) | 2,50 GB | 30,8% | 35,4% | 12,5% | 62,5% | 16,7% | 50,0% | 12,5% | 1.657 |
| Nanbeige 4.1 (3B) | 2,50 GB | 12,5% | 15,6% | 0,0% | 62,5% | 0,0% | 0,0% | 0,0% | 1.911 |

No se han publicado resultados en benchmarks estándar de terceros (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores proceden de la evaluación interna del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q4_K_M, 3,1 GB con Q5_K_M, 3,55 GB con Q6_K y 4,6 GB con Q8_0, más el espacio para la caché KV, que crece con la longitud de contexto hasta 256K tokens.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) para las cuantizaciones Q4_K_M y Q6_K; para contextos muy largos o Q8_0 conviene disponer de 8-12 GB (RTX 4070 Ti, RTX 4080, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias para este tamaño, aunque permitirían mayor paralelismo y contextos completos.
- Cabe en GPU de consumo: sí, desde 4-6 GB de VRAM con Q4_K_M.
- Opciones de despliegue: Ollama (`gatitolabs/gatita-z2`, `:none`, `:max`), llama.cpp y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles de forma directa; la model card reporta una media de 193 tokens generados por tarea en modo `low` y 96 en modo `none`, lo que da una referencia del coste de salida pero no de la velocidad en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Gatita-Z2 | 4,3B | 256K | 56,7-58,3% | Apache 2.0 | GGUF en HF, Ollama |
| Qwen 3.5 (4B) | 4B (no confirmado) | no disponible | 50,0% | no disponible | no disponible |
| Llama 3.2 (3B) | 3B | 128K (referencia externa) | 45,8% | Llama Community License | pesos en HF |
| Gemma 4 (E4B) | 4B efectivos (MoE) | no disponible | 49,2% | Gemma Terms | pesos en HF |
| Mistral (7B) | 7B | no disponible | 48,3% | Apache 2.0 (versiones abiertas) | pesos en HF |

La comparación de rendimiento procede exclusivamente de la evaluación interna de Gatito Labs y no ha sido replicada de forma independiente. Gatita-Z2 destaca en eficiencia de tokens (193 frente a 1.545 de Qwen 3.5 4B y 1.657 de Qwen 3 4B), mientras que Qwen 3.5 4B obtiene mejor resultado en coding ejecutable (87,5% frente a 62,5%) y Gemma 4 E4B y Mistral 7B superan a Gatita-Z2 en UI & craft (83,3% frente a 58,3-66,7%).

## Limitaciones y advertencias

- Los benchmarks son internos del autor, sobre 32 tareas propias y sin replicación independiente; deben tomarse como indicativos y no como comparación neutral.
- El modo `none` degrada notablemente el rendimiento (35,8% overall frente a 56,7% en `low`), por lo que no es adecuado para tareas que requieran razonamiento.
- Riesgo de alucinación inherente a un modelo de 4,3B; el conocimiento declarado hasta 2025-2026 no está verificado de forma externa.
- La ventana de 256K tokens exige mucha memoria para la caché KV; en GPU de consumo el contexto efectivo será muy inferior salvo que se apliquen técnicas de atención eficiente no documentadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo pequeño y con licencia permisiva, la responsabilidad de filtrado recae en el integrador.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece garantía ni indemnización por parte del autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación por la comunidad.
- No hay información sobre soporte de tool calling, agentes o multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatitolabs/gatita-z2-GGUF
- Gatito Labs: https://gatito.tech
- Gatita Ask: https://gatita.tech
- Gatita Search: https://search.gatita.tech
- Gatita News: https://news.gatita.tech
- Gatita API: https://gatita.tech/api
