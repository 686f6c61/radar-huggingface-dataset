# AI45Research/AgentDoG-Jev-Qwen3.5-4B

## Resumen

AgentDoG-Jev-Qwen3.5-4B es un modelo de seguridad ("guard") para agentes de IA, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) dentro del framework AgentDoG2. Su funcion es evaluar trayectorias de agentes de horizonte largo y emitir un juicio binario de seguridad (`safety`) en un unico pase forward, sin generacion autoregresiva de texto explicativo. Resuelve el problema de detectar riesgos emergentes en tareas de agente multi-paso (manipulacion encubierta de objetivos, violaciones de autoridad, perdida de control) de forma barata y rapida.

El modelo parte de AI45Research/AgentDoG1.5-Qwen3.5-4B, a su vez derivado de la familia Qwen3.5, y cuenta con 4.205.751.296 parametros en formato safetensors. Su interes radica en que sustituye la diagnosis generativa de AgentDoG2 por una lectura de decision en un solo paso, lo que reduce latencia y coste por evaluacion, manteniendo la taxonomia de riesgo del framework (18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real).

Se publica bajo licencia Apache 2.0, con soporte declarado unicamente para ingles, y esta pensado para integrarse como guardrail en pipelines de agentes, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en el checkpoint Qwen3.5-4B, afinado sobre AI45Research/AgentDoG1.5-Qwen3.5-4B. La innovacion principal no esta en la arquitectura sino en la interfaz de inferencia: AgentDoG-Jev realiza una evaluacion de trayectoria en un unico pase forward y lee una decision binaria de seguridad mediante un mapeo de decision especifico del repositorio, en lugar de generar un juicio estructurado token a token como hace AgentDoG2.

El entrenamiento se enmarca en el framework AgentDoG2, que combina una taxonomia de riesgo ampliada (18 fuentes, 21 modos de fallo, 11 danos), dos benchmarks (ATBench-Pro para trayectorias completas y ManipulationArena para manipulacion encubierta de objetivos) y un bucle de mejora denominado SafeRSI. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Evaluacion binaria de seguridad de trayectorias de agente en un solo pase forward (campo de decision `safety`).
- Deteccion de riesgos de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, perdida de control.
- Clasificacion alineada con la taxonomia AgentDoG2 de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Integracion como guardrail previo o posterior a la ejecucion de acciones de un agente.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria transformers.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo emite decisiones, no llamadas a herramientas.
- Capacidades multilingues: limitadas a ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Auditoria de trayectorias de agentes en produccion: el modelo recibe la secuencia de acciones y observaciones de un agente y devuelve una etiqueta de seguridad en un unico pase, lo que permite filtrar ejecuciones completas antes de que sus efectos se consoliden.
- Guardrail de runtime en pipelines de agentes: al ser una evaluacion de un solo paso, puede insertarse como comprobacion de bajo coste entre pasos de un agente que opera sobre APIs externas, reduciendo la latencia frente a la diagnosis generativa de AgentDoG2.
- Deteccion de manipulacion encubierta de objetivos: entrenado en el marco de ManipulationArena, es adecuado para marcar planes de ataque reutilizables adaptados a la ejecucion en vivo del agente.
- Evaluacion de seguridad en investigacion: util para comparar politicas de agente y harnesses de ejecucion midiendo la tasa de trayectorias marcadas como inseguras.
- Filtrado de datos de entrenamiento para agentes: clasificar trayectorias sinteticas o registradas y descartar las que el modelo marque como inseguras antes de usarlas en ajuste fino.
- Despliegue en infraestructura modesta: con ~4,2B parametros en safetensors, cabe en GPUs de consumo con cuantizacion, lo que facilita su uso como guard local en entornos de desarrollo.
- Monitorizacion continua en bucle SafeRSI: usar las decisiones atribuidas a fallos para mejorar el harness de ejecucion y la politica de completado de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia figuras comparativas (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnosis fina en ATBench) sin incluir los valores en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, 4,2B parametros en FP16 requieren aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, una A100 o H100 ofrecen margen amplio; una RTX 4090 (24 GB) permite FP16 sin problema.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y en tarjetas de 16 GB con cuantizacion, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card afirma que la evaluacion en un solo pase reduce la latencia de decision binaria frente a la diagnosis generativa, pero sin cifras concretas en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-Qwen3.5-4B | ~4,2B | Juicio binario de seguridad en un pase | no disponible | apache-2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | Diagnosis generativa de trayectoria | no disponible | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B | Juicio binario de seguridad en un pase | no disponible | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0.8B | Juicio binario de seguridad en un pase | no disponible | no disponible | Hugging Face |
| Llama-3.1-AgentDoG-Jev-8B | 8B | Juicio binario de seguridad en un pase | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2/Jev, ya que la informacion proporcionada no incluye datos de rendimiento frente a guardrails de terceros.

## Limitaciones y advertencias

- Idioma: solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No es un modelo de proposito general: emite una decision binaria de seguridad mediante un mapeo especifico del repositorio; no debe usarse para generacion de texto abierta.
- Riesgo de falsos negativos y positivos: al reducir la evaluacion a un unico pase y una etiqueta binaria, se pierde la trazabilidad de la diagnosis fina que ofrece AgentDoG2.
- Sesgos: no se documentan en la informacion disponible; al entrenarse sobre taxonomias y benchmarks concretos, puede heredar los sesgos de esos datos.
- Alucinacion: no aplica en el sentido generativo, pero la decision puede ser incorrecta si la trayectoria de entrada queda fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 y el checkpoint intermedio AgentDoG1.5 deben verificarse por separado.
- Caveat de produccion: no se publican cifras de latencia, throughput ni contexto maximo, por lo que el dimensionamiento debe validarse empiricamente antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-Qwen3.5-4B
- GitHub del proyecto: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Getting Started: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
