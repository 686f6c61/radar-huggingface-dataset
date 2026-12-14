# Hassan-touayouch/QUANT-FR-Ministral-3-8B

## Resumen

QUANT-FR-Ministral-3-8B es una cuantización de 4 bits en formato GPTQ (W4A16) del modelo Ministral-3-8B-Instruct-2512 de Mistral AI, publicada por el desarrollador independiente Hassan-touayouch dentro del proyecto QUANT-FR. El objetivo concreto es preservar el rendimiento en francés tras la compresión: según la model card, este es el único modelo del estudio en el que el francés se degrada más que el inglés cuando la calibración se hace solo en inglés, por lo que la cuantización se calibró con 512 diálogos mixtos (256 en francés, 256 en inglés).

El resultado es un checkpoint de 6,8 GB que cabe en una única GPU de 16 GB y que, según las mediciones del autor, mantiene una divergencia del 6,8 % de tokens frente al modelo de 16 bits en respuestas impuestas de MT-Bench, con una pérdida adicional de 0,026 en francés sobre artículos de prensa. La parte de imagen del modelo original se conserva sin cuantizar, pero el servidor de referencia del proyecto no la utiliza: el caso de uso declarado es texto.

La relevancia práctica es doble: por un lado ofrece una vía de despliegue económica para un modelo de 8B con licencia Apache 2.0; por otro, documenta de forma explícita una metodología de calibración multilingüe con métricas de degradación por idioma, algo poco habitual en las cuantizaciones publicadas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), derivada de Ministral-3-8B-Instruct-2512 |
| Parametros totales | 8B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de referencia de vLLM indicada por el autor; el máximo del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | GPTQ W4A16, simétrica, grupos de 128; pesos en 4 bits, activaciones en 16 bits |
| Idiomas soportados | Francés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con compressed-tensors (GPTQ), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Mistral 3 con 8B parámetros, en su variante Instruct de diciembre de 2025, que incluye un codificador de imágenes y un proyector multimodal. La cuantización se aplicó únicamente a la parte de texto: `lm_head`, el codificador de imágenes y el proyector multimodal quedan sin cuantizar. El proceso se realizó con llm-compressor 0.12.0 en 102 minutos sobre una GPU T4.

La calibración emplea 512 diálogos (256 en francés y 256 en inglés) cuyas respuestas fueron generadas por Qwen3-4B, no por el propio Ministral. Un detalle técnico relevante: el modelo de chat de Ministral antepone un mensaje de sistema por defecto de unos 2400 caracteres que, si se deja en los textos de calibración, consume por sí solo los 512 tokens de ventana y deja la calibración sin diálogo útil; el autor lo elimina antes del proceso. No se documenta en la información disponible si hubo etapas adicionales de RLHF o DPO más allá de las del modelo base.

## Capacidades

- Generación de texto conversacional en francés e inglés.
- Razonamiento y respuesta a preguntas sobre documentos largos: el autor reporta un 100 % de acierto en las pruebas de preguntas sobre documento e información embebida en textos largos, igual que el modelo de 16 bits.
- Extracción de información estructurada en JSON: 95,0 % de exactitud en 60 casos generados en francés, frente al 96,7 % del modelo sin cuantizar.
- Llamada a herramientas (tool calling): soportada mediante `--enable-auto-tool-choice` y el parser `mistral` de vLLM; 77,5 % de exactitud en 40 casos, frente al 82,5 % del modelo de 16 bits.
- Capacidad multimodal heredada del modelo base (codificador de imágenes y proyector conservados), aunque no ha sido validada tras la cuantización y el servidor de referencia la desactiva.
- No se documentan modos de razonamiento extendido ni capacidades de audio en la información disponible.

## Casos de uso

- Atención al cliente en francés sobre GPU de 16 GB: el modelo gestiona conversaciones multi-turno con 8192 tokens de contexto en la configuración recomendada, lo que permite incluir historial e instrucciones de sistema sin salir de una T4 o una RTX 4080.
- Extracción de datos estructurados de correos y formularios: con un 95 % de exactitud en JSON medido sobre casos en francés, es adecuado para pipelines que convierten texto libre en registros validables.
- Asistente con acceso a herramientas: el soporte de function calling con parser de Mistral permite integrarlo en flujos donde el modelo debe consultar APIs o bases de datos antes de responder.
- Respuesta a preguntas sobre documentación interna: el 100 % de acierto reportado en preguntas sobre documento largo lo hace viable para búsqueda aumentada sobre manuales y contratos, aceptando la latencia de unos 5 s hasta el primer token con 2000 tokens de entrada en T4.
- Despliegue en infraestructura modesta o en el borde: al ocupar 6,8 GB, puede servirse en una sola GPU consumer de 16 GB con vLLM, reduciendo coste frente al checkpoint BF16.
- Servicio multiusuario de baja concurrencia: el autor midió 16 usuarios simultáneos y un máximo de 299 tokens/s agregados en una T4 en modo chat, cifra útil para dimensionar un piloto interno.
- Traducción inglés-francés en producción: la model card indica que no se observa una diferencia medible frente al modelo de 16 bits en la tarea de traducción EN a FR.

