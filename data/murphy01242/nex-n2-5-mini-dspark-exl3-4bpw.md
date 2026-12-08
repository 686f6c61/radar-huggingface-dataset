# murphy01242/Nex-N2.5-mini-DSpark-EXL3-4bpw

## Resumen

Nex-N2.5-mini-DSpark-EXL3-4bpw es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario murphy01242. No es un modelo generativo autonomo: es un acelerador de inferencia disenado especificamente para acompanar al modelo objetivo murphy01242/Nex-N2.5-mini-EXL3-4.14bpw (a su vez derivado de nex-agi/Nex-N2.5-mini). Su proposito es reducir la latencia por token durante la generacion, prediciendo varios tokens candidatos que el modelo grande verifica en paralelo.

Tecnicamente es una red de 5 capas de tipo Qwen3DSparkModel con 389 millones de parametros y un rango de Markov de 256, que "toma prestadas" las activaciones ocultas de las capas 3, 11, 19, 27 y 35 del modelo objetivo. Ha sido destilado on-policy contra el profesor y cuantizado a EXL3 de 4 bits por peso con Hessiano real, ocupando tan solo 367,8 MiB en disco y anadiendo unos 0,37 GiB de VRAM.

Su relevancia es practica: sobre una NVIDIA GB10 consigue un promedio de 97,8 tok/s frente a 62,8 tok/s del modelo base, con un speedup de 1,56x global que llega a 2,62x en JSON estructurado y 2,06x en tool calling. Esta pensado para despliegues de baja latencia con ExLlamaV3 en entornos DGX Spark / GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3DSparkModel, 5 capas, draft model con Markov rank 256 y block size 15 |
| Parametros totales | 192.816.897 (segun safetensors); la model card indica 389M para el modelo sin cuantizar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo usa max_num_tokens=16384) |
| Tipos de cuantizacion | EXL3 4 bits por peso (Real-Hessian, X^T X) en las 36 capas lineales |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de 5 capas basado en la arquitectura Qwen3DSparkModel, con rango de Markov de 256 y block size de 15. Se inicializa (warm-start) desde el backbone Apache-2.0 openbmb/MiniCPM-V-4.7-35B-A3B-DSpark y se destila on-policy directamente contra el modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw. Para ello utiliza las activaciones ocultas de las capas [3, 11, 19, 27, 35] del profesor y sus logits Top-16, combinando perdidas KL y CE junto con destilacion con autoalimentacion de Markov (Markov self-feeding distillation).

Tras el entrenamiento se cuantiza a EXL3 de 4 bits por peso aplicando un Hessiano real (X^T X) sobre las 36 capas lineales, lo que reduce el peso en disco a 367,8 MiB. Incorpora una cabeza de confianza calibrada con Platt de 2 parametros que decide dinamicamente cuantos tokens borrador aceptar. Los ajustes recomendados de puerta son num_draft_tokens=7, draft_conf_threshold=0,35 y draft_cum_threshold=0,14.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre el modelo objetivo Nex-N2.5-mini.
- Aceleracion de decodificacion en cargas estructuradas: JSON de acciones de juego, tool calling, scripting Lua, codigo Python y planificacion en chino.
- Soporte de tool calling y flujos agenticos, con ganancias de aceptacion notables en este dominio.
- Capacidad multilingue limitada a ingles y chino, heredada del modelo base.
- Cabeza de confianza calibrada (Platt, 2 parametros) para control fino de la aceptacion de borradores.
- No es un modelo autonomo: no genera respuestas por si mismo, requiere el modelo objetivo y el runtime ExLlamaV3.

## Casos de uso

- Servicio de tool calling de baja latencia: integrado como draft model en ExLlamaV3, reduce la latencia por token de 15,4 a 7,49 ms en cargas de llamadas a herramientas, lo que mejora los tiempos de respuesta en asistentes que encadenan funciones.
- Generacion de JSON estructurado en produccion: con un speedup de 2,62x y 6,95 ms/token en JSON de acciones de juego, es adecuado para APIs que devuelven objetos JSON validados en tiempo real.
- Agentes de planificacion en chino: mantiene 82,6 tok/s en planificacion en chino con aceptacion media de 1,33 tokens, util para asistentes conversacionales en ese idioma.
- Asistencia de codigo interactiva: con 85,1 tok/s en Python y 91,8 tok/s en Lua, mejora la sensacion de fluidez en editores y REPLs que requieren respuestas casi instantaneas.
- Despliegue en hardware de borde tipo DGX Spark / GB10: su huella de 367,8 MiB en disco y 0,37 GiB de VRAM lo hace viable en equipos con memoria limitada donde el modelo grande ya ocupa la mayor parte.
- Aceleracion de pipelines de generacion por lotes pequenos (max_batch_size=1): pensado para inferencia single-stream de baja latencia, como chatbots o agentes en tiempo real.
- Reduccion de coste por token en servicios cloud: al aumentar el throughput efectivo del modelo objetivo, disminuye el coste computacional por token generado.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA GB10 con T=0,0, n=7, th=0,35, cum=0,14:

