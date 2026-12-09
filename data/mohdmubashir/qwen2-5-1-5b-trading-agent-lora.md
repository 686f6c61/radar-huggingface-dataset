# MOHDMUBASHIR/qwen2.5-1.5b-trading-agent-lora

## Resumen

El modelo `MOHDMUBASHIR/qwen2.5-1.5b-trading-agent-lora` es un adaptador LoRA de PEFT construido sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario MOHDMUBASHIR en el marco de la asignatura CS 554 (NLP) del Worcester Polytechnic Institute (otoño de 2026). No se trata de un modelo de trading en sentido estricto, sino de un artefacto de investigación y docencia entrenado para imitar los turnos de llamada a herramientas y la decisión final de un agente de paper trading (cuenta simulada) que opera con acciones.

El adaptador resuelve un problema muy acotado: dentro de un bucle de agente que lee el estado de la cuenta y llama a herramientas de mercado y noticias, el modelo debe emitir una lista JSON de decisiones con la forma `{action, symbol, qty, reason}`. Se entrenó exclusivamente sobre 18 episodios etiquetados como GOOD procedentes de un backtest histórico de 60 días de trading, lo que lo convierte en un ejemplo mínimo de ajuste fino con LoRA (r=8, alpha=16, 1.089.536 parámetros entrenables, el 0,0705 % del total del modelo base).

