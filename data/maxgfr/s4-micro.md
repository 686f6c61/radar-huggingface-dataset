# maxgfr/s4-micro

## Resumen

s4-micro es un modelo de decisión experimental desarrollado por maxgfr dentro del proyecto skycmd. Se trata de un encoder bidireccional de arquitectura propia (denominada s3 escalada a lenguaje) con pesos ternarios, un stack de estados con pesos compartidos y salidas tempranas (early exits) a 2, 4 y 6 pasadas de bloques. Su propósito es resolver tareas de clasificación y decisión sobre opciones en texto libre, destilando el comportamiento de Qwen3.5-4B en un modelo de apenas 5,6 millones de parámetros y 2,4 MB de tamaño.

El modelo es relevante no por su rendimiento, sino como resultado negativo documentado: fue entrenado con una puerta de calidad (gate) predefinida que exigía superar 0,55 en el benchmark `typed_decisions_bench`, y obtuvo 0,343, por debajo de la clase mayoritaria (0,398) y de su predecesor s3-pico (0,382). El autor lo publica explícitamente como demostración de interfaz y como evidencia de un fallo de diseño, no para uso en producción.

La ficha describe, por tanto, un artefacto de investigación con limitaciones severas: solo funciona en el motor skycmd, solo soporta inglés y su utilidad práctica se restringe a explorar mecanismos como opciones en texto libre, probabilidades calibradas, profundidad adaptativa y abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional con stack de estados de pesos compartidos y early exits (2, 4 y 6 pasadas); pesos ternarios entrenados con QAT |
| Parametros totales | 2.214.913 (dato de safetensors); la model card menciona 5,6M de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios nativos (formato GGUF propio); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`s4-micro.gguf`, 2.419.456 bytes, sha256 `49956d1b6d11f772815c9f28bea2a85e5fe7313009ae519012baddc2653848d7`) |

## Arquitectura y entrenamiento

La arquitectura parte del diseño s3 del proyecto skycmd, escalado a lenguaje: un encoder bidireccional en el que la pregunta y las opciones forman un flujo estático que se codifica una sola vez y se cachea. Sobre él se aplica un stack de estados con pesos compartidos y salidas tempranas en 2, 4 y 6 pasadas de bloques, con un umbral de salida calibrado. Las opciones nunca atienden entre sí (no hay atención cruzada entre candidatas), y los pesos son ternarios, entrenados mediante quantisation-aware training (QAT). El modelo completo ocupa 2,4 MB.

El entrenamiento se realizó desde cero en Rust (mlx-rs) sobre un Apple M5. Primero hubo un preentrenamiento con masked-language modelling sobre SimpleStories, TinyStories y fragmentos de FineWeb; después, un entrenamiento de decisión con etiquetas suaves de Qwen3.5-4B (ejecutado localmente sobre letras de opción, calibrado por grupo) mezcladas con etiquetas gold, supervisión de mejora profunda sobre las salidas tempranas y QAT ternario. Los datos cubren conjuntos de decisión tipados, conjuntos de etiquetas aleatorizadas sobre fragmentos web y de historias, enrutamiento de herramientas (function calling de glaive y hermes), triaje de tickets (Bitext) y moderación por reglas (Civil Comments). Banking77 y MASSIVE se reservaron para evaluación zero-shot.

## Capacidades

- Clasificación de texto y decisión sobre opciones en texto libre (el modelo recibe una pregunta y un conjunto de opciones y devuelve una elección con probabilidad calibrada).
- Salida temprana adaptativa: puede responder tras 2, 4 o 6 pasadas de bloques según el umbral calibrado.
- Abstención: el mecanismo de umbral permite no decidir cuando la confianza es baja.
- Enrutamiento de herramientas (tool routing) en el contexto del motor skycmd.
- Triaje de tickets y moderación por reglas, según los datos de entrenamiento.
- Capacidades multilingües: no disponibles; solo inglés.
- No soporta generación de texto libre, razonamiento multi-paso general, código, matemáticas ni visión.

## Casos de uso

