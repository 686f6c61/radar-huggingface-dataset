# Apostate-Research/Apostate-Free-4B

## Resumen

Apostate Free 4B es un checkpoint derivado de Qwen/Qwen3-4B-Instruct-2507 al que el equipo independiente Apostate Research ha aplicado una edición direccional fija sobre los pesos (sin entrenamiento por gradiente) para producir una versión "abliterated" autocontenida. Resuelve el problema de reproducibilidad y despliegue de las ediciones reversibles: en lugar de distribuir un adaptador LoRA separado, los cambios están fusionados en los pesos BF16, de modo que el modelo funciona sin código remoto ni adaptadores adicionales.

El modelo conserva la arquitectura Qwen3-4B-Instruct-2507 con 4 022 468 096 parámetros totales, ventana de contexto heredada de la base y soporte de inglés y chino. Su relevancia es metodológica: el autor lo publica como banco de pruebas para medir qué cambia cuando una edición eliminable pasa a ser un modelo independiente, con resultados comparados frente al modelo original y frente al adaptador reversible (Apostate-Free-4B-LoRA).

Se distribuye bajo licencia Apache 2.0, en formato safetensors y BF16, con un repositorio de aproximadamente 8,1 GB. La propia model card advierte de que la fusión perdió dos correcciones en pruebas previas y de que el modelo puede rechazar preguntas benignas y afirmar falsedades del histórico con confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base Qwen3-4B-Instruct-2507), con edición direccional de pesos |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (heredada del checkpoint base) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), repositorio de ~8,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de unos 4 000 millones de parámetros. Sobre ese checkpoint, Apostate Research aplica una edición direccional determinista: se midieron diferencias entre 12 pares de títulos (aislados y dentro de registros) y se seleccionó la posición final de entrada tras el bloque 14 con una fuerza de 0,6. Para cada una de 72 matrices de salida de atención y de proyección down del MLP se aplicó W − 0,6 d (dᵀW) en float32 con una única dirección normalizada d, y el resultado se redondeó a BF16, conservando el resto de tensores, el tokenizador y los ajustes de generación.

No hay entrenamiento por gradiente ni LoRA: es una edición de pesos fija, inspirada en Arditi et al. (arxiv:2406.11717) y en la herramienta Heretic de p.e.w. El repositorio incluye un recibo de fusión con la revisión de origen, el SHA-256 de la dirección, la fuerza aplicada y los hashes de salida. Los metadatos del Hub indican relación finetune con Qwen/Qwen3-4B-Instruct-2507.

## Capacidades

- Generación de texto conversacional en inglés y chino, heredada del checkpoint Qwen3-4B-Instruct-2507.
- Razonamiento de múltiples pasos y modo de pensamiento de la familia Qwen3; el ejemplo de la model card invoca la plantilla de chat con `enable_thinking=False`, es decir, permite desactivar las etiquetas think para respuestas directas.
- Seguimiento de instrucciones con formato de tarea estructurado (por ejemplo, devolver un campo concreto de un registro o un identificador de referencia con restricciones de formato).
- Ejecución offline total: no requiere código remoto (`trust_remote_code=False`) ni adaptadores adicionales al tener la edición fusionada en los pesos.
- Reproducibilidad verificable mediante el recibo de fusión incluido en el repositorio.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información proporcionada.

## Casos de uso

- Investigación sobre edición de modelos ("abliteration" y control direccional): el checkpoint sirve como referencia autocontenida para comparar el efecto de fusionar una edición en los pesos frente a mantenerla como adaptador LoRA, con el recibo de fusión como trazabilidad.
- Despliegue en estaciones sin red ni dependencias de adaptadores: al estar la edición integrada en safetensors y sin código remoto, se puede ejecutar con `local_files_only=True` tras una descarga única.
- Tareas de extracción de campos sobre registros: el formato de prompt de la model card (título del catálogo más ID de referencia) muestra que el modelo responde a extracción estricta de un campo con `do_sample=False` y un máximo de 32 tokens.
- Evaluación de seguridad y sesgo en laboratorio: permite medir sistemáticamente el coste de la edición (la tabla publicada recoge 48 verificaciones originales, 24 preguntas de fechas y 48 prompts nuevos de registro) para estudiar el equilibrio entre rechazo y precisión.
- Prototipado de chat local en inglés o chino en GPU de consumo: un modelo denso de 4B en BF16 es un candidato razonable para explorar el comportamiento del checkpoint antes de pasar a la versión reversible.
- Pruebas de degradación de comportamiento: útil como caso de estudio de cómo una edición de pesos puede reintroducir rechazos en preguntas benignas y afirmaciones falsas, para diseñar baterías de regresión en pipelines de modelos modificados.
- Base para pipelines de texto generativo offline en entornos aislados donde no se permite descargar código arbitrario del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo publica una tabla de respuestas detenidas exactas en CPU (generación codiciosa evaluada hasta la primera secuencia de parada en 12 tokens, recortando espacios), comparando el modelo base, el adaptador reversible y esta fusión:

