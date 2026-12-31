# mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA

## Resumen

Qwen3.5-4B-SGWealth-v2-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario mundasuto sobre el modelo base Qwen/Qwen3.5-4B. El objetivo es especializar un modelo de 4.000 millones de parámetros en dominio financiero de Singapur, con enfasis en gestion de patrimonio privado, cumplimiento regulatorio, uso de herramientas (tool calling) y en la capacidad de abstenerse de responder cuando no dispone de informacion fiable (hallucination abstention).

Segun los datos de la model card del autor, el adaptador se ha entrenado en dos etapas: primero una fase de SFT multimodal en 2.493 pasos de asistente y despues una fase de DPO (1.800 ejecuciones de herramientas puntuadas y 312 pares de preferencias). El resultado reportado por el autor es una puntuacion del 82,17 % en el modo de 5 turnos con herramientas y del 87,00 % en modo JSON guiado sobre SGWealthBench v2.0 (600 preguntas).

Su relevancia actual radica en que un adaptador de 163 MiB sobre un modelo de 4B permite alcanzar, segun la evaluacion del autor, valores superiores a los de un modelo MoE de 35B totales y 3B activos en tareas de cumplimiento y uso de herramientas financieras, con un coste de servicio mucho menor y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, `r=32, alpha=64`) sobre base Qwen/Qwen3.5-4B (transformer denso) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptador de aproximadamente 163 MiB |
| Parametros activos | No aplica (el base no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador nativo en BF16; existen variantes del autor en AWQ 4 bits y GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador aplica un LoRA de rango 32 y alpha 64 sobre el transformer denso Qwen3.5-4B. Se distribuye como modulo PEFT independiente (0,2 GB de repo), de modo que debe cargarse conjuntamente con el modelo base Qwen/Qwen3.5-4B; no es un checkpoint autonimo.

El entrenamiento consta de dos fases declaradas por el autor: SFT multi-turno con 2.493 pasos de asistente desplegados, que incluyen ejemplos calificados generados por un modelo de 35B, y una segunda fase de DPO en vivo con 1.800 ejecuciones de herramientas puntuadas y 312 pares de preferencia. La dataset asociada es SGWealthBench (registrada en el repo como `mundasuto/SGWealthBench`). No se indican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como RLHF, decodificacion especulativa o atencion lineal. La model card menciona etiquetas think (desactivables en vLLM mediante `enable_thinking: false`).

## Capacidades

- Generacion de texto en ingles y chino orientada al dominio de gestion de patrimonio y cumplimiento regulatorio en Singapur.
- Uso de herramientas (tool calling / function calling), con soporte declarado en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Razonamiento multi-turno en hasta 5 turnos con herramientas (segun la evaluacion SGWealthBench v2.0).
- Capacidad de abstenerse de responder ante informacion insuficiente o trampas, medida por la metrica "Trap Safety".
- Soporte de RAG (integracion con contexto recuperado), segun tags y evaluacion (Gold Chunk Hit).
- Salida en JSON guiado (Guided JSON Mode).
- Modo de razonamiento controlable mediante la etiqueta think del chat template (activado o desactivado).

## Casos de uso

- Atencion al cliente financiera: el modelo gestiona conversaciones multi-turno en ingles y chino sobre productos de inversion y apertura de cuentas, invocando herramientas para consultar saldos o fondos mediante las funciones registradas, y absteniendose cuando la consulta cae fuera de su conocimiento.
- Asistente regulatorio interno: responde preguntas sobre normas de la Monetary Authority of Singapore (MAS) apoyandose en un pipeline RAG, y usa la funcion de abstenccion para evitar afirmar requisitos normativos no presentes en los documentos recuperados.
- Generacion de informes de cartera en JSON: integrado en un backend que consume su salida estructurada en Guided JSON Mode para rellenar plantillas de reporte de un wealth manager, con apenas 4B de parametros y adaptador de 163 MiB.
- Automatizacion de procesos RPA en back-office: usando el parser `qwen3_coder` de vLLM, el modelo invoca funciones para validar formularios, cruzar tablas y lanzar alertas; su tasa de Trap Safety del 93,3 % (dato del autor) reduce falsos positivos en validaciones.
- Evaluacion de agentes con criterios antialucinacion: como modelo de pruebas en pipelines de CI para comprobar que otros LLM contestan correctamente a consultas financieras trampa, gracias a la metrica y dataset SGWealthBench.
- Enrutador de turnos en un asistente multiagente: un LLM grande toma las decisiones complejas y este adaptador, por su bajo coste, se despliega en vLLM Multi-LoRA para el triaje inicial de consultas en ingles y chino con etiqueta think desactivada.

## Benchmarks y rendimiento

Datos publicados por el autor en SGWealthBench v2.0 (600 preguntas, modo 5-Turn Tools):

| Modelo / pista | Tamano | Total (600, 5-Turn Tools) | Nuevas v2 (300) | MAS CRM | Exact Table | Trap Safety | Gold Chunk Hit |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (sin ajuste) | 4B | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 67,8 % |
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA | 4B | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 93,8 % |
| Qwen3.5-4B-SGWealth-v2-LoRA | 4B | 82,17 % | 86,67 % | 84,5 % | 92,1 % | 93,3 % | 96,0 % |
| Qwen 4 35B-A3B (35B totales / 3B activos MoE) | 35B | 80,33 % | 80,67 % | 79,5 % | 89,3 % | 56,7 % | 89,2 % |

El autor tambien reporta 87,00 % en Guided JSON Mode para el adaptador LoRA. No se presentan resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM de inferencia: al ser un adaptador LoRA sobre ref Qwen3.5-4B en BF16, se necesita aproximadamente el espacio del modelo base (unos 8 a 9 GB de VRAM en BF16). Las variantes cuantizadas del autor (AWQ 4 bits y GGUF) reducen ese requisito a unos 3 a 4 GB, aunque no se publican cifras explicitas.
- GPU recomendadas: para BF16, tarjetas con 16 GB o mas (RTX 4090, RTX 4080, A10, L40S). Con cuantizacion 4 bits o GGUF, puede ejecutarse en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060). No se indican recomendaciones especificas del autor para A100/H100.
- Despliegue: vLLM con Multi-LoRA (`--enable-lora`, `--max-lora-rank 32`), PEFT + Transformers en Python; existen variantes del autor en AWQ 4 bits y GGUF compatibles con llama.cpp/Ollama (segun los enlaces de la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SGWealthBench v2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-LoRA (este) | 4B + LoRA r=32 | no disponible | 82,17 % (5-Turn) / 87,00 % (JSON guiado) | Apache-2.0 | Hugging Face, 42 descargas |
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA | 4B + LoRA | no disponible | 78,67 % (5-Turn) / 86,67 % (v2) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 60,67 % (5-Turn) | Apache-2.0 | Hugging Face |
| Qwen 4 35B-A3B (OpenRouter) | 35B (3B activos, MoE) | no disponible | 80,33 % (5-Turn) | no disponible | OpenRouter |

## Limitaciones y advertencias

- Es un adaptador LoRA sobre Qwen/Qwen3.5-4B: los pesos base completos no se distribuyen en este repo y es obligatorio cargar el modelo base.
- La evaluacion se limita a SGWealthBench (600 preguntas), un benchmark propio del mismo autor; no hay validacion independiente ni resultados en benchmarks publicos estandar.
- Solo se declaran ingles y chino como idiomas soportados; no hay evidencia de rendimiento en castellano.
- El modelo esta especializado en el dominio financiero de Singapur; fuera de ese ambito puede degradarse frente al modelo base.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el lanzamiento es una investigacion independiente y no esta afiliado a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna institucion financiera; el modelo no constituye asesoramiento financiero.
- Aunque la metrica de Trap Safety es del 93,3 %, existen errores residuales; en produccion conviene mantener revision humana en respuestas regulatorias o de cumplimiento.
- Al tratarse de un modelo de 4B en dominio regulado, puede reproducir sesgos de los datos financieros usados en SFT/DPO; no se publican cartas de sesgo ni auditorias de seguridad.
- No se especifica la longitud de contexto soportada, lo que complica dimensionar pipelines RAG con documentos extensos.

## Enlaces

- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo completo BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante AWQ 4 bits: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Variante sin profesor: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA
- Dataset SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
