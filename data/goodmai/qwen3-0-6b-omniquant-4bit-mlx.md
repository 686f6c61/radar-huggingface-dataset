# goodmai/Qwen3-0.6B-OmniQuant-4bit-MLX

## Resumen

goodmai/Qwen3-0.6B-OmniQuant-4bit-MLX es una cuantizacion a 4 bits del modelo Qwen3-0.6B de Alibaba, generada por el usuario goodmai mediante la herramienta Basalt y el metodo OmniQuant, con el objetivo de ejecutarse en Apple Silicon usando la libreria MLX. El modelo base es Qwen/Qwen3-0.6B-FP8 (commit e5be08033360), un transformer denso de 0,6 mil millones de parametros de la familia Qwen3, orientado a generacion de texto y conversacion.

La relevancia de esta publicacion es practica: ofrece una version cuantizada en formato MLX para inferencia local en hardware Apple, con metricas de rendimiento declaradas por el autor (165,41 tok/s en decodificacion, 1293,34 tok/s en prefill y un pico de GPU de 0,724 GB). El repositorio ocupa 0,7 GB y se publico el 29 de diciembre de 2026, con cero descargas y cero "likes" en el momento de la consulta.

Se trata de un modelo de nicho, verificado por el autor mediante un "Gate C" con la herramienta Basalt (commit 812d08b2), pero sin datos publicados de benchmarks, licencia explicita ni idiomas declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); cuantizacion OmniQuant a 4 bits sobre formato MLX |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (OmniQuant), formato MLX; el modelo base es FP8 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-0.6B-FP8. El autor aplica el metodo OmniQuant (cuantizacion de pesos y activaciones con optimizacion de parametros de cuantizacion) y exporta el resultado a MLX, la libreria de inferencia de Apple para silicio propio. Segun la model card, la conversion tardo 12,46 segundos y el proceso se verifico con Basalt (commit 812d08b2, binario con SHA-256 34a2c7d952ba), sin hits de kernels nativos desviados y sin fallbacks silenciosos.

No hay informacion en la model card sobre el dataset de entrenamiento original de Qwen3-0.6B, el numero de tokens procesados, el uso de RLHF o DPO, ni innovaciones tecnicas del entrenamiento. Tampoco se documenta si la cuantizacion OmniQuant se aplico solo a pesos o tambien a activaciones, ni el grupo de cuantizacion empleado.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (text-generation y conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3-0.6B, pero no verificadas ni documentadas en esta ficha.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas (idiomas no disponibles).
- Modo de pensamiento (etiquetas think): no confirmado en la model card de esta cuantizacion.
- Inferencia nativa en Apple Silicon mediante MLX, con metricas de rendimiento declaradas por el autor.

## Casos de uso

- Inferencia local en Mac: el modelo esta pensado para ejecutarse con MLX en Apple Silicon, con un pico de GPU de 0,724 GB, lo que permite prototipar generacion de texto en portatiles sin GPU dedicada.
- Asistentes conversacionales ligeros: al ser un modelo de 0,6B cuantizado a 4 bits, es adecuado para chatbots locales de baja latencia (165,41 tok/s declarados) en entornos donde no se quiere enviar datos a la nube.
- Procesamiento por lotes en Mac: el rendimiento de prefill de 1293,34 tok/s permite clasificar o resumir lotes de textos cortos en estaciones de trabajo Apple.
- Experimentacion en investigacion sobre cuantizacion: sirve como referencia reproducible del pipeline OmniQuant con MLX y Basalt para comparar calidad frente al modelo base en FP8.
- Educacion y demostraciones: el reducido tamano del repositorio (0,7 GB) facilita su distribucion en talleres y entornos de formacion sobre IA on-device.
- Componente en pipelines híbridos: puede usarse como generador de borradores o filtro rapido en sistemas que luego escalan a modelos mayores cuando se necesita mas capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye metricas de inferencia medidas durante la verificacion con Basalt:

| Metrica | Valor |
|---|---|
| Tiempo de conversion | 12,46 s |
| Decodificacion | 165,41 tok/s |
| Prefill | 1293,34 tok/s |
| Pico de GPU | 0,724 GB |
| Hits de kernels nativos | 0 |
| Fallbacks | 0 (silent_fallback: false) |

## Requisitos de hardware

- Memoria: el autor reporta un pico de GPU de 0,724 GB en Apple Silicon; el repositorio de pesos ocupa 0,7 GB.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (no se especifica el chip utilizado para las metricas).
- GPU de consumo: no esta pensado para GPU NVIDIA ni AMD; la libreria MLX limita su ejecucion a Apple Silicon.
- Despliegue: MLX (libreria declarada). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165,41 tok/s en decodificacion y 1293,34 tok/s en prefill, segun el autor (hardware no detallado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-OmniQuant-4bit-MLX | 0,6B | No disponible | No disponible | MLX (safetensors) | Hugging Face |
| Qwen/Qwen3-0.6B-FP8 (modelo base) | 0,6B | No disponible | No disponible | FP8, safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-0.6B | 0,6B | No disponible | No disponible | GGUF | No verificado en la informacion |

No se dispone de datos de benchmarks ni de licencia del modelo base en la informacion proporcionada para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Qwen/Qwen3-0.6B-FP8 antes de desplegarlo.
- La cuantizacion OmniQuant a 4 bits puede degradar la calidad de generacion respecto al checkpoint FP8 original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Modelo de 0,6B parametros: capacidad limitada para razonamiento complejo, matematicas y codigo; riesgo de alucinacion alto en tareas de conocimiento factual.
- Solo ejecutable en Apple Silicon con MLX; no es portable a entornos CUDA sin reconvertir pesos.
- Cero descargas y cero "likes" en el momento de la ficha: no hay evidencia comunitaria de uso ni validacion independiente.
- Idiomas no declarados: no se garantiza el rendimiento en castellano.
- No se documenta el hardware usado para las metricas de throughput, por lo que no son directamente replicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-OmniQuant-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-FP8
- Herramienta Basalt: https://github.com/goodmai/basalt