| Carga | Baseline (tok/s) | Baseline latencia | + DSpark (tok/s) | + DSpark latencia | Speedup | TTFT | Aceptados / Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Game JSON actions | 54,8 | 18,2 ms/tok | 143,8 | 6,95 ms/tok | 2,62x | 172,4 ms | 74 / 90 |
| Tool calling | 64,9 | 15,4 ms/tok | 133,6 | 7,49 ms/tok | 2,06x | 114,7 ms | 177 / 220 |
| Lua scripting | 64,1 | 15,6 ms/tok | 91,8 | 10,9 ms/tok | 1,43x | 135,1 ms | 128 / 220 |
| Python coding | 63,1 | 15,8 ms/tok | 85,1 | 11,8 ms/tok | 1,35x | 117,3 ms | 116 / 220 |
| Chinese planning | 63,0 | 15,9 ms/tok | 82,6 | 12,1 ms/tok | 1,31x | 135,1 ms | 105 / 220 |
| Promedio 5 tareas | 62,8 | 15,9 ms/tok | 97,8 | 10,2 ms/tok | 1,56x | 134,9 ms | — |

Ganancia de aceptacion tras destilacion on-policy:

| Dominio | Zero-shot aceptacion media / Top-1 | Post-entrenamiento aceptacion media / Top-1 |
|---|---:|---:|
| Game JSON | 1,81 / 62,5% | 3,66 / 87,5% (+102%) |
| Lua scripting | 2,42 / 91,7% | 3,08 / 91,7% (+27%) |
| Python / Rust | 2,62 / 84,4% | 2,91 / 84,4% (+11%) |
| Chinese planning | 1,25 / 50,0% | 1,33 / 58,3% |

## Requisitos de hardware

- VRAM adicional para el draft model: aproximadamente 0,37 GiB (367,8 MiB en disco).
- VRAM total: la del modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw mas 0,37 GiB del drafter; no se especifica el total del objetivo en la informacion disponible.
- GPU de referencia en las mediciones: NVIDIA GB10 (DGX Spark).
- Cabe en GPU de consumo siempre que el modelo objetivo quepa; el drafter en si es muy ligero.
- Runtime: ExLlamaV3 (libreria exllamav3); no se mencionan otros backends como vLLM, llama.cpp u Ollama.
- Throughput medido: 97,8 tok/s de promedio y hasta 143,8 tok/s en JSON; TTFT entre 114,7 y 172,4 ms segun carga.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros draft models especulativos (por ejemplo, EAGLE, Medusa o variantes de drafter para Qwen3). Los unicos datos comparativos son contra el propio modelo objetivo sin drafter, recogidos en la tabla de benchmarks. Alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como draft model acoplado al objetivo Nex-N2.5-mini-EXL3-4.14bpw; usarlo con otro modelo invalida la aceleracion.
- Depende del runtime ExLlamaV3 y de la configuracion exacta de puerta (n=7, th=0,35, cum=0,14); otros valores pueden degradar el speedup.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Las mediciones se han realizado unicamente en NVIDIA GB10; el rendimiento en otras GPU no esta documentado.
- Riesgo de alucinacion heredado del modelo objetivo; el drafter no corrige errores del profesor, solo acelera la decodificacion.
- No se documentan sesgos especificos del drafter, pero al derivar del modelo base puede heredar los suyos.
- Licencia Apache-2.0, que permite uso comercial; conviene verificar las condiciones del modelo objetivo y del backbone MiniCPM-V-4.7-35B-A3B-DSpark.
- Solo se ha validado con max_batch_size=1; el comportamiento en batching mayor no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/murphy01242/Nex-N2.5-mini-DSpark-EXL3-4bpw
- Modelo objetivo: https://huggingface.co/murphy01242/Nex-N2.5-mini-EXL3-4.14bpw
- Modelo base Nex: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Backbone de inicializacion: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
