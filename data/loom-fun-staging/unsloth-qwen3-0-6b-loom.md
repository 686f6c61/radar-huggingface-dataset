# loom-fun-staging/unsloth-Qwen3-0.6B-loom

## Resumen

El modelo `loom-fun-staging/unsloth-Qwen3-0.6B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF sin modificar `unsloth/Qwen3-0.6B-GGUF`, en su cuantizacion Q4_K_M. Lo publica la organizacion `loom-fun-staging` dentro del ecosistema Loom, asociado al repositorio `ROCm/hrx-system` y generado con el flujo de trabajo `loom-skills`. Su proposito es servir el modelo Qwen3-0.6B de forma optimizada sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Qwen3-0.6B, el miembro mas pequeno de la familia Qwen3 de Alibaba, con arquitectura transformer densa y aproximadamente 0,6 mil millones de parametros. El paquete Loom no altera los pesos: se limita a aportar presets de memoria, configuracion de dispositivo y comandos de servicio (`loom-fetch`, `loom-serve`) para exprimir el hardware AMD mediante el runtime hrx-loom 0.3.0.

Es relevante ahora porque documenta mediciones de rendimiento reales sobre Strix Halo frente a llama.cpp ROCm, con decodificacion de 275,9 tok/s en contexto corto y prefill de 15.568 tok/s en documentos de 1k tokens. Aun asi, el repositorio tiene cero descargas y cero likes, y la informacion sobre el modelo base es escasa en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado Loom sobre GGUF |
| Parametros totales | ~0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32k tokens medidos en las pruebas de rendimiento; limite nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-0.6B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint `Qwen3-0.6B-Q4_K_M.gguf` de unsloth sin modificaciones. La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de la familia Qwen3; los detalles de composicion del dataset, numero de tokens de entrenamiento y etapas de alineacion (RLHF/DPO) no se detallan en la model card proporcionada. El modelo base soporta un modo de razonamiento opcional que se controla mediante `chat_template_kwargs` con `enable_thinking`; en el ejemplo de la tarjeta se desactiva explicitamente.

La innovacion tecnica del paquete reside en la capa de despliegue Loom: presets de memoria con `--pool_backing=fixed` (reserva el pool por adelantado en lugar de crecimiento elastico), `--parameter_mode=preload` (carga de pesos en host) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). Las mediciones se realizaron con hrx-loom 0.3.0 sobre runners AMD DevLab Dispatch, con el mismo GGUF, runner y prompts que llama.cpp ROCm, sin barrido de ajuste en ninguno de los dos motores. No hay cabecera MTP ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable con `enable_thinking` en `chat_template_kwargs`.
- Procesamiento de contextos largos: se han medido prestaciones de prefill y decode hasta 32k tokens.
- Servicio concurrente: soporta multiples peticiones en paralelo (se midieron 4 streams con 961,5 tok/s agregados en Strix Halo).
- Capacidades de codigo, matematicas y tool calling del modelo base: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado rapido en hardware AMD Strix Halo: permite levantar un endpoint compatible con OpenAI en un equipo con GPU integrada gfx1151 mediante `loom-serve`, ideal para validar pipelines antes de escalar a modelos mayores.
- Asistentes conversacionales de baja latencia en local: con 275,9 tok/s de decode en contexto corto, es adecuado para chat interactivo donde la respuesta percibida importa mas que la profundidad de razonamiento.
- Procesamiento de documentos de hasta 32k tokens: el prefill de 15.568 tok/s en documentos de 1k y 4.028 tok/s en 32k permite resumir o extraer informacion de textos largos en una sola pasada.
- Despliegue en estaciones de trabajo con Radeon AI PRO R9700: el preset `chat-r9700` esta pensado para GPUs de 32 GB, util para entornos de desarrollo con aceleracion AMD dedicada.
- Servicio multiusuario ligero: los 4 streams agregados a 961,5 tok/s en Strix Halo permiten atender varias sesiones concurrentes en un unico equipo.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- Base para fine-tuning posterior: al ser un checkpoint Qwen3-0.6B estandar con licencia MIT, puede servir de punto de partida para ajustes especificos antes de reempaquetar en Loom.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), 2026-11-30, hrx-loom 0.3.0:

| Metrica | llama.cpp | Loom |
|---|---|---|
| Decode tok/s, prompt corto | no medido | 275,9 |
| Decode tok/s, contexto 2k | no medido | 198,1 |
| Decode tok/s, contexto 32k | no medido | 49,8 |
| Prefill tok/s, documento 1k | no medido | 15.568,0 |
| Prefill tok/s, documento 2k | no medido | 15.540,5 |
| Prefill tok/s, documento 8k | no medido | 10.904,4 |
| Prefill tok/s, documento 16k | no medido | 7.021,4 |
| Prefill tok/s, documento 32k | no medido | 4.028,1 |
| 4 streams, decode agregado tok/s | no medido | 961,5 |
| Decodificacion especulativa | n/a | n/a |

En la Radeon AI PRO R9700 (gfx1201, 32 GB) la tabla de rendimiento de la model card aparece sin valores medidos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de ~0,6B ocupa del orden de 0,4-0,5 GB de pesos; el pool de memoria de Loom se reserva por adelantado con `--pool_backing=fixed`, por lo que el consumo efectivo depende del preset y del contexto configurado.
- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: el modelo cabe sobradamente en cualquier GPU consumer actual por tamano, pero el paquete esta orientado a hardware AMD con el runtime hrx-loom; no se documenta soporte para NVIDIA ni para Ollama/llama.cpp a traves de este paquete.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve` con los presets `chat` (Strix Halo) o `chat-r9700` (R9700).
- Latencia y throughput: 275,9 tok/s de decode en contexto corto y 49,8 tok/s a 32k en Strix Halo; el rendimiento en R9700 no esta medido en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-fun-staging/unsloth-Qwen3-0.6B-loom | ~0,6B | hasta 32k medidos | GGUF Q4_K_M empaquetado en Loom | MIT | Optimizado para AMD Strix Halo y R9700; sin benchmarks de calidad publicados |
| unsloth/Qwen3-0.6B-GGUF | ~0,6B | no disponible | GGUF | MIT (heredada) | Checkpoint base sin empaquetar; compatible con llama.cpp y derivados |
| Qwen3-0.6B (original) | ~0,6B | no disponible | safetensors | no disponible en la informacion | Modelo de referencia de Alibaba; sin preset de despliegue AMD |

