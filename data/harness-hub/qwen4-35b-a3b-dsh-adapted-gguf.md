# harness-hub/Qwen4-35B-A3B-dsh-adapted-GGUF

## Resumen

Qwen4-35B-A3B-dsh-adapted-GGUF es la version en formato GGUF de un adaptador LoRA entrenado con aprendizaje por refuerzo (RL) dentro de DeepSeek Harness (`dsh`) sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario harness-hub y esta pensado para ejecutarse en llama.cpp: cada archivo GGUF contiene el adaptador ya fusionado en los pesos BF16 del modelo base y cuantizado, de modo que un unico archivo funciona con los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

El interes practico del modelo reside en el consumo de tokens: segun la model card, en SWE-bench Pro (hard 51) reduce el numero de tokens de salida por intento resuelto en un 33 %, 36 % y 10 % en los niveles `low`, `high` y `xhigh`, con variaciones de puntos de -7,3, +3,3 y +3,3 respectivamente. Con un presupuesto de 30 000 tokens de salida por intento, el adaptador resuelve el 29 %, 30 % y 9 % de los intentos frente al 9 %, 4 % y 1 % del modelo base.

Ademas del modelo fusionado, el repositorio publica el adaptador aislado en F16 (`Qwen4-35B-A3B-dsh-adapted-lora-F16.gguf`, 13,8 MB) para aplicarlo con `--lora` sobre un GGUF base de Qwen4-35B-A3B. El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el repositorio ocupa 220,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen4 con capas de atencion completa y mecanismo de atencion lineal; no se especifica el detalle completo |
| Parametros totales | No disponible (el identificador indica 35B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el identificador indica A3B, es decir, arquitectura MoE con aproximadamente 3B activos; no verificado) |
| Longitud de contexto | 262 144 tokens (256k), segun el ejemplo de servicio y la configuracion de `dsh` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 y LoRA en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original esta en safetensors y el modelo base en BF16 safetensors |

Tamano de los archivos publicados:

| Archivo | Cuantizacion | Tamano |
|---|---|---|
| `Qwen4-35B-A3B-dsh-adapted-Q8_0.gguf` | Q8_0 | 60,0 GB |
| `Qwen4-35B-A3B-dsh-adapted-Q6_K.gguf` | Q6_K | 51,3 GB |
| `Qwen4-35B-A3B-dsh-adapted-Q5_K_M.gguf` | Q5_K_M | 41,0 GB |
| `Qwen4-35B-A3B-dsh-adapted-Q4_K_M.gguf` | Q4_K_M | 36,1 GB |
| `Qwen4-35B-A3B-dsh-adapted-Q4_0.gguf` | Q4_0 | 32,0 GB |
| `Qwen4-35B-A3B-dsh-adapted-lora-F16.gguf` | F16 (solo adaptador) | 13,8 MB |

## Arquitectura y entrenamiento

El modelo es un Qwen4 de tipo Mixture-of-Experts (la nomenclatura 35B-A3B indica aproximadamente 35 000 millones de parametros totales y unos 3 000 millones activos por token, aunque el recuento no esta verificado en la informacion disponible). El adaptador LoRA tiene rango 32 y alpha 64 y actua sobre las proyecciones q, k, v y o de las 10 capas de atencion completa, lo que suma 40 proyecciones adaptadas. El checkpoint fusionado conserva la cabeza de prediccion multi-token del modelo base, que llama.cpp descarta en tiempo de carga.

El entrenamiento del adaptador se realizo con aprendizaje por refuerzo dentro de DeepSeek Harness (`dsh`), de forma simultanea para los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). La fusion se calculo como W + (alpha / r) · B·A sobre las 40 proyecciones adaptadas, en float32 y convirtiendo de nuevo a BF16, y coincide con la usada en las evaluaciones. La evaluacion se llevo a cabo con el modelo fusionado en BF16 servido por vLLM, con `dsh` 0.2.2-rc.1, temperatura 1,0 y 256k de contexto. El servidor llama.cpp debe recibir el nivel de esfuerzo mediante `--chat-template-kwargs '{"reasoning_effort": "high"}'`.

## Capacidades

