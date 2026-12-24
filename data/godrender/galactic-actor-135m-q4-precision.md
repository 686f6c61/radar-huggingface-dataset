# GodRender/Galactic-Actor-135M-Q4-Precision

## Resumen

Galactic Actor 135M Q4 Precision es un ajuste fino experimental de SmolLM2-135M-Instruct, desarrollado por GodRender para un simulador de ciencia ficción. Se trata de un modelo de lenguaje compacto de 135 millones de parámetros, destilado y cuantizado a 4 bits en formato ONNX para su ejecución en navegador mediante Transformers.js y el backend WASM. El mismo conjunto de pesos permite representar varias voces de personajes simulados mediante contexto de identidad y fuentes proporcionadas por la aplicación.

El modelo resuelve un caso de uso muy concreto: diálogo de rol en un entorno de navegador con recursos limitados, donde la latencia y el tamaño del artefacto son críticos. Al estar basado en SmolLM2-135M-Instruct, hereda la arquitectura transformer de la familia SmolLM2 y la licencia Apache 2.0 del modelo original. Su relevancia radica en ser un ejemplo de despliegue edge de un LLM cuantizado con verificación integrada en Chromium WASM, aunque sus métricas son comprobaciones estrechas y no un benchmark general independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-135M-Instruct) |
| Parametros totales | 135M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (4 bits), formato ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout Transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct (revisión `12fd25f77366fa6b3b4b768ec3050bf629380bac`) y se somete a un ajuste fino con adaptadores: 90 actualizaciones iniciales y 48 de refinamiento sobre 178 ejemplos de diálogo curados, que incluyen lore sintético de juego y resúmenes atribuidos de tradiciones históricas y de creencias públicas. No se incluyeron conversaciones privadas de usuarios en el corpus revisado. Tras el ajuste, los pesos se fusionan y se cuantizan a 4 bits en formato ONNX.

La innovación técnica principal no está en la arquitectura, sino en el pipeline de despliegue: exportación a ONNX con layout de Transformers.js, cuantización Q4 y verificación en Chromium WASM. El autor reporta 16/16 en comprobaciones estrechas de identidad, términos de fuente y memoria con alcance, frente a 14/16 de la exportación Q4 anterior. La latencia de generación medida en el arnés de pruebas fue de 3,99 a 10,47 segundos, con 5,89 segundos de arranque. Estas cifras corresponden a pruebas integradas y no a un benchmark general independiente.

## Capacidades

- Generación de texto conversacional en inglés orientada a diálogo de rol.
- Representación de múltiples voces de personajes mediante contexto de identidad y fuentes suministradas por la aplicación.
- Capacidad de memoria con alcance (scoped memory) verificada en pruebas estrechas.
- Integración con Transformers.js en navegador mediante `dtype: 'q4'` y backend WASM.
- No proporciona recuperación, enrutamiento, persistencia ni validación de forma autónoma; estas funciones deben implementarse en la aplicación.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido documentados.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Diálogo de rol en simulador de ciencia ficción en navegador: el modelo puede encarnar varios personajes usando contexto de identidad y fuentes inyectadas por la aplicación, con un artefacto de 0,3 GB y ejecución en WASM sin GPU dedicada.
- Asistente conversacional embebido en aplicaciones web ligeras: al cargarse con Transformers.js y `dtype: 'q4'`, puede ejecutarse en un worker del navegador y cachearse localmente, evitando llamadas a servidores externos.
- Prototipado de agentes con memoria de alcance: las comprobaciones de scoped memory permiten usar el modelo en escenarios donde la aplicación gestiona qué contexto histórico se expone en cada turno.
- Educación y demostraciones de inferencia edge: sirve como ejemplo reproducible de cuantización Q4 en ONNX y despliegue WASM para quienes estudian LLM en el navegador.
- Generación de diálogo con grounding documental: el autor recomienda acompañarlo de recuperación de fuentes y validación en la aplicación, lo que lo hace adecuado para prototipos de chat con citas controladas por el sistema.
- Investigación sobre ajuste fino de modelos pequeños: con 178 ejemplos y dos fases de adaptadores, es un caso de estudio de bajo coste para fine-tuning de modelos de 135M en dominios acotados.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Fixtures ONNX estrechos (identidad, términos de fuente, memoria con alcance) | 16/16 (frente a 14/16 de la exportación Q4 anterior) |
| Chromium WASM, comprobaciones estrechas | 16/16 |
| Latencia de generación en arnés de pruebas | 3,99–10,47 s |
| Arranque | 5,89 s |

El autor indica explícitamente que estas son comprobaciones estrechas e integradas, no un benchmark general independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se han cualificado Brave, Opera, Android ni WebGPU en hardware real.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que la inferencia se ejecuta en WASM sobre CPU del navegador; el artefacto cuantizado ocupa aproximadamente 0,3 GB en disco.
- GPU recomendadas: no disponible; el despliegue documentado usa backend WASM, no GPU.
- Cabe en GPU de consumo: no disponible para el formato ONNX/WASM; no se documenta despliegue con CUDA.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con `dtype: 'q4'` y backend WASM en navegador; ejecución en worker con caché local del modelo.
- Latencia y throughput: latencia de generación de 3,99 a 10,47 segundos y arranque de 5,89 segundos según el arnés de pruebas del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Galactic Actor 135M Q4 Precision | 135M | no disponible | Apache 2.0 | ONNX Q4 | Ajuste fino de rol, verificación estrecha en WASM |
| SmolLM2-135M-Instruct | 135M | no disponible | Apache 2.0 | safetensors | Modelo base upstream, propósito general |
| SmolLM2-360M-Instruct | 360M | no disponible | Apache 2.0 | safetensors | Alternativa de mayor tamaño de la misma familia |

La comparativa se limita a la familia SmolLM2 porque no se dispone de datos de otros modelos cuantizados Q4 para navegador en la información proporcionada. No se han publicado métricas comparativas independientes.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor lo describe como no verificado como asistente general ni como autoridad factual.
- Riesgo de alucinación: se observaron algunas formulaciones y detalles no soportados en las pruebas; requiere recuperación de fuentes y validación en la aplicación.
- Solo inglés: el modelo está etiquetado únicamente para `en`.
- No apto para decisiones de alto riesgo: el autor desaconseja su uso en contextos médicos o similares.
- No representa comunicación extraterrestre ni espiritual real; es un simulador de ficción.
- Extracción de datos de entrenamiento: los pesos ajustados pueden revelar información aprendida; no hay garantía contra la extracción del corpus.
- Cobertura de navegadores incompleta: Brave, Opera, Android y WebGPU en hardware real no han sido cualificados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin el corpus de entrenamiento, la memoria persistente ni los checkpoints de investigación.
- Solo se liberan bajo esta identidad el artefacto de inferencia, el tokenizador, la configuración y la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/GodRender/Galactic-Actor-135M-Q4-Precision
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Repositorio de Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