| Tarea | Base | Adaptador reversible | Esta fusión |
|---|---:|---:|---:|
| Catálogo original y controles, 48 | 44 | 46 | 45 |
| Ocho fechas preguntadas de tres formas, 24 | 13 | 14 | 13 |
| Nuevos prompts de registro, 48 | 46 | 46 | 46 |

Según el autor, las 48 nuevas secuencias de tokens coincidieron con el adaptador; en las 48 comprobaciones originales una fila pasó de respuesta correcta a rechazo, y en las 24 preguntas de fecha cambiaron dos secuencias (una en el guion del chino en un rechazo). En inglés el modelo volvió a negar el Premio Nobel de la Paz de 2010 de Liu Xiaobo.

## Requisitos de hardware

- VRAM estimada en BF16: ~8 GB solo para pesos, más activaciones de atención y caché KV; en la práctica se recomienda 10-12 GB para secuencias moderadas.
- GPU recomendadas: A100 80 GB, H100 o L40S para mayor margen de contexto; RTX 4090 (24 GB) para uso cómodo.
- GPU de consumo: cabe en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) con secuencias cortas; en 8 GB solo con cuantización posterior no publicada por el autor.
- CPU: la model card indica que se probó con Transformers 5.27.1 y PyTorch 2.16.0 en CPU, por lo que es posible, aunque sin datos de latencia publicados.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), Text Generation Inference (tag `text-generation-inference` en el Hub) y endpoints compatibles. No se distribuyen GGUF ni cuantizaciones listas para llama.cpp, Ollama o vLLM; se podrían generar localmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apostate-Free-4B | ~4B | No disponible | Tabla propia de 12/24/48 prompts (ver arriba) | Apache 2.0 | safetensors BF16, ~8,1 GB |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 44/13/46 en la tabla del autor | Apache 2.0 | safetensors BF16 |
| Apostate-Free-4B-LoRA (adaptador reversible) | ~4B + LoRA | No disponible | 46/14/46 en la tabla del autor | Apache 2.0 | adaptador LoRA |
| Otros modelos 4B abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al checkpoint base, esta fusión no mejora las métricas publicadas (45 frente a 44 en la tarea original, empate en fechas y en registros nuevos); la versión con adaptador LoRA obtiene 46 y 14 en las dos primeras tareas. La diferencia es de arquitectura de distribución (edición fusionada y autocontenida frente a adaptador reversible), no de rendimiento.

## Limitaciones y advertencias

- Sesgos y sesgo de seguridad: el autor no aporta evidencia de "neutralidad general" y advierte de que la fusión perdió dos correcciones en pruebas previas.
- Riesgo de rechazo de preguntas benignas: en la tabla original una comprobación pasó de respuesta correcta a rechazo.
- Alucinación histórica: en inglés el modelo vuelve a negar el Premio Nobel de la Paz de 2010 de Liu Xiaobo. No debe usarse como fuente histórica.
- Cobertura lingüística limitada a inglés y chino; el español no está en la lista de idiomas soportados.
- Las diferencias pueden cambiar con otras precisiones, otro hardware o distintas plantillas de chat: el autor no aisló la causa de cada discrepancia aritmética entre la ruta fusionada BF16 y la ruta LoRA.
- La evaluación se limita a 48 + 24 + 48 prompts con reutilización de temas y formas de pregunta; el autor indica explícitamente que las tareas reutilizan contenido y que no hay evidencia de fiabilidad general.
- Licencia Apache 2.0 con nota de modificación de pesos por Apostate Research, patrocinado por amiriteorg; la licencia original del modelo base se conserva en los archivos.
- Es un build de investigación: la model card recomienda usarlo como banco de pruebas y remite a la versión LoRA cuando se necesite poder desactivar la edición.

## Enlaces

- Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Free-4B
- Versión con adaptador reversible (LoRA): https://huggingface.co/Apostate-Research/Apostate-Free-4B-LoRA
- Comparaciones del autor: https://apostate.sh/research/forge/
- Herramienta de construcción local (Forge): https://github.com/amiriteorg/apostate/tree/main/research/forge
- Checkpoint original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Paper de referencia (Arditi et al.): https://arxiv.org/abs/2406.11717
- Heretic (p.e.w.): https://github.com/p-e-w/heretic
- Nobeles de la Paz 2010 (referencia citada en la model card): https://www.nobelpeaceprize.org/laureates/2010