- Generacion de texto y razonamiento con control explicito del esfuerzo de razonamiento (`low`, `high`, `xhigh`) en un mismo archivo.
- Pipeline `image-text-to-text` declarado: el modelo acepta entrada de texto e imagen segun la etiqueta de Hugging Face; el detalle de capacidades visuales no esta documentado en la model card.
- Uso como agente de programacion: el adaptador esta entrenado para integrarse en DeepSeek Harness y resolver tareas de ingenieria de software y de terminal.
- Soporte de tool calling y flujos de multiples pasos a traves del cliente `dsh`, que expone el modelo como endpoint compatible con OpenAI (`openai-completions`).
- Reduccion de tokens de salida por intento resuelto: 33 %/36 %/10 % menos en SWE-bench Pro (hard 51) en `low`/`high`/`xhigh`; 41 %/33 %/11 % menos en Terminal-Bench 2.1.
- Capacidad de ejecucion local con llama.cpp y ajuste del nivel de razonamiento por cabecera de chat template.

## Casos de uso

- Agente de programacion en local: servir el GGUF Q4_K_M o Q5_K_M con `llama serve` y conectarlo a `dsh headless` permite lanzar tareas de reparacion de codigo sin enviar datos a un proveedor externo, con 262 144 tokens de contexto para repositorios completos.
- Integracion en CI/CD con presupuesto de tokens: con `reasoning_effort` en `high`, el adaptador resuelve el 30 % de los intentos de SWE-bench Pro con 30 000 tokens de salida frente al 4 % del base, lo que reduce el coste por tarea resuelta en pipelines automatizados de parcheo.
- Automatizacion de tareas de terminal (Terminal-Bench 2.1): el ahorro del 33 % de tokens por intento resuelto en `high` resulta util cuando el agente ejecuta comandos encadenados y el coste de cada iteracion es critico.
- Ajuste fino de coste y precision por tarea: el mismo archivo permite operar en `low` para clasificacion o triaje rapido, `high` para trabajo estandar y `xhigh` para casos complejos, sin descargar pesos distintos.
- Uso en portatiles o estaciones de trabajo con una sola GPU: Q4_0 (32,0 GB) y Q4_K_M (36,1 GB) caben en aceleradores de 40-48 GB, lo que viabiliza un agente de razonamiento autonomo en entornos con presupuesto de hardware limitado.
- Despliegue mediante adaptador LoRA sin duplicar pesos: el archivo de 13,8 MB permite aplicar el comportamiento harness sobre cualquier GGUF base de Qwen4-35B-A3B ya presente en el servidor, evitando almacenar 32-60 GB adicionales por variante.
- Evaluacion comparativa de estrategias de razonamiento: al soportar los tres niveles en un unico checkpoint, un equipo de investigacion puede barrer el parametro `reasoning_effort` y medir latencia, throughput y precisión sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo fusionado en BF16 servido con vLLM, `dsh` 0.2.2-rc.1, temperatura 1,0, contexto de 256k). No se han re-evaluado los archivos GGUF a traves de llama.cpp.

| Benchmark | Nivel | Reduccion de tokens de salida por intento resuelto | Diferencia en puntos |
|---|---|---|---|
| SWE-bench Pro (hard 51) | low | 33 % | -7,3 (IC 95 %: -14,7 a -0,7) |
| SWE-bench Pro (hard 51) | high | 36 % | +3,3 |
| SWE-bench Pro (hard 51) | xhigh | 10 % | +3,3 |
| Terminal-Bench 2.1 | low | 41 % | -2,1 |
| Terminal-Bench 2.1 | high | 33 % | -4,2 |
| Terminal-Bench 2.1 | xhigh | 11 % | -6,1 (IC 95 %: -11,3 a -0,8) |

Tasa de intentos resueltos en SWE-bench Pro (hard 51) con un presupuesto de 30 000 tokens de salida por intento:

| Modelo | low | high | xhigh |
|---|---|---|---|
| Adaptador | 29 % | 30 % | 9 % |
| Base Qwen4-35B-A3B | 9 % | 4 % | 1 % |

El autor advierte de dos configuraciones inferiores al modelo base: SWE-bench Pro en `low` (-7,3 puntos) y Terminal-Bench 2.1 en `xhigh` (-6,1 puntos).

## Requisitos de hardware