## Limitaciones y advertencias

- El paquete no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K); solo hay mediciones de rendimiento en Strix Halo.
- El rendimiento en Radeon AI PRO R9700 esta sin medir en la model card.
- La comparacion con llama.cpp aparece sin valores del lado de llama.cpp ("no medido"), y los argumentos del servidor llama.cpp ROCm no estan registrados, lo que limita la reproducibilidad.
- El repositorio tiene cero descargas y cero likes y la fecha de creacion (2026-11-30) es posterior a la de esta ficha; tratelo como un artefacto de staging, no como un paquete estable.
- Solo se distribuye cuantizacion Q4_K_M; no hay variantes Q8, Q5 o F16 en el paquete.
- Al ser un modelo de 0,6B, la capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano; no se han publicado evaluaciones que lo cuantifiquen.
- Los sesgos del modelo base Qwen3-0.6B no se documentan en la informacion proporcionada; persiste el riesgo habitual de alucinacion en modelos pequenos.
- Idiomas soportados no confirmados; no se garantiza un rendimiento adecuado en castellano.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint base Qwen3-0.6B de forma independiente.
- El despliegue esta atado al runtime hrx-loom 0.3.0 y a GPUs AMD especificas; no se documenta compatibilidad con vLLM, TGI u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-skills/actions/runs/46455947832
