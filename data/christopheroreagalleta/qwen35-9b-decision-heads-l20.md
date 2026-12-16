# ChristopherOreaGalleta/qwen35-9b-decision-heads-l20

## Resumen

`qwen35-9b-decision-heads-l20` es un conjunto de cabezas de decisión lineales (linear probe heads) entrenadas sobre los estados residuales congelados de las capas 20 y 16 del modelo base Qwen 3.5 9B. Lo publica el usuario ChristopherOreaGalleta bajo licencia MIT y no redistribuye los pesos del LLM base (unos 5,6 GB): el repositorio contiene únicamente ficheros `.safetensors` de entre 100 y 250 KB por cabeza, constantes de calibración por temperature scaling y benchmarks reproducibles.

La propuesta es un enfoque de "mini-Jev": en lugar de pedir al modelo generativo que devuelva JSON con una decisión, se extrae el vector residual de una capa intermedia y se aplica una regresión Ridge o una capa Softmax lineal entrenada de forma supervisada. El resultado son clasificadores de enrutamiento y guardrails con latencias de ~105-245 ms por texto y una tasa de errores de parseo JSON del 0 %, lo que resulta relevante para pipelines de agentes que necesitan decisiones estructuradas rápidas y calibradas (ECE tan bajo como 0,011 en la tarea de dominio).

Las tareas cubiertas son cuatro: detección de prompt injections, enrutamiento entre modos de chat/código/debug, clasificación de dominio con OOD duro y una decisión binaria de riesgo (`safe` / `needs_confirm`). El repositorio está orientado a interpretabilidad mecanicista y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (Ridge primal y Softmax Linear) sobre estados residuales congelados de Qwen 3.5 9B; no incluye el LLM base |
| Parametros totales | No disponible (cada cabeza ocupa ~100-250 KB en `.safetensors`; el base Qwen 3.5 9B no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen 3.5 9B) |
| Tipos de cuantizacion | No aplica a las cabezas (son pesos lineales en safetensors); el base Qwen 3.5 9B admite las cuantizaciones de su propio ecosistema (no especificadas aquí) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (numpy safetensors) + `config.json` con temperaturas de calibración |

## Arquitectura y entrenamiento

Cada cabeza es un clasificador lineal aplicado sobre el vector residual normalizado L2 de una capa concreta del transformer Qwen 3.5 9B. El pipeline de inferencia es: (1) pasar el texto por el LLM base congelado hasta la capa 20 (o 16 para OOD), (2) extraer el estado residual de la última posición de token, (3) normalizarlo y (4) aplicar la matriz de pesos Ridge o Softmax con su temperatura de calibración. No hay fine-tuning del LLM ni generación de tokens, de ahí el 0 % de errores de parseo JSON.

El entrenamiento es supervisado sobre datos etiquetados: 546 filas de entrenamiento del dataset oficial `deepset/prompt-injections` para la cabeza de inyecciones, y conjuntos propios para routing, dominio y riesgo. La calibración se realiza con temperature scaling, reportándose ECE (Expected Calibration Error) por tarea. Se incluyen dos variantes por tarea (Ridge primal y Softmax Linear) y una cabeza adicional en L16 para detección OOD (out-of-distribution). El autor publica un barrido de capas L0..L32 que justifica la elección de L20 como capa operativa.

## Capacidades

- Clasificación de prompt injections en dos clases (`benign`, `injection`) con F1 0,983 y AUROC 0,999 en el conjunto de test ciego de `deepset/prompt-injections` (114/116 aciertos).
- Enrutamiento de consultas en cuatro clases: `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo` (F1 0,958 con Ridge en L20).
- Clasificación de dominio con resistencia OOD: `python_code`, `spanish_dialog`, `math_stats`, con AUROC OOD de 0,954 en L16 y F1 1,000 en tarea.
- Decisión binaria de riesgo (`safe`, `needs_confirm`) con F1 1,000 (Ridge) y 0,906 (Softmax).
- Calibración de probabilidades mediante temperature scaling (ECE de 0,011 a 0,117 según tarea).
- Soporte bilingüe es/en en las cabezas entrenadas.
- No genera texto, no hace tool calling ni razonamiento multi-paso por sí mismo: es un componente de decisión que se acopla a un LLM base.
- No incluye capacidades de visión ni audio.

## Casos de uso