## Benchmarks y rendimiento

| Prueba | 16 bits | QUANT-FR | Calibrado solo en inglés |
|---|---|---|---|
| Tokens FR distintos del 16 bits (MT-Bench, respuesta impuesta) | referencia | 6,8 % | 7,7 % |
| Pérdida (nll) FR en artículos de prensa | referencia | +0,026 | +0,038 |
| Belebele FR, MMLU FR, traducción EN a FR | referencia | sin diferencia medible | sin diferencia medible |
| Extracción JSON exacta (60 casos) | 96,7 % | 95,0 % (−1,7 pt; IC 95 % [−5,0; 0,0]) | no disponible |
| Llamada de herramienta exacta (40 casos) | 82,5 % | 77,5 % (−5,0 pt; IC 95 % [−12,5; 0,0]) | no disponible |
| Preguntas sobre documento (60 casos) | 100 % | 100 % | no disponible |
| Información en texto largo (72 casos) | 100 % | 100 % | no disponible |
| Rendimiento en T4 (chat, fp16, vLLM 0.34.0) | no disponible | 16 usuarios simultáneos, 299 tokens/s agregados máx. | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,8 GB de pesos en disco; con overhead de KV cache y activaciones en fp16, encaja en una GPU de 16 GB según el autor.
- GPU recomendadas: T4 (única plataforma medida, con vLLM 0.34.0 en fp16); por tamaño, también debería caber en RTX 4080, RTX 4090, L4, A10G y A100, aunque estas no han sido probadas según la model card.
- GPU consumer: sí, en cualquier tarjeta con al menos 16 GB de VRAM; no se garantiza en tarjetas de 8 o 12 GB con la configuración de contexto indicada.
- Despliegue: vLLM ≥ 0.34 con `--dtype float16 --max-model-len 8192 --tokenizer-mode hf --limit-mm-per-prompt '{"image": 0}' --enable-auto-tool-choice --tool-call-parser mistral`; también mediante el servidor QUANT-FR en Docker con API compatible con OpenAI. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: en T4, aproximadamente 5 s hasta el primer token (p95) para 2000 tokens de entrada con un solo usuario. Throughput máximo medido: 299 tokens/s agregados con 16 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUANT-FR-Ministral-3-8B | 8B | 8192 en config. de referencia | GPTQ W4A16, 4 bits | Apache 2.0 | Hugging Face, 0 descargas en el momento de la consulta |
| Ministral-3-8B-Instruct-2512 (BF16) | 8B | no disponible en la información proporcionada | ninguna (16 bits) | Apache 2.0 | Hugging Face, modelo base oficial de Mistral AI |
| Cuantización 4 bits pública de Ministral-3-8B | 8B | no disponible | no disponible | no disponible | el autor afirma que no existe una versión pública comparable |

No se dispone de datos de benchmarks de terceros para establecer una comparación de rendimiento con alternativas de otros fabricantes; la model card solo compara contra el propio modelo base de 16 bits y contra su variante calibrada únicamente en inglés.

## Limitaciones y advertencias

- Los resultados de degradación en francés provienen de una sola calibración (un único muestreo); el autor advierte que los diferenciales FR/EN deben confirmarse con más ejecuciones.
- Los diálogos de calibración fueron generados por Qwen3-4B y no por Ministral, lo que puede introducir un sesgo de distribución respecto al uso real.
- La parte de imagen no ha sido probada tras la cuantización; no debe asumirse que el rendimiento multimodal se conserva.
- La llamada a herramientas pierde 5 puntos porcentuales frente al modelo de 16 bits, con un intervalo de confianza que roza el cero; en producción conviene validar el caso concreto antes de sustituir el checkpoint completo.
- Las mediciones se hicieron exclusivamente en T4 con fp16 y vLLM 0.34.0; otros motores y GPU no han sido evaluados.
- La lectura de documentos largos es lenta en T4: unos 5 s hasta el primer token para 2000 tokens de entrada con un solo usuario.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible, más allá de las pruebas de exactitud citadas.
- Licencia Apache 2.0 para los pesos, pero el autor señala que los datos de calibración tienen licencia comercial, lo que conviene revisar antes de un uso comercial a gran escala.
- El modelo solo declara francés e inglés; no hay evidencia de comportamiento fiable en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hassan-touayouch/QUANT-FR-Ministral-3-8B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del proyecto QUANT-FR: https://github.com/Touayouch/quant-fr
- Resumen de resultados del modelo: https://github.com/Touayouch/quant-fr/blob/main/results/final/summary_ministral_8b.md
- Guía de despliegue: https://github.com/Touayouch/quant-fr/blob/main/docs/deploiement.md
