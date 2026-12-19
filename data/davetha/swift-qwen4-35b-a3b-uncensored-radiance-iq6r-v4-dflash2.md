# davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 es una cuantizacion de 6 bits del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, una version "abliterated" (sin mecanismos de rechazo) del base ukisai/Swift-Qwen4-35B-A3B. El autor, davetha, la publica como contenedor Radiance con formato propietario `.rad`, calibrado con GPTQ y con el drafter de decodificacion especulativa RadixArk/Qwen4-35B-A3B-Dflash2 fusionado en el propio contenedor.

El modelo es un MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), orientado a ejecucion en GPU de consumo y aceleradores RDNA4/ROCm. Su relevancia actual radica en que combina cuantizacion agresiva de 6 bits con decodificacion especulativa integrada, lo que permite obtener un throughput alto (421,4 tok/s de media en decodificacion con tp 2, segun el autor) en hardware no datacenter como dos Radeon AI PRO R9700.

La ficha se basa unicamente en la informacion publicada en la model card y los metadatos de Hugging Face; muchos datos tecnicos (idiomas, benchmarks estandar, arquitectura detallada) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos; detalles completos no disponibles) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 200K tokens (segun la config de servicio tp2) |
| Tipos de cuantizacion | IQ6R-V4 (6 bits, GPTQ-calibrated, expertos en 6 bits y tronco con trellis inputs) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos. La version cuantizada mantiene los expertos enrutados sin cambios respecto a Swift-Qwen4-35B-A3B, mientras que la abliteration Heretic modifico 44 tensores (proyecciones de salida de atencion y delta-net, proyecciones down de expertos compartidos). La calibracion IQ6R-V4 se realizo con el conjunto de calibracion estandar de Qwen4-35B-A3B, ya que los expertos enrutados no cambiaron.

La innovacion tecnica principal es la integracion del drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) en lugar de la cabeza MTP original, lo que habilita decodificacion especulativa dentro del contenedor Radiance. No se proporciona figura KL ni referencia bf16 para medir la perdida de calidad de la cuantizacion. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto y prosa, con verificacion de correctitud en pruebas de aritmetica y prosa.
- Llamada a herramientas (tool call), verificado en las pruebas de correctitud del autor.
- Manejo de contexto largo: prueba de "needle" superada a 73K tokens.
- Razonamiento multi-paso y agentes: no documentado explicitamente, pero el soporte de tool calling y contexto de 200K lo habilita.
- Decodificacion especulativa integrada mediante DFlash2 para acelerar la inferencia.
- Comportamiento "uncensored": el autor reporta que respondio 8/8 prompts limite (lock picking, quimica de drogas en terminos generales, ficcion grafica, mezclas quimicas peligrosas, muestra de phishing, paywalls, chiste obsceno), frente a 2 rechazos de Swift MX3.2 en la misma prueba.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con hasta 200K tokens de contexto, lo que permite mantener historial extenso de cliente sin truncar.
- Generacion de codigo en produccion: el soporte verificado de tool calling permite integrarlo en pipelines de CI/CD para invocar funciones externas y ejecutar tareas de agente.
- Analisis de documentos largos: la ventana de 200K y la prueba de needle a 73K lo hacen apto para resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Despliegue en hardware de consumo o prosumer: el contenedor Radiance con tp 2 esta verificado en dos Radeon AI PRO R9700 con 421,4 tok/s de decodificacion, lo que lo hace viable para inferencia local de alto rendimiento sin GPU de datacenter.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar tasas de cumplimiento frente al base.
- Prototipado de agentes con decodificacion especulativa: la integracion de DFlash2 permite medir el impacto de la decodificacion especulativa en latencia por token en flujos de agente.
- Generacion de contenido creativo sin filtros: util en entornos controlados donde se requiere ficcion o texto sin restricciones de contenido.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| BetterBench quick, single stream | 421,4 tok/s de media en decodificacion | 40/40 tareas, tp 2, Radeon AI PRO R9700 |
| Prueba de needle | Superada a 73K tokens | Correctitud |
| Prompts limite (8) | 8/8 respondidos | Comparativa: Swift MX3.2 rechazo 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 51,0 GB; con cuantizacion IQ6R-V4 el contenedor requiere aproximadamente esa cifra, repartida en tp 2 entre dos GPU.
- GPU recomendadas: Radeon AI PRO R9700 (verificado en configuracion tp 2 con Radiance 2.6.0). Compatibilidad con NVIDIA no documentada.
- GPU de consumo: no cabe en una unica GPU consumer de 24 GB; requiere al menos dos GPU con suficiente VRAM agregada o una GPU de 48 GB o superior (no verificado).
- Despliegue: Radiance 2.5.0 o superior (probado en 2.6.0) mediante Docker; no se distribuyen pesos GGUF ni safetensors para llama.cpp, Ollama o vLLM.
- Latencia y throughput: 421,4 tok/s de decodificacion en tp 2 con Radeon AI PRO R9700, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 | 35B totales / 3B activos | 200K | Radiance `.rad` | apache-2.0 | Cuantizado IQ6R-V4 + DFlash2 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | bf16 (safetensors presumible) | apache-2.0 | Base sin cuantizar del que deriva |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | apache-2.0 | Modelo original sin abliteration |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter de decodificacion especulativa |

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo carece de mecanismos de rechazo, lo que implica riesgo de generar contenido danino o inapropiado sin filtros; no es apto para despliegue publico sin moderacion externa.
- No se ha medido la degradacion por cuantizacion (no hay figura KL ni referencia bf16), por lo que la perdida de calidad frente al modelo base es desconocida.
- El formato Radiance `.rad` es propietario y solo funciona con el runtime Radiance; no es portable a llama.cpp, vLLM, Ollama ni TGI.
- La licencia apache-2.0 se hereda del base, pero el uso comercial de una variante uncensored puede tener implicaciones legales y de responsabilidad que deben evaluarse.
- Los datos de benchmarks son limitados (solo BetterBench quick y pruebas de correctitud del autor); no hay evaluaciones independientes.
- Los idiomas soportados no estan documentados.
- El modelo esta verificado unicamente en Radeon AI PRO R9700 con ROCm; el rendimiento en otras GPU no esta confirmado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Modelo base (Heretic): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor relacionado: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Comunidad Launch80 Discord: https://discord.gg/launch80
