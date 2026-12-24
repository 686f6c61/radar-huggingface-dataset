# Hygaard/Hy4.1-flash-Q8-MLX

## Resumen

Hy4.1 Flash Q8 MLX es una cuantización en 8 bits de los expertos enrutados del modelo base Hy4.1 Flash de Tencent, realizada por el usuario Hygaard para ejecución en Apple Silicon mediante la librería MLX. Se trata de una conversión preliminar pensada para establecer una referencia de alta precisión antes de generar cuantizaciones más agresivas, como un Q4 construido directamente desde el mismo checkpoint BF16.

El modelo base es un Mixture of Experts (MoE) de Tencent con capacidad de razonamiento y pesos de visión, y se distribuye con pesos auxiliares de Engram y un borrador especulativo propietario denominado DFly2.1. La relevancia actual radica en que permite ejecutar el modelo en equipos con memoria unificada muy grande (el autor lo probó en un Mac M5 Ultra de 256 GB) usando decodificación especulativa y offload de tablas Engram a SSD.

Esta ficha documenta la variante cuantizada publicada en Hugging Face, con el repositorio ocupando 301,2 GB y licencia Tencent Hy License v1.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención y pesos de visión; etiqueta `hy_v4_flash` / `hunyuan` |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible (solo se indica que es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX affine con group size de 64 para expertos enrutados; tablas Engram y pesos de visión en precisión de origen (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (`other`) |
| Formato de pesos | safetensors (MLX), indexados mediante `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es una arquitectura Mixture of Experts de Tencent que incorpora pesos de visión y tablas Engram, cuatro de las cuales suman 118,02 GiB en disco en BF16. La cuantización de Hygaard convierte únicamente los expertos enrutados a MLX affine 8-bit con group size de 64, manteniendo el resto de componentes en precisión original.

Se distribuye por separado un borrador especulativo DFly2.1 de Tencent (pesos, mapa de tensores y configuración) que se activa mediante decodificación especulativa con `mtp_enabled: true` en oMLX. Para usarlo, el autor documenta un procedimiento manual de enlace del shard del borrador, fusión de `DFly2.1/draft-map.json` dentro de `weight_map`, actualización de `metadata.total_size` y ajuste de `dfly_num_hidden_layers` a 5.

No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO).

## Capacidades

- Generación de texto y razonamiento: las pruebas del autor alcanzaron el límite de 2.048 tokens durante el razonamiento en todas las configuraciones probadas.
- Razonamiento multi-paso con modo de razonamiento (generación de tokens de razonamiento previos a la respuesta).
- Capacidad de visión: los pesos de visión están presentes en el paquete, aunque el autor indica que no ha probado visión.
- Contexto largo: el autor probó un prompt de 4.117 tokens; no se ha validado el comportamiento con contextos prolongados.
- Decodificación especulativa: compatible con el borrador DFly2.1 de Tencent mediante el runtime oMLX parcheado.
- Offload de tablas Engram a SSD: configurable en oMLX para aliviar la memoria unificada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Desarrollo local en Mac de gran memoria: ejecución del modelo en equipos Apple Silicon con 256 GB de memoria unificada mediante oMLX 0.8.9, con offload de tablas Engram a SSD para ajustar el uso de RAM.
- Investigación en cuantización: comparación de la calidad del Q8 MLX frente a futuras cuantizaciones (por ejemplo Q4 desde BF16) para evaluar la degradación por cuantización de los expertos enrutados.
- Evaluación de decodificación especulativa: use el borrador DFly2.1 con oMLX parcheado (PR #7000) para medir ganancias de throughput frente a la configuración estándar (24,96 tok/s sin MTP frente a 64,55 tok/s con DFly2.1 a profundidad 5).
- Razonamiento de sesiones largas: con un cap de 2.048 tokens de razonamiento y prompts de 4.117 tokens, puede usarse en tareas de razonamiento complejo donde se prioriza calidad frente a latencia.
- Prototipado de asistentes locales: base para un asistente conversacional offline en estaciones de trabajo Mac sin dependencia de servicios en la nube.
- Benchmarking de runtimes MLX: el paquete sirve como referencia reproducible para medir el impacto de parches de runtime (oMLX PR #7000) y ajustes de profundidad (depth 3 frente a 5).
- Pruebas de visión (pendiente de validar): los pesos de visión están presentes, por lo que puede emplearse en experimentos de entrada multimodal una vez validada esa ruta en el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de decodificación en un Mac M5 Ultra de 256 GB con oMLX 0.8.9, sobre un prompt de 4.117 tokens, temperatura cero y prefix caching desactivado:

| Configuración | Decode (tokens/s) | Tiempo total (s) |
|---|---:|---:|
| Stock, MTP desactivado | 24,96 | 86,32 |
| Parcheado, DFly2.1 profundidad 3 | 54,54 | 39,97 |
| Parcheado, DFly2.1 profundidad 5 | 64,55 | 34,12 |

Las tres ejecuciones alcanzaron el límite de 2.048 tokens durante el razonamiento. Además, dos peticiones de texto breves decodificaron a 24,99 y 25,17 tokens/s en stock (incluyendo tokens de razonamiento), como pruebas de humo.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible como cifra cerrada; el repositorio ocupa 301,2 GB y las cuatro tablas Engram en BF16 suman 118,02 GiB en disco, con opción de offload a SSD en oMLX.
- Equipo probado: Mac M5 Ultra con 256 GB de memoria unificada.
- Compatibilidad con GPU de consumo tipo NVIDIA: no disponible; esta conversión está orientada a Apple Silicon mediante MLX.
- Despliegue: runtime oMLX 0.8.9 (versión estándar o parcheada con el PR #7000 de jundot/omlx para decodificación especulativa). Otros runtimes MLX compatibles no se mencionan.
- Rendimiento observado: 24,96 tok/s en stock sin MTP; hasta 64,55 tok/s con DFly2.1 a profundidad 5 en un único request.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (mismo tamano o misma tarea) en la información disponible. Sólo puede señalarse la comparación interna entre configuraciones del propio runtime recogida en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash Q8 MLX (Hygaard) | no disponible | no disponible | 24,96–64,55 tok/s según config | Tencent Hy License 1.0 | HF (Este repositorio) |
| tencent/Hy4.1-flash (BF16) | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | HF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión preliminar: el autor la describe como una referencia de alta precisión, no como una cuantización optimizada para el máximo rendimiento ni para el mínimo de memoria.
- El procedimiento para activar el borrador DFly2.1 no es automático: exige crear una copia local del directorio, enlazar el shard, fusionar `DFly2.1/draft-map.json` en el `weight_map`, actualizar `metadata.total_size` y editar `config.json`.
- Requiere hardware muy especializado: las pruebas se limitan a un Mac M5 Ultra de 256 GB; no hay datos de comportamiento en equipos con menos memoria unificada ni en GPU.
- La ruta de visión y el contexto largo no están validados por el autor.
- Los datos de rendimiento son de un único request sobre un prompt fijo, sin prefix caching, y miden velocidad de decodificación, no tiempo hasta respuesta completa ni throughput sostenido.
- El verificador por defecto generó texto de razonamiento diferente entre ejecuciones, lo que introduce variabilidad en resultados reproducibles.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación y calidad del modelo base: no se han publicado datos de evaluación que permitan cuantificarlo.
- Restricciones de licencia: Tencent Hy License, Version 1.0; utilice la licencia enlazada para verificar condiciones de uso comercial antes de aplicar el modelo en producción.
- La cuantización en 8 bits de los expertos enrutados puede degradar la precisión frente al BF16 original; no se han publicado evaluaciones comparativas de calidad.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint BF16 de origen (revisión específica): https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Licencia Tencent Hy License 1.0: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- Runtime oMLX y PR de decodificación especulativa: https://github.com/jundot/omlx/pull/7000
