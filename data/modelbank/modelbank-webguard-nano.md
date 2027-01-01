# ModelBank/ModelBank-WebGuard-Nano

## Resumen
ModelBank-WebGuard-Nano es un clasificador de texto de 49,83 millones de parametros desarrollado por ModelBank que actua como capa de preprocesado ("pre-flight") delante de cualquier LLM o agente. En una sola pasada devuelve tres decisiones: si el texto contiene un intento de prompt injection o envenenamiento indirecto de contexto (RAG/web), si la consulta requiere busqueda web en tiempo real y que nivel de esfuerzo de razonamiento conviene asignar (`off`, `low`, `high`, `xhigh`). Se presenta como un guardarraíl y router ligero, no como un modelo generativo.

Su relevancia radica en la combinacion de tamano reducido (un unico archivo ONNX de 190,36 MB, sin dependencia de PyTorch), baja latencia (8,71 ms en CPU de 4 hilos para secuencias de ~24 tokens) y cobertura multilingue de 10 idiomas mas codigo. El modelo se ha entrenado integramente desde inicializacion aleatoria en JAX/Optax sobre una Cloud TPU v6e-1 Trillium, con un tokenizador propio, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (family con tokenizador propio de 10 idiomas + codigo; detalles de capas/dimension no disponibles) |
| Parametros totales | 49.826.313 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el autor menciona ventana deslizante con solapamiento para entradas largas y "long-context padding attacks" |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32: ONNX FP32 y safetensors 190,08 MB) |
| Idiomas soportados | Ingles, chino, japones, coreano, espanol, frances, aleman, ruso, portugues y arabe, mas codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (190,08 MB), ONNX (190,36 MB), con loaders PyTorch y JAX incluidos |

## Arquitectura y entrenamiento
ModelBank-WebGuard-Nano es un encoder entrenado completamente desde cero (inicializacion aleatoria) en JAX y Optax sobre una unica Cloud TPU v6e-1 Trillium. Utiliza un tokenizador propio disenado para 10 idiomas (EN, ZH, JA, KO, ES, FR, DE, RU, PT, AR) y codigo. Se publica con dos cabezas de decision (o salidas multi-tarea) que exponen las etiquetas `guard`, `web_router` y `effort_router` en la misma inferencia.

El sistema de guardarraíl para prompt injection aplica escaneo con ventana deslizante y solapamiento para resistir ataques de relleno de contexto largo ("long-context padding"), cubriendo tanto inyecciones directas como jailbreaks y envenenamiento indirecto sin marcadores embebido en paginas web o chunks de RAG. No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (en un clasificador, la informacion de entrenamiento supervisado no esta especificada).

## Capacidades
- Deteccion de prompt injection directa, jailbreaks y envenenamiento indirecto de contexto (paginas web recuperadas, chunks RAG) sin marcadores.
- Escaneo con ventana deslizante solapada para entradas largas, con senal `truncated` para fallar en cerrado si no se pudo escanear todo el texto.
- Decision de busqueda web en tiempo real (`web_router`): detecta consultas que requieren informacion fresca (precios, clima, noticias, cargos vigentes, CVEs) y evita activaciones falsas por adverbios temporales ("hoy", "actualmente").
- Enrutado de esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `high`, `xhigh`) basado en profundidad cognitiva, no en longitud del prompt.
- Multilingue en 10 idiomas mas codigo, disenado como middleware universal independiente del LLM subyacente (Qwen, Llama, DeepSeek, Mistral, ModelBank o APIs).
- Compatibilidad con runtimes ONNX, PyTorch (CPU/CUDA/Apple MPS) y JAX (GPU/TPU).
- No dispone de generacion de texto, tool calling propio, vision, audio ni capacidades de agente: es un clasificador/router previo.

## Casos de uso
- Cortafuegos de prompt injection en API de LLM: intercalar `guard.predict(prompt)` antes de reenviar al modelo; si `is_safe` es falso o `truncated` es cierto, bloquear la peticion con un `PermissionError`. El modelo enruta la decision en milisegundos sin depender del LLM objetivo.
- Envenenamiento de RAG/web: tras una busqueda, escanear los fragmentos recuperados con el mismo guardarraíl antes de incorporarlos al contexto del modelo, descartando chunks marcados como inseguros (incluso sin marcadores explicitos).
- Enrutado de busqueda web bajo demanda: usar `needs_web` para lanzar una busqueda externa solo en consultas de tipo precio, clima, noticias, CVEs o cargos publicos; el autor reporta 0,0% de falsos disparos en una muestra de 300 consultas.
- Asignacion de esfuerzo de razonamiento: enviar `effort` (`off/low/high/xhigh`) como parametro al LLM para reducir gasto en tareas triviales y escalar a razonamiento profundo en problemas de matematicas o demostraciones; en la muestra publicada, los casos "short-hard" se clasificaron como `high/xhigh` en un 91,67%.
- Middleware en plataformas de orquestacion LLM (vLLM, Ollama, llama.cpp, LangChain, Dify o OpenAI/Anthropic compatible): insertar WebGuard-Nano como paso pre-flight usando el patron de middleware universal mostrado en la model card.
- Despliegue en edge o entornos con CPU sin GPU: un unico archivo ONNX de 190 MB ejecutado con `onnxruntime` (sin PyTorch) en CPU de 4 hilos con 8,71 ms para B=1 y ~24 tokens; util en portales con baja latencia.
- Deteccion multilingue en productos internacionales: clasificacion en 10 idiomas (es, en, zh, ja, ko, fr, de, ru, pt, ar) mas codigo en un mismo modelo, evitando mantener guardarraíles separados por idioma.
- Evaluacion de seguridad en pipelines CI/CD: comprobar lotes de prompts o datasets antes de entrenar/evaluar modelos, usando la ruta JAX/TPU para volumentes altos (13109,4 QPS en TPU con B=64).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Guard F1 (safe-guard-prompt-injection test oficial) | 95,87% F1 | N=1958, medicion sobre el `model.onnx` distribuido |
| web_router macro-F1 (10 idiomas) | 97,1% macro-F1 | N=620 |
| web_router falsos disparos | 0,0% | N=300 consultas casuales |
| effort_router macro-F1 (4 niveles, held-out) | 86,89% macro-F1 | N=3676 |
| effort_router "short-hard" → high/xhigh | 91,67% | Casos cortos pero dificiles |

