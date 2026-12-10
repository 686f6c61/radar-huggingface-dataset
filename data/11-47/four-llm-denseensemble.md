# 11-47/Four-LLM.DenseEnsemble

## Resumen

Four-LLM.DenseEnsemble es un bundle publicado por el usuario 11-47 en Hugging Face que agrupa cuatro modelos causales de lenguaje independientes de la familia Falcon-H1-Tiny, cada uno de aproximadamente 90 millones de parametros. En lugar de fusionar pesos, el autor mantiene las cuatro ramas intactas bajo el directorio `branches/` y propone un runtime que ejecuta las cuatro en cada paso de generacion, promediando sus logits en float32. No se trata de un transformer convencional ni de un modelo MoE con router, sino de un ensemble denso a nivel de inferencia.

El interes tecnico del artefacto es acotado pero ilustrativo: demuestra una estrategia de combinacion de modelos especializados (codigo, tool calling, razonamiento e instrucciones generales) sin perder la trazabilidad de los checkpoints originales, ya que incluye un manifiesto de verificacion con SHA-256 por fichero y por tensor. El repositorio ocupa 0,7 GB y suma 364.524.288 parametros almacenados en total entre las cuatro ramas.

La relevancia practica es limitada: el runtime incluido es deliberadamente sin cache (recalcula el prefijo completo en cada token), no hay tokenizer compartido entre ramas, no se ofrece GGUF compuesto y no se han publicado benchmarks. Es un experimento reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble denso de cuatro transformers causales independientes (Falcon-H1-Tiny), promedio de logits en float32 |
| Parametros totales | 364.524.288 (suma de las cuatro ramas; ~90M por rama) |
| Parametros activos | No aplica (no es MoE; las cuatro ramas se ejecutan siempre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; no se proporciona GGUF compuesto |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bajo `branches/`), compatible con transformers |

## Arquitectura y entrenamiento

Cada rama es un modelo causal de la familia Falcon-H1-Tiny de TII (90M parametros), especializado respectivamente en codigo, tool calling, razonamiento e instrucciones generales. El ensemble no entrena ni modifica pesos: en cada paso de generacion ejecuta las cuatro ramas sobre el mismo prefijo y promedia los logits resultantes en float32 antes de aplicar el muestreo o argmax. Los pesos originales no se promedian, podan, destilan ni sobrescriben, y cada snapshot se conserva intacto con verificacion criptografica por fichero y por tensor.

El punto critico es la tokenizacion: el autor indica explicitamente `Shared token-ID compatibility: False`, es decir, las ramas no comparten un espacio de identificadores de token. Esto implica que el promedio de logits solo es valido si las ramas comparten tokenizer o si se aplica una proyeccion entre vocabularios, algo que la model card no documenta. El runtime de referencia (`runtime/ensemble_runtime.py`) evita el cache de clave-valor para maximizar compatibilidad con Transformers, a costa de recalcular el prefijo completo en cada token, lo que degrada fuertemente la latencia en secuencias largas. No se documentan datos de entrenamiento, tokens vistos, ni fases de RLHF o DPO, ya que el autor no entrena ningun componente.

## Capacidades

- Generacion de texto autoregresiva combinando cuatro especializaciones: codigo, tool calling, razonamiento e instrucciones generales.
- Razonamiento multi-paso potencial, al agregar las salidas de la rama R y la Instruct.
- Soporte de tool calling heredado de la rama Falcon-H1-Tiny-Tool-Calling-90M.
- Generacion de codigo heredada de la rama Falcon-H1-Tiny-Coder-90M.
- Capacidades multilingues: no disponibles (dependen de cada rama y no se documentan).
- No incluye vision, audio ni modo thinking explicito.
- No es un router MoE: no hay seleccion dinamica de expertos, todas las ramas computan siempre.

## Casos de uso

- Investigacion sobre ensembles de inferencia: util para estudiar como el promedio de logits entre modelos pequenos especializados afecta a la perplejidad y a la diversidad de salida, con pesos verificables por SHA-256.
- Reproducibilidad de experimentos: el manifiesto de verificacion por tensor permite auditar que las cuatro ramas no han sido alteradas, adecuado para trabajos academicos que exigen trazabilidad.
- Prototipado de agregacion de especialistas en entornos con poca VRAM: cuatro modelos de 90M caben facilmente en una GPU consumer, lo que permite experimentar con combinaciones sin infraestructura grande.
- Educacion y docencia: ejemplo didactico de ensemble denso frente a MoE, util para explicar diferencias entre promediar logits y enrutar expertos.
- Pruebas de robustez frente a desacuerdos entre ramas: la divergencia de logits entre especialistas puede usarse como senal de incertidumbre en investigacion sobre calibracion.
- Base para experimentos de destilacion: las salidas agregadas pueden servir como profesor para un modelo unico mas pequeno, aunque el autor no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los cuatro checkpoints suman 364M parametros; en fp32 (~1,46 GB), en fp16 (~0,73 GB) y en int8 (~0,36 GB) de pesos, mas overhead de activaciones y del promedio de logits en float32.
- Cabe en cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); tambien en CPU, aunque con latencia alta.
- GPU recomendadas para uso comodo: RTX 4090 o A100 si se busca throughput, aunque el cuello de botella real es el runtime sin cache.
- Despliegue: transformers con el runtime incluido (`runtime/ensemble_runtime.py`). No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama, y no existe GGUF compuesto.
- Latencia y throughput: no disponibles; el autor advierte que el runtime sin cache "puede ser lento" al recalcular el prefijo completo en cada token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Four-LLM.DenseEnsemble (11-47) | 364M totales (4x90M) | No disponible | No disponible | Hugging Face, 0 descargas | Ensemble denso sin benchmarks |
| Falcon-H1-Tiny-Coder-90M (TII) | 90M | No disponible en esta ficha | No disponible | Hugging Face | Rama individual del ensemble |
| Falcon-H1-Tiny-Tool-Calling-90M (TII) | 90M | No disponible en esta ficha | No disponible | Hugging Face | Rama individual del ensemble |
| Falcon-H1-Tiny-R-90M (TII) | 90M | No disponible en esta ficha | No disponible | Hugging Face | Rama de razonamiento |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de tokenizer entre ramas (`Shared token-ID compatibility: False`), lo que cuestiona la validez del promedio de logits sin una proyeccion de vocabulario no documentada.
- Runtime sin cache de clave-valor: recalcula el prefijo completo en cada token, con latencia que crece de forma cuadratica con la longitud de la secuencia.
- No hay GGUF compuesto ni soporte en llama.cpp, Ollama o vLLM; el despliegue queda limitado al runtime de referencia.
- Ausencia total de benchmarks, evaluaciones y datos de entrenamiento publicados.
- Licencia no especificada: no se puede asumir uso comercial permitido; conviene verificar las licencias individuales de cada rama Falcon-H1-Tiny.
- Riesgo de alucinacion inherente a modelos de 90M, agravado por el promedio de logits entre especialistas con distribuciones posiblemente divergentes.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia: sin validacion por parte de la comunidad.
- No es un MoE: el coste computacional es la suma de las cuatro ramas, no el de una sola.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/Four-LLM.DenseEnsemble
- Rama Falcon-H1-Tiny-Coder-90M: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M
- Rama Falcon-H1-Tiny-Tool-Calling-90M: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M
- Rama Falcon-H1-Tiny-R-90M: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-90M
- Rama Falcon-H1-Tiny-90M-Instruct: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
