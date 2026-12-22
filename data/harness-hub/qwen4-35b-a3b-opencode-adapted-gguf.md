# harness-hub/Qwen4-35B-A3B-opencode-adapted-GGUF

## Resumen

Qwen4-35B-A3B-opencode-adapted-GGUF es la version cuantizada en GGUF del adaptador LoRA `harness-hub/Qwen4-35B-A3B-opencode-adapted`, un ajuste por refuerzo (RL) entrenado dentro de OpenCode sobre el modelo base `Qwen/Qwen4-35B-A3B` y fusionado en los pesos base para su uso con llama.cpp. El modelo esta orientado a tareas de agente de programacion: edicion de codigo, resolucion de bugs y ejecucion de comandos en terminal, con un unico archivo valido para tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

La propuesta relevante es la eficiencia en tokens de salida: segun la model card, el adaptador reduce entre un 24% y un 34% los tokens generados por intento resuelto en SWE-bench Pro (hard 51) y entre un 30% y un 45% en Terminal-Bench 2.1, con variaciones de pocos puntos en la tasa de exito. En inferencia local, donde cada token generado cuesta tiempo, ese ahorro es el dato diferencial. El repositorio incluye tanto el modelo fusionado en Q8_0 (60 GB) como el adaptador LoRA aislado en F16 (13,8 MB) para aplicar sobre un GGUF base.

El pipeline declarado es `image-text-to-text`, pero la model card indica explicitamente que el archivo GGUF contiene solo el modelo de texto: la torre de vision no esta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa en 10 capas y mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles completos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | 3B (segun la nomenclatura A3B; no verificado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256k, configurado en los comandos de ejemplo y en la evaluacion) |
| Tipos de cuantizacion | Q8_0 (modelo fusionado); LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original en safetensors |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de tipo MoE con 35B parametros totales y 3B activos por token, con 10 capas de atencion completa. El adaptador LoRA se entreno con aprendizaje por refuerzo dentro de OpenCode y se aplica sobre las proyecciones q, k, v y o de esas 10 capas de atencion completa: rango 32, alpha 64, 40 proyecciones adaptadas en total. El adaptador fue entrenado simultaneamente para los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`), de modo que un unico archivo sirve para los tres.

La fusion se realizo sobre los safetensors BF16 de `Qwen/Qwen4-35B-A3B` con la formula W + (alpha / r) · B·A en float32 y conversion posterior a BF16, el mismo procedimiento usado en las evaluaciones. Despues se convirtio directamente a Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (commit `8142a9c76663bf117b3583eea5c25f170f9e47f6`). El archivo GGUF conserva la cabeza de prediccion multi-token (MTP), que llama.cpp ignora al cargar. El chat template embebido lee el parametro `reasoning_effort`. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del adaptador.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`) mediante `reasoning_effort` en el chat template.
- Programacion agéntica: resolucion de bugs, edicion de codigo y ejecucion de comandos en terminal, evaluado en SWE-bench Pro y Terminal-Bench 2.1.
- Soporte de tool calling y function calling a traves del formato compatible con OpenAI que expone llama.cpp (`--jinja`).
- Uso como agente multi-paso dentro de OpenCode (evaluado con la version 2.2.7) y otros clientes compatibles con la API de OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el pipeline declarado es `image-text-to-text`, pero la torre de vision no esta incluida en el GGUF; solo texto.

## Casos de uso

- Resolucion automatica de bugs en repositorios: el modelo se conecta a OpenCode apuntando a un servidor llama.cpp local y ejecuta el ciclo de lectura de tests, diagnostico y parche, con 256k de contexto para cargar archivos relevantes del proyecto. El ahorro de tokens por intento resuelto reduce el tiempo de cada iteracion en hardware local.
- Agente de terminal para tareas de DevOps: con Terminal-Bench como referencia, el modelo puede encadenar comandos, interpretar salidas y corregir errores en un bucle, usando `reasoning_effort` alto para tareas complejas y bajo para operaciones rutinarias.
- Asistente de programacion en IDE o CLI sin conexion a la nube: al ejecutarse en llama.cpp, permite mantener el codigo dentro de la infraestructura local, algo relevante para equipos con requisitos de confidencialidad.
- Integracion en pipelines de CI/CD: el servidor compatible con OpenAI permite lanzar el modelo como paso de revision o correccion automatica de fallos en tests, con control del presupuesto de tokens de salida por intento.
- Evaluacion comparativa de adaptadores: el LoRA aislado en F16 (13,8 MB) se puede aplicar sobre distintos GGUF base de Qwen4-35B-A3B para medir el efecto del adaptador con diferentes cuantizaciones sin volver a fusionar pesos.
- Prototipado de agentes de investigacion: el modelo puede servir como base para experimentos de RL o de ajuste de prompts sobre tareas de codigo, dado que el adaptador y la receta estan publicados y la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

