# harness-hub/Qwen4-35B-A3B-hermes-adapted-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-GGUF es la version cuantizada en formato GGUF de un adaptador LoRA entrenado mediante aprendizaje por refuerzo dentro del agente Hermes sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario harness-hub y combina el adaptador ya fusionado en los pesos base con la infraestructura de llama.cpp, de modo que un unico fichero Q8_0 (60 GB) sirve para los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

El modelo resuelve un problema concreto en despliegues de agentes: reducir el numero de tokens generados por intento resuelto sin degradar de forma apreciable la calidad en tareas de ingenieria de software. Segun la model card, en SWE-bench Pro (hard 51) se mantiene a menos de 3 puntos del modelo base en todos los niveles de esfuerzo, con entre un 24 % y un 29 % menos de tokens de salida por intento resuelto; en Terminal-Bench 2.1 la reduccion es del 12 % al 38 %.

La relevancia practica es local: en inferencia en llama.cpp cada token generado cuesta tiempo, por lo que ese ahorro se traduce directamente en latencia y en coste de GPU. El repositorio incluye tambien el adaptador LoRA en F16 (13,8 MB) para aplicarlo sobre un GGUF base de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion completa y atencion lineal (hibrida); el nombre indica 35B totales y 3B activos (MoE), dato no verificado de forma independiente |
| Parametros totales | 35B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | 262.144 tokens (256k) en la configuracion de evaluacion y en el comando de ejemplo |
| Tipos de cuantizacion | Q8_0 (fichero fusionado de 60 GB); LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador LoRA tambien en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura transformer hibrida con 10 capas de atencion completa; el adaptador LoRA se aplica sobre las proyecciones q, k, v y o de esas 10 capas, con rango 32 y alpha 64, lo que da 40 proyecciones adaptadas. El adaptador se entreno con aprendizaje por refuerzo dentro del agente Hermes, de forma simultanea para los tres niveles de `reasoning_effort` (`low`, `high` y `xhigh`), de modo que un mismo fichero cubre los tres.

La fusion se realizo sobre los pesos BF16 de Qwen/Qwen4-35B-A3B con la formula W + (alpha / r) · B·A calculada en float32 y convertida de nuevo a BF16, y despues se convirtio directamente a Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (commit `8142a9c76663bf117b3583eea5c25f170f9e47f6`). El fichero Q8_0 incluye la cabeza de prediccion multi-token, que llama.cpp omite al cargar. Solo se incluye el modelo de texto: la torre de vision no esta presente, pese a que el pipeline declarado en el repositorio es image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `high`, `xhigh`).
- Ingenieria de software y uso de terminal: evaluado en SWE-bench Pro (hard 51) y Terminal-Bench 2.1.
- Soporte de agentes y razonamiento multi-paso dentro de Hermes Agent, con plantilla de chat que lee `reasoning_effort`.
- Uso como servidor compatible con la API de OpenAI (`/v1`) mediante `llama serve`.
- Aplicacion del adaptador LoRA por separado sobre cualquier GGUF base de Qwen4-35B-A3B con `--lora`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el pipeline del repositorio es image-text-to-text, pero la torre de vision no esta incluida en este GGUF.

## Casos de uso

- Agentes de resolucion de bugs en repositorios: el modelo se conecta a Hermes Agent con `OPENAI_BASE_URL` apuntando a `llama serve` y resuelve tareas tipo SWE-bench con menos tokens por intento resuelto, lo que reduce el tiempo de pared en ejecuciones locales.
- Automatizacion de terminal y tareas de sistema: con Terminal-Bench 2.1 como referencia, el adaptador reduce entre un 12 % y un 38 % los tokens por intento resuelto, adecuado para agentes que ejecutan comandos y verifican resultados en bucle.
- Despliegue local en una sola GPU con llama.cpp: un unico fichero Q8_0 sirve los tres niveles de esfuerzo, evitando mantener checkpoints distintos por nivel de razonamiento.
- Ajuste fino ligero sobre el modelo base: el LoRA F16 de 13,8 MB se aplica con `--lora` sobre `ggml-org/Qwen4-35B-A3B-GGUF`, util para experimentar con el adaptador sin descargar el modelo fusionado completo.
- Servidor interno compatible con OpenAI: `llama serve --alias qwen4-hermes` expone `/v1` para integrarse en pipelines existentes que ya consumen la API de chat completions.
- Evaluacion comparativa de esfuerzo de razonamiento: cambiar `reasoning_effort` entre `low`, `high` y `xhigh` permite medir el compromiso entre calidad y tokens generados en un mismo entorno de inferencia.
- Contexto largo en tareas de codigo: con 262.144 tokens de ventana se pueden pasar repositorios o trazas de agente extensas sin trocear.

