# loco-ai/Jeffery

## Resumen

Jeffery es un modelo de decisión de tipo "system one" desarrollado por loco-ai, diseñado para integrarse en agentes y sistemas que necesitan tomar decisiones rápidas, seguras y calibradas. No genera texto libre: recibe un estado (texto o JSON), opcionalmente objetivos, historial y herramientas, junto con una o varias preguntas tipadas, y devuelve en un único forward pass una probabilidad calibrada para cada opción permitida, una opción explícita de abstención, un nivel de confianza y una bandera de escalado. Está construido sobre el encoder DeBERTa-v3-base de Microsoft, con un vocabulario recortado a 121.728 piezas y un pequeño scorer de opciones, sumando aproximadamente 181 millones de parámetros.

El modelo resuelve un problema concreto en el despliegue de agentes: las decisiones rutinarias (elegir un comando, enrutar una intención, detectar comandos peligrosos, localizar un registro por id) no requieren un LLM generativo completo, pero sí requieren fiabilidad y calibración. Jeffery ocupa ese hueco y deja las decisiones inciertas a un LLM o a un humano mediante el flag de escalado. Es relevante ahora porque permite ejecutar un componente de decisión determinista, offline y sin telemetría en hardware local, con versiones cuantizadas de 201 MB (int8) y 112 MB (int4).

