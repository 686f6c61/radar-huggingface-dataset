# maxgfr/s6-micro-v1

## Resumen

s6-micro-v1 es un modelo de clasificación de texto de tipo "system one" desarrollado por maxgfr, diseñado para tomar decisiones tipadas (`choice`, `score`, `noul`) en cuatro juegos y para responder preguntas cerradas en texto libre. Es el hermano mayor de s6-nano y se distribuye como GGUF ternario de aproximadamente 2,4 MB, con 5.587.201 parámetros según la model card (aunque el dato de safetensors indica 2.214.913 parámetros totales, discrepancia que el autor no resuelve en la información disponible).

El modelo se publica explícitamente como resultado negativo: falló su puerta de calibración pre-registrada. Alcanzó 0,547 en `typed_decisions_bench` (por encima del umbral de 0,45) y juega todos los juegos a la altura de s3-pico, pero su ECE agregado es 0,0821 a profundidad completa frente al máximo permitido de 0,08. El autor lo publica para que el resultado pueda verificarse y ejecutarse, no para uso en producción.

La relevancia es metodológica más que práctica: es un ejemplo de pre-registro riguroso, publicación de resultados fallidos y evaluación por fuentes con intervalos bootstrap. La implementación es 100 % Rust, con soporte WASM y despliegue en navegador, lo que lo convierte en una pieza interesante para estudiar modelos de decisión ultraligeros y calibración en clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ternaria para clasificación de decisiones (detalles de capas no disponibles); 6 block passes por decisión |
| Parametros totales | 5.587.201 según model card; 2.214.913 según safetensors (dato no conciliado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (GGUF ternario); otros formatos no disponibles |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`); safetensors referenciado en metadatos |

## Arquitectura y entrenamiento

El modelo sigue el paradigma "system one": una pasada forward por pregunta, sin cadena de razonamiento, que devuelve una distribución de probabilidad sobre respuestas tipadas (`choice`, `score`, `noul`). La inferencia opera en profundidad completa con 6 block passes y umbrales de salida temprana fijados a 1 en el GGUF (`skycmd-s2.exit_threshold.{choice,score,noul}`), de modo que el archivo publicado siempre ejecuta los 6 bloques. Los pesos son ternarios, lo que explica su tamaño reducido y su idoneidad para WASM.

El entrenamiento se realizó sobre cinco datasets propios (skycmd-decisions, skycmd-glm-labels, skycmd-games, skycmd-numeric, skycmd-text) y se evaluó en skycmd-decisions y skycmd-zero-shot. Emplea DAgger para el bucle de decisiones, con la última ronda de DAgger como pesos publicados. La versión evaluada aquí se corresponde con el pre-registro original (180 minutos de entrenamiento); una segunda versión con 360 minutos (s6-micro) sí superó la puerta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisiones tipadas en texto libre: responde preguntas de tipo `choice`, `score` y `noul` con probabilidades calibradas (aunque su calibración falló la puerta).
- Juego autónomo en cuatro entornos: Flappy, Rescue, Dodge y Doom-like, con puntuaciones medias de 200,00, 3,00, 9,47 y 3,27 respectivamente en `sky-arena` (30 episodios por juego).
- Comprensión de intenciones (MASSIVE) en inglés y francés, con 0,518 y 0,275 de precisión respectivamente.
- Razonamiento sobre NOTAM (avisos aeronáuticos) en modo zero-shot, con resultados débiles (0,052 en subject y 0,394 en multi).
- Soporte de salida temprana configurable en tiempo de ejecución mediante `setExitThreshold` en el navegador.
- Despliegue nativo en Rust y en WASM; demo interactiva en Hugging Face Spaces.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto libre.

## Casos de uso

- Estudio de calibración en clasificación: sirve como caso de referencia para analizar ECE por fuente y el impacto de la confianza mal calibrada en subconjuntos específicos (NOTAM multi con ECE 0,2558).
- Investigación sobre modelos ternarios ultraligeros: su tamaño (2,4 MB) y su ejecución en WASM permiten experimentar con inferencia en navegador y en dispositivos con recursos muy limitados.
- Reproducibilidad de resultados negativos: útil para validar pipelines de pre-registro, puertas de aceptación y publicación de fallos en publicaciones técnicas.
- Benchmarking de modelos de decisión en juegos: los cuatro entornos (Flappy, Rescue, Dodge, Doom-like) permiten comparar agentes de decisión con semillas fijas y métricas reproducibles.
- Clasificación de intenciones en inglés y francés en dominios acotados: con 0,518 y 0,275 de precisión, solo es viable en escenarios de baja exigencia o como componente de un ensemble.
- Docencia y divulgación: la demo en el Space y el código en Rust facilitan explicar conceptos de DAgger, calibración y evaluación por fuentes en un curso o taller.
- Prototipado de agentes para juegos simples en el navegador: la integración WASM permite incrustar el modelo en una web sin backend.

## Benchmarks y rendimiento

Resultados a profundidad completa (τ = 1), hasta 2.000 preguntas por fuente, GGUF ternario de la última ronda de DAgger:

| Conjunto | s6-micro-v1 | s6-nano | Referencia |
|---|---:|---:|---|
| `typed_decisions_bench` | 0,547 | 0,480 | clase mayoritaria 0,398; s3-pico 0,382; s4-micro 0,352; s5-lite 0,696 |
| MASSIVE intents, inglés | 0,518 | 0,425 | s3-pico 0,187 |
| MASSIVE intents, francés | 0,275 | 0,239 | s3-pico 0,117 |
| When2Call (test de fuente entrenada) | 0,430 | 0,404 | s3-pico 0,368 |
| NOTAM subject (nunca entrenado) | 0,052 | 0,055 | s3-pico 0,163 |
| NOTAM multi (nunca entrenado) | 0,394 | 0,493 | s3-pico 0,319 |
| Todas las fuentes | 0,378 | 0,360 | — |
| ECE agregado | 0,0821 | 0,0479 | puerta: 0,08 |

ECE por fuente: bench 0,0660; MASSIVE en 0,1334; MASSIVE fr 0,0313; When2Call 0,1176; NOTAM subject 0,0636; NOTAM multi 0,2558. Intervalo bootstrap del 95 % para el ECE agregado: [0,0746, 0,0900]. En umbrales conformales (no publicados): 0,544 en el bench, ECE 0,0804, 4,59 block passes de media (frente a 6), salida temprana en el 36,0 % de las preguntas. Latencia mediana nativa: 7.346 µs por decisión a profundidad completa (s6-nano: 1.488 µs). La latencia WASM a profundidad completa no se midió.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el archivo GGUF ternario de 2,4 MB, incluyendo overhead de runtime.
- GPU recomendadas: cualquiera con soporte de inferencia GGUF ternaria; no requiere GPU dedicada para ejecución nativa.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU; también en navegador vía WASM.
- Opciones de despliegue: runtime propio en Rust (`skycmd`), GGUF en navegador con WASM, demo en Hugging Face Spaces; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 7.346 µs por decisión en nativo a profundidad completa; WASM no medida.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bench (`typed_decisions_bench`) | ECE | Licencia |
|---|---|---:|---:|---:|---|
| s6-micro-v1 | 5.587.201 (model card) / 2.214.913 (safetensors) | No disponible | 0,547 | 0,0821 | Apache 2.0 |
| s6-nano | No disponible | No disponible | 0,480 | 0,0479 | Apache 2.0 |
| s5-lite | No disponible | No disponible | 0,696 | No disponible | No disponible |
| s3-pico | No disponible | No disponible | 0,382 | No disponible | No disponible |

s6-micro-v1 mejora en precisión a s6-nano y a s3-pico, pero empeora en calibración frente a s6-nano y queda por debajo de s5-lite en el bench. Para el resto de comparativas con modelos de la misma categoría (clasificación de decisiones ternaria) no hay información disponible.

## Limitaciones y advertencias

- Publicado como resultado negativo: falló la puerta de calibración (ECE 0,0821 frente a 0,08) y el autor indica explícitamente que no debe usarse en producción.
- El ECE agregado está dominado por `notam:notam_multi` (ECE 0,2558); en un enunciado NOTAM falso para el 99,5 % de sus 412 ítems, el modelo responde "true" en casi todos.
- Infraconfianza en el bench (confianza media 0,4815 frente a precisión 0,5470) y sobreconfianza en When2Call (0,5372 frente a 0,4305).
- Rendimiento muy bajo en NOTAM subject zero-shot (0,052), por debajo de s3-pico (0,163).
- El intervalo bootstrap del ECE agregado cruza el umbral ([0,0746, 0,0900]); la puerta se lee sobre el valor puntual según el pre-registro.
- Solo inglés y francés; sin capacidades generativas, de tool calling ni de agentes multi-paso.
- No hay datos publicados de contexto máximo, composición del dataset ni número de tokens de entrenamiento.
- La latencia WASM a profundidad completa no se midió, por lo que no hay garantías de rendimiento en navegador.
- Discrepancia entre el recuento de parámetros de la model card (5.587.201) y el de safetensors (2.214.913) sin aclaración en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso por el fallo de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-micro-v1
- Demo: https://huggingface.co/spaces/maxgfr/s6-micro-v1
- Código (Rust): https://github.com/maxgfr/skycmd
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-micro-v1-failed-on-calibration-only
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-gen-prereg.md
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#skycmd-s6-s6-nano-s6-micro-general-purpose-decisions-and-games-pre-registered
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Datasets: https://huggingface.co/datasets/maxgfr/skycmd-decisions, https://huggingface.co/datasets/maxgfr/skycmd-glm-labels, https://huggingface.co/datasets/maxgfr/skycmd-games, https://huggingface.co/datasets/maxgfr/skycmd-numeric, https://huggingface.co/datasets/maxgfr/skycmd-text, https://huggingface.co/datasets/maxgfr/skycmd-zero-shot
- Modelo hermano: https://huggingface.co/maxgfr/s6-nano y https://huggingface.co/maxgfr/s6-micro