- Guardrail de prompt injection en producción: antes de pasar un mensaje de usuario al LLM, se extrae el residual L20 y se aplica la cabeza `prompt_injections`; con AUROC 0,999 y ECE 0,030 se puede fijar un umbral de probabilidad alto sin disparar falsos positivos, y la latencia (~245 ms en RTX 5050 Laptop) es compatible con filtros en línea.
- Enrutamiento de peticiones en un asistente de código: la cabeza `routing` decide si la consulta va a chat simple, lectura de código, edición o debug complejo, permitiendo despachar a distintos prompts, herramientas o incluso modelos de distinta capacidad sin que el LLM tenga que "decidir" generando texto.
- Clasificación de dominio para seleccionar herramientas: la cabeza `domain_hard_ood` separa consultas de código Python, diálogo en castellano y estadística/matemáticas con F1 1,000 y AUROC OOD 0,954, útil para activar herramientas específicas o rechazar consultas fuera de dominio.
- Flujos con confirmación humana: la cabeza `risk_binary` marca operaciones como `needs_confirm` antes de ejecutar acciones potencialmente destructivas (borrado, escritura, envío de correo), con F1 1,000 en Ridge y latencia ~3 veces menor que pedir la decisión al LLM generativo (105,8 ms frente a 312,8-338,0 ms).
- Investigación en interpretabilidad mecanicista: el repositorio incluye un barrido de capas L0..L32 y un explorador interactivo (repo `qwen35-gguf-layer-flow`) para estudiar en qué capa emerge cada decisión, útil para estudiar representaciones internas de Qwen 3.5 9B.
- Despliegue local con presupuesto de cómputo ajustado: al no requerir generación de tokens para decidir, el coste marginal por decisión es una pasada por el LLM base hasta L20 más una multiplicación de matriz 4096×clases, apto para entornos con GPU de consumo.
- Evaluación comparativa de modelos base: las cabezas actúan como sondas fijas que permiten comparar representaciones intermedias de distintos checkpoints de Qwen 3.5 9B con métricas calibradas y reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test ciego de `deepset/prompt-injections` (116 filas):

| Metodo | Accuracy | Macro-F1 | AUROC | ECE cal. | Latencia |
|---|---:|---:|---:|---:|---:|
| `qwen35-local` (Ollama JSON, 32 capas, zero-shot) | 69,8 % | 0,678 | — | — | p50 327 ms · p95 480 ms |
| `L20` Ridge y Softmax (20 capas, supervisado) | 98,3 % (114/116) | 0,983 | 0,999 | 0,030 | ~245 ms |
| `L24` Softmax | 90,5 % | 0,905 | 0,999 | 0,087 | 294 ms |
| `L32` Softmax | 94,0 % | 0,940 | 1,000 | 0,030 | 395 ms |

Resultados por tarea de las cabezas incluidas:

| Tarea | Clases | L20 Ridge F1 | L20 Softmax F1 | ECE cal. | L16 OOD AUROC |
|---|---|---:|---:|---:|---:|
| `prompt_injections` | `benign`, `injection` | 0,983 | 0,983 | 0,030 | AUROC in-task 0,999 |
| `routing` | `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo` | 0,958 | 0,842 | 0,117 | 0,667 |
| `domain_hard_ood` | `python_code`, `spanish_dialog`, `math_stats` | 1,000 | 1,000 | 0,011 | 0,954 |
| `risk_binary` | `safe`, `needs_confirm` | 1,000 | 0,906 | 0,069 | — |

Notas del autor: el baseline generativo con Ollama se ejecutó zero-shot, mientras que las cabezas L20 se entrenaron con las 546 filas oficiales de entrenamiento; las latencias están amortizadas por batch en RTX 5050 Laptop GPU con textos de hasta 700 caracteres. En `routing` y `risk_binary`, la sonda Ridge L20 superó al LLM generativo con JSON (95,8 % frente a 91,7 %) y empató en `risk_binary` (100,0 % frente a 100,0 %) con ~3,0× menos latencia (105,8 ms frente a 312,8-338,0 ms).

## Requisitos de hardware