## Benchmarks y rendimiento

Datos de la model card, medidos con el modelo fusionado en BF16 servido por vLLM bajo Hermes Agent 0.22.6 (temperatura 1.0, contexto de 256k, 64k tokens de salida por llamada). El GGUF no se ha reevaluado a traves de llama.cpp y la cuantizacion Q8_0 puede alterar ligeramente los resultados.

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | Diferencia frente al base (puntos) | +2.6 | +2.6 | −0.7 |
| SWE-bench Pro (hard 51) | Reduccion de tokens de salida por intento resuelto | 24–29 % | 24–29 % | 24–29 % |
| Terminal-Bench 2.1 | Diferencia frente al base (puntos) | −1.0 | −5.0 | −1.5 |
| Terminal-Bench 2.1 | Reduccion de tokens de salida por intento resuelto | 12–38 % | 12–38 % | 12–38 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 60 GB, por lo que se necesita al menos esa capacidad de memoria mas el margen de contexto KV para 262.144 tokens; el margen exacto no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, el Q8_0 no cabe en GPUs de consumo de 24 GB.
- Cabe en consumer GPU: el fichero Q8_0 fusionado no; el LoRA F16 de 13,8 MB si cabe en cualquier GPU y se aplica sobre un GGUF base que si debe caber.
- Opciones de despliegue: llama.cpp (`llama serve -hf ... -c 262144 --jinja`), con soporte de `--lora` para el adaptador; vLLM se uso para las evaluaciones en BF16, no para el GGUF.
- Latencia y throughput estimados: no disponibles; la model card solo indica la reduccion de tokens de salida por intento resuelto (24–29 % en SWE-bench Pro y 12–38 % en Terminal-Bench 2.1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos (sin verificar) | 262.144 | SWE-bench Pro: +2.6 / +2.6 / −0.7 pts frente al base; 24–29 % menos tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | no disponible | Referencia de las comparaciones anteriores | no disponible | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | Base cuantizada para aplicar el LoRA | no disponible | GGUF en Hugging Face |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos (sin verificar) | 262.144 | Resultados completos en su model card | Apache 2.0 | safetensors en Hugging Face |

## Limitaciones y advertencias

- El GGUF no se ha reevaluado con llama.cpp: las cifras de benchmarks provienen de vLLM en BF16 y la cuantizacion Q8_0 puede mover los resultados.
- El adaptador no se ha evaluado sobre bases cuantizadas, solo en BF16.
- Hermes Agent envia peticiones a la Responses API (`/v1/responses`); el entrenamiento y las evaluaciones convirtieron esas peticiones a chat completions antes de llegar al servidor, y ejecutar Hermes directamente contra llama.cpp no se ha evaluado.
- La torre de vision no esta incluida: el modelo es solo de texto pese al pipeline image-text-to-text declarado.
- El fichero Q8_0 ya contiene el adaptador; aplicar encima el LoRA F16 duplicaria el ajuste.
- El recuento de parametros (35B totales, 3B activos) procede de la denominacion del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia, no disponible en esta ficha, que conviene revisar antes de produccion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-GGUF
- Adaptador original (merged): https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base para aplicar el LoRA: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Blog post sobre el adaptador: https://huggingface.co/blog/qwen4-harness-adapters
- llama.cpp: https://github.com/ggml-org/llama.cpp