- Exploración de interfaces de decisión: sirve para probar el formato System One del motor skycmd (opciones en texto libre, probabilidades calibradas, profundidad adaptativa y abstención) antes de invertir en modelos mayores.
- Investigación sobre resultados negativos: útil como referencia metodológica para estudiar por qué un modelo pequeño destilado de un profesor grande falla en tareas de decisión y cómo el preentrenamiento de lenguaje es un componente crítico.
- Pruebas de enrutamiento de herramientas en entornos controlados: permite validar la integración del motor skycmd con el formato de function calling, aunque el router tiende a enviar la mayoría de peticiones a `no_tool`.
- Experimentos de calibración: su ECE de 0,066 sobre los conjuntos de prueba lo hace útil para estudiar calibración en modelos ternarios de muy bajo parámetro.
- Docencia y divulgación: ejemplo compacto de QAT ternario, early exits y destilación de etiquetas suaves en un artefacto de 2,4 MB.
- Validación de pipelines de despliegue en Rust/WASM: permite probar el motor skycmd en navegador, Node, Python, CLI o servidor con un modelo mínimo.

## Benchmarks y rendimiento

| Conjunto | s4-micro | Referencia |
|---|---|---|
| typed-decisions bench | 0,343 | clase mayoritaria 0,398; s3-pico 0,382; profesor 0,501; oscar-1-17m 0,6775 |
| Banking77 (zero-shot, 8 opciones) | 0,303 | s3-pico 0,247 |
| MASSIVE English (zero-shot, 8 opciones) | 0,335 | s3-pico 0,187 |

El ECE sobre todos sus conjuntos de prueba (bench, Banking77, MASSIVE English y French, When2Call) es de 0,066. Un BERT-Tiny de 4,4M parámetros afinado alcanza 0,794 en Banking77, lo que según el autor indica que faltó preentrenamiento de lenguaje (30 minutos de masked-language modelling desde cero), carencia que motivó s5-lite.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el archivo GGUF pesa 2,4 MB y el modelo tiene 2,2M parámetros según safetensors.
- GPU recomendadas: no requiere GPU; el motor skycmd está pensado para ejecución en CPU (Rust/WASM).
- Cabe en cualquier GPU consumer e incluso en navegador mediante WASM.
- Opciones de despliegue: exclusivamente el motor skycmd (`cargo install --git https://github.com/maxgfr/skycmd sky-serve`), con soporte para navegador, Node, Python, CLI y servidor. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (typed-decisions bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s4-micro | 2,2M (5,6M según model card) | No disponible | 0,343 | Apache-2.0 | GGUF, solo motor skycmd |
| s3-pico | No disponible | No disponible | 0,382 | No disponible | Proyecto skycmd |
| oscar-1-17m | 17M | No disponible | 0,6775 | No disponible | No disponible |
| BERT-Tiny afinado | 4,4M | No disponible | 0,794 en Banking77 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo falló su puerta de calidad: 0,343 frente al umbral de 0,55 y por debajo de la clase mayoritaria (0,398). El autor lo publica como resultado negativo, no para uso real.
- En las demos, el router de herramientas envía la mayoría de peticiones a `no_tool` y el guardrail rara vez marca violaciones.
- Solo soporta inglés; no hay capacidades multilingües.
- Solo funciona en el motor skycmd; no es desplegable en stacks estándar como vLLM, llama.cpp u Ollama.
- Riesgo de alucinación y decisiones erróneas inherente a su baja precisión; no debe usarse para decisiones automatizadas en producción.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja su uso más allá de la exploración de la interfaz.
- El corpus de entrenamiento con etiquetas de Qwen3.5-4B no se republica, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s4-micro
- Demo: https://huggingface.co/spaces/maxgfr/s4-micro
- Código: https://github.com/maxgfr/skycmd
- Historia del desarrollo (capítulo 22): https://maxgfr.github.io/skycmd/tutorial/22-s4-generic-decisions
- Página de resultados: https://maxgfr.github.io/skycmd/results/
- BENCH.md: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#skycmd-s4-s4-micro-generic-decisions-distilled-from-qwen35-experimental
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro (issue #1): https://github.com/maxgfr/skycmd/issues/1
- Dataset skycmd-decisions: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset skycmd-zero-shot: https://huggingface.co/datasets/maxgfr/skycmd-zero-shot
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Guía de instalación: https://maxgfr.github.io/skycmd/install/
- Licencias de datos: https://github.com/maxgfr/skycmd/blob/main/DATA_LICENSES.md
- Modelo sucesor s5-lite: https://huggingface.co/maxgfr/s5-lite