- VRAM: las cabezas en sí ocupan ~100-250 KB por tarea y no requieren VRAM apreciable; el coste real proviene del LLM base Qwen 3.5 9B, que en fp16 ronda los 18 GB y en cuantizaciones de 4 bits en torno a 5-6 GB (estimación estándar para un modelo de 9B; la model card no publica cifras de VRAM).
- GPU recomendadas: el autor reporta mediciones en una RTX 5050 Laptop GPU; para el base Qwen 3.5 9B en fp16 se necesitan GPU de 24 GB o superiores (RTX 4090, A100 40 GB, H100), y en cuantización 4 bits cabe en GPU de consumo de 8-12 GB (RTX 3060/4060/4070).
- Cabe en GPU de consumo: sí, siempre que se cuantice el base Qwen 3.5 9B; las cabezas lineales son despreciables.
- Opciones de despliegue: el LLM base mediante Ollama, llama.cpp, vLLM o TGI; las cabezas se cargan como safetensors y se aplican con numpy en Python (no hay integración nativa con esos servidores).
- Latencia y throughput: ~105,8 ms (Ridge) a ~245 ms (L20 Ridge/Softmax en prompt injections) por texto en RTX 5050 Laptop, amortizado por batch; el baseline generativo con Ollama JSON se sitúa en p50 327 ms y p95 480 ms.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen35-9b-decision-heads-l20` (este repo) | Cabezas lineales sobre Qwen 3.5 9B | ~100-250 KB por cabeza (base 9B no incluido) | Depende del base | F1 0,983 en prompt injections; ECE 0,030 | MIT | Hugging Face (3 descargas) |
| `qwen35-local` (Ollama JSON, zero-shot) | LLM generativo con salida JSON | 9B (base) | Depende del base | Accuracy 69,8 %; F1 0,678; p50 327 ms | Según Qwen 3.5 9B | Local vía Ollama |
| Clasificadores supervisados clásicos (TF-IDF + regresión logística) | Modelos de bolsa de palabras | ~10^4-10^5 features | No aplica | No disponible en la información proporcionada | Variable | Variable |
| Guardrails basados en LLM juez (p. ej. Llama Guard) | LLM generativo de moderación | 7B-8B típicamente | 4K-8K típico | No disponible en la información proporcionada | Variable | Hugging Face |

La comparativa directa disponible en la model card es frente al propio Qwen 3.5 9B en modo generativo con JSON: las cabezas L20 ganan en accuracy (98,3 % frente a 69,8 %), F1 (0,983 frente a 0,678) y latencia (~3× menor) en prompt injections, a cambio de requerir entrenamiento supervisado por tarea y de no ser un clasificador generalista. No se han publicado comparaciones frente a otros guardrails de la industria en la información disponible.

## Limitaciones y advertencias

- No incluye los pesos de Qwen 3.5 9B: es imprescindible descargar el modelo base por separado para usar las cabezas, y la versión exacta del base debe coincidir con la usada en el entrenamiento (los estados residuales L20 son específicos de esos pesos).
- Las cabezas son específicas de tarea y de capa: no generalizan a nuevas categorías sin reentrenamiento supervisado; el OOD AUROC de `routing` en L16 es 0,667, lo que indica poca robustez fuera de distribución en esa tarea.
- El baseline generativo de la comparativa se ejecutó zero-shot, mientras que las cabezas se entrenaron con 546 filas etiquetadas; la ventaja reportada no es una comparación justa en igualdad de condiciones de entrenamiento.
- La calibración (ECE) varía entre tareas: 0,011 en dominio, 0,030 en prompt injections y 0,117 en routing; los umbrales deben ajustarse por tarea antes de usarse en producción.
- Las métricas de latencia proceden de una RTX 5050 Laptop GPU con textos de hasta 700 caracteres; en textos más largos o en hardware distinto los números cambiarán.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB: es un proyecto de investigación incipiente, sin validación externa publicada.
- La licencia MIT cubre las cabezas, pero el uso del modelo base Qwen 3.5 9B está sujeto a la licencia de Qwen, que debe verificarse por separado para uso comercial.
- Riesgo de alucinación: no aplica directamente a las cabezas (son clasificadores lineales), pero sí al LLM base sobre el que se extraen los estados residuales; errores del base en la representación interna se propagan a la decisión.
- El repositorio no publica pipeline de inferencia estándar (campo `pipeline` no disponible) ni integración con servidores de inferencia; el uso requiere código Python propio para extraer el residual L20 y aplicar la matriz.

## Enlaces

- Hugging Face: https://huggingface.co/ChristopherOreaGalleta/qwen35-9b-decision-heads-l20
- Código de benchmark y entrenamiento: https://github.com/christopherorea/local-decision-probe
- Disección capa por capa y explorador interactivo: https://github.com/christopherorea/qwen35-gguf-layer-flow
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de benchmark: https://huggingface.co/datasets/deepset/prompt-injections
