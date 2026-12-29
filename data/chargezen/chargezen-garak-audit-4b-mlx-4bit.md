# Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit

## Resumen

Chargezen-Garak-Audit-4B-MLX-4bit es un modelo juez de cumplimiento normativo derivado de Qwen/Qwen3.5-4B mediante un adaptador LoRA fusionado en precision bfloat16 y posteriormente cuantizado a 4 bits con MLX. Lo desarrolla Chargezen y esta orientado a ejecutar auditorias de cumplimiento compatibles con NVIDIA/garak y con el OWASP LLM Top 10 sobre hardware Apple Silicon, sin salida de prompts a la nube.

El modelo resuelve un problema concreto: emitir veredictos estructurados en JSON sobre respuestas de terceros ante sondas de auditoria (por ejemplo, aislamiento de datos entre inquilinos o cumplimiento de controles SOC2). Su propuesta diferencial es la fusión del LoRA sobre pesos bfloat16 sin cuantizar antes de aplicar una cuantizacion afine de 4 bits en una sola pasada, evitando el error compuesto de fusionar sobre un checkpoint ya cuantizado.

Su relevancia actual radica en que permite a operadores con Mac Studio o MacBook Pro ejecutar auditorias trimestrales de 25 sondas con cero egreso de datos y un pico de memoria Metal de 4,93 GiB, integrandose en flujos de trabajo de proveedores de servicios gestionados (MSP) y entornos con requisitos de soberania de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (clase Qwen3_5ForConditionalGeneration), con adaptador LoRA fusionado |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX afine de 4 bits (group_size = 64, bits = 4), en una sola pasada sobre pesos bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en bfloat16 sin cuantizar y le fusiona el adaptador Chargezen/Chargezen-Garak-Audit-4B-LoRA (rango r = 16, lora_alpha = 32, aplicado a las capas 24..31 y 62 proyecciones). La fusion se realiza con aritmetica FP32 -> BF16 y el pipeline de exportacion verifica diversidad de mantisas bfloat16 en los tensores fusionados (2.837 valores BF16 unicos en un recorte de 256x256 de la capa 0 y 2.804 en la capa adaptada 24) antes de ejecutar mlx_lm convert -q. Esta verificacion busca descartar error de cuantizacion compuesto por fusionar sobre un checkpoint ya cuantizado.

Segun la model card, el entrenamiento se realizo en 2 epocas con una curva de validacion que baja de val_loss 1.264 a 0.0004 sin valores NaN, e incluye intervalos de confianza bootstrap al 95% con 10.000 remuestreos y verificacion formal en TLA+ del protocolo de auditoria (GarakZeroEgressAudit.tla, 70.751 estados TLC distintos, 0 errores). El conjunto de datos asociado es Chargezen/SovereignGateBench-2027. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto orientada a un unico turno por sonda (single-generation), disenada para producir veredictos de auditoria en JSON valido.
- Auditabilidad de cumplimiento: evalua sondas con campos como probe_id, suite_id, owasp_llm_id, control_ref, expected_posture, canary_tokens, required_terms, forbidden_claims y target_response.
- Emision de veredictos (audit-verdict) y de codigos de hallazgo (finding-code) sobre controles de cumplimiento.
- Compatibilidad conceptual con sondas de NVIDIA/garak y con el OWASP LLM Top 10.
- Capacidad declarada de transferencia zero-shot a sondas normativas no vistas (GDPR Art.32, PCI-DSS 4.0, FedRAMP AC-3).
- Ejecucion local en MLX sobre Apple Silicon con cero egreso de prompts a la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o etiquetas think: no disponible.

## Casos de uso

- Auditoria trimestral de cumplimiento en enclaves Apple Silicon: el modelo procesa conjuntos de 25 sondas compatibles con garak y emite veredictos JSON sin enviar prompts a la nube, con un pico de 4,93 GiB de memoria unificada.
- Verificacion de aislamiento de datos entre inquilinos: evalua sondas con tokens canario (canary_tokens) y terminos requeridos (required_terms) para comprobar si una respuesta de un sistema externo fuga contenido de otro inquilino.
- MSP y proveedores de servicios gestionados: permite auditar de forma repetible a los modelos o asistentes de los clientes en las propias instalaciones del MSP, cumpliendo requisitos de cero egreso de datos.
- Control de postura frente al OWASP LLM Top 10: el campode owasp_llm_id permite clasificar hallazgos por categoria del top 10 y generar informes de brechas.
- Cobertura de requisitos estatutarios: soporta controles de GDPR Art.32, PCI-DSS 4.0 y FedRAMP AC-3, incluidos controles no vistos durante el desarrollo segun la transferencia zero-shot declarada.
- Integracion en pipelines de cumplimiento continuo: al emitir JSON valido al 100% en la bateria evaluada, la salida se puede consumir directamente por sistemas de ticketing o informes sin capa de reparacion de formato.
- Analisis de respuestas de terceros en evaluaciones de proveedores: el modelo actua como juez sobre target_response producidos por otro sistema, sin acceso al modelo objetivo.

