# audenvenn/raceline-qwen3.8-27b

## Resumen

raceline-qwen3.8-27b es una conversión cuantizada del modelo Qwen/Qwen3.8-27B para raceline, un runtime de agentes local con motor de inferencia propio desarrollado por audenvenn para Macs con Apple Silicon que incorporan aceleradores neuronales en la GPU (familias M5 y M6). No se distribuye en formatos estándar como safetensors o GGUF, sino en el formato nativo del motor (`.rlm`), lo que lo hace inutilizable fuera de raceline 0.2.0 o superior.

El paquete contiene pesos en FP4 de 4 bits por peso con escalas por fila y por columna, cuantizados con GPTQ tras una rotación de Hadamard del flujo residual plegada en los propios pesos. Incluye además la cabeza de predicción multi-token (MTP) del modelo original, que raceline aprovecha para decodificación especulativa exacta, y un torre de visión separada en float16 (0.92 GB) para entrada de imágenes a partir de raceline 0.6.0.

Es relevante para desarrolladores que trabajen en inferencia local sobre hardware Apple reciente y quieran ejecutar un modelo multimodal de 27B con decodificación especulativa integrada sin depender de mlx-lm ni de otros runtimes. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-27B), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 (4 bits por peso), escalas por fila y por columna, GPTQ con rotacion de Hadamard |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rlm` (nativo de raceline), dividido en partes de menos de 2 GB descritas por `qwen3.8-27b.rlm.json`; torre de vision en `.vision.safetensors` (float16) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3.8-27B original, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base Qwen (transformer denso de 27B), del que no se detallan en la información disponible ni la composición del dataset ni las fases de alineación (RLHF/DPO). La innovación técnica de esta ficha está en el proceso de conversión y en el runtime, no en el entrenamiento.

La cuantización aplica una rotación de Hadamard sobre el flujo residual que se pliega en los pesos antes de cuantizar con GPTQ a FP4, con escalas por fila y por columna. El paquete conserva la cabeza de predicción multi-token (MTP) del modelo, que raceline usa para decodificación especulativa exacta: según el autor, la elección principal de la cabeza borrador coincide con el token siguiente-siguiente real del modelo el 81,7% de las veces. La calidad medida frente al modelo en coma flotante sobre texto retenido (1152 posiciones) es de divergencia KL de 0,148 nats, perplejidad de 1,979 y acuerdo top-1 del 90,6%.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-27B.
- Entrada de imágenes (image-text-to-text) mediante la torre de visión en float16, disponible a partir de raceline 0.6.0 tanto en el agente de terminal como a través de las APIs compatibles con OpenAI y Anthropic que expone raceline.
- Decodificación especulativa exacta gracias a la cabeza MTP conservada en el paquete.
- Ejecución local en Apple Silicon con aceleradores neuronales (M5 y M6), sin dependencia de servicios en la nube.
- Soporte de tool calling y flujos de agente multi-paso a través del runtime raceline (no confirmado explícitamente en la información disponible para este paquete concreto).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de terminal local: `raceline chat qwen3.8-27b` arranca una sesión conversacional en la terminal del Mac, adecuada para tareas de desarrollo asistido sin enviar datos a terceros.
- Análisis de imágenes en local: con la torre de visión instalada, el modelo puede procesar capturas, diagramas o documentos escaneados dentro del flujo del agente, útil en entornos con requisitos de privacidad.
- Integración con APIs compatibles OpenAI/Anthropic: raceline expone el modelo a través de estas interfaces, lo que permite conectar herramientas existentes que ya hablan esos protocolos sin reescribir clientes.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP permite medir el impacto de la decodificación especulativa exacta en latencia sobre hardware Apple, útil para investigación en optimización de inferencia.
- Sustitución de mlx-lm en pipelines locales: el autor publica comparativas de velocidad frente a mlx-lm en el README de raceline, por lo que encaja en flujos que ya corrían sobre Apple Silicon y buscan un motor alternativo.
- Evaluación de cuantización FP4 con rotación de Hadamard: investigadores pueden reproducir las métricas de calidad (KL, perplejidad, acuerdo top-1) declaradas por el autor sobre sus propios corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al modelo en coma flotante:

| Metrica | Valor |
|---|---|
| Divergencia KL (nats) | 0,148 |
| Perplejidad | 1,979 |
| Acuerdo top-1 | 90,6% |
| Acierto de la cabeza borrador (token siguiente-siguiente) | 81,7% |
| Posiciones evaluadas | 1152 |

## Requisitos de hardware

- Hardware objetivo: Macs con Apple Silicon de las familias M5 y M6, cuyas GPU incorporan aceleradores neuronales. No se indica compatibilidad con generaciones anteriores.
- VRAM/unified memory estimada: el peso ensamblado ocupa 13,81 GB, más 0,92 GB de la torre de visión en float16; se necesita al menos esa cantidad de memoria unificada disponible, más overhead del runtime y del contexto.
- GPU recomendadas: no disponibles más allá de la restricción a M5/M6.
- Cabe en GPU consumer: sí, en equipos Apple Silicon M5/M6 con memoria unificada suficiente; no es ejecutable en GPU NVIDIA ni AMD con este formato.
- Opciones de despliegue: exclusivamente raceline 0.2.0 o superior (0.6.0 o superior para visión). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor remite al README de raceline para mediciones de velocidad frente a mlx-lm; no se reproducen cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| raceline-qwen3.8-27b | 27B | no disponible | `.rlm` (FP4) | raceline (Apple Silicon M5/M6) | Apache-2.0 |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | multiplataforma | Apache-2.0 |
| Versiones GGUF de Qwen3.8-27B | 27B | no disponible | GGUF | llama.cpp, Ollama, etc. | Apache-2.0 |

La comparativa se limita al modelo base y a conversiones GGUF del mismo, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada. La diferencia principal es el formato propietario y la dependencia exclusiva del runtime raceline.

## Limitaciones y advertencias

- Formato propietario: el archivo `.rlm` solo lo lee raceline; no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Dependencia de hardware: requiere Apple Silicon M5 o M6 con aceleradores neuronales en GPU; no funciona en generaciones anteriores ni en otras plataformas.
- Dependencia de versión: necesita raceline 0.2.0 o superior, y 0.6.0 o superior para entrada de imágenes.
- Calidad degradada respecto al modelo en coma flotante: acuerdo top-1 del 90,6% y divergencia KL de 0,148 nats, lo que implica errores de generación medibles en tareas sensibles.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción en castellano.
- Licencia Apache-2.0 permite uso comercial, pero la viabilidad práctica queda limitada por el hardware y el runtime requeridos.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audenvenn/raceline-qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de raceline: https://github.com/audenvenn/raceline
- Guía de inicio rápido de raceline: https://github.com/audenvenn/raceline#quick-start
