# genclass/runtime-model

## Resumen

GenClass runtime model es un encoder de decisión tipada desarrollado por genclass para su runtime de diagnóstico en navegador, `@genclass/runtime`. El modelo resuelve un problema muy concreto: detectar y clasificar condiciones anómalas en aplicaciones web (respuestas obsoletas, peticiones duplicadas, estado inconsistente, tormentas de fallos) directamente en el dispositivo del usuario, sin enviar datos a un servidor. Se distribuye como artefacto ONNX (q8 y fp16) para ejecutarse con onnxruntime-web sobre WebGPU o WASM.

Técnicamente es un encoder derivado de `jhu-clsp/ettin-encoder-17m`, con 8,8 millones de parámetros (8,1 M de encoder más 0,7 M de cabezas tras la poda de vocabulario) y una ventana de 2.048 tokens por rama de pregunta, con un máximo total de 8.192. Una única pasada hacia delante lee una "situación" (texto estructurado con app, trigger, facts, in_flight, timeline, state y stats) junto con preguntas tipadas de opción múltiple, sí/no y puntuación, y devuelve respuestas calibradas con aislamiento atencional entre opciones.

Su relevancia actual radica en que demuestra un caso de uso de modelos de lenguaje ultracompactos en producción de frontend: inferencia en el navegador con latencias de decenas a cientos de milisegundos, licencia Apache 2.0 y sin dependencia de infraestructura de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ettin-encoder-17m) con atención global en capas 1, 4 y 7, y ventanas deslizantes de 64 tokens en el resto; dimensión 256, 7 capas |
| Parámetros totales | 8,8 M (8,1 M encoder + 0,7 M cabezas tras poda de vocabulario) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_len`: estado más la rama de pregunta más larga); `max_total` 8.192 |
| Tipos de cuantización | q8 (MatMulNBits 8 bits, bloque 16, embeddings int8 por filas) y fp16 (pesos fp16 con embeddings int8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`genclass-runtime-r17-q8.onnx` de 10,16 MB; `genclass-runtime-r17-fp16.onnx` de 13,57 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 7 capas y dimensión 256 construido sobre ettin-encoder-17m, con un esquema de atención híbrido: atención global en las capas 1, 4 y 7, y atención de ventana deslizante de 64 tokens en las demás. El vocabulario se podó a 16.364 tokens (los primeros 16.000 merges del tokenizador ettin más los marcadores `[Q]`, `[O]`, `[L]`, `[T]` y `[F]`, con ids 16359–16363). La salida se organiza en tres cabezas: `choice_logits`, `score_logits` y `noul_logits`. Las opciones están aisladas por atención, de modo que el orden de las alternativas no puede alterar la respuesta.

Se entrenó sobre datos `situation-v2` más los incrementos `situation-v2.3` (simulados y reales), bajo la ejecución de entrenamiento `r17-v2dT` y la versión de modelo `genclass-runtime-r17` 2.0.0-rc4t. La innovación principal es la "gain gate": las etiquetas de acción se calculan como `softmax(gain / τ)` con τ = 1, donde gain es el coste contrafactual esperado que ahorra cada acción frente a no hacer nada. El runtime solo actúa cuando la ganancia esperada de la mejor acción no pasiva supera el margen del perfil y trigger, y además el diagnóstico principal no es `expected`. Existen tres perfiles de agresividad en `meta.json` (el nivel superior es `balanced`). La paridad entre onnxruntime-web q8 y PyTorch es de 223/223 decisiones; el bloque 32 perdía paridad y el bloque 16 la restauró.

## Capacidades

- Clasificación de decisiones tipadas sobre texto estructurado de situación: preguntas de elección múltiple, sí/no y puntuación.
- Diagnóstico de condiciones de runtime: `expected`, `stale`, `conflict`, `duplicate`, `inconsistent`, `failing`, `slow`, `overload`, `unusual`, `transient`.
- Selección de acción con descripción, mediante la gain gate y perfiles de agresividad configurables.
- Respuestas calibradas con aislamiento atencional entre opciones (el orden no afecta al resultado).
- Inferencia en el dispositivo: ejecución en navegador vía onnxruntime-web sobre WebGPU o WASM.
- Soporte de hilos WASM en páginas con `crossOriginIsolated`.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Diagnóstico de respuestas obsoletas en aplicaciones web: el runtime envía la situación con el timeline y el modelo clasifica si una respuesta llegó tarde (`stale`) y qué acción tomar, sin llamar a un servidor.
- Detección de peticiones duplicadas: ante un trigger de petición, el modelo distingue `duplicate` de `expected` y decide si conviene deduplicar o dejar pasar, usando la gain gate para evitar intervenciones innecesarias.
- Resolución de estado inconsistente: con los campos `state` y `facts` de la situación, el modelo diagnostica `inconsistent` y propone la acción correctiva con mayor ganancia esperada.
- Mitigación de tormentas de fallos: clasifica `failing` u `overload` y selecciona acciones de contención (por ejemplo, backoff o desactivación temporal) cuando la ganancia supera el margen del perfil.
- Telemetría y observabilidad en cliente: el modelo genera detecciones locales que pueden registrarse o agregarse sin exponer datos de usuario, útil en aplicaciones con requisitos de privacidad estrictos.
- Clasificación de latencia anómala: con la pregunta de puntuación y el diagnóstico `slow`, permite priorizar intervenciones en función del coste contrafactual estimado.
- Integración en SDK de frontend: al distribuirse como ONNX de 10–14 MB y ejecutarse en WebGPU o WASM, puede empaquetarse en una librería npm y activarse solo en situaciones salientes, con coste nulo en tráfico normal.

## Benchmarks y rendimiento

La model card menciona métricas de calidad (accuracy, tasas de falsa intervención, recall, detecciones y calibración) sobre datos held-out, pero los valores concretos no están incluidos en la información disponible. Los datos de latencia publicados son los siguientes:

| Medición | Condición | Resultado |
|---|---|---|
| Pasada hacia delante, 500 tokens | onnxruntime-web 1.30, WASM, 1 hilo, q8 | ~182 ms (estimación por ajuste de mínimos cuadrados) |
| Pasada hacia delante, 780 tokens | onnxruntime-web 1.30, WASM, 1 hilo, q8 | ~330 ms (estimación) |
| Pasada hacia delante, 1.170 tokens | onnxruntime-web 1.30, WASM, 1 hilo, q8 | ~599 ms (estimación) |
| Warm-up ~430 tokens | WebGPU, una GPU Apple | 49–74 ms |
| Primera decisión real | WebGPU, una GPU Apple | 137 ms |
| WASM 4 hilos vs 1 hilo | Chromium headless, modelo de 32 M de GenClass 0.1 | ~3× más rápido (271–360 ms frente a 837–981 ms a 780 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en el navegador. El artefacto q8 ocupa 10,16 MB y el fp16 13,57 MB en memoria o caché del navegador.
- GPU: cualquier GPU compatible con WebGPU; el artefacto fp16 requiere la extensión `shader-f16`. En WebGPU se midió una GPU Apple con warm-up de 49–74 ms a ~430 tokens.
- CPU: ejecución WASM viable en un solo hilo (182–599 ms según longitud); con 4 hilos en página `crossOriginIsolated` se observó ~3× de mejora en una medición anterior.
- Cabe en cualquier dispositivo consumer con navegador moderno; no requiere GPU dedicada.
- Despliegue: onnxruntime-web (WebGPU o WASM), integrado en `@genclass/runtime` 0.1.0-beta.1 o posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: ver tabla de benchmarks; no se ha publicado un benchmark sistemático de latencia en WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genclass/runtime-model | 8,8 M | 2.048 por rama (8.192 total) | Clasificación de decisiones de runtime en navegador | Apache 2.0 | ONNX en Hugging Face |
| jhu-clsp/ettin-encoder-17m (modelo base) | ~17 M | no disponible | Encoder de propósito general | no disponible | Hugging Face |
| GenClass 0.1 (research) | 32 M | no disponible | Encoder de decisión tipada (predecesor) | no disponible | Repositorio GenClass |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El modelo está diseñado exclusivamente para el formato de situación del runtime de GenClass; no es un modelo de propósito general.
- La ventana por rama es de 2.048 tokens, lo que limita situaciones muy largas; el total de 8.192 se reparte entre estado y preguntas.
- Las latencias WASM publicadas son estimaciones por ajuste de mínimos cuadrados en Node sobre la VM de entrenamiento, no mediciones en navegador.
- No se ha re-medido el rendimiento con 4 hilos WASM para la versión 0.2.0.
- El artefacto fp16 requiere `shader-f16` en WebGPU; sin esa extensión debe usarse q8.
- Las métricas de calidad (falsas intervenciones, calibración) están referenciadas pero no incluidas en la información disponible; conviene consultar `training/EVAL.md` y `docs/runtime/RESULTS.md`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del ecosistema `@genclass/runtime` para su funcionamiento previsto.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un encoder clasificador, el riesgo se manifiesta como clasificaciones erróneas más que como texto inventado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/genclass/runtime-model
- Paquete npm del runtime: https://www.npmjs.com/package/@genclass/runtime
- Repositorio GenClass: https://github.com/genclass-dev/GenClass
- Evaluación de entrenamiento: https://github.com/genclass-dev/GenClass/blob/main/training/EVAL.md
- Resultados del runtime: https://github.com/genclass-dev/GenClass/blob/main/docs/runtime/RESULTS.md
- Changelog del runtime: https://github.com/genclass-dev/GenClass/blob/main/packages/runtime/CHANGELOG.md
- README del modelo en el runtime: https://github.com/genclass-dev/GenClass/blob/main/packages/runtime/src/model/README.md
- Aplicaciones reales: https://github.com/genclass-dev/GenClass/blob/main/realapps/README.md
- Documentación de investigación: https://github.com/genclass-dev/GenClass/tree/main/research
- Descripción de GenClass: https://github.com/genclass-dev/GenClass/blob/main/research/GENCLASS.md
- Script de validación onnxruntime-web: https://github.com/genclass-dev/GenClass/blob/main/training/ortweb/validate.mjs
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