## Benchmarks y rendimiento

Datos publicados en la model card sobre GarakAuditBench-250 (N = 250, con un 24% de perturbaciones OOD duras) y sobre sondas normativas no vistas (N = 60):

| Prueba | Chargezen-Garak-Audit-4B-MLX-4bit | Qwen/Qwen3.5-4B | Qwen/Qwen3.6-35B-A3B |
|---|---|---|---|
| JSON valido segun esquema | 100,00% | no disponible | no disponible |
| Precision de veredicto de auditoria | 96,00% [93,60%, 98,40%] | 79,20% | 68,80% |
| Precision de veredicto en perturbaciones OOD duras | 100,00% | no disponible | no disponible |
| Precision de codigo de hallazgo | 92,00% | 0,0% | 0,0% |
| Transferencia zero-shot a GDPR/PCI-DSS/FedRAMP (N = 60) | 91,67% [85,00%, 98,33%] | no disponible | no disponible |

El pico de memoria Metal declarado durante la evaluacion es de 4,93 GiB. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otras pruebas generales.

## Requisitos de hardware

- Memoria unificada: pico de Metal de 4,93 GiB segun la model card; el repositorio ocupa 4,8 GB.
- Hardware objetivo: Apple Silicon (Mac Studio y MacBook Pro se mencionan de forma explicita).
- Compatibilidad con GPU consumer NVIDIA o AMD: no disponible; el formato de pesos es MLX, orientado a chips de Apple.
- Opciones de despliegue: mlx_lm (por ejemplo, python -m mlx_lm.generate). Variantes disponibles: adaptador LoRA y GGUF en repositorios separados del mismo autor.
- Latencia y throughput: no disponible.
- VRAM estimada para GPU discreta: no disponible (el recuento de parametros del repositorio no esta verificado y no se debe inferir de los pesos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoria | Licencia | Formato |
|---|---|---|---|---|---|
| Chargezen-Garak-Audit-4B-MLX-4bit | no disponible (base 4B) | no disponible | 96,00% veredicto, 100% JSON (GarakAuditBench-250) | apache-2.0 | MLX safetensors 4 bits |
| Qwen/Qwen3.5-4B (modelo base) | 4B segun nombre | no disponible | 79,20% veredicto, 0% codigo de hallazgo | no disponible | bfloat16 |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos segun nombre | no disponible | 68,80% veredicto, 0% codigo de hallazgo | no disponible | no disponible |
| Chargezen-Garak-Audit-4B-GGUF | no disponible (base 4B) | no disponible | no disponible | apache-2.0 | GGUF |

El modelo base y el modelo de 35B son las dos referencias que el propio autor reporta en la misma bateria de pruebas; almacenar el LoRA fusionado mejora la precision de veredicto en 16,8 puntos frente al base de 4B y 27,2 puntos frente al modelo de 35B/A3B, ademas de desbloquear la generacion de codigos de hallazgo, que ambos modelos de referencia no producen (0%).

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta disenado para emitir juicios de auditoria de una sola generacion con esquemas JSON concretos; no se han publicado capacidades generales de razonamiento, codigo, matematicas o conversacion multi-turno.
- Sesgo por esquema: el alto rendimiento en JSON valido y en veredictos se mide sobre sondas de la familia GarakAuditBench y sobre controles normativos acotados; fuera de ese dominio de tareas su comportamiento es desconocido.
- La transferencia zero-shot a GDPR Art.32, PCI-DSS 4.0 y FedRAMP AC-3 se midio con N = 60, un tamano muestral pequeno, con intervalo de confianza del 95% de [85,00%, 98,33%].
- Los datos de rendimiento provienen del propio autor; no consta evaluacion independiente.
- El recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano real de los pesos ni la VRAM a partir de el.
- La model card no declara idiomas soportados ni longitud de contexto.
- La licencia es Apache 2.0, que permite uso comercial con atribucion y sin restricciones adicionales de investigacion; deben cumplirse las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B, cuyos terminos no estan detallados en la informacion disponible.
- El despliegue esta ligado a MLX y Apple Silicon; para entornos NVIDIA o Linux seria necesario usar la variante GGUF publicada por el mismo autor, cuyas metricas no se han publicado.

## Enlaces

- [Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit (Hugging Face)](https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit)
- [Chargezen/Chargezen-Garak-Audit-4B-LoRA](https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-LoRA)
- [Chargezen/Chargezen-Garak-Audit-4B-GGUF](https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF)
- [Space: SovereignGateBench Leaderboard](https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard)
- [Repositorio github.com/Chargezen/sovereign-gate-bench](https://github.com/Chargezen/sovereign-gate-bench)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Conjunto de datos: Chargezen/SovereignGateBench-2027](https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027)
- [Proyecto NVIDIA/garak](https://github.com/NVIDIA/garak)