- VRAM de inferencia segun el archivo: Q8_0 unos 60,0 GB de pesos; Q6_K 51,3 GB; Q5_K_M 41,0 GB; Q4_K_M 36,1 GB; Q4_0 32,0 GB. La VRAM total debe anadir la cache KV para un contexto de hasta 262 144 tokens, que no esta cuantificada en la informacion disponible.
- GPU recomendadas: Q8_0 y Q6_K requieren aceleradores de 80 GB (A100 80GB, H100) o reparto multi-GPU; Q5_K_M y Q4_K_M encajan en A100 40GB, A6000/L40S 48GB o configuraciones de dos GPU de 24 GB; Q4_0 es la opcion mas ligera de la familia.
- No cabe en GPU de consumo de 24 GB con un solo archivo (el minimo publicado, Q4_0, ocupa 32,0 GB); haria falta reparto de capas entre VRAM y RAM o el adaptador LoRA de 13,8 MB sobre un GGUF base mas agresivamente cuantizado, no publicado en este repositorio.
- Opciones de despliegue: llama.cpp (`llama serve -hf harness-hub/Qwen4-35B-A3B-dsh-adapted-GGUF:Q8_0 -c 262144 --jinja`) o aplicando `--lora` con el adaptador F16 sobre un GGUF base como `ggml-org/Qwen4-35B-A3B-GGUF`. Para las evaluaciones originales se empleo vLLM con el checkpoint en BF16.
- Latencia y throughput: no disponibles. El autor indica que los archivos GGUF no se han evaluado a traves de llama.cpp y que las cuantizaciones bajas pueden alterar los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dsh-adapted-GGUF | 35B totales / ~3B activos (segun identificador, no verificado) | 262 144 | Apache 2.0 | GGUF | SWE-bench Pro: 29/30/9 % de intentos resueltos con 30k tokens (low/high/xhigh) |
| Qwen/Qwen4-35B-A3B (base) | Mismo identificador 35B-A3B, no verificado | 262 144 segun la configuracion de evaluacion | No disponible en la informacion proporcionada | safetensors BF16 | SWE-bench Pro: 9/4/1 % de intentos resueltos con 30k tokens |
| harness-hub/Qwen4-35B-A3B-dsh-adapted (adaptador original) | Adaptador LoRA r=32, alpha=64 sobre 40 proyecciones | Heredado del base | Apache 2.0 | safetensors | Mismos resultados que el modelo fusionado en BF16 |

No se dispone de datos de comparacion frente a otros modelos de la misma categoria (por ejemplo, otros modelos MoE de 30-40B orientados a agentes) en la informacion proporcionada.

## Limitaciones y advertencias

- Dos configuraciones empeoran respecto al modelo base: SWE-bench Pro en `low` (-7,3 puntos, IC 95 % -14,7 a -0,7) y Terminal-Bench 2.1 en `xhigh` (-6,1 puntos, IC 95 % -11,3 a -0,8). Conviene validar el nivel de esfuerzo elegido antes de usarlo en produccion.
- Los archivos GGUF no se han evaluado a traves de llama.cpp; todos los numeros provienen del modelo fusionado en BF16 servido con vLLM. Las cuantizaciones Q6_K, Q5_K_M, Q4_K_M y Q4_0 son especialmente susceptibles de mover los resultados.
- La cabeza de prediccion multi-token incluida en los GGUF se descarta en tiempo de carga en llama.cpp, por lo que no hay decodificacion especulativa aprovechable en ese runtime.
- El adaptador LoRA F16 no debe aplicarse sobre el archivo Q8_0 fusionado, porque ya contiene el adaptador.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el modelo hereda los del base Qwen4-35B-A3B.
- El nivel de razonamiento debe coincidir entre el campo `reasoning` del perfil de `dsh` y el valor de `--chat-template-kwargs` del servidor; una discrepancia puede degradar el comportamiento.
- El perfil de `dsh` publicado desactiva `supportsDeveloperRole` y las herramientas web (`tool-web` con `search: false`, `fetch: false`), por lo que el agente no dispone de busqueda ni descarga web con esa configuracion.
- Idiomas soportados: no disponibles. No se puede garantizar cobertura multilingue de Espana sin validacion propia.
- Licencia Apache 2.0: permite uso comercial, pero los terminos del modelo base Qwen4-35B-A3B y del adaptador original deberian verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un artefacto muy reciente (creado el 2026-12-25) sin validacion comunitaria.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base alternativo para aplicar el LoRA: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Blog post: https://huggingface.co/blog/qwen4-harness-adapters
- Paquete DeepSeek Harness: https://www.npmjs.com/package/@deepseek-ai/dsh
- llama.cpp: https://github.com/ggml-org/llama.cpp
