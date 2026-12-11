# firelzrd/Qwen4-35B-A3B-Unbound-RR

## Resumen

Qwen4-35B-A3B-Unbound-RR es un ajuste fino experimental del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario firelzrd en Hugging Face. Se trata de una variante de la familia Qwen4 de Alibaba Cloud con arquitectura MoE (Mixture of Experts), disenada para reducir la tendencia del modelo a entrar en bucles de repeticion durante las fases de razonamiento (thinking loops). El sufijo RR significa Repetition-Reduced.

El cambio aplicado es quirurgico: se ponen a cero 1.048.576 pesos (el 0,003% del total) en las columnas de la matriz `self_attn.o_proj.weight` de la ultima capa (capa 39, atencion completa) que leen de las cabezas de atencion 9 y 12 (256 columnas cada una). La estructura del modelo es identica a la del original; no se trata de una arquitectura con capas en bucle.

El modelo es relevante como experimento de interpretabilidad y control de comportamiento: demuestra que la ablacion selectiva de cabezas de atencion puede mitigar patologicamente la repeticion en tareas agenticas de codigo sin alterar la arquitectura ni la velocidad de inferencia. El autor lo clasifica explicitamente como candidato experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion completa en la capa 39 |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (la prueba se hizo con ~145k tokens de contexto) |
| Tipos de cuantizacion | BF16 (pesos del repo); GPTQ INT4 y otro formato de 4 bits usados en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base de Alibaba Cloud, un transformer con mezcla de expertos (MoE) y atencion completa en la ultima capa. La unica modificacion respecto a nokeepai/Qwen4-35B-A3B-Unbound es la puesta a cero de dos conjuntos de 256 columnas en la matriz de proyeccion de salida de atencion (`o_proj`) de la capa 39, correspondientes a las cabezas 9 y 12 (indexadas desde 0). No hay reentrenamiento ni ajuste adicional: es una edicion directa de pesos.

La idea proviene de la discusion de la comunidad Qwen/Qwen4-35B-A3B #130, titulada "Fixing thinking loops", que la reportaba sin numeros. El autor la implementa y la mide sobre conversaciones agenticas reales de codigo de aproximadamente 145k tokens, con el sampler por defecto del servidor (temperatura 1.0, top-k 20, top-p 0.95). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking), heredado del modelo base.
- Generacion de codigo y asistencia en tareas agenticas de programacion de multiples pasos.
- Soporte de conversaciones multi-turno con contexto largo (las pruebas usaron ~145k tokens).
- Capacidad de procesamiento image-text-to-text segun los tags del repositorio (aunque la model card se centra en texto).
- Reduccion de bucles de repeticion en el razonamiento: el objetivo principal del ajuste.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia agentica de codigo en sesiones largas: el modelo esta pensado para conversaciones de ~145k tokens en las que el original tendia a repetir frases durante el razonamiento; la ablacion reduce ese fallo de 16/24 a 7/24 en las pruebas del autor.
- Investigacion sobre interpretabilidad de cabezas de atencion: sirve como caso de estudio de como la ablacion selectiva de cabezas afecta al comportamiento de repeticion sin cambiar la arquitectura.
- Evaluacion comparativa de tecnicas anti-looping: util para investigadores que comparan ablacion de cabezas frente a otras estrategias (penalizacion de repeticion, samplers, etc.).
- Prototipado de agentes de codigo de multiples pasos: adecuado para entornos de experimentacion donde el coste de un bucle infinito en el razonamiento es alto.
- Despliegue en pipelines de CI/CD como asistente de revision: el modelo mantiene la misma velocidad que el original (un solo tensor editado, mismo grafo de computo).
- Base para nuevos ajustes de reduccion de repeticion: el metodo (cero en columnas de cabezas concretas) es reproducible y puede extenderse a otras cabezas o capas.

## Benchmarks y rendimiento

Datos de la model card sobre deteccion de bucles (no son benchmarks de calidad general):

| Prueba | Original Unbound | Este modelo | p-valor |
|---|---|---|---|
| 12 prompts propensos a bucle x 2 muestras | 16/24 (67%) | 7/24 (29%) | 0,02 |
| 9 prompts x 3 muestras (historial sin cambios) | 10/27 (37%) | 2/27 (7%) | 0,019 |
| 8 prompts que no hacian bucle antes | 0/8 | 0/8 | no aplica |

Medido sobre la build GPTQ INT4 servida por QEngine; con el mismo cambio aplicado a otro formato de 4 bits, el resultado fue 16/24 -> 9/24. No se han publicado resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 56,8 B de parametros, en BF16 se necesitan aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion INT4 (GPTQ), el peso se reduce a unos 28-30 GB, lo que podria caber en una GPU de 48 GB (A6000, L40S) o en configuraciones multi-GPU consumer.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; A6000 o L40S para INT4.
- No cabe en una unica GPU consumer de 24 GB (RTX 4090) en BF16; en INT4 requeriria offloading o multi-GPU.
- Despliegue: transformers (libreria indicada), QEngine para la build GPTQ INT4; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput: sin cambios respecto al original segun el autor (mismo grafo, un tensor editado); no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Repeticion en pruebas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-RR (este) | 56,8 B | no disponible | 7/24 (29%) | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | 16/24 (67%) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la metrica de repeticion reportada por el autor; no hay datos de calidad general ni de rendimiento en benchmarks estandar para ninguno de los tres en la informacion disponible.

## Limitaciones y advertencias

- Estado experimental: el autor lo clasifica como candidato; no se han comprobado cabezas de control, benchmarks de calidad general ni otras cargas de trabajo.
- Medicion limitada: todas las pruebas provienen de una unica sesion de codigo; 24-27 muestras por celda; el detector de bucles es heuristico.
- Los pesos BF16 de este repositorio no se probaron directamente con la prueba de replay; las mediciones se hicieron sobre la build GPTQ INT4.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible, pero heredados del modelo base.
- Restriccion de atribucion: segun el NOTICE del modelo base, cualquier servicio alojado, API o producto derivado debe acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Idiomas soportados no confirmados; no se garantiza cobertura multilingue.
- El cambio de pesos es una edicion manual sin validacion exhaustiva; puede afectar a comportamientos no medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion de la comunidad sobre bucles: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- nokeep: https://nokeep.ai
