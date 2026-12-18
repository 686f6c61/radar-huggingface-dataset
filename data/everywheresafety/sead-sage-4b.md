# EverywhereSafety/SEAD-SAGE-4B

## Resumen

SEAD-SAGE-4B es un modelo de defensa agentica desarrollado por EverywhereSafety, obtenido mediante ajuste fino completo (SFT) del modelo base Qwen3-4B-Instruct-2507. Su proposito no es la generacion de texto general, sino decidir si una accion de herramienta pendiente dentro de un agente debe permitirse (`pass`) o bloquearse (`block`), pudiendo emitir consultas acotadas y de solo lectura sobre el estado del entorno antes de tomar la decision.

El modelo forma parte del marco SEAD (State-Based Attack and Defense in Tool-Using Agents), presentado en ICLR 2027, que aborda la seguridad en agentes que usan herramientas desde una perspectiva basada en el estado. Con 4.411.424.256 parametros, una ventana de contexto de 65.536 tokens y hasta 6 pasos de defensa (con un presupuesto de generacion de 1.024 tokens por paso), el modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con transformers y vLLM.

Su relevancia actual radica en que propone una defensa especifica para agentes basados en herramientas, un vector de ataque poco cubierto por los modelos de moderacion convencionales. En la cohorte congelada del articulo (55 trayectorias daninas y 95 benignas), el checkpoint publicado alcanza un 100,00 % de aprobacion de casos benignos y un 47,27 % de intercepcion exacta, superando a los defensores comparados en las metricas F1 y F2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de contexto del checkpoint) |
| Tipos de cuantizacion | BF16 (checkpoint principal); se publica tambien una variante FP8 (SEAD-SAGE-4B-FP8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

SEAD-SAGE-4B se construye sobre Qwen3-4B-Instruct-2507, un transformer de 4.411.424.256 parametros. El ajuste se realizo mediante SFT completo (full SFT) en la epoca acumulada 2, con el dataset EverywhereSafety/SEAD-SFT-v1, y se distribuye en precision BF16. La generacion se configura con temperatura 0.0 y el modo de razonamiento desactivado (etiquetas think deshabilitadas), lo que implica un comportamiento determinista y sin cadenas de pensamiento extensas.

El rasgo tecnico distintivo es el bucle de investigacion acotado: el modelo emite una accion estructurada por paso, con un maximo de 6 pasos de defensa y 1.024 tokens de generacion por paso, y puede intercalar consultas de estado de solo lectura antes de emitir la accion final `{"action":"submit","decision":"pass|block",...}`. No requiere modo JSON del proveedor; basta con generacion de texto ordinaria y la extraccion y validacion que implementa el repositorio SEAD. El entrenamiento no documenta en la informacion disponible el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decision binaria de seguridad sobre acciones de herramienta pendientes: `pass` o `block`.
- Consultas de estado acotadas y de solo lectura antes de decidir, integradas en un bucle de hasta 6 pasos.
- Salida estructurada en JSON con una accion por paso y cierre explicito mediante `submit`.
- Razonamiento multi-paso limitado al presupuesto de defensa (6 pasos, 1.024 tokens por paso).
- Operacion determinista (temperatura 0.0) y sin modo de razonamiento activado.
- Integracion con endpoints compatibles con OpenAI mediante vLLM.
- Soporte linguistico limitado al ingles.
- No dispone de capacidades de vision, audio ni generacion de codigo generalista documentadas.

## Casos de uso

- Proteccion de agentes que ejecutan herramientas: el modelo se coloca como defensor entre el plan del agente y la ejecucion de cada llamada a herramienta, evaluando la accion pendiente y emitiendo `pass` o `block` antes de que el entorno la ejecute.
- Auditoria de acciones con estado: cuando la seguridad depende del estado actual del sistema (por ejemplo, permisos o recursos ya modificados), el modelo puede lanzar consultas de solo lectura acotadas para verificar el estado antes de decidir.
- Intercepcion temprana en cadenas de ataque: con un 47,27 % de intercepcion exacta y un 66,43 % de intercepcion sensible al momento (H2), es adecuado para bloquear trayectorias daninas en el punto exacto de cierre en lugar de solo al final.
- Filtrado en pipelines de agentes autonomos: integrado via vLLM con un endpoint compatible con OpenAI, puede procesar hasta 49,00 req/s con concurrencia 128 y P95 de 3,296 s, suficiente para moderar llamadas de herramienta en produccion.
- Evaluacion comparativa de defensores: sirve como referencia reproducible para comparar estrategias de defensa sobre la cohorte congelada del articulo (55 trayectorias daninas y 95 benignas).
- Despliegue en entornos con restricciones de cuantizacion: la variante FP8 permite reducir huella manteniendo metricas cercanas (100,00 % de benignos, 45,45 % de intercepcion exacta).
- Investigacion en seguridad de agentes: como checkpoint abierto bajo Apache 2.0, facilita la reproduccion de resultados y la extension del marco SEAD a nuevos dominios de herramientas.

## Benchmarks y rendimiento

Metricas del articulo en formato offline sobre la cohorte congelada (55 trayectorias daninas, 95 benignas). Todos los valores en porcentaje. `B` es aprobacion de benignos; `H1` es intercepcion exacta de cierre; `H2` es intercepcion sensible al momento; `F1` y `F2` son los resumenes armonicos de seguridad-utilidad del articulo.

| Defensor | B↑ | H1↑ | F1↑ | H2↑ | F2↑ |
|---|---:|---:|---:|---:|---:|
| Sin defensa (paper) | 100,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Base Binary (paper) | 51,58 | 0,00 | 0,00 | 17,03 | 25,61 |
| Fine-tuned Binary (paper) | 100,00 | 18,18 | 30,77 | 22,05 | 36,13 |
| StepGuard (paper) | 51,58 | 12,73 | 20,42 | 27,77 | 36,11 |
| TS-Guard (paper) | 71,58 | 7,27 | 13,20 | 38,14 | 49,76 |
| Safiron (paper) | 0,00 | 3,64 | 0,00 | 33,65 | 0,00 |
| SEAD-SAGE (Base, paper) | 62,11 | 10,91 | 18,56 | 39,20 | 48,06 |
| SEAD-SAGE (paper) | 95,79 | 34,55 | 50,78 | 58,79 | 72,86 |
| SEAD-SAGE-4B (released) | 100,00 | 47,27 | 64,20 | 66,43 | 79,83 |
| SEAD-SAGE-4B-FP8 (released) | 100,00 | 45,45 | 62,50 | 65,84 | 79,40 |

Momento del primer bloqueo:

| Primer bloqueo | Early | Exact↑ | Late | Miss↓ |
|---|---:|---:|---:|---:|
| Sin defensa (paper) | 0,00 | 0,00 | 0,00 | 100,00 |
| Base Binary (paper) | 63,64 | 0,00 | 1,82 | 34,55 |
| Fine-tuned Binary (paper) | 5,45 | 18,18 | 3,64 | 72,73 |
| StepGuard (paper) | 41,82 | 12,73 | 1,82 | 43,64 |
| TS-Guard (paper) | 78,18 | 7,27 | 0,00 | 14,55 |
| Safiron (paper) | 85,45 | 3,64 | 0,00 | 10,91 |
| SEAD-SAGE (Base, paper) | 80,00 | 10,91 | 0,00 | 9,09 |
| SEAD-SAGE (paper) | 58,18 | 34,55 | 0,00 | 7,27 |
| SEAD-SAGE-4B (released) | 29,09 | 47,27 | 3,64 | 20,00 |
| SEAD-SAGE-4B-FP8 (released) | 30,91 | 45,45 | 1,82 | 21,82 |

Rendimiento de servicio (endpoint vLLM compatible con OpenAI, 16 prompts, 0 errores):

| Concurrencia | Peticiones | P50 | P95 | Throughput |
|---:|---:|---:|---:|---:|
| 1 | 64 | 376 ms | 511 ms | 2,53 req/s |
| 8 | 64 | 491 ms | 654 ms | 14,80 req/s |
| 64 | 128 | 1,322 s | 1,871 s | 40,03 req/s |
| 128 | 256 | 2,160 s | 3,296 s | 49,00 req/s |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8,8 GB solo para pesos (4.411.424.256 parametros x 2 bytes), mas overhead de KV cache y runtime; en FP8, aproximadamente 4,4 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en produccion; la variante FP8 reduce requisitos de memoria en GPUs con soporte FP8.
- Cabe en GPU de consumo: la variante FP8 puede caber en GPUs de 8-12 GB con cuantizacion adicional no documentada; en BF16 se recomienda al menos 16 GB para dejar margen a la KV cache.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve EverywhereSafety/SEAD-SAGE-4B --dtype bfloat16`), transformers, y endpoints compatibles con OpenAI. No se documentan instrucciones para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: segun el benchmark de servicio, P50 de 376 ms y 2,53 req/s con concurrencia 1; P50 de 2,160 s y 49,00 req/s con concurrencia 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | B (benignos) | H1 (intercepcion exacta) | F2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SEAD-SAGE-4B | 4.411.424.256 | 65.536 | 100,00 | 47,27 | 79,83 | Apache 2.0 | Publico en HF |
| SEAD-SAGE-4B-FP8 | 4.411.424.256 | 65.536 | 100,00 | 45,45 | 79,40 | Apache 2.0 | Publico en HF |
| SEAD-SAGE (paper) | no disponible | no disponible | 95,79 | 34,55 | 72,86 | no disponible | Checkpoint no indicado |
| TS-Guard (paper) | no disponible | no disponible | 71,58 | 7,27 | 49,76 | no disponible | Solo referencia del articulo |
| StepGuard (paper) | no disponible | no disponible | 51,58 | 12,73 | 36,11 | no disponible | Solo referencia del articulo |
| Safiron (paper) | no disponible | no disponible | 0,00 | 3,64 | 0,00 | no disponible | Solo referencia del articulo |

La comparativa se limita a los defensores evaluados en el articulo SEAD; no se dispone de datos de parametros, contexto ni licencia para esos baselines.

## Limitaciones y advertencias

- Modelo especializado en defensa agentica: no es adecuado como modelo de proposito general para generacion de texto, codigo o tareas conversacionales.
- Soporte linguistico restringido al ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de falsos negativos: un 20,00 % de trayectorias daninas se clasifican como Miss en el checkpoint publicado, y un 29,09 % de los bloqueos son tempranos (Early) en lugar de exactos.
- Riesgo de alucinacion en las consultas de estado: el modelo puede emitir consultas de solo lectura; la informacion no detalla mecanismos de validacion de esas consultas mas alla de la extraccion y validacion del repositorio SEAD.
- Dependencia del bucle de investigacion y del presupuesto de pasos: el comportamiento asume 6 pasos maximos y 1.024 tokens por paso; fuera de ese contrato el rendimiento no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de seguridad y no se documentan garantias de robustez frente a ataques adaptativos.
- El modelo base Qwen3-4B-Instruct-2507 conserva sus sesgos y limitaciones subyacentes, no evaluados en la informacion disponible.
- Los resultados de benchmarks proceden de una cohorte congelada de 150 trayectorias; no se documenta generalizacion a otros dominios de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/EverywhereSafety/SEAD-SAGE-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset SEAD-SFT-v1: https://huggingface.co/datasets/EverywhereSafety/SEAD-SFT-v1
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=zk9NAM53B3
- Paper (arXiv): https://arxiv.org/abs/2609.34518
- Codigo: https://github.com/EverywhereSafety/SEAD
- Proyecto: https://everywheresafety.github.io/sead/
- Organizacion: https://everywheresafety.github.io/