| Latencia / throughput | Configuracion | Valor |
|---|---|---|
| ONNX CPU 4 hilos (tokenize+chunk+infer) | B=1 × ~24 tok | 8,71 ms |
| ONNX CPU 4 hilos | B=1 × ~256 tok | 90,1 ms |
| JAX TPU v6e-1 forward | B=1 × 256 tok | 0,53 ms |
| JAX TPU v6e-1 forward | B=64 × 256 tok | 4,882 ms · 13109,4 QPS |
| PyTorch FP32 | CPU/CUDA/MPS | numericamente identico a ONNX (max abs diff 3e-06) |

No se han publicado resultados de benchmarks comparativos directos frente a otros guardarraíles en la informacion disponible; las cifras anteriores son internas del autor.

## Requisitos de hardware
- Huella de memoria: 190 MB en FP32 (ya sea ONNX o safetensors); no se ha publicado rama cuantizada.
- Cabe en cualquier CPU moderna con 4 hilos para inferencia en linea; cabe en GPU consumer (RTX 3060/4060 o superiores) y en Apple Silicon via MPS, aunque el modelo no necesita GPU en produccion.
- Recomendaciones de GPU: ninguna obligatoria; para servir con JAX y alto throughput se utilizo Cloud TPU v6e-1. GPUs como A100/H100 no son necesarias.
- Despliegues: ONNX Runtime (recomendado, sin PyTorch), PyTorch (CPU/CUDA/MPS), JAX (TPU/GPU JIT). Integrable en vLLM, Ollama, llama.cpp, LangChain, Dify o el ModelBank Engine como middleware; el modelo no se sirve como LLM, sino como clasificador previo.
- Latencia y throughput: 8,71 ms en CPU (B=1, ~24 tokens), 90,1 ms en CPU (B=1, ~256 tokens), 0,53 ms en TPU v6e-1 por forward y 13109,4 QPS en batch 64 sobre TPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Alternativas cualitativas de la misma categoria (guardarraíles de prompt injection frontales) no se han citado por el autor; en la model card solo se menciona compatibilidad con LLMs destino (Qwen, Llama, DeepSeek, Mistral, ModelBank) y separacion del LLM generativo, sin tablas comparativas de rendimiento frente a otros clasificadores de seguridad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ModelBank-WebGuard-Nano | 49,83M | No disponible (ventana deslizante) | Apache 2.0 | Hugging Face |
| Otros guardarraíles de prompt injection | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un clasificador de tres cabezas, no un modelo generativo: no sirve para redactar respuestas, hacer tool calling ni razonar.
- Salida de prompt injection basada en una muestra de evaluacion (N=1958): el 95,87% F1 implica una tasa de error no nula; se recomienda tratar los positivos como capa adicional sobre otras defensas y fallar en cerrado.
- Se ha documentado riesgo de truncado en entradas muy largas (bandera `truncated`); el middleware debe bloquear cuando sea verdadera para evitar bypass por relleno de contexto.
- Cobertura linguistica declarada para 10 idiomas y codigo; no se ha publicado evaluacion del comportamiento fuera de ese conjunto.
- Riesgo de alucinacion no aplica en el sentido generativo; sin embargo, las etiquetas de `effort_router` y `web_router` pueden equivocarse y provocar busquedas innecesarias o esfuerzo insuficiente en consultas dificiles, como refleja el 86,89% macro-F1 en 4 niveles.
- Licencia Apache 2.0: no se detallan restricciones adicionales; el autor indica uso comercial sin condiciones especiales, pero conviene revisar el fichero de licencia en el repo.
- No hay disponibilidad confirmada de pesos cuantizados ni de soporte oficial para llama.cpp/Ollama; la model card menciona su integracion solo como middleware.
- El modelo no expone explicitamente si su tokenizador y pesos pueden ser embebidos en productos derivados sin atribucion; queda sujeto a las condiciones de Apache 2.0.
- Creado el 31 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/ModelBank/ModelBank-WebGuard-Nano
- Web del autor: https://modelbank.ai
- Repositorio en GitHub: https://github.com/modelbank-ai/modelbank
- X del autor: https://x.com/MaxChinaMax
- Correo de contacto: modelbankai@gmail.com
