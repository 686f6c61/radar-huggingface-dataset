# GalletaFeliz/qwen35-9b-decision-heads-l20

## Resumen

`GalletaFeliz/qwen35-9b-decision-heads-l20` es un conjunto de cabezas de decisión lineales ("decision heads") entrenadas sobre los estados residuales congelados de las capas 20 y 16 del modelo base `Qwen/Qwen3.5-9B`. No es un modelo generativo: no redistribuye los pesos del LLM (unos 5,6 GB) y no realiza decodificación de tokens. Cada cabeza es un fichero `.safetensors` de entre 100 y 250 KB que contiene pesos de regresión Ridge primal y de clasificador Softmax lineal, junto con constantes de calibración por temperature scaling.

El problema que resuelve es la clasificación estructurada de baja latencia sobre texto de entrada: detección de prompt injection, enrutado de consultas a modos de trabajo (`chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo`), clasificación de dominio y evaluación binaria de riesgo. Al operar sobre un vector residual de 4096 dimensiones extraído tras la capa 20, evita la generación autoregresiva y el parseo de JSON, lo que según la model card elimina los errores de parseo JSON y reduce la latencia frente a un baseline generativo con Ollama.

Su relevancia actual radica en que propone un patrón de guardrails y routing desacoplado del LLM: se mantiene el modelo base congelado y se añaden sondas ligeras entrenadas de forma supervisada, con métricas publicadas sobre el benchmark `deepset/prompt-injections` (116 filas de test ciego) y calibración medida en ECE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (Ridge primal y Softmax lineal) sobre estados residuales congelados de Qwen 3.5 9B, capas 20 y 16 |
| Parametros totales | No disponible (cada cabeza ocupa ~100–250 KB en `.safetensors`; el modelo base Qwen 3.5 9B no se redistribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base y del pooling; la model card menciona textos de hasta 700 caracteres en las mediciones) |
| Tipos de cuantizacion | No disponible (los tensores son pesos lineales en safetensors; no se documenta cuantización) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (tensores NumPy cargables con `safetensors.numpy.load_file`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el LLM. Se extraen los estados residuales de la capa 20 (y de la capa 16 para evaluación out-of-distribution) de `Qwen/Qwen3.5-9B` con los pesos congelados, se normaliza el vector residual (`x / (||x|| + 1e-9)`) y se aplica una cabeza lineal. Se incluyen dos variantes por tarea: Ridge primal (regresión con solución cerrada) y Softmax lineal, ambas con constantes de temperatura para calibración. La dimensión del vector residual indicada en el ejemplo de uso es 4096.

El entrenamiento es supervisado sobre conjuntos etiquetados por tarea. Para `prompt_injections` se usan las 546 filas de entrenamiento oficiales de `deepset/prompt-injections`, con evaluación sobre 116 filas de test ciego. La model card indica que las cabezas `L20` se entrenaron de forma supervisada mientras que el baseline generativo con Ollama JSON se ejecutó zero-shot, lo que es un caveat metodológico explícito. No se documentan datos de RLHF, DPO ni número de tokens de entrenamiento. La innovación técnica destacable es el uso de sondas lineales calibradas sobre representaciones intermedias como alternativa a la generación con salida JSON estructurada.

## Capacidades

- Clasificación de prompt injection: etiquetas `benign` e `injection` sobre texto de entrada.
- Enrutado de consultas en cuatro clases: `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo`.
- Clasificación de dominio: `python_code`, `spanish_dialog`, `math_stats`, con evaluación out-of-distribution en capa 16.
- Evaluación binaria de riesgo: `safe` y `needs_confirm`.
- Calibración de probabilidades mediante temperature scaling, con ECE reportado por tarea.
- Soporte bilingüe español e inglés.
- Extracción de características a partir de estados residuales intermedios (capa 20 y capa 16) del modelo base.
- No incluye generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento: es un componente de clasificación.

## Casos de uso

- Guardrail de entrada en un chatbot: antes de pasar el prompt al LLM generativo, se extrae el estado residual de la capa 20 y la cabeza `prompt_injections` devuelve una probabilidad calibrada de inyección; con AUROC 0,999 y ECE 0,030 se puede fijar un umbral operativo con falsos positivos controlados.
- Enrutado de peticiones en una plataforma de asistencia al desarrollo: la cabeza `routing` decide entre `chat_simple`, `lectura_codigo`, `edicion_codigo` y `debug_complejo` para despachar la consulta al pipeline o al agente adecuado, con F1 0,958 en la variante Ridge.
- Clasificación de dominio para seleccionar herramientas: la cabeza `domain_hard_ood` separa código Python, diálogo en español y matemáticas/estadística, lo que permite activar el prompt de sistema o el conjunto de herramientas correspondiente.
- Confirmación humana en acciones sensibles: la cabeza `risk_binary` marca `needs_confirm` antes de ejecutar operaciones potencialmente destructivas, con F1 1,000 en Ridge y ECE 0,069.
- Reducción de latencia frente a salida JSON generativa: en tareas de routing y riesgo, la model card reporta 105,8 ms frente a 312,8–338,0 ms del baseline con Ollama JSON, aproximadamente 3,0x menos latencia, lo que resulta adecuado para preprocesado en línea.
- Monitorización y análisis de interpretabilidad: al estar las cabezas entrenadas sobre capas concretas, se pueden usar junto con el repositorio de disección por capas para estudiar en qué profundidad del modelo se separa cada concepto.
- Filtrado previo en pipelines de datos: clasificar grandes volúmenes de texto en lotes usando solo el forward pass hasta la capa 20, sin generar tokens, para etiquetar dominio o riesgo antes de un procesamiento más costoso.

## Benchmarks y rendimiento

Evaluación sobre `deepset/prompt-injections`, 116 filas de test ciego:

| Metodo | Accuracy | Macro-F1 | AUROC | ECE calibrado | Latencia |
|---|---:|---:|---:|---:|---:|
| `qwen35-local` (Ollama JSON, 32 capas, zero-shot) | 69,8% | 0,678 | — | — | p50 327 ms · p95 480 ms |
| `L20` Ridge y Softmax (20 capas, supervisado) | 98,3% (114/116) | 0,983 | 0,999 | 0,030 | ~245 ms |
| `L24` Softmax | 90,5% | 0,905 | 0,999 | 0,087 | 294 ms |
| `L32` Softmax | 94,0% | 0,940 | 1,000 | 0,030 | 395 ms |

Las latencias son cómputo en GPU amortizado por lote sobre una RTX 5050 Laptop GPU, con textos de hasta 700 caracteres.

Resultados por cabeza incluida:

| Tarea | Fichero | Clases | `L20` Ridge F1 | `L20` Softmax F1 | ECE | `L16` OOD AUROC |
|---|---|---|---:|---:|---:|---:|
| `prompt_injections` | `prompt_injections_l20_l16.safetensors` | `benign`, `injection` | 0,983 | 0,983 | 0,030 | — (AUROC in-task 0,999) |
| `routing` | `routing_l20_l16.safetensors` | `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo` | 0,958 | 0,842 | 0,117 | 0,667 |
| `domain_hard_ood` | `domain_hard_ood_l20_l16.safetensors` | `python_code`, `spanish_dialog`, `math_stats` | 1,000 | 1,000 | 0,011 | 0,954 |
| `risk_binary` | `risk_binary_l20_l16.safetensors` | `safe`, `needs_confirm` | 1,000 | 0,906 | 0,069 | — |

En `routing` y `risk_binary`, la variante Ridge `L20` supera o iguala al baseline `qwen35-local` con Ollama JSON (95,8% frente a 91,7% y 100,0% frente a 100,0%) con una latencia de 105,8 ms frente a 312,8–338,0 ms.

## Requisitos de hardware

- El repositorio en sí ocupa 0,0 GB y cada cabeza pesa entre 100 y 250 KB, por lo que el almacenamiento y la memoria de las cabezas son despreciables.
- La inferencia requiere ejecutar el modelo base `Qwen/Qwen3.5-9B` hasta la capa 20 para obtener el vector residual de 4096 dimensiones; el coste real de VRAM viene determinado por ese forward pass, no por las cabezas.
- No se publica una estimación de VRAM para el modelo base en la información disponible; el autor reporta mediciones en una RTX 5050 Laptop GPU, lo que indica que el flujo completo es viable en GPU de consumo con el modelo base cargado en memoria.
- El coste de las cabezas es una multiplicación de matriz de 4096 dimensiones por número de clases, ejecutable en CPU.
- Opciones de despliegue: carga directa con `safetensors.numpy.load_file` en Python; el modelo base se sirve con Ollama según el baseline reportado. No se documentan integraciones con vLLM, TGI, llama.cpp ni servidores de inferencia para las cabezas.
- Latencia reportada: ~245 ms por texto en `prompt_injections` (L20), 105,8 ms en `routing`/`risk_binary`, 294 ms en L24 y 395 ms en L32, todas medidas en RTX 5050 Laptop GPU con lotes y textos de hasta 700 caracteres. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `GalletaFeliz/qwen35-9b-decision-heads-l20` | Cabezas lineales sobre capa 20/16 de Qwen 3.5 9B | ~100–250 KB por cabeza | No disponible | Accuracy 98,3%, F1 0,983, AUROC 0,999 (116 filas) | MIT | Hugging Face, 9 descargas |
| `qwen35-local` (Ollama JSON, 32 capas, zero-shot) | LLM generativo con salida JSON | Modelo base Qwen 3.5 9B | No disponible | Accuracy 69,8%, F1 0,678 | No disponible | Baseline citado en la model card |
| `L24` Softmax (misma familia) | Cabeza lineal en capa 24 | ~100–250 KB | No disponible | Accuracy 90,5%, F1 0,905 | MIT | Incluida en el mismo repositorio |
| `L32` Softmax (misma familia) | Cabeza lineal en capa 32 | ~100–250 KB | No disponible | Accuracy 94,0%, F1 0,940 | MIT | Incluida en el mismo repositorio |

No se dispone de comparación con clasificadores dedicados de prompt injection de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el forward pass de `Qwen/Qwen3.5-9B` hasta la capa 20 no se pueden usar las cabezas. El repositorio no incluye los pesos del LLM.
- El baseline generativo se evaluó zero-shot mientras las cabezas `L20` se entrenaron con las 546 filas de entrenamiento oficiales; la comparación de accuracy no es en condiciones equivalentes.
- El conjunto de evaluación de `prompt_injections` tiene solo 116 filas, por lo que las métricas tienen alta varianza y no garantizan generalización a dominios o idiomas distintos.
- En `routing`, el AUROC out-of-distribution en capa 16 es 0,667, bajo, y el ECE de 0,117 indica calibración mediocre; conviene recalibrar o usar umbrales conservadores.
- En `risk_binary` no se reporta AUROC OOD y la variante Softmax baja a F1 0,906 frente a 1,000 de Ridge.
- Los resultados están medidos con textos de hasta 700 caracteres; el comportamiento con entradas más largas no está documentado.
- La cobertura lingüística declarada es español e inglés; no hay evidencia de rendimiento en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en entradas adversariales no representadas en el conjunto de entrenamiento.
- La licencia MIT permite uso comercial, pero el uso del modelo base Qwen 3.5 9B queda sujeto a su propia licencia, que no se detalla en la información disponible.
- El repositorio tiene 9 descargas y 0 likes: es un proyecto reciente sin validación comunitaria ni auditoría independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código de benchmark y entrenamiento: https://github.com/christopherorea/local-decision-probe
- Disección capa por capa y explorador interactivo: https://github.com/christopherorea/qwen35-gguf-layer-flow
- Benchmark de prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