Su relevancia es fundamentalmente pedagógica: demuestra el flujo completo de un agente con tool calling nativo sobre la plantilla de chat de Qwen, y documenta de forma transparente los fallos típicos de un modelo de 1,5B en tareas de razonamiento financiero (JSON malformado, ventas de posiciones no poseídas, justificaciones contradictorias con los indicadores). No es un modelo útil de forma autónoma: requiere las herramientas y los prompts del agente original, que no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA sobre las proyecciones q_proj y v_proj |
| Parametros totales | 1,54 B (modelo base); adaptador LoRA: 1.089.536 parámetros entrenables (0,0705 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima usada en el entrenamiento); el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica el adaptador en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, SHA-256 `03870334fbfde838fd909e2788594103206f9c995752d69cc3149f33d57e8615`) + `adapter_config.json` + `training_log.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parámetros. El ajuste fino se realizó con PEFT 0.21.2 usando LoRA con r=8, alpha=16, dropout de 0,05 y únicamente las proyecciones `q_proj` y `v_proj` como módulos objetivo. Los datos de entrenamiento son 18 episodios GOOD extraídos de un backtest histórico de 60 días de trading (14 de agosto a 6 de noviembre de 2026) ejecutado por el modelo base; un episodio se etiqueta GOOD cuando la P&L del día siguiente a sus propias operaciones es positiva y las justificaciones están ancladas en los valores reales de los indicadores.

La supervisión se limita a los turnos de llamada a herramientas del asistente y a la decisión JSON final; los tokens de sistema, usuario y resultado de herramienta se enmascaran. Todas las conversaciones superaban los 2.048 tokens, por lo que se recortó la parte central del prompt conservando los tokens supervisados. Se entrenaron 3 épocas con learning rate 2e-4 y batch de 1, con una pérdida media de entrenamiento de 0,6288, 0,3626 y 0,2562 por época. No se usó conjunto de validación ni técnicas de RLHF o DPO; el entrenamiento es puramente de imitación supervisada.

## Capacidades

- Generación de decisiones de trading en formato JSON estructurado con los campos `action`, `symbol`, `qty` y `reason`.
- Llamada a herramientas (tool calling) multi-turno usando la plantilla de chat nativa de Qwen, incluyendo herramientas de mercado y de noticias.
- Lectura e interpretación del estado de la cuenta dentro del bucle del agente.
- Razonamiento de un solo paso sobre indicadores técnicos para justificar cada decisión.
- Capacidades multilingües: únicamente inglés.
- No dispone de modo de razonamiento extendido (thinking mode), visión, audio ni capacidades multimodales.
- No soporta agentes multi-paso autónomos fuera del bucle concreto para el que fue entrenado.

## Casos de uso

- Docencia de ajuste fino con LoRA: sirve como ejemplo reproducible de entrenamiento de un adaptador PEFT de rango bajo sobre un modelo de 1,5B con datos de imitación, útil en asignaturas de NLP o cursos de agentes.
- Investigación sobre tool calling en modelos pequeños: permite estudiar cómo un modelo de 1,5B gestiona llamadas a herramientas multi-turno con la plantilla de chat de Qwen y qué tipos de error comete.
- Evaluación de guardas deterministas: el adaptador se diseñó para operar detrás de salvaguardas de riesgo que filtran propuestas inválidas; sirve para probar sistemas de validación de salidas estructuradas.
- Reproducción de experimentos de paper trading: con una cuenta simulada de Alpaca y el código del repositorio del autor, permite replicar el bucle completo de agente con 240 iteraciones y 42 órdenes simuladas.
- Estudio de sesgos en datos financieros sintéticos: los 18 episodios están dominados por una sola acción (9 de 18 principalmente AAPL) y por compras (17 compras frente a 5 ventas), lo que lo convierte en un caso de análisis de desbalance de clases en ajuste fino.
- Prototipado de pipelines de generación de JSON estructurado: útil para medir la tasa de JSON malformado en modelos pequeños y calibrar capas de reparación o validación posteriores.

## Benchmarks y rendimiento

| Configuracion | Backtest historico pareado (20 fechas, 12 oct – 6 nov 2026, in-sample) |
|---|---:|
| Modelo base Qwen2.5-1.5B-Instruct | −0,19457 % (13 operaciones) |
| Este adaptador LoRA | −0,04197 % (5 operaciones) |

| Configuracion | Semana de paper trading en vivo (11–13 nov 2026) |
|---|---:|
| Adaptador (SHA-256 verificado al inicio de cada ejecución) | 240 iteraciones, 42 órdenes simuladas, 100.000,00 USD → 99.968,08 USD (−0,03192 %) |
| Guardas deterministas | 201 anulaciones frente a 243 propuestas de compra/venta |

Ambos modelos perdieron dinero en el backtest, y las fechas solapan con la ventana de etiquetas de entrenamiento, por lo que no constituye evidencia de generalización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 para el modelo base de 1,54B; en torno a 1,5–2 GB con cuantización de 4 bits. El adaptador LoRA añade unos pocos megabytes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para servir varias peticiones concurrentes se recomienda una A10, L4 o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM (GTX 1650 4 GB en adelante, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama con el modelo base cuantizado más la carga del adaptador PEFT; también es posible usar Transformers con PEFT directamente.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-1.5B-Instruct) | 1,54 B + 1,09 M entrenables | 2.048 tokens en entrenamiento | −0,04197 % en backtest in-sample; −0,03192 % en paper trading | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens | −0,19457 % en el mismo backtest | Apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens | no disponible para esta tarea | Apache-2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens | no disponible para esta tarea | Llama 3.2 Community License | Hugging Face, Meta |

La comparación con modelos de la misma categoría (1–2B) solo es significativa en términos de tool calling y generación de JSON estructurado; no existen evaluaciones públicas de estos modelos en la tarea concreta de trading del adaptador.

## Limitaciones y advertencias

- Entrenado con solo 18 ejemplos, todos truncados a 2.048 tokens; no hay conjunto de validación ni evaluación fuera de muestra.
- Fuerte desbalance en los datos: 9 de 18 episodios centrados en AAPL y 17 compras frente a 5 ventas.
- El modelo de 1,5B produce con frecuencia JSON malformado, propone ventas de acciones que no se poseen y genera justificaciones contradictorias con los valores de los indicadores; las guardas deterministas del agente corrigen estos casos.
- No es un modelo de trading: es un artefacto de investigación y docencia que perdió dinero en todas las configuraciones evaluadas. No debe usarse para decisiones financieras reales.
- Solo funciona dentro del bucle de agente original con sus herramientas y prompts, que no se incluyen en el repositorio.
- Idiomas: únicamente inglés.
- Licencia Apache-2.0, que permite uso comercial, pero el autor desaconseja explícitamente cualquier uso en producción financiera.
- Riesgo de alucinación elevado en justificaciones y en la selección de símbolos.
- Sin evidencia de generalización: la única evaluación disponible es in-sample.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MOHDMUBASHIR/qwen2.5-1.5b-trading-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/machackgo/agentic-ai-trading-system
