# ExemplumLab/qwen2.5-1.5b-http-api-distill-v1

## Resumen

`ExemplumLab/qwen2.5-1.5b-http-api-distill-v1` es un adaptador LoRA (PEFT) de ambito restringido a tarea, publicado por ExemplumLab sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su proposito concreto es la generacion y gestion de peticiones HTTP: construir solicitudes, elegir el esquema de autenticacion, manejar paginacion y redirecciones, y seleccionar acciones de recuperacion ante respuestas 4xx/5xx. El adaptador se entrena mediante un metodo etiquetado como `distill` y se distribuye en precision bf16.

No es un modelo de proposito general ni un chat generalista: es un ajuste especifico que debe cargarse sobre la revision fijada del modelo base de Qwen2.5 de 1.5B parametros. El interes practico radica en su tamano reducido (apto para despliegues compactos de integracion de API) y en que incluye evidencia de evaluacion reproducible con hashes SHA-256 y un pack de validacion propio.

El repositorio ocupa aproximadamente 0.1 GB y contiene unicamente el adaptador (no incluye pesos fusionados, GGUF ni bundles MLX). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-1.5B-Instruct); adaptador LoRA PEFT sobre el base |
| Parametros totales | 1.5 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (declarado); no se incluyen bundles GGUF ni MLX en esta version |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros, mediante PEFT LoRA. La revision del modelo base fijada es `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`. El metodo de ajuste se etiqueta como `distill` y la receta asociada es `http-api-distill-qwen25-1p5b-v1` (ruta `tuning/optimization/http-api-distill-qwen25-1p5b-v1/recipe.yaml`).

El entrenamiento emplea el pack `http-api-distill-basics` con 598 ejemplos de entrenamiento y 195 de validacion. El calendario de ajuste es de 60 pasos con tasa de aprendizaje 0.0001. Se publican los SHA-256 del dataset (`75efcb7d...`) y de la validacion (`0374ca42...`) para verificar la procedencia. No se detallan la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del ajuste LoRA y la destilacion declarada.

## Capacidades

- Generacion de texto orientada a la construccion de peticiones HTTP.
- Seleccion del esquema de autenticacion adecuado para un endpoint dado.
- Gestion de paginacion y seguimiento de redirecciones.
- Seleccion de acciones de recuperacion ante respuestas de error 4xx y 5xx.
- Integracion con esquemas y reglas de recuperacion proporcionados en el prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible como capacidad declarada; la tarea se centra en HTTP.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion automatica de clientes HTTP: el adaptador construye solicitudes correctas a partir de un endpoint y un esquema dados en el prompt, reduciendo el codigo de integracion manual en servicios internos.
- Orquestacion de llamadas a API en agentes: el modelo elige el esquema de autenticacion y gestiona paginacion y redirecciones, lo que resulta util en pipelines donde un agente debe recorrer resultados paginados.
- Recuperacion ante errores en integraciones: ante respuestas 4xx/5xx, el adaptador selecciona una accion de recuperacion (reintento, refresco de token, backoff), adecuado para capas de resiliencia en microservicios.
- Despliegue compacto en entornos con recursos limitados: al ser un adaptador de 1.5B en bf16, puede ejecutarse en GPU de consumo, lo que facilita integraciones de API ligeras en el borde o en entornos de desarrollo.
- Validacion de contratos de API en CI: el adaptador puede generar peticiones de prueba a partir de esquemas para comprobar que un endpoint responde segun lo esperado.
- Asistencia en documentacion de integraciones: genera ejemplos de llamadas HTTP con autenticacion y manejo de paginacion a partir de la especificacion del servicio.

## Benchmarks y rendimiento

| Pack | Version | Base | Adaptador | p50 base | p50 adaptador |
|---|---|---:|---:|---:|---:|
| `http-api` | `2027-01` | 0/30 | 28/30 | 2025 ms | 1513 ms |

| Pack | Version | Passed | Total | Rate | State |
|---|---|---:|---:|---:|---|
| `http-api` | `2027-01` | 28 | 30 | 93.3% | verified |

Los datos corresponden a evidencia del split de desarrollo (dev); la evidencia sellada es privada y solo se publica en recuentos. Los valores del base provienen de una reejecucion emparejada bf16-vllm-0.35 y la fila base del leaderboard publicado difiere como maximo en un caso. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 1.5B en bf16 se situa en torno a 3-4 GB, mas el overhead del adaptador LoRA.
- GPU recomendadas: no especificadas por el autor; por tamano, es compatible con GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas de VRAM (estimacion basada en el tamano del base, no en datos del autor).
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base); la evidencia cita una reejecucion con `bf16-vllm-0.35`, por lo que vLLM es una opcion compatible. No se incluyen bundles GGUF ni MLX en esta version.
- Latencia y throughput estimados: p50 de 1513 ms en el pack de evaluacion `http-api` (frente a 2025 ms del base); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExemplumLab/qwen2.5-1.5b-http-api-distill-v1 | 1.5 B (base) + LoRA | no disponible | 28/30 en pack http-api (dev) | Apache 2.0 | Adaptador PEFT en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5 B | no disponible | 0/30 en pack http-api (dev) | Apache 2.0 | Pesos completos en Hugging Face |
| Alternativas de 1.5B para tareas HTTP | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es frente a su propio modelo base: el adaptador pasa de 0/30 a 28/30 en el pack `http-api` de desarrollo y reduce la latencia p50 de 2025 ms a 1513 ms. No se dispone de comparativas con otros adaptadores o modelos especializados en HTTP en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido a tarea: no es un modelo de chat de proposito general; su uso fuera de la generacion y gestion de peticiones HTTP no esta respaldado por la evaluacion.
- Las puntuaciones reportadas son mediciones deterministas del pack de desarrollo, no afirmaciones de capacidad general; la evidencia sellada es solo en recuentos y no se incluye.
- Es una release solo de adaptador: no incluye pesos fusionados, GGUF ni bundles MLX, lo que obliga a cargar el base fijado.
- Requiere validacion propia en prompts, esquemas y runtime antes de desplegar en produccion.
- Riesgo de alucinacion en esquemas o endpoints no cubiertos por el entrenamiento; debe acompanarse de validacion estructural de las peticiones generadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la evaluacion se centra en la tarea HTTP.
- Restricciones de licencia: Apache 2.0, heredada del base; el uso comercial esta permitido sujeto a los terminos de dicha licencia.
- La fecha de creacion del repositorio indicada (2026-12-23) y la version del pack (`2027-01`) deben verificarse contra los hashes publicados (`SHA256SUMS`).

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/qwen2.5-1.5b-http-api-distill-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Los resultados de busqueda web proporcionados no contienen enlaces relevantes al modelo (corresponden a perfiles de LinkedIn y directorios de centros educativos sin relacion).
