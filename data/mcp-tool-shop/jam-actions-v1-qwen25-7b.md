# mcp-tool-shop/jam-actions-v1-qwen25-7b

## Resumen

jam-actions-v1-qwen25-7b es un adaptador LoRA publicado por el estudio mcp-tool-shop sobre el modelo base Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un ajuste fino muy específico entrenado para una única tarea: aplicar una regla aritmética de comparación contra umbrales acústicos (50 cents de desviación de tono, 40 ms de onset y una ratio cromática de 0,2) y emitir una etiqueta de fallo o acierto. El adaptador escribe primero el cálculo y después la etiqueta, siguiendo un patrón de cadena de pensamiento corto.

El modelo resuelve un problema concreto de evaluación musical automatizada dentro de un ecosistema MCP (Model Context Protocol) con un catálogo de 54 herramientas. Se entrenó sobre el corpus jam-actions-v1, compuesto por once canciones, y se publican dos semillas (13 y 42) del mismo recipe. La relevancia del trabajo es metodológica: documenta con detalle cómo un modelo de 7B aprende a leer una comparación con signo a partir de los dígitos de la herramienta, mientras que el mismo recipe aplicado a un 3B no consigue fijar la resta ni el vocabulario de la compuerta.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en safetensors, no el modelo fusionado. La longitud de contexto del modelo base es de 32.768 tokens, y el entrenamiento usó secuencias de hasta 16.384 tokens porque cada ejemplo incluye el catálogo completo de 54 herramientas (entre 13,0 y 13,4 mil tokens por ejemplo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct); el adaptador LoRA añade un subconjunto reducido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con max_seq_len de 16.384 |
| Tipos de cuantizacion | no especificados por el autor; al ser LoRA en safetensors, admite fusión y posterior cuantización con las herramientas habituales (GGUF, AWQ, GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-SA-3.0-DE para el adaptador; el modelo base Qwen2.5-7B-Instruct es Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, r = 16, α = 32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros. El ajuste es un LoRA en bf16 con r = 16, α = 32 y dropout de 0,1, aplicado a las proyecciones q, k, v, o, gate, up y down. Se entrenó con learning rate de 1,5e-4 con schedule coseno, 10 pasos de warmup, batch efectivo de 8 (1 × 8 de acumulación) y tres épocas. La pérdida usa cross-entropy por chunks con un peso de 0,1 sobre el prompt, de modo que el modelo aprende principalmente la respuesta generada.

El corpus de entrenamiento son once canciones del dataset jam-actions-v1, con unas 48 tomas acústicas de entrenamiento en la versión publicada. Cada ejemplo incluye el catálogo completo de 54 herramientas, lo que explica las secuencias de 13,0 a 13,4 mil tokens. La innovación técnica destacable no está en la arquitectura sino en el diseño del objetivo: la línea de respuesta incluye la resta explícita (`|66,9| − 50 = 16,9`) antes de la etiqueta, y el autor documenta que el mismo modelo 3B con el mismo recipe aprende la resta a partir de los dígitos pero no a partir de una etiqueta desnuda. La predicción es greedy con max_new_tokens de 128; la línea de trabajo mostrado ocupa entre 51 y 56 tokens.

## Capacidades

- Generación de texto especializada en aplicar una regla de comparación aritmética contra tres umbrales acústicos fijos.
- Cadena de pensamiento corta: escribe el cálculo con signo y después la etiqueta de fallo.
- Uso de herramientas en formato MCP: el prompt incluye un catálogo de 54 herramientas y el modelo selecciona y lee el resultado de la herramienta correspondiente.
- Copia exacta de los valores numéricos devueltos por la herramienta al razonamiento intermedio.
- Clasificación de fallos acústicos con vocabulario de compuerta restringido (por ejemplo, `pitch_fail`, `inside`, `against the gate`).
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado únicamente en inglés.
- No es un evaluador general: no generaliza a otros umbrales, otro vocabulario de herramientas ni otras canciones.

## Casos de uso

- Validación automática de tomas musicales en un pipeline de producción: el adaptador recibe el resultado de una herramienta de análisis acústico y emite una etiqueta de fallo reproducible, con la resta intermedia visible para auditoría.
- Integración en un servidor MCP como paso de razonamiento: el modelo lee el catálogo de 54 herramientas y aplica la regla sobre los valores devueltos, encajando en flujos de agentes que ya usan MCP.
- Generación de trazas auditables para control de calidad: cada predicción incluye la operación aritmética y el número copiado de la herramienta, lo que permite verificar manualmente por qué se emitió una etiqueta.
- Investigación sobre ajuste fino de modelos pequeños: sirve como caso de estudio reproducible de cómo el formato del objetivo (etiqueta desnuda frente a comparación con signo frente a resta con dígitos) determina si un modelo aprende una regla.
- Evaluación de robustez cerca del umbral: el split de prueba near-gate (24 tomas) está diseñado para medir el comportamiento en la frontera de la compuerta, útil para probar metodologías de test adversarial.
- Base para adaptadores similares en otros dominios: el recipe (LoRA r = 16, tres épocas, prompt-loss 0,1, secuencias largas con catálogo de herramientas) es reutilizable para tareas de aplicación de reglas con tool calling.
- Despliegue en entornos con requisitos de licencia permisiva: al partir de Qwen2.5-7B-Instruct (Apache-2.0), el modelo fusionado puede usarse comercialmente, a diferencia de la variante sobre 3B.

## Benchmarks y rendimiento

Los datos proceden del split held-out por canción (17 tomas), del conjunto global de 40 y de la sonda near-gate de 24 tomas nunca vistas en entrenamiento.

| Modelo / adaptador | Held-out acústico (17) | Global (40) | Sonda near-gate (24) |
|---|---|---|---|
| 7b-s13 (semilla 13) | 16/17 | 37/40 | 24/24 |
| 7b-s42 (semilla 42) | 17/17 | 38/40 | 24/24 |
| Qwen2.5-7B-Instruct base | 7/17 | 29/40 | 12/24 |
| Qwen2.5-3B-Instruct base | 5/17 | 20/40 | 6/24 |
| Suelo de tres vías (azar) | 5,7/17 | no disponible | 8/24 |

Las dos semillas del 7B coinciden en las 24 tomas de la sonda near-gate (ambas 24/24, exactas en 21-22 de 24 restas, con el mismo error de redondeo en una toma) y difieren en una sola toma del held-out. Los adaptadores sobre 3B no se publican: con unas 45 tomas acústicas de entrenamiento copian los números y mantienen el formato, pero no fijan la resta (semilla 13: exacta en 7 de 24 tomas de sonda) ni el vocabulario de la compuerta (semilla 42 inventa «within», «beyond», «behind»). Con un corpus de cuatro tomas por canción (96 tomas acústicas, mismas once canciones) el 3B alcanza 17/17 y 23/24 y 24/24 en las dos semillas, lo que indica que el límite era el número de tomas por canción, no el número de canciones.

## Requisitos de hardware

- VRAM para el adaptador solo: menos de 1 GB en safetensors; requiere cargar el modelo base completo para inferencia.
- VRAM para el modelo base en bf16: aproximadamente 15-16 GB, más overhead de activaciones y caché KV; con secuencias de 13-16 mil tokens la caché KV crece de forma significativa.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX 4090 de 24 GB para bf16 con contexto moderado. En consumer, una RTX 3090 o 4090 de 24 GB puede alojar el modelo en bf16 si se limita el contexto; con cuantización a 8 bits cabe en 16 GB y a 4 bits en 8-10 GB.
- Despliegue: transformers con PEFT para cargar el adaptador, o fusión previa del LoRA y exportación a vLLM, TGI, llama.cpp u Ollama. La fusión es recomendable para producción porque evita el coste de aplicar el adaptador en cada paso.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia. La generación es greedy con un máximo de 128 tokens nuevos, y la línea de salida típica ocupa 51-56 tokens, lo que acota la latencia por petición en función del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jam-actions-v1-qwen25-7b (este) | 7,6 B + LoRA | 32.768 | 16-17/17 held-out, 24/24 near-gate | CC-BY-SA-3.0-DE (adaptador); Apache-2.0 (base) | Hugging Face |
| Qwen2.5-7B-Instruct sin ajustar | 7,6 B | 32.768 | 7/17 held-out, 12/24 near-gate | Apache-2.0 | Hugging Face |
| jam-actions-v1-qwen3-4b | 4 B + LoRA | no disponible | no disponible | Apache-2.0 (base Qwen3-4B-Instruct-2507) | Hugging Face |
| Qwen2.5-3B-Instruct con el mismo recipe | 3 B | 32.768 | 12-14/17 held-out, 11-13/24 near-gate | Qwen Research (restringe uso comercial) | No publicado |

La comparación directa más relevante es contra el modelo base sin ajustar, que falla de forma sistemática (responde `match` a todas las tomas de la sonda). La variante sobre Qwen3-4B-Instruct-2507 se ofrece como alternativa con licencia permisiva para quien necesite un modelo más pequeño con uso comercial.

## Limitaciones y advertencias

- El adaptador está entrenado para tres umbrales concretos (50 cents, 40 ms, ratio cromática 0,2), un vocabulario de herramientas concreto y once canciones; no es un evaluador general y no debe usarse fuera de ese dominio.
- Solo soporta inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en el vocabulario de la compuerta: el autor documenta que el 3B inventa términos como «within», «beyond» o «behind»; el 7B no lo hace en las pruebas publicadas, pero el margen existe.
- Riesgo de error de redondeo en la resta: se observa un fallo de redondeo compartido en una de las 24 tomas de la sonda en ambas semillas.
- La licencia del adaptador es CC-BY-SA-3.0-DE, lo que obliga a compartir bajo la misma licencia las obras derivadas; el uso comercial del modelo fusionado está permitido por la base Apache-2.0, pero conviene revisar la interacción de ambas licencias.
- El modelo no incluye pesos fusionados en el repositorio; hay que cargar el adaptador con PEFT o fusionarlo manualmente antes de desplegar.
- No hay mediciones publicadas de latencia, throughput ni consumo de VRAM; los requisitos de hardware son estimaciones basadas en el tamaño del modelo base.
- El autor advierte que los adaptadores sobre 3B no se publican porque no aprenden la tarea con este corpus; no debe asumirse que el recipe funciona igual en todos los tamaños.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Alternativa sobre Qwen3-4B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen3-4b
- Organización en Hugging Face: https://huggingface.co/mcp-tool-shop
- Código fuente: https://github.com/mcp-tool-shop-org
- Tienda del estudio: https://mcptoolshop.com
- Dataset de entrenamiento: https://huggingface.co/datasets/mcp-tool-shop/jam-actions-v1
- Dataset de sonda: https://huggingface.co/datasets/mcp-tool-shop/jam-actions-v1-probe
