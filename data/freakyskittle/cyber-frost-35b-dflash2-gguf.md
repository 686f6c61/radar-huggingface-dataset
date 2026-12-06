# freakyskittle/Cyber-Frost-35B-DFlash2-GGUF

## Resumen

Cyber-Frost-35B-DFlash2-GGUF es una conversion al formato GGUF del drafter de decodificacion especulativa DFlash2, publicado por el usuario freakyskittle a partir del modelo original Blackfrost-AI/Cyber-Frost-35B-DFlash2. No se trata de un modelo generativo autonomo, sino de un modelo borrador (draft model) de 5 capas disenado para acelerar la inferencia de un modelo objetivo Cyber-Frost-35B, especializado en ciberseguridad, mediante decodificacion especulativa.

El drafter incorpora un selector de candidatos top-16 con block size 8 y fue entrenado con salidas on-policy del modelo objetivo. Su funcion es proponer tokens que el modelo grande verifica en paralelo, reduciendo el coste por token generado. El repositorio incluye tres cuantizaciones (BF16, Q8_0 y Q4_K_M) con tests de humo superados sobre llama.cpp.

La relevancia actual radica en que permite desplegar aceleracion especulativa en entornos llama.cpp, incluyendo hardware de consumo y GPUs integradas, sin depender de SGLang ni de infraestructura de datacenter. El modelo hereda la licencia Apache-2.0 del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model de decodificacion especulativa), 5 capas, block size 8, selector de candidatos top-16 |
| Parametros totales | 395.158.784 (segun safetensors; el nombre comercial "35B" se refiere al modelo objetivo, no al drafter) |
| Parametros activos | no disponible (no es un MoE declarado; el objetivo si usa expertos) |
| Longitud de contexto | no disponible para el drafter; el ejemplo de uso del objetivo configura 32768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (hereda el tokenizer del objetivo, `tokenizer.ggml.pre` = `qwen35`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (arquitectura `dflash`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de tipo DFlash2, con 5 capas y un mecanismo de propuesta por bloques (block size 8) que emplea un selector de candidatos top-16. Lee los estados ocultos del modelo objetivo en las capas 19, 23, 27, 31 y 35, lo que le permite condicionar sus propuestas al contexto interno del modelo grande. El tokenizer y los metadatos derivan del objetivo Cyber-Frost-35B (mask token id 248077, pre-tokenizer `qwen35`).

El entrenamiento se realizo con salidas on-policy generadas por el propio Cyber-Frost-35B, de modo que el drafter aprende a predecir la distribucion real del objetivo en lugar de una distribucion aproximada. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La innovacion principal es la integracion de este drafter en llama.cpp mediante los tipos `draft-dflash2` y `qwen4exp`, con soporte para mantener expertos en CPU (`-ot "per_layer_token_embd=CPU,exps=CPU"`) y atencion flash.

## Capacidades

- No genera texto de forma autonoma: es exclusivamente un modelo borrador que propone tokens para que el modelo objetivo los verifique.
- Acelera la decodificacion del objetivo Cyber-Frost-35B mediante decodificacion especulativa por bloques.
- Aprovecha estados ocultos intermedios del objetivo (capas 19, 23, 27, 31, 35) para alinear sus propuestas.
- Soporta cuantizacion agresiva (Q4_K_M, 240 MB) manteniendo tasas de aceptacion altas en los tests realizados.
- Compatible con llama.cpp upstream con soporte `draft-dflash2` y `qwen4exp`.
- Capacidades multilingues, tool calling o agentes: no disponibles en el drafter por si mismo; dependen del modelo objetivo.
- Capacidad especial: decodificacion especulativa con verificacion paralela y selector top-16.

## Casos de uso

- Aceleracion de inferencia en produccion: emparejar el drafter con Cyber-Frost-35B en llama-server para reducir la latencia por token en tareas de ciberseguridad, aprovechando la verificacion paralela de bloques de 8 tokens.
- Despliegue en hardware de consumo: con la variante Q4_K_M (240 MB) y expertos en CPU, permite decodificacion especulativa en GPUs integradas como la Radeon 680M usada en los tests.
- Analisis de codigo y scripts de seguridad: el test de humo genera scripts Python correctos (por ejemplo, `is_prime`) a temperatura 0, lo que lo hace util en pipelines de generacion de utilidades de auditoria.
- Servicio de asistencia tecnica en ciberseguridad: al reducir latencia, mejora la experiencia en conversaciones multi-turno donde el objetivo mantiene contexto de hasta 32768 tokens.
- Entornos con memoria limitada: al ocupar solo 240-801 MB, deja la mayor parte de la VRAM para el modelo objetivo y sus expertos.
- Evaluacion y experimentacion con decodificacion especulativa: sirve como caso de referencia para medir tasas de aceptacion y longitud media aceptada en distintas cuantizaciones.
- Integracion en pipelines CI/CD de generacion de codigo: combinado con el objetivo, acelera la produccion de parches y scripts en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos son tests de humo (no benchmarks) sobre un unico prompt de generacion de un script `is_prime` en Python a temperatura 0, con el objetivo Cyber-Frost-35B Q4_K_M en llama-server (Vulkan, Radeon 680M, expertos en CPU):

| Cuantizacion del drafter | Aceptados / propuestos | Tasa de aceptacion | Longitud media aceptada |
|---|---:|---:|---:|
| BF16 | 82 / 105 | 78% | 3.34 |
| Q8_0 | 82 / 105 | 78% | 3.34 |
| Q4_K_M | 84 / 102 | 82% | 3.47 |

El autor indica que las cifras de speedup de la model card original corresponden a SGLang sobre una B300 y no son extrapolables a este entorno. Los tokens/s en el equipo de prueba estan limitados por el streaming de expertos desde mmap.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0.8 GB en BF16, 0.43 GB en Q8_0 y 0.24 GB en Q4_K_M, mas el espacio del modelo objetivo.
- El modelo objetivo Cyber-Frost-35B requiere ademas su propia VRAM; el ejemplo oficial descarga expertos a CPU con `-ot "per_layer_token_embd=CPU,exps=CPU"`.
- GPUs recomendadas: no hay recomendacion oficial; los tests se ejecutaron en una Radeon 680M (GPU integrada) con Vulkan y `GGML_VK_DISABLE_ASYNC=1`.
- Cabe en cualquier GPU de consumo, incluidas integradas, dado su tamano reducido; el cuello de botella es el modelo objetivo.
- Opciones de despliegue: llama.cpp upstream (llama-server) con soporte `draft-dflash2` y `qwen4exp`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma fiable; el autor advierte que los tokens/s medidos no reflejan el rendimiento del drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Frost-35B-DFlash2-GGUF (este) | Drafter DFlash2, 5 capas | 395 M | no disponible | Apache-2.0 | GGUF |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Drafter DFlash2 original | no disponible | no disponible | Apache-2.0 | safetensors (presumible) |
| Cyber-Frost-35B (objetivo) | Modelo generativo con expertos | ~35B (nominal) | 32768 en ejemplo | no disponible | GGUF |
| Otros drafters EAGLE/Medusa | Drafters especulativos | variable | no disponible | variable | variable |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un objetivo Cyber-Frost-35B emparejado no produce salidas utiles.
- Requiere una build de llama.cpp con soporte `draft-dflash2` y `qwen4exp` (upstream master); versiones estables pueden no incluirlo.
- Los tests de humo se basan en un unico prompt y no constituyen una evaluacion representativa; las tasas de aceptacion pueden variar mucho segun la tarea.
- El nombre "35B" del repositorio puede inducir a error: el drafter tiene 395 millones de parametros; el tamano de 35B corresponde al modelo objetivo.
- No hay informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas propias; estos riesgos recaen en el modelo objetivo.
- La licencia Apache-2.0 se hereda del modelo fuente, pero conviene verificar las condiciones del objetivo Cyber-Frost-35B para uso comercial conjunto.
- El rendimiento depende fuertemente de la configuracion (expertos en CPU, atencion flash, tipo de KV cache) y del hardware; las cifras de speedup publicadas corresponden a SGLang en B300 y no aplican a llama.cpp.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freakyskittle/Cyber-Frost-35B-DFlash2-GGUF
- Modelo base (drafter original): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo objetivo GGUF: https://huggingface.co/freakyskittle/Cyber-Frost-35B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
