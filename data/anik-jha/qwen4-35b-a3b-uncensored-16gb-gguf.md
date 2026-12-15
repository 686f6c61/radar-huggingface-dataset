# anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-16GB-GGUF es una cuantizacion GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La ficha corresponde al repositorio publicado por el usuario anik-jha, que aplica tecnicas de poda de expertos (expert pruning, REAP) y cuantizacion con imatrix para reducir el modelo a un tamano manejable de aproximadamente 16 GB, pensado para ejecutarse en GPU de consumo mediante llama.cpp.

El modelo base Qwen4-35B-A3B cuenta con unos 18.920.993.920 parametros totales segun los metadatos del Hub, con activacion dispersa por expertos, lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno. Esta version "uncensored" elimina las capas de rechazo del modelo original mediante tecnicas de abliteration, orientandose a casos de uso donde se requiere menor filtrado en las respuestas.

El repositorio acumula 16.688 descargas y 6 likes, con licencia Apache 2.0 y acceso restringido (gated) que exige aceptar condiciones en Hugging Face. Es relevante ahora porque demuestra el ecosistema de derivados comunitarios sobre modelos MoE abiertos: poda de expertos, cuantizacion agresiva y desbloqueo de contenido, todo empaquetado para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer; derivada de Qwen/Qwen4-35B-A3B con poda de expertos (REAP) |
| Parametros totales | 18.920.993.920 (segun metadatos del Hub); el nombre del repo indica 35B-A3B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; el nombre del repo indica un objetivo de ~16 GB, pero no se detallan los niveles exactos (Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: en lugar de activar todos los parametros en cada token, enruta la computacion a un subconjunto de expertos, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base, el autor del repositorio aplica dos transformaciones principales: abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones para reducir la censura del modelo) y poda de expertos mediante REAP (Router-weighted Expert Activation Pruning), una tecnica que elimina expertos poco utilizados ponderando su activacion por el router.

La cuantizacion se realiza con imatrix (importance matrix), que calibra los niveles de cuantizacion segun la importancia estadistica de cada peso, mejorando la calidad frente a una cuantizacion uniforme. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Modo "uncensored": respuestas con menor filtrado de contenido sensible gracias a la abliteration.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Ejecucion local mediante llama.cpp (etiqueta "llama.cpp").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cuantizado a ~16 GB cabe en tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5080) y permite ejecutar un MoE de gran tamano total sin depender de la nube.
- Generacion de texto creativo sin filtrado: la abliteration reduce los rechazos en tareas de escritura creativa, roleplay o generacion de ficcion con tematicas sensibles.
- Prototipado de asistentes conversacionales: la compatibilidad con endpoints y llama.cpp facilita integrar el modelo en pipelines de desarrollo y pruebas rapidas.
- Investigacion sobre poda de expertos: el repositorio sirve como referencia practica de REAP e imatrix aplicados a un MoE, util para estudiar el impacto de la poda en la calidad.
- Evaluacion de cuantizacion agresiva: permite medir la degradacion de calidad de un MoE cuantizado a ~16 GB frente al modelo base de mayor precision.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del hardware del usuario, adecuado para prototipos con informacion sensible.
- Experimentacion con modelos sin censura para analisis de sesgos: util en investigacion sobre seguridad y alineacion para comparar respuestas filtradas y no filtradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB segun el nombre del repositorio; el tamano real depende del nivel de cuantizacion elegido dentro del repo (51,1 GB totales, lo que sugiere varios archivos GGUF).
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5080 (16 GB o mas de VRAM) para el archivo de ~16 GB; A100 o H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM; no cabe en tarjetas de 8-12 GB sin offloading a RAM.
- Opciones de despliegue: llama.cpp (etiqueta explicita), Ollama y servidores compatibles con GGUF; compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-16GB-GGUF (este) | 18,9B totales (metadatos) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (segun nombre) | No disponible | Apache 2.0 | Hugging Face |
| Otros derivados abliterated de Qwen | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros, licencia y disponibilidad. Los modelos alternativos de la misma categoria (MoE abiertos cuantizados para consumo) no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- La poda de expertos (REAP) puede degradar la calidad en dominios donde los expertos eliminados eran relevantes; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- La cuantizacion a ~16 GB con imatrix introduce perdida adicional de precision frente al modelo base en BF16/FP16.
- Existe una discrepancia entre el nombre del repo (35B-A3B) y los metadatos del Hub (18,9B), no aclarada en la informacion disponible; conviene verificar el tamano real antes de planificar el despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada en pipelines.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas aqui; revisar la licencia de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados y longitud de contexto no disponibles, lo que impide garantizar su comportamiento en espanol o en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