Datos publicados en la model card (modelo fusionado en BF16 servido con vLLM, OpenCode 2.2.7, temperatura 1.0, contexto de 256k, herramientas web desactivadas; el GGUF no ha sido reevaluado en llama.cpp):

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | Reduccion de tokens de salida por intento resuelto | 24% | 24% | 34% |
| SWE-bench Pro (hard 51) | Diferencia en puntos frente al base | -2,6 | -2,6 | +1,3 |
| SWE-bench Pro (hard 51) | Intentos resueltos con presupuesto de 30k tokens (adaptador) | 41% | 43% | 21% |
| SWE-bench Pro (hard 51) | Intentos resueltos con presupuesto de 30k tokens (base) | 19% | 9% | 7% |
| Terminal-Bench 2.1 | Reduccion de tokens de salida por intento resuelto | 30% | 30% | 45% |
| Terminal-Bench 2.1 | Diferencia en puntos frente al base | -3,0 | -1,4 | +2,4 |

La model card advierte que la cuantizacion Q8_0 puede alterar ligeramente estos resultados. No hay resultados publicados del GGUF evaluado en llama.cpp.

## Requisitos de hardware

- El archivo Q8_0 ocupa 60 GB, por lo que la inferencia requiere al menos esa cantidad de VRAM o de memoria unificada, mas margen para la cache KV a 256k de contexto.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU. En consumer, solo cabe en equipos con memoria unificada de 64 GB o mas (por ejemplo, Apple Silicon de gama alta) o en configuraciones multi-GPU.
- El adaptador LoRA aislado (13,8 MB) permite usar bases GGUF mas pequenas en cuantizaciones inferiores, aunque el autor no ha evaluado el adaptador sobre bases cuantizadas.
- Despliegue: llama.cpp (`llama serve`, con `--jinja` y `--chat-template-kwargs '{"reasoning_effort": "high"}'`); las evaluaciones originales se hicieron con vLLM en BF16.
- Latencia y throughput: no disponibles. La model card solo cuantifica el ahorro de tokens de salida, no tiempos absolutos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `Qwen/Qwen4-35B-A3B` (sin adaptador) es la alternativa directa: misma arquitectura, mismo contexto de 256k y misma licencia Apache 2.0, pero con tasas de exito notablemente menores bajo presupuesto de 30k tokens (19/9/7% frente a 41/43/21% en SWE-bench Pro hard 51). No hay informacion sobre otros adaptadores comparables salvo la mencion a una version "pi" del mismo adaptador, sin datos en la informacion disponible.

## Limitaciones y advertencias

- El GGUF no ha sido reevaluado en llama.cpp; los resultados publicados corresponden al modelo fusionado en BF16 con vLLM y la cuantizacion Q8_0 puede degradarlos ligeramente.
- El adaptador no ha sido evaluado sobre bases GGUF cuantizadas (solo en BF16); aplicar el LoRA sobre cuantizaciones inferiores es un uso no verificado.
- El archivo no incluye la torre de vision pese al pipeline `image-text-to-text` declarado; no admite entradas de imagen.
- El adaptador esta especializado en tareas de agente de codigo dentro de OpenCode; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- Idiomas soportados: no disponibles.
- La evaluacion uso herramientas web desactivadas; el comportamiento con acceso a red no esta medido.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de atribucion correspondientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-GGUF
- Adaptador original (safetensors): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Blog post sobre la receta de entrenamiento: https://huggingface.co/blog/qwen4-harness-adapters
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenCode: https://opencode.ai