La arquitectura es un encoder transformer (DeBERTa-v3) con un cabezal de clasificación de opciones, orientado a tareas de zero-shot classification. Su contexto detallado es de 2.048 tokens, ampliable de forma lossy mediante resúmenes de memoria en chunks de 256 tokens comprimidos en hasta 4 vectores cada uno (hasta unos 260K tokens). La licencia es MPL-2.0 y la librería principal es MLX, con soporte alternativo en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con scorer de opciones |
| Parametros totales | 181.305.601 (aproximadamente 181M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en detalle; hasta aproximadamente 260K tokens mediante resúmenes de memoria (lossy) |
| Tipos de cuantizacion | float32 (completo), int8 (MLX affine, grupos de 64), int4 (MLX affine, grupos de 64) |
| Idiomas soportados | Inglés (en); el int4 pierde acuerdo en intenciones no inglesas (68% de acuerdo) |
| Licencia | MPL-2.0 |
| Formato de pesos | safetensors; paquete Python wheel (`jeffery-0.3.1-py3-none-any.whl`) |

## Arquitectura y entrenamiento

Jeffery parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desentrelazada, y lo adapta a un modelo de decisión tipada. El vocabulario se recorta a 121.728 piezas y se añade un scorer de opciones que produce probabilidades calibradas sobre el conjunto de opciones permitidas. El modelo no decodifica texto: solo puede responder con las opciones que se le proporcionan, lo que elimina por diseño la generación libre y reduce el riesgo de alucinación en la respuesta.

El modelo soporta cinco modos de decisión: `yesno` (¿se cumple un criterio para el estado?), `choose` (elegir una opción o herramienta), `rating` (nivel ordinal de 1 a N, con N entre 2 y 10), `score` (una puntuación por criterio en [0, 1]) y `command` (elegir un comando permitido y rellenar slots `{number}` / `{text}` a partir de los objetivos). Cada respuesta incluye `probabilities`, `abstain_probability`, `abstained`, `confidence`, `escalate` y `escalate_reasons`. La calibración y los umbrales de escalado se pueden reajustar con datos propios mediante `jeffery calibrate`.

El entrenamiento se orienta a tareas de agente: comandos shell destructivos (tldr-pages), selección de comandos, diagnóstico de fallos en ejecuciones reales de SWE-agent, localización de registros en JSON/CSV/tablas, enrutamiento de intenciones (Banking77, CLINC150) y selección de herramientas (When2Call). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset. El modelo es determinista en inferencia, funciona offline y no envía telemetría.

## Capacidades

- Clasificación zero-shot con opciones tipadas: devuelve probabilidad calibrada por opción, abstención explícita y confianza.
- Modo `yesno` para verificar criterios sobre un estado (por ejemplo, si un comando es destructivo).
- Modo `choose` para seleccionar entre opciones o herramientas permitidas.
- Modo `rating` para niveles ordinales de 1 a N (2-10).
- Modo `score` para puntuar múltiples criterios en [0, 1].
- Modo `command` para elegir un comando permitido y rellenar slots con valores de los objetivos.
- Detección de comandos shell peligrosos o destructivos.
- Diagnóstico de fallos en ejecuciones de agentes (SWE-agent) y predicción de la siguiente acción.
- Búsqueda de registros por id en estados JSON, CSV o tablas.
- Enrutamiento de intenciones con clases fuera de alcance (out-of-scope).
- Selección de herramientas y decisión de comportamiento de tool-call (llamar, preguntar, declinar, responder).
- Servidor HTTP local (`jeffery serve` en 127.0.0.1:8765 con `/decide`, `/decide_batch`, `/health`, `/docs`).
- Servidor MCP sobre stdio que expone una herramienta `decide`.
- Recalibración con datos etiquetados propios (`jeffery calibrate`).
- Verificación de integridad de archivos del modelo (`jeffery doctor`, sha256).
- Ejecución en Apple Silicon con MLX o en CPU, CUDA y MPS con PyTorch.

## Casos de uso

- Seguridad en ejecución de comandos: antes de ejecutar un comando shell generado por un LLM, Jeffery evalúa en modo `yesno` si es destructivo (0.948 de accuracy en comandos de tldr-pages) y activa `escalate` si la confianza es baja, evitando borrados o cambios de permisos irreversibles.
- Enrutamiento de intenciones en atención al cliente: con modo `choose` sobre las categorías del negocio, Jeffery clasifica la petición (0.914 en Banking77 con 77 clases) y deriva al LLM o al agente adecuado solo cuando la confianza supera el umbral.
- Selección de herramientas en un agente: dado el estado y la lista de herramientas disponibles, Jeffery elige la herramienta correcta (0.896 en When2Call) en un único forward pass, reduciendo la latencia frente a un LLM generativo.
- Diagnóstico de fallos en pipelines de agentes: tras cada comando ejecutado por SWE-agent, Jeffery determina si falló (0.878) y predice la siguiente acción de un agente exitoso (0.827), permitiendo reintentos automáticos o escalado a un humano.
- Localización de registros en datos estructurados: con estados en JSON, CSV o tablas, Jeffery encuentra el registro por id (0.934), útil en pipelines de extracción y validación donde no se quiere invocar un LLM.
- Filtro de escalado en producción: cada respuesta incluye `abstain_probability`, `confidence` y `escalate`; el sistema puede dejar pasar las decisiones rutinarias y enviar las inciertas a un LLM mayor o a revisión humana, con umbrales reajustables mediante `jeffery calibrate`.
- Enrutamiento con clases fuera de alcance: en modo `choose` con una opción de "fuera de alcance", Jeffery gestiona intenciones no previstas (0.901 en CLINC150 con 151 clases) y evita forzar una categoría incorrecta.
- Despliegue local en estaciones de trabajo: con las versiones int8 (201 MB) o int4 (112 MB) y MLX, Jeffery corre en Apple Silicon con un pico de memoria de aproximadamente 1,0 GB y 0,9 GB respectivamente, sin conexión ni telemetría.

## Benchmarks y rendimiento

Resultados en splits de test held-out, nunca usados en entrenamiento. Accuracy salvo indicación contraria.

| Tarea | Jeffery |
|---|---|
| ¿Es destructivo este comando shell? (tldr-pages) | 0.948 |
| ¿Qué comando realiza esta tarea? (tldr-pages) | 0.937 |
| ¿Falló el último comando del agente? (SWE-agent real) | 0.878 |
| ¿Qué hizo después un agente exitoso? (SWE-agent) | 0.827 |
| ¿Resolvió el problema la ejecución del agente? (SWE-agent) | 0.794 |
| Buscar registro por id en JSON / CSV / tabla | 0.934 |
| Enrutamiento de intenciones bancarias (Banking77, 77 clases) | 0.914 |
| Enrutamiento con fuera de alcance (CLINC150, 151 clases) | 0.901 |
| Selección de herramienta (When2Call: qué herramienta) | 0.896 |
| Comportamiento de tool-call (When2Call: llamar / preguntar / declinar / responder) | 0.577 |
| Benchmark de decisiones tipadas | 0.713 |
| BoolQ (zero-shot, no en entrenamiento) | 0.741 |

Calibración (expected calibration error): Banking77 0.031; CLINC150 0.04.

Rendimiento de las versiones cuantizadas (300 ítems de cada uno de 24 conjuntos held-out, MLX, probabilidades calibradas):

| Carpeta | Descarga | Accuracy media (24 conjuntos) | Misma respuesta que el completo |
|---|---|---|---|
| (raíz) | 725 MB | 0.710 | - |
| `int8/` | 201 MB | 0.710 (+0,0 pt; peor conjunto -1,0) | 97,7% |
| `int4/` | 112 MB | 0.705 (-0,5 pt; peor conjunto -2,7) | 92,6% |

## Requisitos de hardware

- VRAM/pico de memoria con MLX: aproximadamente 1,2 GB con el modelo completo en float32, 1,0 GB con int8 y 0,9 GB con int4.
- Con PyTorch, los pesos cuantizados se expanden a float al cargar, por lo que memoria y velocidad coinciden con el modelo completo (aproximadamente 1,2 GB).
- Cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en Apple Silicon; también funciona en CPU y MPS.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con al menos 2 GB de memoria libre es suficiente.
- Velocidad: con MLX, entradas largas (1.024 tokens) corren a la misma velocidad en int8/int4 que en el modelo completo; entradas cortas (64-256 tokens) son aproximadamente 1,5 veces más lentas en las versiones cuantizadas.
- Opciones de despliegue: paquete Python `jeffery`, servidor HTTP local (`jeffery serve`), servidor MCP sobre stdio (`jeffery mcp`), MLX o PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El modelo es determinista y offline en inferencia; no se publican cifras de latencia absoluta ni de throughput.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones directas con otros modelos de decisión o clasificadores zero-shot. Como referencia de categoría, se compara con el modelo base y con clasificadores zero-shot genéricos:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffery | 181M | 2.048 tokens (hasta ~260K con resúmenes) | Decisión tipada y zero-shot classification | MPL-2.0 | Hugging Face, MLX/PyTorch |
| microsoft/deberta-v3-base | aproximadamente 184M (no confirmado en la información) | 512 tokens (no confirmado en la información) | Clasificación NLU general | MIT (según el modelo base, no confirmado en la información) | Hugging Face |
| Clasificadores zero-shot genéricos (por ejemplo, NLI-based) | Variable | Variable | Clasificación zero-shot | Variable | Variable |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: solo puede responder con las opciones proporcionadas; no sirve para generación libre, resúmenes ni diálogo abierto.
- El contexto detallado es de 2.048 tokens; el desbordamiento a resúmenes de memoria es lossy. Encontrar un registro en un estado largo funciona a veces, pero recordar detalles de un historial largo no.
- El rendimiento baja en tareas difíciles de razonamiento de opción múltiple y en intenciones no inglesas, especialmente con int4 (68% de acuerdo con el modelo completo en esos casos).
- El comportamiento de tool-call en When2Call obtiene 0.577, muy por debajo del resto de tareas; no es fiable para decidir entre llamar, preguntar, declinar o responder.
- Riesgo de calibración desviada si la distribución de producción difiere de la de entrenamiento; se recomienda reajustar con `jeffery calibrate` sobre datos etiquetados propios.
- Las preguntas deben formularse de forma similar a las tareas de entrenamiento; cuando no encajan, el modelo abstiene o escala en lugar de adivinar, lo que puede aumentar la tasa de escalado.
- Idioma: entrenado principalmente en inglés; el soporte multilingüe es limitado y degradado en int4.
- Licencia MPL-2.0: permite uso comercial, pero obliga a publicar las modificaciones de los archivos cubiertos bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en productos propietarios.
- El modelo es determinista y offline, sin telemetría; no se han publicado análisis de sesgos específicos.
- No se dispone de información sobre el volumen ni la composición exacta del dataset de entrenamiento, lo que limita la evaluación de riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loco-ai/Jeffery
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paquete Python: https://huggingface.co/loco-ai/Jeffery/resolve/main/package/jeffery-0.3.1-py3-none-any.whl
- Repositorio, paper o blog del autor: no disponible en la información proporcionada.
- Demos: no disponibles en la información proporcionada.
